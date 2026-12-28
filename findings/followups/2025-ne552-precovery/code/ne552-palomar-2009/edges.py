"""Secondary PS1 detector-edge and aperture test. Apply each rule to target and controls."""
from skytest import *
from scipy.ndimage import distance_transform_edt
import warnings
warnings.filterwarnings('ignore')
def measure():
 edge=[];aps=[]
 u,v=np.mgrid[-8:9,-8:9];rad=np.hypot(u,v)
 for r in d.itertuples():
  z=np.load('warps/'+r.shortname+'.npz');a=z['stamp'].astype(float);m=json.loads(str(z['row']))
  w=WCS(fits.Header.fromstring(str(z['hdr'])));w.wcs.crpix-=[m['i0'],m['j0']]
  x,y=w.all_world2pix(r.ra_both+east/3600/np.cos(np.radians(r.dec_both)),r.dec_both+north/3600,0)
  D=distance_transform_edt(np.pad(np.isfinite(a),1))[1:-1,1:-1]*.25
  edge.append(map_coordinates(D,[y,x],order=1,cval=0))
  samp=map_coordinates(a,[y[:,None,None]+v,x[:,None,None]+u],order=1,cval=np.nan)
  ap=np.mean(samp[:,rad<=3],1)-np.median(samp[:,(rad>=5)&(rad<=8)],1)
  aps.append(std(ap))
 np.savez_compressed('apertures.npz',clearance=edge,aperture=aps)
def check():
 q=(np.load('apertures.npz') if Path('apertures.npz').exists() else {k:np.loadtxt(k+'.csv',delimiter=',') for k in ['clearance', 'aperture']});M=(np.load('veto.npz') if Path('veto.npz').exists() else {k:np.loadtxt(k+'.csv',delimiter=',') for k in ['basic', 'wide']})['basic']<=3
 print('earliest clearance',q['clearance'][:6,0])
 out=[]
 for name,v in [('standard',spat.to_numpy()),('aperture',q['aperture'])]:
  for e in [0,2.5,3.0,5.0,10.0]:
   mask=M&(q['clearance']>=e)&np.isfinite(v)
   for label,keep in [('all',dates!=''),('through2010',dates<'2011'),('early',dates<'2013'),('late',dates>='2013')]:
    if not sum(mask[keep,0]):continue
    a=pd.DataFrame(np.where(mask,np.clip(v,-4,4),np.nan),index=dates)[keep].groupby(level=0).mean()
    b=a.mean().where(a.count()>=a[0].count()*.9)
    out.append([name,e,label,sum(mask[keep,0]),a[0].count(),sum(a[0]>0),a[0].dropna().index.min(),b[0],sum(b[1:]>=b[0]),b[1:].count()])
 f=pd.DataFrame(out,columns='method margin sample images nights positive first score as_high controls'.split())
 print(f.round(3).to_string(index=False));f.to_csv('edge_tests.csv',index=False)
if __name__=='__main__':
 if not Path('apertures.npz').exists():measure()
 check()
