"""Repeated forced measurements in old PS1 images, unrelated to the dates of the moving target."""
from measure import *
out=[]
for i,r in enumerate(rows('ps.csv')):
 a,b=[float(r.get('mpc_'+k,'') or r[k]) for k in ['ra','dec']]
 val=[]
 for band in 'griz':
  with fits.open(cache/(band+('ps22' if i<4 else 'ps24')+'.fits')) as h:
   w=WCS(h[0].header);p=w.all_world2pix([[a,b]],0)[0]
   val.append(score(h[0].data.astype(float),p,1.35/.261/2.355,[0,0],np.linalg.inv(matrix(w,p))))
 joint=np.sum(val,axis=0)
 z=(joint[0]-np.nanmedian(joint[1:]))/mad(joint[1:])
 out.append(dict(file=r['file'],**dict(zip('griz',np.round(np.array(val)[:,0],3))),joint=round(z,3),higher=sum(joint[1:]>=joint[0]),offsets=np.isfinite(joint[1:]).sum()))
save('historical.csv',out)
