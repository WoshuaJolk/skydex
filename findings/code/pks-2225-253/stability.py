from fieldfit import *
for f in ['1352','1416']:
 xyz,z,bl,t,fr=[np.concatenate(m) for m in zip(*[data(f'd{d}/i.{f}.fits') for d in [28,29]])]
 scans=np.cumsum(np.r_[0,np.diff(t)>.004])
 print(f)
 for n in [60,130]:
  v,noise,res=fit(xyz,z,fr,n=n)
  q=res*np.exp(-2j*np.pi*(xyz[:,:2]@np.array([.771,-1.094])/206265))
  print('n,fit,nominal',n,v,noise,'by scan',np.round([q[scans==k].mean() for k in range(6)],2))
  jk=[]
  for k in range(6):
   g=scans!=k;jk.append(fit(xyz[g],z[g],fr[g],n=n)[0])
  print('omit-one',np.round(jk,2),'se',np.std(jk)*np.sqrt(5))
  print('channels',np.round([q[fr==k].mean().real for k in np.unique(fr)],2))
