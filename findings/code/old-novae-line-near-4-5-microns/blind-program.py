"""look.py - is there an emission line at the place, between 4.45 and 4.57 micrometres?

1. Light at the place in every picture. Per visit all pictures are fitted together: one free star at the place in
   every picture, stars on a grid around it (half a pixel apart, not closer than 0.75 pixel) whose light changes only
   smoothly with colour, and a sloping background per picture. Star shapes come from star_shape of the item itself.
2. Search: a narrow bump (0.036 to 0.09 um wide) on a gently bent curve within 0.17 um, one height per visit.
   Z = common height / error, error = larger of the given errors and the real scatter of the item.
   Zloo = Z after the single most helpful picture is thrown away.
3. Checks: every visit, both sides, not a wide hump, sits at the place.
"""
import numpy as np
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import median_filter

STEP=0.1; HALF=8.0
def fine_star(ps,x,y):
    """one oversampled star shape from all pictures: least squares on a bilinear 0.25-pixel mesh, light smoothing"""
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    h=0.25; n=int(2*7/h)+1
    yy,xx=np.mgrid[:11,:11]
    dx=(xx[None]-x[:,None,None]).ravel(); dy=(yy[None]-y[:,None,None]).ravel(); p=ps.ravel()
    ok=np.isfinite(p)&(abs(dx)<6.9)&(abs(dy)<6.9); dx,dy,p=dx[ok],dy[ok],p[ok]
    fx=(dx+7)/h; fy=(dy+7)/h
    # cubic B-spline basis
    def b(f):
        i=np.floor(f).astype(int); t=f-i
        return i,np.stack([(1-t)**3/6,(3*t**3-6*t**2+4)/6,(-3*t**3+3*t**2+3*t+1)/6,t**3/6])
    ix,bx=b(fx); iy,by=b(fy); m=n+3
    r=np.tile(np.arange(len(p)),16); c=[];v=[]
    for a in range(4):
        for q in range(4):
            c.append((iy+q)*m+(ix+a)); v.append(bx[a]*by[q])
    A=sp.csr_matrix((np.concatenate(v),(r,np.concatenate(c))),shape=(len(p),m*m))
    D=sp.diags([1,-2,1],[0,1,2],shape=(m-2,m)); I=sp.identity(m)
    R=sp.vstack([sp.kron(I,D),sp.kron(D,I),0.01*sp.identity(m*m)])
    lam=2e-3
    co=sl.spsolve((A.T@A+lam*R.T@R).tocsc(),A.T@p)
    rms=np.sqrt(np.mean((A@co-p)**2))
    co=co.reshape(m,m)
    def star(ddx,ddy):
        ddx=np.asarray(ddx,float); ddy=np.asarray(ddy,float)
        out=np.zeros(ddx.shape); g=(abs(ddx)<6.9)&(abs(ddy)<6.9)
        ix,bx=b((ddx[g]+7)/h); iy,by=b((ddy[g]+7)/h); s=0
        for a in range(4):
            for q in range(4): s=s+co[iy+q,ix+a]*bx[a]*by[q]
        out[g]=s; return out
    return star,rms

def load(f):
    d=np.load(f); o={k:d[k] for k in d.files}
    for k in ('image','variance','star_shape','wavelength','x','y','mjy_per_unit'): o[k]=o[k].astype(float)
    return o

