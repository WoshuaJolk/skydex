"""Test 1 (are the periods right?), Test 2 (do the clocks drift?), the fit of the eclipse shapes and the check with injected eclipses.

For reading: these are the working scripts, joined in one file. They need the downloaded images, spectra and
light curves, which are too large to keep here. check.py runs on the tables beside it.
"""

# ----- test1.py
# Test 1 of PREREG.md on the ATLAS light
import sys,json,os;sys.path.insert(0,'.');import numpy as np,pandas as pd
PUB={int(x['gaia_dr4']):x for x in json.load(open('systems.json'))}
C={s:dict(P=x['period_h'],T0=x['t0_bmjd_utc'],eP=x['period_err_h'],eT=x['t0_err_s'],D=x['half_duration_s'],h=x['half_crossing_s'],lo=x['light_left_95']) for s,x in PUB.items()}
C[1831493390690161536]=dict(P=5.245968,T0=57015.41199,D=320.,h=40.,free=True,lo=[.09,.26])
C[4978552130464190976]=dict(P=10.962506,T0=57100.25296,D=600.,h=40.,free=True,lo=[.26,.28])
C[6132691069323722112]=dict(P=1.886980,T0=57075.75681,D=250.,h=20.,free=True,lo=[.05,.28])
def light(s):
    d=pd.read_parquet(f'work/lc_{s}.parquet');d=d[d.fil.isin(['c','o'])&(d.chi<4)&(d.chi>.5)&(d.fw>2.5)&(d.zsd<.12)&(d.fw<11)&np.isfinite(d.f)&(d.e>0)].copy();d['g']=d.site+d.fil;L=[]
    for g,q in d.groupby('g'):
        if len(q)<25:continue
        m=np.median(q.f[q.e<q.e.median()*1.5]);q=q[(q.e/m<.75)].copy();q['r']=q.f/m;q['re']=q.e/m;k=max(1,1.4826*np.median(abs(q.r-1)/q.re));q['re']=np.maximum(q.re*k,.4*(q.re*k).median());L.append(q)
    d=pd.concat(L);return d[(d.r<1+6*d.re)&(d.r>-5*d.re)]
def stat(t,r,w,T0,P,D):   # depth inside 0.8 of the half length
    x=(t-T0)/P;x=abs(x-np.round(x))*P;i=x<.8*D;o=x>1.3*D+60;b=(w[o]*r[o]).sum()/w[o].sum();W=w[i].sum();return (b-(w[i]*r[i]).sum()/W,W**-.5,i.sum()) if W>0 else (0,9e9,0)
def go(s,N=1500,d=None,verbose=True):
    c=C[s];d=light(s) if d is None else d;t=d.bmjd.values*86400;r=d.r.values;w=1/d.re.values**2;P=c['P']*3600;T0=c['T0']*86400
    n=np.round((np.average(t,weights=w)-T0)/P);span=abs(t-T0).max()
    if c.get('free'):dP=np.linspace(-3,3,25)*60/(span/P);dT=np.zeros(1)
    else:e=np.hypot(c['eP']*3600*abs(n),c['eT']);dP=np.zeros(1);dT=np.linspace(-2,2,9)*e if e>.15*c['D'] else np.zeros(1)
    def best(T,PP):return max((stat(t,r,w,T+a,PP+b,c['D']) for a in dT for b in dP),key=lambda q:q[0]/q[1])
    a=best(T0,P);rng=np.random.default_rng(3);z=[]
    for _ in range(N):
        q=best(T0+rng.random()*P,P*(1+rng.uniform(.003,.08)*rng.choice([-1,1])));z.append(q[0]/q[1])
    z=np.array(z);sc=max(1,z.std() if len(dP)==1 and len(dT)==1 else 1);need=(1-np.mean(c['lo']))/2;Z=a[0]/a[1]/sc
    v='CONFIRMED' if Z>=5 and a[0]/a[1]>z.max() and a[0]>=need else ('REFUTED' if need/a[1]/sc>=5 and (need-a[0])/a[1]/sc>=3 else 'UNDECIDED')
    o=dict(star=s,P=c['P'],n=len(d),n_in=int(a[2]),depth=a[0],err=a[1]*sc,z=Z,wrong_max=z.max(),wrong_sd=z.std(),need=need,verdict=v)
    if verbose:print({k:(round(float(x),3) if isinstance(x,(float,np.floating)) else x) for k,x in o.items()},flush=True)
    return o
