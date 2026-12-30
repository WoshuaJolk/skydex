"""LP 797-73: no orbit, one orbit, two orbits, and a double image whose blend depends on the scan angle, from the raw Gaia passes"""
import small as R,numpy as np,sys
from small import *
S['lp']=('3604705445250272384',.193,162.5)
d=load('lp',True);t,psi,y,s=d['t'],d['psi'],d['y'],d['s'];N=len(y);S_,C_=np.sin(psi),np.cos(psi)
def orbc(q):P,e,T=q;E=kepler(2*np.pi*((t-T)/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);return np.c_[C_*X,S_*X,C_*Y,S_*Y]
def har(ks):return np.concatenate([[np.cos(k*psi),np.sin(k*psi)] for k in ks]).T if ks else np.zeros((N,0))
def sol(qs,ja,ks=()):
    A=np.hstack([base(d)]+[orbc(q) for q in qs]+[har(ks)]);w=1/np.hypot(s,ja);p=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];r=(y-A@p);return np.sum((r*w)**2),p,r
def fitn(q0,ja,ks=(),nf=40):
    n=len(q0)//3;P0=np.array(q0);cl=lambda q:[(q[3*i],min(max(q[3*i+1],0),.95),q[3*i+2]) for i in range(n)]
    r=least_squares(lambda q:sol(cl(q),ja,ks)[2]/np.hypot(s,ja),P0,bounds=(np.tile([.05,0,-60],n),np.tile([60,.95,60],n)),x_scale=np.concatenate([[P0[3*i]*.02,.05,P0[3*i]*.05] for i in range(n)]),max_nfev=nf);return 2*r.cost,cl(r.x)
if __name__=='__main__':
    print('passes',N,'span d %.0f'%((t.max()-t.min())*365.25),'median error %.3f'%np.median(s))
    print('no orbit rms %.2f mas'%sol([],0)[2].std())
