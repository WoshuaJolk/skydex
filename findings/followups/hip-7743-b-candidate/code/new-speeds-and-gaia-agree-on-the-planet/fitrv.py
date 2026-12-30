# Kepler fits to the speeds alone, two offsets (fibre change June 2015)
import json,sys
import numpy as np
from orbit import kepler
from scipy.optimize import least_squares
R=json.load(open('rvs.json')); t=2000+(np.array([r['mjd'] for r in R])-51544.5)/365.25-2017.5; v=np.array([r['rv'] for r in R]); JIT=4.; e=np.hypot([r['err'] for r in R],JIT); old=t<2015.42-2017.5
def lin(P,ec,ph,v=v,e=e,old=old,t=t):
    E=kepler(2*np.pi*((t/P-ph)%1),ec); c,s=np.cos(E)-ec,np.sqrt(1-ec*ec)*np.sin(E); r=1-ec*np.cos(E); nu=np.arctan2(s,c)
    A=np.c_[old*1.,~old*1.,np.cos(nu),np.sin(nu)]; q=np.linalg.lstsq(A/e[:,None],v/e,rcond=None)[0]; return (v-A@q)/e,q
def fit1(P0=(4.3,),v=v,emax=.8):
    b=None
    for P in P0:
        for ec in (.05,.4):
            for ph in np.arange(0,1,.2):
                r=least_squares(lambda x:lin(np.exp(x[0]),x[1],x[2],v)[0],[np.log(P),ec,ph],bounds=([np.log(.5),0,-9],[np.log(40),emax,9]),x_scale=[.03,.1,.1],max_nfev=40)
                if b is None or r.cost<b.cost: b=r
    x=b.x; q=lin(np.exp(x[0]),x[1],x[2],v)[1]; return 2*b.cost,(q[0]+x[1]*q[2],q[1]+x[1]*q[2]) if 0 else (q[0],q[1]),np.exp(x[0]),x[1],np.hypot(q[2],q[3]),x[2]
def circ(P,v):
    c=2*np.pi*t/P; A=np.c_[old*1.,~old*1.,np.cos(c),np.sin(c)]/e[:,None]; q=np.linalg.lstsq(A,v/e,rcond=None)[0]; return ((v/e-A@q)**2).sum()
if __name__=='__main__':
    A=np.c_[old*1.,~old*1.]/e[:,None]; c0=((v/e-A@np.linalg.lstsq(A,v/e,rcond=None)[0])**2).sum(); print('constant chi2 %.1f, %d points'%(c0,len(v)))
    f=np.arange(1/12.,1/.02,.004); X=np.array([circ(1/a,v) for a in f]); i=np.argsort(X); 
    pk=[]; 
    for k in i:
        if all(abs(f[k]-f[j])>.03 for j in pk): pk.append(k)
        if len(pk)==12: break
    print('best circular periods (yr, chi2):',[(round(1/f[k],3),round(X[k],1)) for k in pk])
    print('longer than 1.5 yr:',[(round(1/f[k],2),round(X[k],1)) for k in np.where(f<.66)[0][::6]])
    r=fit1((4.3,)); print('Kepler: chi2 %.1f offsets %s P %.3f e %.2f K %.1f'%(r[0],np.round(r[1],1),r[2],r[3],r[4]))
    g=np.random.default_rng(3); n=0;best=[]
    M=[]
    for a in f[f<2]: 
        c=2*np.pi*t*a; Q,_=np.linalg.qr(np.c_[old*1.,~old*1.,np.cos(c),np.sin(c)]/e[:,None]); M.append(Q)
    M=np.array(M); lo=X[f<2].min()
    for _ in range(4000):
        p=np.arange(len(v)); 
        for m in(old,~old): p[m]=g.permutation(p[m])
        z=v[p]/e; best.append(((z**2).sum()-((M.transpose(0,2,1)@z)**2).sum(1).max()))
    print('periods above 0.5 yr: real best chi2 %.1f; shuffled speeds as good %d of 4000, best %.1f'%(lo,(np.array(best)<=lo).sum(),min(best)))
