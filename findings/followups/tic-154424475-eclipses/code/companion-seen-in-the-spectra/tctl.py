"""Errors and controls for the companion in the spectra. usage: tctl.py boot|fake|null|ctl"""
import sys;from tfit import *;import tfit,spec2
from multiprocessing import Pool
s=TP['g'];C2,B2,_r=fit(s,Z0);C1,B1,_r=fit(s,Z0,fix={1:50,5:0.,7:1.,9:8.});G0=C1-C2;SC=np.sqrt(C2/OK.sum());ED=np.where(OK,1/np.where(W>0,W,1),0)
F1={1:50,5:0.,7:1.,9:8.}
def noisy(p,g):return mod(p,s)+g.normal(size=Y.shape)*ED*SC
def job(a):
    m,i=a;g=np.random.default_rng(100+i)
    if m=='boot':u=list(g.integers(0,NV,NV));c,p,r=fit(s,B2,use=u);return c,p
    if m=='fake':c,p,r=fit(s,Z0,y=noisy(B2,g));return c,p
    if m=='null':
        y=noisy(B1,g);c1=fit(s,B1,y=y,fix=F1)[0];z=list(B1);z[5]=.1;z[8]=5;b=min((fit(s,np.r_[z[0],k,z[2:]],y=y)[:2] for k in(35,65)),key=lambda q:q[0]);return c1-b[0],b[1]
    if m=='K2':
        c,p,r=fit(s,np.r_[B2[0],i,B2[2:]],fix={1:float(i)});return C1-c,p
if __name__=='__main__':
    m=sys.argv[1];print(m,'gain of the companion %.0f'%G0,'best',B2.round(3),'masses %.3f %.3f'%mass(B2),'noise scale %.2f'%SC,flush=True)
    J=[('K2',k) for k in(-90,-70,-50,-30,-10,10,25,35,45,50,55,60,65,75,90,110)] if m=='ctl' else [(m,i) for i in range(20)]
    with Pool(5) as q:R=q.map(job,J,1)
    if m=='ctl':
        for (a,k),(c,p) in zip(J,R):print('  companion forced to K2 %d: gain %.1f light %.3f K1 %.1f'%(k,c,p[5],p[0]))
    elif m=='null':print('  gains without a real companion',sorted(np.round([r[0] for r in R],1)))
    else:
        A=np.array([r[1] for r in R]);M=np.array([mass(p) for p in A]);print('  mean',A.mean(0).round(3)[:6],'spread',A.std(0,ddof=1).round(3)[:6]);print('  masses mean',M.mean(0).round(3),'median',np.median(M,0).round(3),'spread',M.std(0,ddof=1).round(3),'ratio %.3f+-%.3f'%((M[:,1]/M[:,0]).mean(),(M[:,1]/M[:,0]).std(ddof=1)))
