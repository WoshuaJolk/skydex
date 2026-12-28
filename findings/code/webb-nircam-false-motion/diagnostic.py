import numpy as np,pandas as pd
from scipy.ndimage import gaussian_filter,map_coordinates
def score(d):
 out=[]
 for r in d.itertuples():
  z=np.load('proof/'+r.pair+'-'+str(r.idx)+'.npz')
  p=np.array([8.15+.005*(r.x-1000),-21.45+.005*(r.y-650)])
  q=p+[9.55,.65]+.005*np.array([r.x2-r.x-175.,r.y2-r.y-203.])
  # Take center minus a local annulus. Compare A-B at p and B-A at q.
  theta=np.deg2rad(np.arange(360))
  rot=np.stack([np.cos(theta),-np.sin(theta),np.sin(theta),np.cos(theta)],-1).reshape(-1,2,2)
  di=z['a']-z['b']
  u=gaussian_filter(di,1.35)-gaussian_filter(di,3.6)
  s1=map_coordinates(u,(38+rot@p).T[::-1],order=1)
  s2=-map_coordinates(u,(38+rot@q).T[::-1],order=1)
  out.append([s1,s2])
 return np.array(out)
if __name__=='__main__':
 import sys
 label=sys.argv[1];d=pd.read_csv(label+'-stars.csv')
 a=score(d);d['p']=a[:,0,0];d['q']=a[:,1,0]
 d.to_csv(label+'-checks.csv',index=False)
 np.save(label+'-rot.npy',a)
 print(d.nlargest(9,'peak')[['dt','peak','x','y','p','q']].round(2).to_string(index=False))
 for hi in [500,5000]:
  m=np.minimum(d.peak,d.peak2)>hi
  if not m.sum():continue
  b=a[m];t=np.median(b.min(1),axis=0)
  print(hi,m.sum(),d[m].pair.nunique(),'both positive',np.sum(np.all(b[:,:,0]>0,axis=1)),'med',t[0],t.max(),t.argmax(),'others >=',sum(t[12:349]>=t[0]))
