from pathlib import Path
import json, numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.stats import chi2
from measure import prep, meas, second, ph
root=Path(__file__).resolve().parent
E=json.loads((root/'evidence.json').read_text())
Q=E['phot']
star=E['star']
R=float(star['srad'])
M=float(star['mass'])
P,T,d=Q['P1'],Q['T1'],Q['d']
def load(prefix='s'):
    A={}
    for s in (E['hunt'] if prefix=='s' else [])+E['unseen']:
        t,f=np.loadtxt(root/f'{prefix}{s}.csv',delimiter=',',skiprows=1).T
        A[s]=prep(t,f if s in E['hunt'] else f.astype('f4'),np.zeros(len(t)),s,d,Q['dep'])
    return A

def velocities():
    rv=pd.read_csv(root/'rv.csv')
    t,v,e=rv[['obs_time_rv','radial_velocity','radial_velocity_error']].values.T
    if max(abs(t))>1e12:t=t/86400e9
    u=2*np.pi*t/P
    X=np.c_[np.ones(len(t)),np.sin(u),np.cos(u)]/e[:,None]
    C=np.linalg.inv(X.T @ X)
    return [len(t),np.linalg.norm((C @ X.T @ (v/e))[1:]),np.sqrt(np.trace(C[1:,1:])/2)]

def scale(p):
    return (6.6743e-11*M*1.98847e30*(p*86400/(2*np.pi))**2)**(1/3)/(R*695700000)

def profile(x,dt,p,k,b):
    # Small-planet approximation with exact circle overlap and local limb intensity.
    angle=2*np.pi*(x[:,None]+dt[:,None]*((np.arange(15)+.5)/15-.5))/p
    z=np.sqrt(b*b+(scale(p)**2-b*b)*np.sin(angle)**2)
    f=np.where(z<1,k*k,0.)
    j=abs(z-1)<k
    r=z[j]
    a=np.arccos(np.clip((r*r+k*k-1)/(2*r*k),-1,1))
    c=np.arccos(np.clip((r*r+1-k*k)/(2*r),-1,1))
    f[j]=(k*k*a+c-r*k*np.sin(a))/np.pi
    h=1-np.sqrt(1-np.minimum(z,1-k)**2)
    return 1e6*(f*(1-.4*h-.2*h*h)/(1-.4/3-.2/6)).mean(1)

def solve(A):
    H=np.hstack([A[s] for s in E['hunt']])
    U=np.hstack([A[s] for s in E['unseen']])
    L=load('q')
    n,x=ph(H[0],P,T)
    checks={str(s):meas(a,P,T,d) for s,a in A.items()}
    checks.update(odd=meas(H,P,T,d,n%2==1),even=meas(H,P,T,d,n%2==0),hunt_all=meas(H,P,T,d),
        pixels=meas(U,P,T,d),qlp=meas(np.hstack(list(L.values())),P,T,d))
    cycle=round((3901.308-T)/P)
    keep=lambda a:ph(a[0],P,T)[0]!=cycle
    checks.update(clean=meas(U,P,T,d,keep(U)),event=meas(A[95],P,T,d,~keep(A[95])),s95_clean=meas(A[95],P,T,d,keep(A[95])))
    phase,S,sec=second(H,P,T,d)
    def run(B):
        n,x=ph(B[0],P,T)
        mask=abs(x)<.21
        t,y,w,s,dt=B[:,mask]
        nn=n[mask]-100
        labels,j=np.unique(s,return_inverse=True)
        W=np.bincount(j,w)
        def model(u):
            return profile(t-(T+100*P)-nn*P-u[0]/1440-nn*u[1]*1e-6,dt,P+u[1]*1e-6,*u[2:])
        def residual(u):
            dy=y-model(u)
            return (dy-(np.bincount(j,w*dy)/W)[j])*np.sqrt(w)
        fits=[]
        for b0 in (0.15,0.35,0.50,0.65,0.80):
            f=least_squares(residual,[0,0,.037,b0],bounds=([-80,-600,.005,0],[80,600,.12,.99]),x_scale='jac',ftol=1e-10)
            if not f.success:raise RuntimeError(f.message)
            fits.append(f)
        fit=min(fits,key=lambda f:f.cost)
        u=fit.x
        t0,p,k,b=T+100*P+u[0]/1440,P+u[1]*1e-6,*u[2:]
        cov=np.linalg.inv(fit.jac.T @ fit.jac)*max(1,2*fit.cost/(len(t)-4-len(W)))
        dur=24*p/np.pi*np.arcsin(np.sqrt(((1+k)**2-b*b)/(scale(p)**2-b*b)))
        result=dict(t0=t0,p=p,k=k,b=b,dur=dur,errors=np.sqrt(cov.diagonal()).tolist(),cov=cov[:2,:2].tolist(),costs=[f.cost for f in fits])
        m=model(u)
        return result,(t-t0-nn*p)*24,(np.bincount(j,w*(y-m))/W)[j]-y,-m,w
    B=np.hstack(list(A.values()))
    r,h,flux,curve,w=run(B)
    clean=run(B[:,keep(B)])[0]
    t0,p,cov=r['t0'],r['p'],np.array(r['cov'])
    points=[]
    for mid in np.arange(-4.45,4.5,.1):
        j=abs(h-mid)<.05
        points.append([round(mid,2),*[round(np.average(f[j],weights=w[j]),2) for f in (flux,curve)],round(w[j].sum()**-.5,2)])
    events=[]
    for i in range(int(np.ceil((4406.5-t0)/p)),int(np.ceil((4771.5-t0)/p))):
        v=np.array([1,i*.00144])
        events.append([i,round(t0+i*p+2457000,7),round(np.sqrt(v  @  cov[:2,:2]  @  v),3)])
    for key in ('95','s95_clean'):
        rows=[checks[str(i)] for i in A if i!=95 and checks[str(i)]]+[checks[key]]
        dep,err=np.array([[q['ppm'],q['err']] for q in rows],float).T
        ch=np.sum(((dep-np.average(dep,weights=err**-2))/err)**2)
        (r if key=='95' else clean).update(chi=ch,prob=chi2.sf(ch,len(rows)-1))
    return dict(**r,clean=clean,k_clean=clean['k'],checks=checks,secondary=sec,points=points,events=events,rv=velocities(),qlp={str(s):meas(a,P,T,d) for s,a in L.items()}),(phase,S)

if __name__=='__main__':
    r,_=solve(load())
    print({k:v for k,v in r.items() if k not in ('events','points','qlp')})