yy,xx=np.mgrid[:11,:11]
RFIT=4.6
def fit_visit(o,s,star,ndeg=3,hole=0.75,span=6.0,niter=4,relerr=0.03):
    w=o['wavelength'][s];im=o['image'][s]*o['mjy_per_unit'][s][:,None,None];va=o['variance'][s]*o['mjy_per_unit'][s][:,None,None]**2
    x,y,ps=o['x'][s],o['y'][s],o['star_shape'][s]
    good=~o['bad'][s]&np.isfinite(im)&np.isfinite(va)&(va>0)
    good&=np.hypot(xx[None]-x[:,None,None],yy[None]-y[:,None,None])<RFIT
    K=len(w); t=(w-4.55)/0.35
    B=np.polynomial.legendre.legvander(t,ndeg-1)
    g=np.arange(-span,span+.1,0.5); GX,GY=np.meshgrid(g,g); GX,GY=GX.ravel(),GY.ravel()
    rr=np.hypot(GX,GY); whole=(GX%1==0)&(GY%1==0)
    keep=(rr>=hole)&((rr<=3.6)|(whole&(rr<=6.2))); GX,GY=GX[keep],GY[keep]; G=len(GX)
    # star images of all grid positions in all pictures
    P=np.zeros((K,121,G))
    for k in range(K):
        P[k]=star(xx.ravel()[:,None]-x[k]-GX[None],yy.ravel()[:,None]-y[k]-GY[None])
    bgm=np.array([np.nanpercentile(np.where(good[k],im[k],np.nan),20) for k in range(K)])
    amp=np.nanpercentile(np.where(good,im,np.nan)-bgm[:,None,None],99)
    ntheta=G*ndeg; nl=4*K
    base=va.copy(); mask=good.copy(); model_nb=np.zeros_like(im)
    psig=np.full(G,max(0.3,amp))
    for it in range(niter):
        var=base+(relerr*model_nb)**2
        W=np.where(mask,1/var,0.).reshape(K,121)
        # local block per picture: place flux, background, 2 slopes
        AtA=np.zeros((ntheta,ntheta)); Atb=np.zeros(ntheta); L=[]
        for k in range(K):
            loc=np.c_[ps[k].ravel(),np.ones(121),(xx.ravel()-5)/5,(yy.ravel()-5)/5]
            w1=W[k]; N=(loc*w1[:,None]).T@loc+np.diag([1e-6,1e-6,1/0.1**2,1/0.1**2]); Ni=np.linalg.inv(N)
            WP=P[k]*w1[:,None]; C=loc.T@WP; b=im[k].ravel()*w1; b=np.nan_to_num(b)
            PP=P[k].T@WP-C.T@Ni@C; Pb=P[k].T@b-C.T@Ni@(loc.T@b)
            AtA+=np.kron(np.outer(B[k],B[k]),PP); Atb+=np.kron(B[k],Pb); L.append((loc,Ni,C,b))
        prior=np.concatenate([psig*fac for fac in ([1,.3,.15,.1][:ndeg])])
        H=AtA+np.diag(1/prior**2); cho=np.linalg.cholesky(H); 
        th=np.linalg.solve(cho.T,np.linalg.solve(cho,Atb)); Th=th.reshape(ndeg,G)
        f=np.zeros(K);e=np.zeros(K);res=np.zeros_like(im);
        nb=np.einsum('kpg,dg,kd->kp',P,Th,B).reshape(K,11,11)
        for k in range(K):
            loc,Ni,C,b=L[k]; q=Ni@(loc.T@b-C@(B[k]@Th)); f[k]=q[0]
            D=Ni[0]@C; J=np.kron(B[k],D); z=np.linalg.solve(cho,J); e[k]=np.sqrt(Ni[0,0]+z@z)
            res[k]=im[k]-nb[k]-(loc@q).reshape(11,11)
        model_nb=np.abs(nb)
        # sources that turned out bright get more freedom, faint ones less
        psig=np.clip(np.sqrt(Th[0]**2+(0.1*amp)**2),0.1,None)
        pull=res/np.sqrt(base+(relerr*(model_nb+np.abs(f)[:,None,None]*ps))**2)
        if it>=1:
            # wrong pixels: far from the model, but do not cut pixels that carry the place itself unless picture misfits
            r=np.hypot(xx[None]-x[:,None,None],yy[None]-y[:,None,None])
            mask=good&~((np.abs(pull)>6)&(r>1.5))&~((np.abs(pull)>8))
    r=np.hypot(xx[None]-x[:,None,None],yy[None]-y[:,None,None])
    core=(r<2.6)&mask
    chi=np.array([np.mean(pull[k][core[k]]**2)*core[k].sum()/max(1,core[k].sum()-2) for k in range(K)])
    share=np.array([(ps[k]*(mask[k]&(r[k]<2.6))).sum()/(ps[k]*(r[k]<2.6)).sum() for k in range(K)])
    return dict(w=w,f=f,e=e,chi=chi,share=share,res=res,var=base+(relerr*(model_nb+np.abs(f)[:,None,None]*ps))**2,mask=mask,idx=np.where(s)[0])

