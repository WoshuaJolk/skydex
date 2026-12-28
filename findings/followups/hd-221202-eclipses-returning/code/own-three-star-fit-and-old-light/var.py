"""Converge the best family under different assumptions. Prints chi2 and the forecast of each."""
from gscan import *
import multiprocessing as mp
h=.02
def fc(q,lo=-9000,hi=5000):   # main-eclipse dates and depths
    tc,b,f=ecl(par(q),lo,hi,h);_,_,v=line(traj(par(q),tc,h),tc);d=depth(b,v,q[14],q[15],q[16],q[17],f)*100;return tc,yr(tc),d,f
def cj(a):
    nm,x,m,fr,cut=a;x=x.copy()
    if m:x[2]*=(m[0]+m[1])/(x[0]+x[1]);x[0],x[1]=m
    W=np.ones(111)
    if cut:W[:84]=E.tess_sector.values<cut;W[84:104]=np.repeat(SEC<cut,2)
    try:
        if m or cut:c,x,_=lm(lambda q:W*w(q,3,h),x,SC,[2,3,4,5,6,7,8,9,10,11,12,13,14],10)
        c,x,_=lm(lambda q:W*res(q,h),x,SC,fr,45)
    except Exception as e:return nm,1e9,x,0
    return nm,c,x,W
if __name__=='__main__':
    t0=time.time();a=np.loadtxt('starts.txt');C=[];H=list(range(2,18));A=list(range(18));b=a[0,1:]
    x2=a[a[:,1]<.4][0,1:]
    J=[('best, all free',b,0,A,0),('masses 0.85+0.47',b,(.85,.47),H,0),('masses 1.0+0.55',b,(1.,.55),H,0),('masses 0.7+0.4',b,(.7,.4),H,0),('masses 0.85+0.6',b,(.85,.6),H,0),('without 2026',b,0,A,102),('without 2025-26',b,0,A,94),('light pair 0.30+0.57',x2,0,A,0),('best, restart',b*(1+0*b)+np.r_[0,0,.02,np.zeros(16)],0,A,0),('second family',a[1,1:] if a[1,1]>.5 else a[3,1:],0,A,0)]
    with mp.Pool(10) as po:
        for nm,c,x,W in po.imap_unordered(cj,J):
            if c>1e8:print(nm,'failed');continue
            z=res(x,h);tc,y,d,f=fc(x);g=lambda u:d[f&(abs(y-u)<.05)].mean()
            C.append((nm,c,x));print(f'{nm:22s} chi2 {c:.1f} times {(z[:84]**2).sum():.1f} depth {(z[84:104]**2).sum():.1f} | 2026.3 {g(2026.3):.2f} 2027.0 {g(2027.01):.2f} 2027.5 {g(2027.5):.2f} 2028 {g(2028.):.2f} |',round(time.time()-t0),x[:17].round(4).tolist(),flush=True)
    C.sort(key=lambda r:r[1]);import json;json.dump([[n,c,x.tolist()] for n,c,x in C],open('var.json','w'))
