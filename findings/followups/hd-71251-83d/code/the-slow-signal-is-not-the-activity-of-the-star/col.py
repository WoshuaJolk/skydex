# size of both signals in our speeds, by colour and by part of the data; period search
import json,numpy as np
from scipy.optimize import minimize
R=json.load(open('rvs.json')); g=lambda f:np.array([f(r) for r in R]); bjd=g(lambda r:r['bjd']); st0=np.searchsorted([2454272.,2456975.],bjd); B=g(lambda r:r['bands'])
S=dict(header=(g(lambda r:r['header']-(-32450)),g(lambda r:5.)),ours=(g(lambda r:r['rv']),g(lambda r:r['err'])))
for i,n in enumerate(('4000-4600 A','4600-5200 A','5200-5800 A','5800-6800 A')): S[n]=(B[:,2*i],B[:,2*i+1])
def night(v,e):
    ok=abs(v-np.median(v))<250; o=[]
    for d in np.unique(np.floor(bjd[ok])): k=ok&(np.floor(bjd)==d); w=1/(e[k]**2+9); o.append([np.average(bjd[k],weights=w),np.average(v[k],weights=w),w.sum()**-.5,st0[k][0]])
    o=np.array(o); return o[:,0],o[:,1],o[:,2],o[:,3].astype(int)
def lin(t,v,e,st,P1=83.182,P2=4230.,j=None,part=None):
    O=np.array([[a==k for k in range(3)] for a in st],float); O=O[:,O.any(0)]; T=t-2457500; M=np.column_stack([O]+[f(2*np.pi*T/P) for P in(P1,P2) for f in(np.cos,np.sin)]); s=np.hypot(e,j[st]); k=np.ones(len(t),bool) if part is None else part; A=M[k]/s[k][:,None]; A=A[:,abs(A).sum(0)>0]; V=np.linalg.pinv(A.T@A); c=V@(A.T@(v[k]/s[k])); r=v[k]-M[k][:,abs(M[k]).sum(0)>0]@c; return c,V,r,((r/s[k])**2).sum()+2*np.log(s[k]).sum()
def jit(t,v,e,st): f=lambda x:lin(t,v,e,st,j=np.exp(x))[3]; return np.exp(minimize(f,[2.5,2.,2.],method='Nelder-Mead').x)
if __name__=='__main__':
    a,b=S['header'][0],S['ours'][0]; d=b-a; d=np.concatenate([d[st0==k]-np.median(d[st0==k]) for k in range(3)]); d=d[abs(d)<60]; print('our speeds minus header speeds: scatter %.1f m/s'%(1.4826*np.median(abs(d))),len(d))
    for n,(v,e) in S.items():
        t,v,e,st=night(v,e); j=jit(t,v,e,st); c,V,r,_=lin(t,v,e,st,j=j); K1,K2=np.hypot(*c[-4:-2]),np.hypot(*c[-2:]); print('%-12s nights %d  83 days: %.1f +- %.1f m/s, phase %.0f +- %.0f deg | slow: %.1f +- %.1f m/s, phase %.0f +- %.0f deg | noise'%(n,len(t),K1,V[-4,-4]**.5,np.degrees(np.arctan2(c[-3],c[-4])),np.degrees(V[-4,-4]**.5/K1),K2,V[-1,-1]**.5,np.degrees(np.arctan2(c[-1],c[-2])),np.degrees(V[-1,-1]**.5/K2)),j.round(1))
    t,v,e,st=night(*S['ours']); j=jit(t,v,e,st)
    for q in np.array_split(np.arange(len(t)),4): c,V,r,_=lin(t,v,e,st,j=j,part=np.isin(np.arange(len(t)),q)); print('part %.1f-%.1f: 83 days %.1f +- %.1f'%(*(2000+(t[q][[0,-1]]-2451544.5)/365.25),np.hypot(*c[-4:-2]),V[-4,-4]**.5))
    O=np.array([[a==k for k in range(3)] for a in st],float); F=np.arange(1/9000,1/1.5,1/(6*np.ptp(t)))
    def ps(Y,ex=()):
        s=1/np.hypot(e,j[st]); Q=np.linalg.qr(np.column_stack([O]+[f(2*np.pi*t/P) for P in ex for f in(np.cos,np.sin)])*s[:,None])[0]; Y=np.atleast_2d(Y)*s; Y=Y-(Y@Q)@Q.T; P=[]
        for ff in np.array_split(F,80):
            a=2*np.pi*np.outer(ff,t); C,D=(x*s-(x*s@Q)@Q.T for x in(np.cos(a),np.sin(a))); cc,dd,cd=(C*C).sum(1),(D*D).sum(1),(C*D).sum(1); u,z=Y@C.T,Y@D.T; P.append((u*u*dd+z*z*cc-2*u*z*cd)/np.maximum(cc*dd-cd*cd,1e-9))
        return np.hstack(P)/(Y*Y).sum(1)[:,None]
    rng=np.random.default_rng(1)
    for ex in((),(83.182,),(83.182,4230.)):
        p=ps(v,ex)[0]; k=p.argmax(); sh=[]
        for _ in range(300): i=np.arange(len(t)); [i.__setitem__(slice(None),np.where(st==s,0,i)+0*i) for s in()]; y=v.copy(); [y.__setitem__(st==s,rng.permutation(v[st==s])) for s in range(3)]; sh.append(y)
        m=ps(np.array(sh),ex).max(1); print('search, taken out',ex,': %.2f d explains %.2f; 300 shuffles at most %.2f'%(1/F[k],p[k],m.max()))
