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
def load():
    A={}
    for sector in E['sectors']:
        s=int(sector['sector'])
        t,f=np.loadtxt(root/f's{s}.csv',delimiter=',',skiprows=1).T
        A[s]=prep(t,f.astype('f4') if s==109 else f,np.zeros(len(t)),s,d,Q['dep'])
    return A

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
    H=np.hstack(list(A.values())[:-1])
    n,x=ph(H[0],P,T)
    checks={str(s):meas(a,P,T,d) for s,a in A.items()}
    checks.update(odd=meas(H,P,T,d,n%2==1),even=meas(H,P,T,d,n%2==0),hunt_all=meas(H,P,T,d))
    n109,_=ph(A[109][0],P,T)
    s109_outlier=meas(A[109],P,T,d,n109==1966)
    s109_clean=meas(A[109],P,T,d,n109!=1966)
    phase,S,sec=second(H,P,T,d)
    def run_fit(B_in):
        nn,xx=ph(B_in[0],P,T)
        mask=abs(xx)<.135
        t,y,w,s,dt=B_in[:,mask]
        nn=nn[mask]-1000
        def unpack(u):
            return T+1000*P+u[0]/1440,P+u[1]*1e-6,u[2],u[3]
        def predict(u):
            t0,p,k,b=unpack(u)
            return profile(t-t0-nn*p,dt,p,k,b)+u[4:][np.searchsorted(list(A),s)]
        best=None
        for b0 in (.15,.35,.5,.65,.8):
            f_try=least_squares(lambda u:(y-predict(u))*np.sqrt(w),[0,0,.022,b0]+[0]*5,
                bounds=([-40,-30,.005,0]+[-500]*5,[40,30,.08,.99]+[500]*5),x_scale='jac',diff_step=1e-5,ftol=1e-10)
            if f_try.success and (best is None or f_try.cost<best.cost):best=f_try
        fit=best
        assert fit is not None and fit.success
        return fit,unpack,predict,t,y,w,s,nn
    B=np.hstack(list(A.values()))
    fit,unpack,predict,t,y,w,s,n=run_fit(B)
    t0,p,k,b=unpack(fit.x)
    cov=np.linalg.inv(fit.jac.T @ fit.jac)*max(1,2*fit.cost/(len(y)-9))
    dur=24*p/np.pi*np.arcsin(np.sqrt(((1+k)**2-b*b)/(scale(p)**2-b*b)))
    B_clean=np.hstack([*list(A.values())[:-1],A[109][:,n109!=1966]])
    fit_c,unpack_c,*_=run_fit(B_clean)
    _,_,k_clean,_=unpack_c(fit_c.x)
    h=(t-t0-n*p)*24
    model=predict(fit.x)
    base=fit.x[4:][np.searchsorted(list(A),s)]
    points=[]
    for mid in np.arange(-2.45,2.5,.1):
        j=abs(h-mid)<.05
        points.append([round(mid,2),*[round(np.average(f[j],weights=w[j]),2) for f in (base-y,base-model)],round(w[j].sum()**-.5,2)])
    events=[]
    for i in range(int(np.ceil((4406.5-t0)/p)),int(np.ceil((4771.5-t0)/p))):
        v=np.array([1,i*.00144])
        events.append([i,round(t0+i*p+2457000,7),round(np.sqrt(v @ cov[:2,:2] @ v),3)])
    dep,err=np.array([[checks[str(i)][k] for k in ('ppm','err')] for i in A]).T
    ch=np.sum(((dep-np.average(dep,weights=err**-2.))/err)**2)
    dep_c,err_c=np.array([[s109_clean[k] if i==109 else checks[str(i)][k] for k in ('ppm','err')] for i in A]).T
    ch_c=np.sum(((dep_c-np.average(dep_c,weights=err_c**-2.))/err_c)**2)
    return dict(t0=t0,p=p,k=k,b=b,dur=dur,k_clean=k_clean,errors=np.sqrt(cov.diagonal()).tolist(),cov=cov[:2,:2].tolist(),checks=checks,s109_outlier=s109_outlier,s109_clean=s109_clean,secondary=sec,points=points,events=events,chi=ch,prob=chi2.sf(ch,len(A)-1),chi_clean=ch_c,prob_clean=chi2.sf(ch_c,len(A)-1)),(phase,S)

if __name__=='__main__':
    r,_=solve(load())
    print({k:v for k,v in r.items() if k not in ('events','points')},r['events'][0],r['events'][-1])


