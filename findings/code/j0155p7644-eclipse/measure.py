"""J0155+7644: period, eclipse depth in each colour, wrong-period control, strength of the humps in each colour,
and the same measurement on two eclipsing pairs already listed by J. van Roestel. Needs numpy. Prints and writes numbers.json (about two minutes)."""
import csv,json,numpy as np; np.set_printoptions(legacy='1.25')
from collections import defaultdict
TAU=2*np.pi; MIN=1440.; EDGE=1.5          # EDGE: minutes the light takes to fall in the model
def read(f): return list(csv.DictReader(open(f)))
def group(rows,key,val):                  # rows -> {set: [time, flux, error, field number]}
    o=defaultdict(list)
    for r in rows:
        v=val(r)
        if v and np.isfinite(v[1]) and v[2]>0: o[key(r)].append(v)
    return {k:[np.array(x) for x in zip(*v)] for k,v in o.items()}
def mag(r,m0): f=10**(-.4*(float(r['mag'])-m0)); return float(r['bjd_tdb']),f,max(f*float(r['err'])/1.0857,.003*f),int(r.get('field') or 0)
def phase(t,P,T0): return ((t-T0)/P+.5)%1-.5
def notch(t,P,T0,W): return np.clip((W/2+EDGE/2-abs(phase(t,P,T0))*P*MIN)/EDGE,0,1)
def smooth(t,g,P,T0,nh=2): x=TAU*(t-T0)/P; return np.column_stack([(g==i)*1. for i in np.unique(g)]+[u(h*x) for h in range(1,nh+1) for u in(np.cos,np.sin)])
def lsq(A,f,w): return np.linalg.lstsq(A*w[:,None],f*w,rcond=None)[0]
def prepare(S,P,T0,W,nh=2):               # clip points over 4.5 sigma off (outside the eclipse only) and scale errors to the scatter
    out={}
    for b,(t,f,e,g) in S.items():
        A=np.column_stack([smooth(t,g,P,T0,nh),-notch(t,P,T0,W)]); ins=notch(t,P,T0,W)>0; k=np.ones(len(t),bool)
        for _ in range(4): r=(f-A@lsq(A,f,k/e))/e; s=max(1,1.4826*np.median(abs(r[k]))); k=ins|(abs(r)<4.5*s)
        o=k&~ins; e=e*max(1,((r[o]**2).sum()/max(1,o.sum()-A.shape[1]))**.5); out[b]=[x[k] for x in(t,f,e,g)]
    return out
def chi2(D,P,T0,W,wt=None,nh=2):
    c=0
    for b,(t,f,e,g) in D.items(): w=1/e if wt is None else wt[b]/e; A=np.column_stack([smooth(t,g,P,T0,nh),-notch(t,P,T0,W)]); r=(f-A@lsq(A,f,w))*w; c+=r@r
    return c
def best(D,P,T0,W,wt=None,steps=((4e-8,3e-4,1.),(1.5e-8,1e-4,.5),(.5e-8,4e-5,.25))):   # grid walk in period, eclipse time and width
    x=np.array([P,T0,W]); c=chi2(D,*x,wt)
    for s in steps:
        for _ in range(12):
            y=min(((chi2(D,x[0]+i*s[0],x[1]+j*s[1],x[2]+k*s[2],wt),i,j,k) for i in(-1,0,1) for j in(-1,0,1) for k in(-1,0,1)),key=lambda q:q[0])
            if y[0]>=c-1e-9: break
            c=y[0]; x=x+np.array(y[1:])*s
    return x,c
def depth(d,P,T0,W,nh=2,half=False):      # share of the light lost at mid-eclipse, against the smooth curve there, with its error; strength = depth / error
    t,f,e,g=d; n=notch(t,P,T0+(P/2 if half else 0),W); A=np.column_stack([smooth(t,g,P,T0,nh),-n]); w=1/e; c=lsq(A,f,w); C=np.linalg.pinv((A*w[:,None]).T@(A*w[:,None])); ng=len(np.unique(g))
    lev=np.average(c[:ng],weights=[(g==i).sum() for i in np.unique(g)]); s=1 if not half else -1; m=lev+sum(c[ng+2*h]*(s**(h+1)) for h in range(nh)); return c[-1]/m,C[-1,-1]**.5/m,int((n>.5).sum()),c[-1]/C[-1,-1]**.5,c[-1]/lev,c[-1]
def hump(d,P,T0):                         # strength of the two-a-turn wave as a share of the mean light, eclipse left out
    t,f,e,g=d; k=abs(phase(t,P,T0))>.052; t,f,e,g=t[k],f[k],e[k],g[k]; A=smooth(t,g,P,T0); w=1/e; c=lsq(A,f,w); C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None])); ng=len(np.unique(g)); m=np.average(c[:ng],weights=[(g==i).sum() for i in np.unique(g)]); return -c[ng+2]/m,C[ng+2,ng+2]**.5/m