if __name__=='__main__':
    R=[go(int(s)) for s in sys.argv[1:]]

# ----- timing.py
# Test 2: mid-eclipse times by season from Gaia, TESS, ATLAS and DECam, then line against parabola
import sys,os,json,glob;sys.path.insert(0,'.');sys.path.insert(0,'work');import numpy as np,pandas as pd,efit,pfind;from ccdread import read
from scipy.optimize import minimize
from test1 import C,light,PUB
DEAD={5036140117120855936:[3,108],5569113672717935104:[61,87],4978552130464190976:[96],6132691069323722112:[101],5899029592693715200:[38]}
def shape(s):
    q=f'work/sh_{s}.json'
    if os.path.exists(q) and os.path.exists(f'work/t2_{s}.json'):j=json.load(open(q));k=json.load(open(f'work/t2_{s}.json'));return k['period_h']*3600,k['t0_bmjd']*86400,j['D'][2],j['h'][2],max(0,j['left_gaia'][2])
    p=f'work/ef_{s}.json'
    if os.path.exists(p):j=json.load(open(p));return j['P_h']*3600,j['Tm']*86400,j['D'][2],j['h'][2],j['lo'][2]
    x=PUB[s];return x['period_h']*3600,x['t0_bmjd_utc']*86400,x['half_duration_s'],x['half_crossing_s'],np.mean(x['light_left_95'])