WIDTHS=(0.036,0.05,0.07,0.09)
BAND=(4.45,4.57)
def prep(m):
    e=np.sqrt(m['e']**2+(0.02*np.abs(m['f']))**2)*np.sqrt(np.maximum(1,m['chi']))
    g=(m['share']>0.75)&(m['chi']<4)&np.isfinite(m['f']+e)
    return m['w'][g],m['f'][g],e[g],m['v'][g],np.where(g)[0]
def item_scale(w,f,e,v):
    """real scatter of the pictures outside the band about a smooth curve, in units of their errors"""
    o=(w<BAND[0]-0.02)|(w>BAND[1]+0.02); w,f,e,v=w[o],f[o],e[o],v[o]
    A=np.array([(v==a)*1. for a in np.unique(v)]+[((w-4.55)/.35)**p for p in (1,2,3)]).T
    k=np.ones(len(w),bool)
    for _ in range(4):
        c=np.linalg.lstsq(A[k]/e[k][:,None],f[k]/e[k],rcond=None)[0]; r=(f-A@c)/e
        k=np.abs(r)<4*max(.5,1.48*np.median(np.abs(r)))
    return float(np.clip(np.sqrt((r[k]**2).sum()/(k.sum()-A.shape[1])),0.3,None))
def design(w,v,l0,wd):
    vs=np.unique(v); T=np.exp(-4*np.log(2)*((w-l0)/wd)**2)
    C=[(v==a)*1. for a in vs]+[(w-l0)/.1,((w-l0)/.1)**2-1]
    return vs,T,np.array(C).T
def fit1(w,f,e,v,l0,wd,scale=None,half=0.17,floor=1.0):
    """line heights per visit and the common height"""
    s=np.abs(w-l0)<half; w,f,e,v=w[s],f[s],e[s],v[s]
    vs,T,C=design(w,v,l0,wd)
    seen=np.array([T[v==a].max()>0.5 for a in vs]) if len(vs) else np.array([])
    if seen.sum()<2: return None
    A=np.c_[C]+0; L=np.array([T*(v==a) for a in vs[seen]]).T
    keep=np.ones(len(w),bool)
    for it in range(3):
        W=keep/e; X=np.c_[A,L]*W[:,None]; N=X.T@X+1e-9*np.eye(X.shape[1]); Ni=np.linalg.inv(N); c=Ni@(X.T@(f*W))
        r=(f-np.c_[A,L]@c)/e; far=T<0.1; dof=max(3,keep.sum()-X.shape[1]); sc=np.sqrt((r[keep]**2).sum()/dof)
        rob=1.48*np.median(np.abs(r))*np.sqrt(len(w)/dof)
        nk=~(far&(np.abs(r)>4*max(floor,rob)))
        if (nk==keep).all(): break
        keep=nk
    sc=max(floor,sc) if scale is None else scale
    a=c[-seen.sum():]; Cv=Ni[-seen.sum():,-seen.sum():]*sc**2; ae=np.sqrt(np.diag(Cv))
    ic=np.linalg.inv(Cv); o=np.ones(len(a)); se=1/np.sqrt(o@ic@o); A0=(o@ic@a)*se**2
    return dict(l0=l0,wd=wd,a=a,ae=ae,vis=vs[seen],z=a/ae,A=A0,sA=se,Z=A0/se,sc=sc,chi2=((r[keep])**2).sum(),n=int(keep.sum()),T=T,w=w,v=v,cont=(A@c[:A.shape[1]]),f=f,e=e,nseen=int(seen.sum()),nv=len(vs))
def loo(w,f,e,v,q):
    """height certainty when the most helpful single picture is left out"""
    k=np.where(np.abs(w-q['l0'])<q['wd']*0.6)[0]; best=q['Z']; zmin=q['z'].min()
    for i in k:
        g=np.ones(len(w),bool); g[i]=False
        r=fit1(w[g],f[g],e[g],v[g],q['l0'],q['wd'],scale=q['sc'])
        if r is None: continue
        best=min(best,r['Z'])
    return best
