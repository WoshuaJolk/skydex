import json,itertools
import numpy as np
S=json.load(open('spd.json')); L=['HeI5876','HeI6678','SiII6347','Ha']
N={}
for r in S:
    z=np.median(r['air']); N.setdefault(int(r['mjd']*20),[]).append((r['mjd'],r['phase'],[r[k]-z for k in L]))
T=[]
for k,v in sorted(N.items()):
    A=np.array([x[2] for x in v]); T.append((np.mean([x[0] for x in v]),np.mean([x[1] for x in v]),*A.mean(0)))
T=np.array(T); V=T[:,2:]-T[:,2:].mean(0); m=V.mean(1); s=V.std(1,ddof=1)/2
for a,b,c in zip(T,m,s): print('MJD %.3f phase %.3f'%(a[0],a[1]),np.round(a[2:],1),'mean %.1f +- %.1f'%(b,c))
ph=2*np.pi*T[:,1]; A=np.c_[np.ones(len(m)),-np.sin(ph)]; q=np.linalg.lstsq(A,m,rcond=None)[0]; r=m-A@q; e=np.sqrt((r**2).sum()/(len(m)-2)*np.linalg.inv(A.T@A)[1,1])
print('spread %.1f; in step with eclipses K=%.1f +- %.1f, scatter left %.1f'%(m.std(ddof=1),q[1],e,r.std(ddof=2)))
for mb in (3.5,4,5):
    for x in (.05,.1,.2,.4,.6): print(mb,x,'K %.0f'%(212.9*(x*mb)/(mb*(1+x))**(2/3)/1.147471**(1/3)),end=' | ')
    print()
# rotation at 2.58 d
for P in (2.58,2.572,2.59): 
    p=2*np.pi*T[:,0]/P; A=np.c_[np.ones(len(m)),np.sin(p),np.cos(p)]; q=np.linalg.lstsq(A,m,rcond=None)[0]; print(P,'left',(m-A@q).round(1))