def sets(s):
    L=[];a=light(s);yr=np.floor((a.bmjd-57000)/365.25)
    for y,q in a.groupby(yr):L.append(('ATLAS',q.bmjd.values*86400,q.r.values,q.re.values,30.,True))
    for f in [f'tcb/{s}.parquet']+sorted(glob.glob(f'tcx/{s}_*.parquet')):
        for k,q in pd.read_parquet(f).groupby('sec'):
            if k in DEAD.get(s,[]):continue
            ex=q.dt.iloc[0]*86400;W=max(5,int(2/24/q.dt.iloc[0])|1);W=(9 if s in(4978552130464190976,5602308306736175360) else 5) if ex>1000 else W
            if s==4978552130464190976:W=max(W,int(4/24/q.dt.iloc[0])|1)
            y=q.f.values-pd.Series(q.f.values).rolling(W,center=True,min_periods=max(2,W//3)).median().values;e=np.maximum(q.e.values,1.4826*np.median(abs(y)));z=abs(y)<9*e;L.append((f'TESS{k}',q.t.values[z]*86400,y[z],e[z],round(ex)*.99,True))
    g=read(s,'ccd');bad=(g.fl&1152)!=0;g=g[~bad] if bad.mean()<.9 else g;g=g[g.ccd>0];sc=max(1.4826*np.median(abs(g.r-1)),.02);e=np.hypot(np.hypot(g.re,.03),sc);z=np.isfinite(e);g=g[z];e=e[z]
    yr=np.floor((g.mjd-56800)/730.5)
    for y,q in g.groupby(yr):L.append(('Gaia',q.mjd.values*86400,q.r.values,e[q.index].values,4.4,False))
    p=f'nsc_{s}.csv'
    if os.path.exists(p):
        d=pd.read_csv(p);d=d[d.magerr_auto<.25];d['m0']=d.groupby('filter').mag_auto.transform('median');d=d[d.groupby('filter').mag_auto.transform('size')>2];r=10**(-.4*(d.mag_auto-d.m0))
        for y,q in d.assign(r=r,er=np.hypot(d.magerr_auto*.92*r,.06)).groupby(np.floor((d.bmjd-56200)/730.5)):L.append(('DECam',q.bmjd.values*86400+q.exptime.values/2,q.r.values,q.er.values,q.exptime.values.astype(float),False))
    return L
def curve(s,l,sh,P,T,D,h,lo):   # chi-square against shift, depth and level free where the scale is not known
    n,t,r,e,ex,free=l;x0=((t-T)/P+.5)%1*P-P/2;k=abs(x0)<D+h+max(sh)+600 if P>8000 else np.ones(len(t),bool);t=t[k];r=r[k];e=e[k];x0=x0[k];o=[];w=1/e**2;A=[]
    if n=='DECam':ex=ex[k]
    for u in sh:
        y_=((x0-u+P/2)%P)-P/2
        if n=='DECam':
            v=np.empty(len(t))
            for q in np.unique(ex):v[ex==q]=efit.smear(y_[ex==q],D,h,q,efit.CV)
        else:v=efit.smear(y_,D,h,ex,efit.CV)
        if free:
            M=np.stack([v,np.ones(len(v))]);c=(M*w)@M.T;b=(M*w)@r
            if np.linalg.det(c)<=1e-12*c[0,0]*c[1,1]:o.append((w*r*r).sum());A.append(0);continue
            z=np.linalg.solve(c,b)
            if z[0]<0:z=np.array([0,b[1]/c[1,1]])
            o.append(np.minimum(w*(r-z@M)**2,25).sum());A.append(z[0])
        else:o.append(np.minimum(w*(r-(lo+(1-lo)*v))**2,25).sum());A.append(1-lo)
    return np.array(o),np.array(A)
def go(s,verbose=True):
    P,T,D,h,lo=shape(s);sh=np.arange(-240,241,2.) if D<150 else np.arange(-400,401,4.);R=[]
    for l in sets(s):
        q=curve(s,l,sh,P,T,D,h,lo)
        if q is None:continue
        c,a=q;v0=l[2].std() if False else None;i=c.argmin();tm=np.median(l[1])
        n=np.minimum(((l[2]-np.average(l[2],weights=l[3]**-2))/l[3])**2,25).sum() if l[5] else c.max()
        R.append(dict(set=l[0],mjd=tm/86400,shift=sh[i],dchi=n-c[i],c=c-c.min(),cyc=(tm-T)/P));
        g=sh[c-c.min()<1];R[-1]['lo']=g.min();R[-1]['hi']=g.max()
    U=[r for r in R if r['dchi']>=9]
    def tot(p,k,skip=None):
        x=0
        for j,r in enumerate(U):
            if j==skip:continue
            n=r['cyc']/1e4;u=p[0]+p[1]*n+(p[2]*n*n if k==3 else 0);x+=np.interp(u,sh,r['c'],left=r['c'][0]+9,right=r['c'][-1]+9)
        return x
    def best(k,skip=None):
        b=None
        for a in np.arange(-20,21,10):
            for d in (-3,0,3):
                for q in ((0,) if k==2 else (-.6,-.2,0,.2,.6)):
                    z=minimize(tot,[a,d,q][:k],args=(k,skip),method='Nelder-Mead',options=dict(xatol=.001,fatol=.001,maxiter=3000,initial_simplex=None));b=z if b is None or z.fun<b.fun else b
        return b
    L=best(2);Q=best(3);q0=Q.x[2];g=np.linspace(-1,1,81)*max(3,abs(q0)*2+2);pr=[]
    for v in g:
        z=min((minimize(lambda p:tot([p[0],p[1],v],3),[a,b],method='Nelder-Mead') for a,b in ((Q.x[0],Q.x[1]),(L.x[0],L.x[1]))),key=lambda z:z.fun);pr.append(z.fun)
    pr=np.array(pr)-min(pr);k=g[pr<3.84];k1=g[pr<1]
    f=2/(1e4**2)/P    # quadratic coefficient (s per (1e4 cycles)^2) to Pdot: O-C = Pdot P n^2 / 2
    H=np.zeros((2,2));d=np.array([.5,.05]);
    out=dict(star=s,P_h=(P+L.x[1]/1e4)/3600,T0=(T+L.x[0])/86400,n=len(U),chi_line=L.fun,gain=L.fun-Q.fun,pdot=q0*f,pdot95=[k.min()*f,k.max()*f],pdot1=[k1.min()*f,k1.max()*f],line=[float(v) for v in L.x],sets=[{a:(round(float(b),3) if not isinstance(b,str) else b) for a,b in r.items() if a!='c'} for r in R])
    # period and time errors from the chi-square surface
    e=[]
    for j,st in ((0,.25),(1,.02)):
        for w in np.arange(0,400):
            p=list(L.x);p[j]+=w*st;z=minimize(lambda y:tot([p[0],y[0]] if j==0 else [y[0],p[1]],2),[L.x[1-j]],method='Nelder-Mead').fun-L.fun
            if z>1:break
        e.append(w*st)
    out['eT0_s']=e[0];out['eP_h']=e[1]/1e4/3600;json.dump(out,open(f'work/tm_{s}.json','w'))
    if verbose:
        print(s,'P %.9f +- %.1e h  T0 %.6f +- %.1f s | epochs %d chi2(line) %.1f gain of parabola %.1f  Pdot %.1e  95%% %.1e to %.1e'%(out['P_h'],out['eP_h'],out['T0'],e[0],len(U),L.fun,out['gain'],out['pdot'],*out['pdot95']))
        print('   ',' '.join(f"{r['set']}@{r['mjd']:.0f}:{r['shift']:+.0f}[{r['lo']:+.0f},{r['hi']:+.0f}]({r['dchi']:.0f})" for r in R),flush=True)
if __name__=='__main__':
    for s in sys.argv[1:]:go(int(s))

# ----- timing2.py
# Test 2, final version: mid-eclipse shifts per season with realistic errors, line against parabola.
# Each chi-square curve is widened by a systematic error (ATLAS: until it matches the bootstrap scatter;
# Gaia and DECam: the uncertainty of the eclipse half length, because single looks catch one edge; TESS: 3 s).
import sys;sys.path.insert(0,'.');sys.path.insert(0,'work');import numpy as np,json
from scipy.optimize import minimize
from timing import *
def vmat(l,x0,sh,P,D,h):
    ex=l[4];V=np.empty((len(sh),len(x0)))
    for i,u in enumerate(sh):
        y=((x0-u+P/2)%P)-P/2
        if np.ndim(ex):
            for q in np.unique(ex):V[i,ex==q]=efit.smear(y[ex==q],D,h,q,efit.CV)
        else:V[i]=efit.smear(y,D,h,ex,efit.CV)
    return V
def chi(V,r,e,lo,free,m=None):
    w=1/e**2 if m is None else m/e**2
    if not free:return (np.minimum((r-(lo+(1-lo)*V))**2/e**2,25)*(1 if m is None else m)).sum(1),np.full(len(V),1-lo)
    S=w.sum();Sv=V@w;Svv=(V*V)@w;Sr=(w*r).sum();Svr=V@(w*r);d=S*Svv-Sv**2;ok=d>1e-10*S*S
    a=np.where(ok,(S*Svr-Sv*Sr)/np.where(ok,d,1),0);a=np.maximum(a,0);b=(Sr-a*Sv)/S
    return (np.minimum((r-b[:,None]-a[:,None]*V)**2/e**2,25)*(1 if m is None else m)).sum(1),a
def sigD(s):
    p=f'work/sh_{s}.json'
    try:
        j=json.load(open(p));v=j.get('D') or j.get('D_s');return max(5.,(v[-1]-v[0])/4)
    except Exception:pass
    try:v=json.load(open(f'work/ef_{s}.json'))['D'];return max(5.,(v[-1]-v[0])/4)
    except Exception:return 6.
def soft(c,sh,sg):return (c[None,:]+(sh[:,None]-sh[None,:])**2/sg**2).min(1)
def half(c,sh):
    c=c-c.min();i=c.argmin();g=sh[c<1];return max((g.max()-g.min())/2,(sh[1]-sh[0])/2)
def epochs(s,B=100,seed=1):
    P,T,D,h,lo=shape(s);m=min(D*1.6+60,P*.2,500);st=2. if D<150 else 3.;sh=np.arange(-m,m+.1,st);R=[];rng=np.random.default_rng(seed);sD=sigD(s)
    for l in sets(s):
        n,t,r,e,ex,free=l;x0=((t-T)/P+.5)%1*P-P/2;k=abs(x0)<D+h+m+600 if P>8000 else np.ones(len(t),bool)
        if k.sum()<3:continue
        x=x0[k];q=(n,t[k],r[k],e[k],ex[k] if np.ndim(ex) else ex,free);V=vmat(q,x,sh,P,D,h);c,a=chi(V,q[2],q[3],lo,free);i=c.argmin()
        flat=np.minimum((q[2]-np.average(q[2],weights=q[3]**-2))**2/q[3]**2,25).sum() if free else np.minimum((q[2]-1)**2/q[3]**2,25).sum()
        g=flat-c[i];lk=half(c,sh);bs=np.nan
        if n=='ATLAS' and g>=9:
            b=np.array([sh[chi(V,q[2],q[3],lo,free,np.bincount(rng.integers(0,len(x),len(x)),minlength=len(x)))[0].argmin()] for _ in range(B)]);md=np.median(b);mad=1.4826*np.median(abs(b-md));bs=max(mad,np.sqrt(np.mean(np.minimum(abs(b-md),4*max(mad,5))**2)))
            sg=max(3.,np.sqrt(max(bs**2-lk**2,0)))
        else:sg=3. if n.startswith('TESS') else sD
        cs=soft(c,sh,sg);R.append(dict(set=n,mjd=float(np.median(t)/86400),cyc=float(np.median(np.round((t-T)/P))),n_in=int((abs(x)<D+h).sum()),shift=float(sh[i]),like=lk,boot=float(bs),err=half(cs,sh),depth=float(a[i]),gain=float(g),c=cs-cs.min()))
    return R,sh,(P,T,D,h,lo)
def fit(U,sh):
    W=max(abs(r['cyc']) for r in U)
    def tot(p,k,sk=None):
        x=0
        for j,r in enumerate(U):
            if j!=sk:
                n=r['cyc']/W;u=p[0]+p[1]*n+(p[2]*n*n if k==3 else 0);x+=np.interp(u,sh,r['c'])+max(0,abs(u)-sh[-1])
        return x
    def best(k,sk=None,starts=None):
        o=None
        for a in (-15,0,15):
            for d in (-25,0,25):
                for q in ((0,) if k==2 else (-30,0,30)):
                    x0=[a,d,q][:k];z=minimize(tot,x0,args=(k,sk),method='Nelder-Mead',options=dict(xatol=.02,fatol=.005,initial_simplex=np.vstack([x0]+[np.array(x0)+8*np.eye(k)[i] for i in range(k)])));o=z if o is None or z.fun<o.fun else o
        return o
    return tot,best,W
def go(s):
    R,sh,(P,T,D,h,lo)=epochs(s);U=[r for r in R if r['gain']>=9 and r['n_in']>=3 and r['shift'] not in (sh[0],sh[-1])];tot,best,W=fit(U,sh);L=best(2);Q=best(3);gain=L.fun-Q.fun
    q=np.linspace(-1,1,61)*max(60,3*abs(Q.x[2]));pr=np.array([min(minimize(lambda p:tot([p[0],p[1],v],3),x,method='Nelder-Mead').fun for x in (Q.x[:2],L.x)) for v in q]);pr-=pr.min();k=q[pr<3.84]
    f=2/W**2/P;loo=[]
    if gain>=6:loo=[(U[j]['set'],round(U[j]['mjd']),round(float(best(2,j).fun-best(3,j).fun),1)) for j in range(len(U))]
    e=[]
    for j in (0,1):
        for w in np.arange(0,80,.1):
            p=L.x[j]+w
            if minimize(lambda y:tot([p,y[0]] if j==0 else [y[0],p],2),[L.x[1-j]],method='Nelder-Mead').fun-L.fun>1:break
        e.append(w)
    Pn=P+L.x[1]/W;o=dict(star=str(s),period_h=Pn/3600,period_err_h=e[1]/W/3600,t0_bmjd=(T+L.x[0])/86400,t0_err_s=e[0],epochs=len(U),first=min(r['mjd'] for r in U),last=max(r['mjd'] for r in U),chi2_line=L.fun,gain_parabola=gain,pdot=Q.x[2]*f,pdot95=[k.min()*f,k.max()*f],leave_one_out=loo,sets=[{a:(b if isinstance(b,(str,int)) else round(float(b),3)) for a,b in r.items() if a!='c'}|dict(oc=round(float(r['shift']-L.x[0]-L.x[1]*r['cyc']/W),1),used=any(r is u for u in U)) for r in R])
    json.dump(o,open(f'work/t2_{s}.json','w'),indent=1)
    print(s,'P %.10f +- %.1e h T0 %.6f +- %.1f s n=%d %.0f-%.0f chi2 %.1f parabola gain %.1f Pdot %.1e [%.1e,%.1e]'%(Pn/3600,o['period_err_h'],o['t0_bmjd'],e[0],len(U),o['first'],o['last'],L.fun,gain,o['pdot'],*o['pdot95']),'LOO min',min([x[2] for x in loo],default=None))
    print('  ',' '.join('%s@%.0f:%+.0f+-%.0f'%(x['set'],x['mjd'],x['oc'],x['err']) for x in o['sets'] if x['used']),flush=True)
if __name__=='__main__':
    for s in sys.argv[1:]:go(int(s))

# ----- shapefit.py
# eclipse length, crossing time and light left from ATLAS + TESS + Gaia + DECam together
import sys;sys.path.insert(0,'.');sys.path.insert(0,'work');from timing import *;import emcee
def run(s,N=1500):
    j=json.load(open(f'work/t2_{s}.json'));P0,T0,D,h,lo=shape(s);P=j['period_h']*3600;T=j['t0_bmjd']*86400;L=[]
    for l in sets(s):
        n,t,r,e,ex,free=l;x=((t-T)/P+.5)%1*P-P/2;k=abs(x)<min(D+h+900,P*.3);ex=np.broadcast_to(np.asarray(ex,float),t.shape)[k]
        if k.sum()<3:continue
        L.append((n,x[k],r[k],e[k],ex,free))
    A=[l for l in L if l[0]=='ATLAS'];G=[l for l in L if not l[5]];Ts=[l for l in L if l[5] and l[0]!='ATLAS'];m=lambda Q:[np.concatenate([q[i] for q in Q]) for i in range(1,5)] if Q else None
    A=m(A);G=m(G)
    def sm(x,D,h,ex):
        v=np.empty(len(x))
        for q in np.unique(ex):k=ex==q;v[k]=efit.smear(x[k],D,h,q,efit.CV)
        return v
    # TESS binned by sector to speed up: model with free depth and level per sector
    def lp(p):
        dt,D_,h_,la,b,lg=p
        if not(.3*D<D_<2*D and 2<h_<200 and h_<D_ and -.3<la<.9 and .7<b<1.3 and -.02<lg<.8 and abs(dt)<40):return -1e18
        c=0;x,r,e,ex=A;v=sm(x-dt,D_,h_,ex);c+=np.minimum(((r-b*(la+(1-la)*v))/e)**2,25).sum()
        x,r,e,ex=G;v=sm(x-dt,D_,h_,ex);c+=np.minimum(((r-(lg+(1-lg)*v))/e)**2,25).sum()
        for n,x,r,e,ex,_ in Ts:
            v=sm(x-dt,D_,h_,ex);w=1/e**2;M=np.stack([v,np.ones(len(v))]);C=(M*w)@M.T
            if np.linalg.det(C)<1e-12*C[0,0]*C[1,1]:c+=(w*r*r).sum();continue
            z=np.linalg.solve(C,(M*w)@r);c+=np.minimum(w*(r-z@M)**2,25).sum()
        return -.5*c-np.log(h_)
    rng=np.random.default_rng(0);w0=np.array([0,D,h,.05,1,max(lo,.02)])+rng.normal(size=(24,6))*[2,4,3,.03,.01,.01];w0[:,5]=abs(w0[:,5]);w0[:,2]=np.clip(w0[:,2],4,150)
    S=emcee.EnsembleSampler(24,6,lp,moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)]);S.run_mcmc(w0,N,skip_initial_state_check=True);c=S.get_chain(discard=N//2,flat=True);q=np.percentile(c,[2.5,16,50,84,97.5],axis=0)
    o=dict(star=s,P_h=P/3600,**{k:[round(float(v),4) for v in q[:,i]] for i,k in enumerate('dt D h left_atlas level left_gaia'.split())});json.dump(o,open(f'work/sh_{s}.json','w'));print(s,'half length %.1f (%.1f-%.1f) s, half crossing %.1f (%.1f-%.1f) s, light left Gaia %.2f-%.2f ATLAS %.2f+-%.2f'%(q[2,1],q[0,1],q[4,1],q[2,2],q[0,2],q[4,2],q[0,5],q[4,5],q[2,3],(q[3,3]-q[1,3])/2),flush=True)
if __name__=='__main__':
    for s in sys.argv[1:]:run(int(s))

# ----- inject.py
# Check of the ATLAS season timing errors: put the same eclipse at random other phases of the real data and time it back
import sys;sys.path.insert(0,'.');sys.path.insert(0,'work')
from timing2 import *
def go(s,N=40):
    P,T,D,h,lo=shape(s);rng=np.random.default_rng(5);m=min(D*1.6+60,P*.2,500);sh=np.arange(-m,m+.1,2. if D<150 else 3.);t2=json.load(open(f'work/t2_{s}.json'));out=[]
    er={round(x['mjd']):x for x in t2['sets'] if x['set']=='ATLAS' and x['used']}
    for l in sets(s):
        if l[0]!='ATLAS':continue
        y=min(er,key=lambda v:abs(v-np.median(l[1])/86400),default=None)
        if y is None or abs(y-np.median(l[1])/86400)>3:continue
        n,t,r,e,ex,free=l;x=((t-T)/P+.5)%1*P-P/2;k=abs(x)>D+h+60;t=t[k];r=r[k];e=e[k];res=[]
        for _ in range(N):
            ph=rng.uniform(0,P);x0=((t-T-ph)/P+.5)%1*P-P/2
            if (abs(x0)<D+h).sum()<.6*er[y]['n_in']:continue
            V0=efit.smear(x0,D,h,ex,efit.CV);r2=r-er[y]['depth']*(1-V0);V=vmat((n,t,r2,e,ex,free),x0,sh,P,D,h);c,a=chi(V,r2,e,lo,free);res.append(sh[c.argmin()])
        if len(res)>8:
            b=np.array(res);out.append((y,len(b),1.4826*np.median(abs(b)),er[y]['err'],np.median(b)))
    A=np.array(out);print(s,'median scatter of injected eclipses / quoted error: %.2f'%np.median(A[:,2]/A[:,3]),'median offset %.1f s'%np.median(A[:,4]),'|',' '.join('%d:%.0f/%.0f'%(a[0],a[2],a[3]) for a in A));return A
o=[go(int(s)) for s in sys.argv[1:]];A=np.vstack(o);print('all seasons',len(A),'median ratio %.2f'%np.median(A[:,2]/A[:,3]),'rms ratio %.2f'%np.sqrt(np.mean(np.minimum(A[:,2]/A[:,3],5)**2)),'offset %.1f'%np.median(A[:,4]))
