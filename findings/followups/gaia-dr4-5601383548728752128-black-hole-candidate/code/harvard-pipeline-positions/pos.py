"""Positions from Harvard's own pipeline (DASCH DR7): star against its Gaia DR3 straight path, relative to neighbours on the same plate."""
import pandas as pd,numpy as np,glob,os
from scipy.spatial import cKDTree
C=pd.read_csv('cone.csv').fillna({'pmra':0,'pmdec':0});cd=np.cos(np.radians(28.12136));T0=(116.70148181,-28.12136382)
TG=5601383548728752128;G=C.set_index('source_id');rows=[]
def gx(y):return (C.ra-T0[0])*cd*3600+C.pmra/1e3*(y-2016),(C.dec-T0[1])*3600+C.pmdec/1e3*(y-2016)
cat=pd.read_csv('cat2.csv').set_index('ref_number')
for f in glob.glob('dl/*.csv'):
    d=pd.read_csv(f,low_memory=False)
    if not len(d):continue
    n=int(os.path.basename(f)[:-4]);r=cat.loc[n];r=r.iloc[0] if isinstance(r,pd.DataFrame) else r
    x,y=gx(2000.);q=np.hypot(x-(r.ra_deg-T0[0])*cd*3600,y-(r.dec_deg-T0[1])*3600);k=q[C.phot_g_mean_mag<15.5].idxmin()
    if q[k]>2:continue
    d=d.assign(src=C.source_id[k],k=k);rows.append(d)
D=pd.concat(rows);D['yr']=2000+(D.date_jd-2451545)/365.25;g=C.loc[D.k].reset_index(drop=True);D=D.reset_index(drop=True)
D['gx']=(g.ra-T0[0])*cd*3600+g.pmra/1e3*(D.yr-2016);D['gy']=(g.dec-T0[1])*3600+g.pmdec/1e3*(D.yr-2016)
D['jr']=D.date_jd.round(1);D['x']=(D.ra_deg-T0[0])*cd*3600;D['y']=(D.dec_deg-T0[1])*3600;D['dx']=D.x-D.gx;D['dy']=D.y-D.gy;D['G']=g.phot_g_mean_mag;D['col']=g.bp_rp
D=D[np.hypot(D.dx,D.dy)<8].drop_duplicates(['src','series','plate_number','jr'])
# stars with a neighbour that can blend: within 12 arcsec and less than 2.5 mag fainter
X=np.c_[(C.ra-T0[0])*cd*3600,(C.dec-T0[1])*3600];t=cKDTree(X);bl={}
for s,k in {(a,b) for a,b in zip(D.src,D.k)}:
    bl[s]=any(j!=k and C.phot_g_mean_mag[j]<C.phot_g_mean_mag[k]+2.5 for j in t.query_ball_point(X[k],12))
D['blend']=D.src.map(bl)
print(len(D),D.src.nunique(),D.groupby(['series','plate_number']).size().describe());out=[]
for (s,p,j),q in D.groupby(['series','plate_number','jr']):
    if len(q)<15:continue
    for i in range(len(q)):
        a=q.iloc[i];o=q[(q.src!=a.src)&~q.blend]
        A=np.c_[np.ones(len(o)),o.gx/1000,o.gy/1000];b=np.array([1,a.gx/1000,a.gy/1000]);e=[]
        if len(o)<12:continue
        for c in('dx','dy'):
            v=o[c].values;w=np.ones(len(v))
            for _ in range(10):
                z=np.linalg.lstsq(A*w[:,None],v*w,rcond=None)[0];r=v-A@z;sg=1.4826*np.median(abs(r))+1e-3;w=1/np.sqrt(1+(r/(2*sg))**2)
            e+=[a[c]-b@z,sg]
        out.append((s,p,a.yr,a.src,a.G,a.col,a.blend,a.gx,a.gy,len(o),*e))
R=pd.DataFrame(out,columns='series plate yr src G col blend gx gy n dx sx dy sy'.split());R.to_csv('res.csv',index=False);print(len(R),R.src.nunique(),R.groupby('series')[['sx','sy']].median().round(2).assign(plates=R.groupby('series').plate.nunique()))
