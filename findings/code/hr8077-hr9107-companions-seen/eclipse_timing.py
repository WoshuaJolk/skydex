"""Do the eclipses ride on the companion's 5.4-year orbit? Eclipse times from the 2-minute light curves, then T0 + P n + s x light-time(companion)."""
import sys,glob,numpy as np
from astropy.io import fits
from scipy.optimize import minimize_scalar
P=2.09222; T0=2797.8343
def load(f):
    h=fits.open(f); d=h[1].data; ok=(d['QUALITY']==0)&np.isfinite(d['PDCSAP_FLUX'])&np.isfinite(d['TIME']); return h[0].header['SECTOR'],d['TIME'][ok].astype(float),d['PDCSAP_FLUX'][ok].astype(float)
L=[load(f) for f in sorted(glob.glob(sys.argv[1]))]
def cut(t,y,c,H=2.6):
    x=(t-c)*24; s=np.abs(x)<H; return x[s],y[s]/np.median(y[s])
ev=[]
for sec,t,y in L:
    for kind,off in ((0,0.),(1,.5)):
        for n in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2):
            c=T0+(n+off)*P; x,v=cut(t,y,c)
            if len(x)>0.93*2*2.6*30 and np.diff(np.r_[-2.6,x,2.6]).max()<0.2: ev.append([sec,kind,n+off,c,x,v])
print('complete dips:',{(int(a),'AB'[b]):sum(1 for e in ev if e[0]==a and e[1]==b) for a,b in {(e[0],e[1]) for e in ev}})
# template per kind: iterated mean shape on a 0.05 h grid
g=np.arange(-3.2,3.21,.05); sh=np.zeros(len(ev)); tpl={}
def depth_fit(x,v,s,k): m=np.interp(x-s,g,tpl[k]); A=np.c_[np.ones(len(x)),x,m]; c,*_=np.linalg.lstsq(A,v,rcond=None); return c,v-A@c
for it in range(6):
    for k in (0,1):
        X=np.concatenate([e[4]-s for e,s in zip(ev,sh) if e[1]==k]); V=[]
        for e,s in zip(ev,sh):
            if e[1]!=k: continue
            o=np.abs(e[4]-s)>1.35; q=np.polyfit(e[4][o],e[5][o],1); V.append(1-e[5]/np.polyval(q,e[4]))
        V=np.concatenate(V); m=np.array([np.mean(V[np.abs(X-a)<.06]) if (np.abs(X-a)<.06).any() else 0 for a in g]); m[np.abs(g)>1.35]=0; m=(m+m[::-1])/2; tpl[k]=m
    for i,e in enumerate(ev): sh[i]=minimize_scalar(lambda s:(depth_fit(e[4],e[5],s,e[1])[1]**2).sum(),bounds=(-.4,.4),method='bounded',options=dict(xatol=1e-5)).x
err=[]
for i,e in enumerate(ev):
    c,r=depth_fit(e[4],e[5],sh[i],e[1]); h=.01; d=(depth_fit(e[4],e[5],sh[i]+h,e[1])[1]**2).sum()+(depth_fit(e[4],e[5],sh[i]-h,e[1])[1]**2).sum()-2*(r**2).sum(); err.append(np.sqrt(2*r.var()/(d/h**2)))
sec=np.array([e[0] for e in ev]); kind=np.array([e[1] for e in ev]); n=np.array([e[2] for e in ev]); tt=np.array([e[3] for e in ev])+sh/24; et=np.array(err)/24
# companion's light time
def kep(M,e):
    E=M+e*np.sin(M)
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def z1(t,Po=1976.6,e=.389,w=14.2,Tp=2452976.8,K=10.54):   # star's distance along the line of sight (away positive), in days of light time
    M=np.mod(2*np.pi*(t+2457000-Tp)/Po,2*np.pi); E=kep(M,e); nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); a=K*Po*86400*np.sqrt(1-e*e)/(2*np.pi); return a*(1-e*np.cos(E))*np.sin(nu+np.radians(w))/299792.458/86400
def fit(q,use=slice(None),show=False,**k):
    d=-q*z1(tt,**k); A=np.c_[np.ones(len(n)),n,kind,d][use]; W=1/np.hypot(et,S0)[use]; c,*_=np.linalg.lstsq(A*W[:,None],tt[use]*W,rcond=None); r=(tt[use]-A@c); chi=((r*W)**2).sum(); cov=np.linalg.inv((A*W[:,None]).T@(A*W[:,None])); return c,np.sqrt(np.diag(cov)),chi,r
S0=0.; 
for _ in range(20):
    c,e_,chi,r=fit(1.38/1.19); dof=len(n)-4
    if chi>dof: S0=np.sqrt(S0**2+(5/86400)**2)
    else: break
print('timing errors %.0f s (median), extra scatter added %.0f s'%(np.median(et)*86400,S0*86400))
for s_ in (55,82):
    k=sec==s_; A=np.c_[np.ones(k.sum()),n[k],kind[k]]; W=1/np.hypot(et,S0)[k]; c,*_=np.linalg.lstsq(A*W[:,None],tt[k]*W,rcond=None); cov=np.linalg.inv((A*W[:,None]).T@(A*W[:,None])); print('sector',s_,'dips',k.sum(),'period inside the sector %.6f +- %.6f d'%(c[1],cov[1,1]**.5),'predicted light-time slope for the companion: %+.2f km/s'%(-(1.38/1.19)*np.diff(z1(np.array([tt[k].mean()-1,tt[k].mean()+1])))[0]/2*299792.458))
for q in (1.05,1.38/1.19,1.25):
    c,e_,chi,r=fit(q); print('mass ratio %.2f: s = %.2f +- %.2f ; inner period %.6f +- %.6f d ; second dip off the half-way point by %+.1f +- %.1f min ; chi2 %.1f for %d'%(q,c[3],e_[3],c[1],e_[1],c[2]*1440,e_[2]*1440,chi,len(n)-4))
c,e_,chi,r=fit(1.38/1.19); print('scatter about the fit %.0f s'%(r.std()*86400))
for s in (0,1,-1.19/1.38):
    d=-1.38/1.19*z1(tt); A=np.c_[np.ones(len(n)),n,kind]; W=1/np.hypot(et,S0); y=(tt-s*d); cc,*_=np.linalg.lstsq(A*W[:,None],y*W,rcond=None); print('  s fixed at %+.2f: chi2 %.1f'%(s,(((y-A@cc)*W)**2).sum()))
rng=np.random.default_rng(1); b=[]
for _ in range(2000):
    i=rng.integers(0,len(n),len(n))
    if len(np.unique(sec[i]))<2: continue
    try: b.append(fit(1.38/1.19,use=i)[0][3])
    except np.linalg.LinAlgError: pass
print('bootstrap over dips: s 16/50/84%%: %s'%np.round(np.percentile(b,[16,50,84]),2)); b=[]
for i in range(len(n)): b.append(fit(1.38/1.19,use=np.arange(len(n))!=i)[0][3])
print('leave one dip out: s from %.2f to %.2f'%(min(b),max(b)))
np.savetxt('eclipse_times.csv',np.c_[sec,kind,n,tt,np.hypot(et,S0)],fmt=['%d','%d','%.1f','%.6f','%.6f'],delimiter=',',header='sector,kind(0=A 1=B),cycle,mid_time_BTJD,error_d',comments='')