def search(w,f,e,v,band=BAND):
    best=None; fl=item_scale(w,f,e,v)
    for l0 in np.arange(band[0],band[1]+1e-6,0.005):
        for wd in WIDTHS:
            q=fit1(w,f,e,v,l0,wd,floor=fl)
            if q is None: continue
            # certainty that counts: common height, single best picture dropped
            if best is None or q['Z']>best['Z']: best=q
    if best is not None: best['Zloo']=loo(w,f,e,v,best)
    return best

def measure(file,change=None):
    o=load(file)
    if change is not None: change(o)
    star,rms=fine_star(o['star_shape'],o['x'],o['y']); out=[]
    for v in np.unique(o['visit']):
        s=o['visit']==v
        if s.sum()<8: continue            # too few pictures to model the neighbours; reported in the table
        r=fit_visit(o,s,star); r['v']=np.full(s.sum(),v); out.append(r)
    m={k:np.concatenate([r[k] for r in out]) for k in out[0]}
    m['x']=o['x'][m['idx']];m['y']=o['y'][m['idx']];m['ps']=o['star_shape'][m['idx']]; m['nvall']=len(np.unique(o['visit']))
    return m,star

def sides(w,f,e,v,q):
    """plain test: middle pictures against the left and against the right side, visit offsets removed; smaller certainty"""
    d=w-q['l0']; mid=np.abs(d)<0.5*q['wd']; out=[]
    for sg in (-1,1):
        lo=max(0.05,0.9*q['wd']); n=0;dn=0
        for a in np.unique(v):
            i=mid&(v==a); j=(sg*d>lo)&(sg*d<lo+0.09)&(v==a)
            if not j.any(): j=(sg*d>lo)&(sg*d<lo+0.18)&(v==a)      # no picture there: look a little further out
            if i.any() and j.any():
                wi,wj=1/e[i]**2,1/e[j]**2; D=(f[i]*wi).sum()/wi.sum()-np.median(f[j]); s2=1/wi.sum()+1.57/wj.sum(); n+=D/s2;dn+=1/s2
        out.append(n/np.sqrt(dn)/q["sc"] if dn>0 else np.nan)
    return out

def hump(w,f,e,v,q,excl=None):
    """whole range: does a wide hump explain the light better than a narrow line? returns chi2(narrow)-chi2(wide), best wide width"""
    vs=np.unique(v); t=(w-4.55)/.35; C=np.array([(v==a)*1. for a in vs]+[t,t*t]).T; ee=e*q["sc"]
    def c2(l0,wd):
        T=np.exp(-4*np.log(2)*((w-l0)/wd)**2); L=np.array([T*(v==a) for a in q['vis']]).T
        X=np.c_[C,L]/ee[:,None]; y=f/ee; c=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@c
        return np.minimum(r*r,16).sum()
    nar=min(c2(l,wd) for l in np.arange(q['l0']-.02,q['l0']+.021,.01) for wd in (.036,.05,.07,.09))
    W=[(c2(l,wd),wd) for l in np.arange(q['l0']-.06,q['l0']+.061,.02) for wd in (.13,.17,.22,.28,.35)]
    b=min(W); return nar-b[0],b[1]

