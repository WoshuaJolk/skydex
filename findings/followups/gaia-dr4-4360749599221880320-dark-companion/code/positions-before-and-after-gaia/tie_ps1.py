"""Own tie of the Pan-STARRS1 detections, exposure by exposure"""
from tie import *;from scipy.spatial import cKDTree
p=pd.read_csv('ps1_det.csv');p=p[(p.psfQfPerfect>.9)&(p.psfFlux>0)].copy();p['t']=2000+(p.obsTime-51544.5)/365.25;h=g[np.isfinite(g.pmra)]
dt=p.t.mean()-2017.5;X=np.column_stack([(h.ra-RA0)*cd*3600+h.pmra*dt/1e3,(h.dec-DE0)*3600+h.pmdec*dt/1e3]);T=cKDTree(X);x=np.column_stack([(p.ra-RA0)*cd*3600,(p.dec-DE0)*3600]);d,i=T.query(x);p=p[d<.6].copy();p['source_id']=h.index.values[i[d<.6]]
p['ex']=p.raErr*1e3;p['ey']=p.decErr*1e3;C=controls();print('dets',len(p),'images',p.imageID.nunique(),'target',(p.source_id==TID).sum(),'controls',len(C));rows=[]
for im,e in p.groupby('imageID'):
    if TID not in e.source_id.values or len(e)<30:continue
    zx,zy=zen(e.obsTime.iloc[0],20.707,-156.256)
    for r in tie(prep(e),[TID]+C):rows.append(('ps1',im,'grizy'[e.filterID.iloc[0]-1],e.t.iloc[0],0,zx,zy)+r)
R=pd.DataFrame(rows,columns='sv img band t fwhm zx zy star x y s f n edge X Y'.split());R.to_csv('tied_ps1.csv',index=False);print(R.img.nunique(),'images tied; target on',(R.star==TID).sum())
