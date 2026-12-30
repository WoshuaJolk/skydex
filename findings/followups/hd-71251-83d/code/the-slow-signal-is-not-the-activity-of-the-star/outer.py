# slow signal: our speeds + Gaia visits + Hipparcos-Gaia motion. Best fit at each true mass. run: outer.py [ours|header] [fakes N]
import csv,json,sys,numpy as np, col as K, orbit as Orb
from multiprocessing import Pool
from scipy.optimize import least_squares
MS=.89; PLX=22.256; MJ=1/1047.57; W=sys.argv[1] if len(sys.argv)>1 else 'ours'
t,v,e,st=K.night(*K.S[W]); J=K.jit(t,v,e,st); s=np.hypot(e,J[st]); tv=(t-2457936.875)/365.25
g=[{k:float(x) for k,x in r.items()} for r in csv.DictReader(open('e/gaia_positions.csv'))]; f=lambda k:np.array([r[k] for r in g]); tg=(f('bjd_tcb')-2457936.875)/365.25; gs,gc,pf,y,ey=f('scan_sin'),f('scan_cos'),f('parallax_factor'),f('along_scan_mas'),f('error_mas')
BG=np.c_[gs,gc,gs*tg,gc*tg,pf]; ex=0.
for _ in range(60): w=1/(ey**2+ex**2); r=y-BG@np.linalg.lstsq(BG*np.sqrt(w)[:,None],y*np.sqrt(w),rcond=None)[0]; ex=np.sqrt(max(0,ex**2+((r**2*w).sum()/(len(y)-5)-1)/w.mean()*.5))
sg=np.hypot(ey,ex); HG=np.array([116.949,-152.759]); eH=np.array([.045,.030]); T1,T2=1991.15-2017.5,2016.15-2017.5
A=np.vstack([BG/sg[:,None],np.array([[0,0,1,0,0],[0,0,0,1,0.]])/eH[:,None]]); QG=np.linalg.qr(A)[0]
O=np.array([[a==k for k in range(3)] for a in st],float); MV=np.column_stack([O]+[h(2*np.pi*k*tv*365.25/83.182) for k in(1,2) for h in(np.cos,np.sin)])/s[:,None]; QV=np.linalg.qr(MV)[0]
def kep(t,P,ec,ph): return Orb.kepler(2*np.pi*((t/P-ph)%1),ec)
def sky(q,t):
    P,ec=np.exp(q[0]),q[1]; X=kep(t,P,ec,q[2]); a,b=np.cos(X)-ec,np.sqrt(1-ec*ec)*np.sin(X); x=a*np.cos(q[3])-b*np.sin(q[3]); z=a*np.sin(q[3])+b*np.cos(q[3]); ci=np.cos(q[5]); return np.sin(q[4])*x+np.cos(q[4])*ci*z,np.cos(q[4])*x-np.sin(q[4])*ci*z
def vel(q,t,m):
    P,ec=np.exp(q[0]),q[1]; X=kep(t,P,ec,q[2]); nu=2*np.arctan2(np.sqrt(1+ec)*np.sin(X/2),np.sqrt(1-ec)*np.cos(X/2)); return 28.4329*m*np.sin(q[5])*P**(-1/3)*(MS+m*MJ)**(-2/3)/np.sqrt(1-ec*ec)*(np.cos(nu+q[3])+ec*np.cos(q[3]))
D=dict(y=y,HG=HG,v=v)
def res(q,m,D=D,part=False):
    a0=(np.exp(2*q[0])*(MS+m*MJ))**(1/3)*m*MJ/(MS+m*MJ)*PLX; x,n=sky(q,tg); xx,nn=sky(q,np.array([T1,T2])); r1=np.r_[(D['y']-a0*(gs*x+gc*n))/sg,(D['HG']-a0*np.array([xx[1]-xx[0],nn[1]-nn[0]])/(T2-T1))/eH]; r1=r1-QG@(QG.T@r1); r2=(D['v']-vel(q,tv,m))/s; r2=r2-QV@(QV.T@r2); return (r1,r2) if part else np.r_[r1,r2]
def fit(m,D=D,n=16,seed=0,em=.6):
    h=np.random.default_rng(seed); b=None; ms=1.45
    for k in range(n):
        si=np.clip(ms/m,.03,.999); inc=np.arcsin(si) if k%2 else np.pi-np.arcsin(si); q=[np.log(11.6)+h.normal(0,.05),h.uniform(.02,.3),h.uniform(0,1),h.uniform(0,6.28),h.uniform(0,6.28),inc]
        r=least_squares(res,q,args=(m,D),bounds=([np.log(5),0,-9,-40,-40,0],[np.log(60),em,9,40,40,np.pi]),x_scale=[.05,.05,.1,.3,.3,.1],max_nfev=80)
        if b is None or r.cost<b.cost: b=r
    return 2*b.cost,b.x.tolist()
def jobm(a): return (*a,*fit(a[0],seed=a[1]))
def fake(k):   # no wobble on the sky: straight path plus noise; how much does a planet orbit improve it?
    h=np.random.default_rng(k); b=np.linalg.lstsq(A,np.r_[y/sg,HG/eH],rcond=None)[0]; z=A@b+h.normal(0,1,len(A)); E=dict(y=z[:-2]*sg,HG=z[-2:]*eH,v=v); base=((z-QG@(QG.T@z))**2).sum(); c=min((fit(m,E,8,k) for m in(1.5,2.,3.)),key=lambda r:r[0]); r1=res(np.array(c[1]),1.5,E,True)[0]; return base+rv0-c[0]
z0=np.r_[y/sg,HG/eH]; base=((z0-QG@(QG.T@z0))**2).sum(); rv0=0.
if __name__=='__main__':
    print('Gaia visits %d, extra noise %.3f mas; straight path chi2 %.1f (62-5 free)'%(len(y),ex,base)); M=[1.2,1.3,1.4,1.45,1.5,1.6,1.8,2,2.5,3,4,5,7,10,15,25,40]
    with Pool(9) as p:
        T=p.map(jobm,[(m,k) for m in M for k in range(3)],chunksize=1); o={m:min((r for r in T if r[0]==m),key=lambda r:r[2]) for m in M}; b=min(r[2] for r in o.values())
        for m in M: q=np.array(o[m][3]); r1,r2=res(q,m,part=True); print('%5.2f MJ  %.1f worse | P %.1f yr e %.2f tilt %.0f | Gaia and Hipparcos %.1f (straight %.1f) speeds %.1f'%(m,o[m][2]-b,np.exp(q[0]),q[1],np.degrees(q[5]),(r1**2).sum(),base,(r2**2).sum()))
        rv0=min((res(np.array(r[3]),r[0],part=True)[1]**2).sum() for r in o.values()); json.dump([list(o[m]) for m in M],open('outer_%s.json'%W,'w'))
        if len(sys.argv)>2:
            real=base+rv0-b; F=np.array(p.map(fake,range(int(sys.argv[2])),chunksize=1))+rv0; print('a planet improves the sky path by %.1f; in %d fake paths without wobble: median %.1f, 95%% %.1f, as large: %d'%(real,len(F),np.median(F),np.percentile(F,95),(F>=real).sum()))