def where(m,g,q,star):
    """where does the line light sit? per visit: best offset from the place (pixels), chi2(place)-chi2(best)"""
    yy,xx=np.mgrid[:11,:11]; off=np.arange(-2,2.01,.25); out=[]
    sel=g[np.abs(m['w'][g]-q['l0'])<0.17]          # same pictures as in q
    for a in q['vis']:
        ks=[(k,i) for i,k in enumerate(sel) if m['v'][k]==a and q['T'][i]>0.3]
        c2=np.zeros((len(off),len(off)))
        num=np.zeros_like(c2);den=np.zeros_like(c2);
        for k,i in ks:
            D=m['res'][k]+(m['f'][k]-q['cont'][i])*m['ps'][k]; r=np.hypot(xx-m['x'][k],yy-m['y'][k]); p=m['mask'][k]&(r<3.2)
            W=1/(m['var'][k][p]*max(1,m['chi'][k])); y=D[p]; y=y-(W*y).sum()/W.sum()
            for iy,oy in enumerate(off):
                for ix,ox in enumerate(off):
                    M=q['T'][i]*star(xx[p]-m['x'][k]-ox,yy[p]-m['y'][k]-oy); M=M-(W*M).sum()/W.sum()
                    num[iy,ix]+=(W*M*y).sum();den[iy,ix]+=(W*M*M).sum()
        gain=np.where(num>0,num**2/np.maximum(den,1e-9),0.); j=np.unravel_index(gain.argmax(),gain.shape)
        c=len(off)//2; out.append((float(np.hypot(off[j[0]],off[j[1]])),float(gain[j]-gain[c,c]),float(gain[j]),float(off[j[1]]),float(off[j[0]])))
    return out

# ---- limits (reasons in RESULT.md) ----
Z_LINE=4.5; Z_NEAR=3.5; Z_VISIT=1.5; Z_SIDE=3.0; BLIND=0.45
def decide(m,star,band=BAND,mask=None):
    w,f,e,v,g=prep(m)
    if mask is not None: o=~((w>mask[0])&(w<mask[1])); w,f,e,v,g=w[o],f[o],e[o],v[o],g[o]
    q=search(w,f,e,v,band)
    if q is None: return dict(ans='cannot tell',why='fewer than two visits looked',q=None)
    r=dict(q=q,ans='no line',why='')
    r['side']=sides(w,f,e,v,q); r['hump']=hump(w,f,e,v,q); r['place']=[]
    if q['Zloo']<Z_NEAR and q['Z']<Z_LINE:
        if q['sA']>BLIND: r['ans']='cannot tell'; r['why']='too uncertain: a line of %.1f mJy could hide'%(Z_LINE*q['sA'])
        return r
    r['place']=where(m,g,q,star); bad=[];soft=[]
    if q['Zloo']<Z_LINE: soft.append('certainty %.1f below the limit'%q['Zloo'])
    if q['z'].min()<Z_VISIT: (bad if q['Zloo']<Z_LINE else soft).append('not in every visit')
    if np.nanmin(r['side'])<Z_SIDE or np.isnan(r['side']).any(): (bad if np.nanmin(r['side'])<1.5 else soft).append('does not stand out on both sides')
    if r['hump'][0]>4: (bad if r['hump'][0]>9 else soft).append('wide hump')
    wrong=[p for p,z in zip(r['place'],q['z']) if p[0]>0.75 and p[1]>9]
    if wrong: bad.append('light sits beside the place')
    r['ans']='no line' if bad else ('cannot tell' if soft else 'line'); r['why']='; '.join(bad+soft)
    return r

if __name__=='__main__':
    import sys,os,csv,pickle
    out=csv.writer(open(sys.argv[1],'w')); out.writerow('item answer l0 width A sA Z Zloo z_visits a_visits ae_visits visits_seen nvisits side_l side_r hump hump_w place why'.split())
    keep={}
    for file in sys.argv[2:]:
        n=os.path.basename(file)[:-4]; m,star=measure(file); r=decide(m,star); q=r['q']
        keep[n]=({k:m[k] for k in ('w','v','f','e','chi','share','idx')},r)
        if q is None: out.writerow([n,r['ans']]+['']*15+[r['why']]); continue
        j=lambda x,k=2:' '.join(str(round(float(t),k)) for t in x)
        out.writerow([n,r['ans'],round(q['l0'],3),q['wd'],round(q['A'],3),round(q['sA'],3),round(q['Z'],2),round(q['Zloo'],2),j(q['z'],1),j(q['a']),j(q['ae']),' '.join(map(str,q['vis'])),m['nvall'],round(r['side'][0],1),round(r['side'][1],1),round(r['hump'][0],1),r['hump'][1],' | '.join('%.2f/%.1f/%.0f'%p[:3] for p in r['place']),r['why']])
    pickle.dump(keep,open(sys.argv[1].replace('.csv','.pkl'),'wb'))
