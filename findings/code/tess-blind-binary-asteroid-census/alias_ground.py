import numpy as np
def power(t,r,P,nh=2):
    w=2*np.pi*t/(P/24); X=[np.ones_like(t)]
    for k in range(1,nh+1): X+= [np.cos(k*w),np.sin(k*w)]
    X=np.array(X).T; b,*_=np.linalg.lstsq(X,r,rcond=None)
    return 1-np.sum((r-X@b)**2)/np.sum((r-r.mean())**2)
for f,Ps in (('obs_2736_fold.npz',[18.77086,18.7848,18.785195,18.7859,18.799322]),('obs_10400_fold.npz',[29.5997,29.6177,29.6364,29.6536,29.6729,29.68])):
  d=np.load(f); t=d['te']; r=d['res']
  print(f,'N',len(t),'span yr %.1f'%((t.max()-t.min())/365.25))
  for p in Ps: print('  P %.6f  var explained %.5f'%(p,power(t,r,p)))
  g=np.arange(min(Ps)-0.02,max(Ps)+0.02,0.00002); pg=np.array([power(t,r,p) for p in g])
  i=[k for k in range(1,len(g)-1) if pg[k]>pg[k-1] and pg[k]>=pg[k+1]]
  i=sorted(i,key=lambda k:-pg[k])[:6]
  print('  top local maxima',[(round(g[k],5),round(pg[k],5)) for k in i])