def steady(Dg,Dr,x):                       # hump the green light should have if the hidden light is steady and the red star changes as much in green as in red
    hr=hump(Dr,*x[:2])[0]; lr=depth(Dr,*x)[4]; lg=depth(Dg,*x)[4]; return hr/(1-lr)*(1-lg)
def boot(D,x,n,seed=1):                   # whole nights drawn again with replacement
    rng=np.random.default_rng(seed); o=[]
    for _ in range(n):
        wt={b:np.sqrt(np.bincount(rng.integers(0,len(u),len(u)),minlength=len(u))[i].astype(float)) for b,(t,*_) in D.items() for u,i in[np.unique(np.floor(t),return_inverse=True)]}; o.append(best(D,*x,wt)[0])
    return np.array(o)
N={}
if __name__=='__main__':
    z=read('ztf.csv'); im=read('images.csv'); gaia=read('gaia.csv')
    cat=group([r for r in z if r['band'] in 'gri'],lambda r:r['band']+' catalogue',lambda r:mag(r,{'g':21.3,'r':20.0,'i':18.6}[r['band']]))
    pic=group(im,lambda r:r['band']+' pictures',lambda r:(float(r['bjd_tdb']),float(r['ratio']),float(r['err']),0)); ga=group(gaia,lambda r:'Gaia '+r['band'],lambda r:mag(r,{'G':19.35,'BP':21.,'RP':18.}[r['band']]))
    ALL={**pic,**cat,**ga}; P,T0,W=.1448087,2459500.1296,18.5
    for _ in range(2): D=prepare(ALL,P,T0,W); F={b:D[b] for b in('g pictures','r catalogue','Gaia G')}; (P,T0,W),c=best(F,P,T0,W)       # r pictures show the same nights as the r catalogue: left out of the fit
    B=boot(F,(P,T0,W),300); lo,md,hi=np.percentile(B,[2.5,50,97.5],axis=0); print('orbit %.8f d (95%%: %.8f to %.8f) = %.4f min; mid-eclipse BJD_TDB %.5f (%.5f to %.5f); width at half depth %.2f min (%.1f to %.1f); chi2 %.0f for %d points'%(P,lo[0],hi[0],P*MIN,T0,lo[1],hi[1],W,lo[2],hi[2],c,sum(len(d[0]) for d in F.values())))
    N['ranges']='best value, then the 95% range of 300 night bootstraps'; N['orbit_d']=[round(P,8),round(lo[0],8),round(hi[0],8)]; N['orbit_min']=round(P*MIN,4); N['orbit_h']=round(P*24,5); N['mid_eclipse_bjd_tdb']=[round(T0,5),round(lo[1],5),round(hi[1],5)]; N['width_min']=[round(W,2),round(lo[2],2),round(hi[2],2)]
    N['light_lost']={}
    for b in('g pictures','r catalogue','r pictures','Gaia G','Gaia RP'):
        v=[depth(prepare({b:ALL[b]},P,T0,W,nh)[b],P,T0,W,nh) for nh in(2,3,4)]; h=depth(D[b],P,T0,W,half=True); N['light_lost'][b]=dict(share=round(v[0][0],3),err=round(v[0][1],3),points_inside=v[0][2],strength=round(v[0][3],1),with_3_and_4_waves=[round(v[1][0],3),round(v[2][0],3)],half_a_turn_later=[round(h[0],3),round(h[1],3),h[2]] if h[2]>3 else None); print(b,N['light_lost'][b])
    N['mid_eclipse_alone_minutes']={}                            # each data set alone, orbit and width fixed: minutes from the common mid-eclipse
    for b in('g pictures','r catalogue','r pictures','Gaia G'):
        x=np.arange(-8,8.01,.25); q=np.array([chi2({b:D[b]},P,T0+u/MIN,W) for u in x]); k=x[q<q.min()+1]; N['mid_eclipse_alone_minutes'][b]=[round(float(x[q.argmin()]),2),float(k.min()),float(k.max())]
    print('each data set alone, minutes from the common mid-eclipse (68% range):',N['mid_eclipse_alone_minutes'])
    g_=19.35-2.5*np.log10(depth(D['Gaia G'],P,T0,W)[5]); N['hidden_light_gaia_G']=round(g_,1); N['hidden_light_absolute_G_no_dust']=round(g_+5*np.log10(2.6136/100),1); print('hidden light: G %.1f, absolute %.1f at parallax 2.61 mas'%(g_,N['hidden_light_absolute_G_no_dust']))
    N['points_left_out_as_outliers']={b:len(ALL[b][0])-len(D[b][0]) for b in F}; N['points_used']={b:len(D[b][0]) for b in F}; print('points used',N['points_used'],'left out',N['points_left_out_as_outliers'])
    # wrong periods: smooth curve kept at the true orbit, eclipse free in phase and width at 1,000 other periods
    rng=np.random.default_rng(3); Q={}
    for b,(t,f,e,g) in F.items(): A=smooth(t,g,P,T0)/e[:,None]; q,_=np.linalg.qr(A); y=f/e; Q[b]=(t,1/e,q,y-q@(q.T@y))
    def strength(p):
        c=T0+np.arange(0,1,.01)*p; top=0
        for w in(12.,15.,18.,21.):
            s=0
            for t,ie,q,y in Q.values():
                n=-np.clip((w/2+EDGE/2-abs(((t[None]-c[:,None])/p+.5)%1-.5)*p*MIN)/EDGE,0,1)*ie; r=n-(n@q)@q.T; x=(r**2).sum(1); d=np.where(x>1,(r@y)/np.sqrt(np.maximum(x,1e-9)),0); s=s+np.maximum(d,0)**2
            top=max(top,s.max()**.5)
        return top
    wrong=[]
    while len(wrong)<1000:
        p=P*rng.uniform(.75,1.3)
        if min(abs(P/p*j-k+a*1.0027379*P) for j in(1,2,3) for k in(1,2,3) for a in range(-3,4))>.004: wrong.append(strength(p))
    N['strength_all_colours']=[round(strength(P),1),round(max(wrong),1)]; print('strength at the true period %.1f; best of 1,000 wrong periods %.1f'%tuple(N['strength_all_colours']))
    # the Gaia visits around the eclipse, in minutes from its middle
    t,f,e,g=D['Gaia G']; A=smooth(t,g,P,T0); n=notch(t,P,T0,W); c=lsq(np.column_stack([A,-n]),f,1/e); m=phase(t,P,T0)*P*MIN; k=abs(m)<13; o=np.argsort(m[k]); N['gaia_visits_min_lost']=[[round(a,1),round(b,3)] for a,b in zip(m[k][o],(1-f/(A@c[:-1]))[k][o])]; print('Gaia visits (minute, share lost):',N['gaia_visits_min_lost'])
    N['fall_time_test']={}
    for x in(.5,1.5,3.,5.,8.,12.): EDGE=x; N['fall_time_test'][x]=round(best(F,P,T0,W)[1],1)
    EDGE=1.5; m=min(N['fall_time_test'].values()); N['fall_time_test']={k:round(v-m,1) for k,v in N['fall_time_test'].items()}; print('misfit against the time the light takes to fall (min):',N['fall_time_test'])
    v=lambda M:TAU*(M*(P/365.25)**2)**(1/3)*215.03/(P*MIN); N['hidden_source_radius_below_suns']={'total mass %.1f'%M:round(3*v(M)/2,3) for M in(.6,1.,1.8)}; print('a fall within 3 minutes means a radius below (Suns)',N['hidden_source_radius_below_suns'])
    # humps, and the two listed stars
    N['humps']={'J0155+7644':{b:[round(x,3) for x in hump(D[b],P,T0)] for b in('g pictures','g catalogue','r pictures','r catalogue','i catalogue','Gaia G','Gaia RP')}}
    k=read('ztf_listed_stars.csv'); L={'ZTFJ0011-2033':(.141093738124492,2459082.96977174,13.5),'ZTFJ0151+0456':(.131221256367319,2458779.05063673,16.)}; N['listed_stars']={}
    for s,(p,t0,w) in L.items():
        d=group([r for r in k if r['star']==s],lambda r:r['band'],lambda r:mag(r,19.)); E={b:d[b] for b in 'gr'}; c0=t0+round((2459500-t0)/p)*p; x=(p,c0,w)
        for _ in range(2): G=prepare(E,*x); x,_c=best(G,*x)
        b_=boot(G,x,60); G3=prepare({b:v for b,v in d.items() if len(v[0])>20},*x); N.setdefault('green_hump_if_hidden_light_steady',{})[s]=round(steady(G['g'],G['r'],x),3); N['listed_stars'][s]=dict(orbits_since_list=int(round((c0-t0)/p)),orbit_d=round(x[0],8),orbit_err=round(b_[:,0].std(),8),minus_list_minutes=round((x[1]-c0)*MIN,2),err_minutes=round(b_[:,1].std()*MIN,2),width_min=round(x[2],1),light_lost={b:[round(q,3) for q in depth(G[b],*x)[:2]] for b in 'gr'}); N['humps'][s]={b:[round(q,3) for q in hump(v,x[0],x[1])] for b,v in G3.items()}
        print(s,N['listed_stars'][s])
    N['green_hump_if_hidden_light_steady']['J0155+7644']=round(steady(D['g pictures'],D['r catalogue'],(P,T0,W)),3)
    q=[r for r in im if r['band']=='g' and r['check_ratio'] not in('','nan')]; t,f,e=[np.array([float(r[c]) for r in q]) for c in('bjd_tdb','check_ratio','check_err')]; N['humps']['steady star in the same g pictures']=[round(x,3) for x in hump([t,f,e,0*t],P,T0)]
    N['steady_star_lost_in_eclipse_g']=[round(x,3) for x in depth([t,f,e,0*t],P,T0,W)[:2]]; print('steady star in g during the eclipse: light lost',N['steady_star_lost_in_eclipse_g'])
    for s_,h in N['humps'].items(): print('humps',s_,h)
    print('green hump expected if the hidden light is steady:',N['green_hump_if_hidden_light_steady'])
    json.dump(N,open('numbers.json','w'),indent=1)
