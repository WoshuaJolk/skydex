"""Check position, period and rise fraction in each band separately."""
from pathlib import Path
import numpy as np,pandas as pd
from astropy.time import Time
from astropy.coordinates import SkyCoord,get_body_barycentric
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle
import astropy.units as u
from astropy.utils import iers
iers.conf.auto_download=False
root=Path(__file__).resolve().parent
data=pd.read_csv(root/'measurements.csv')
obs=pd.read_csv(root/'ztf_positions.csv',dtype={'oid':str})
c=SkyCoord(303.55886,41.14148,unit='deg')
def fit(t,y,e,f):
 a=2*np.pi*f*t
 x=np.column_stack((np.ones(len(t)),np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a)))
 z=np.linalg.lstsq(x/e[:,None],y/e,rcond=None)[0]
 grid=2*np.pi*np.arange(5000)/5000
 model=z[1]*np.cos(grid)+z[2]*np.sin(grid)+z[3]*np.cos(2*grid)+z[4]*np.sin(2*grid)
 return ((np.argmax(model)-np.argmin(model))/5000)%1,np.ptp(model)
D=[]
for b,oid in zip(['G','g','r'],['','729111400058714','729211400066108']):
 q=data[data.band==b]
 t=q.time_days.values
 if b=='G':
  t=Time(2455197.5,t,format='jd',scale='tcb').tdb.jd-2459000
  raw=t.copy()
 else:
  z=obs[obs.oid==oid]
  idx=np.searchsorted(np.sort(z.hjd.values),t+2459000-.00000001)
  r=z.sort_values('hjd').iloc[idx]
  print(b,'offset arcsec',c.separation(SkyCoord(r.ra.median(),r.dec.median(),unit='deg')).arcsec,'max HJD discrepancy s',np.max(abs(r.hjd.values-2459000-t))*86400,'exp',r.exptime.value_counts().to_dict())
  raw=t.copy()
  t0=Time(2459000,t,format='jd',scale='utc')
  corr=(get_body_barycentric('sun',t0.tdb).xyz.to_value(u.au).T@c.cartesian.xyz.value)*499.00478
  t=t0.tdb.jd-2459000+corr/86400
  print('shift s',np.percentile((t-raw)*86400,[0,50,100]))
 y=q.brightness.values;e=q.uncertainty.values
 ls=LombScargle(raw,y,e)
 print('power rounded vs full',ls.power(86400/494.59),ls.power(174.689978))
 D.append((t,y,e,raw))
# Independent searches of each time-corrected series between 2 and 60 minutes.
# Refine the highest sampled peak in each chunk, then compare exact powers.
for band,(t,y,e,raw) in zip("Ggr",D):
 ls=LombScargle(t,y,e)
 step=1/(6*np.ptp(t))
 peaks=[]
 for k in range(0,int(696/step)+1,160000):
  fs=24+step*(k+np.arange(160000))
  fs=fs[fs<=720]
  center=fs[np.argmax(ls.power(fs,method="fast",assume_regular_frequency=True))]
  best=minimize_scalar(lambda v:-ls.power(center+v,method="cython"),
                       bounds=(max(24-center,-step),min(720-center,step)),
                       method="bounded",options={"xatol":1e-12})
  peaks.append((-best.fun,center+best.x))
 power,f=max(peaks)
 print(band,len(t),"peak seconds",86400/f,"power",power,"rise fraction and range",fit(t,y,e,f))
