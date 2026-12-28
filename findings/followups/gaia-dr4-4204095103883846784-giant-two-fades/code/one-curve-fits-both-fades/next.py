"""Expected r fade in 2027 if the 2020 curve repeats"""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    from same import *
from astropy.time import Time
for x in('2027-01-15','2027-02-15','2027-03-01','2027-03-15','2027-04-01','2027-05-01','2027-06-01','2027-07-15','2027-08-15','2027-09-15'):
    t=Time(x).mjd-q.x[0];v=[np.interp(t+s,t0,T) for s in(-10,0,10)];print(x,'2020 curve at MJD %.0f: %.1f (%.1f to %.1f)'%(t,v[1],min(v),max(v)),'nearest ZTF night %.0f d'%abs(R[:,0]-t).min())
