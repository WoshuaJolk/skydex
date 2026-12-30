"""Recompute topocentric residuals, not image significance, identity or discovery priority.
Usage: python check.py PATH_TO_DE440S. Requires astropy, jplephem, scipy, numpy.
Each state is a supplied barycentric ICRS solution, in au and au/day.
"""
import csv,json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from astropy.coordinates import EarthLocation,solar_system_ephemeris,get_body_barycentric
from astropy.time import Time
from astropy.utils import iers
iers.conf.auto_download=False
solar_system_ephemeris.set(sys.argv[1])
root=Path(__file__).parent
sites={'W84':(-70.81489,-30.16606,2215),'X05':(-70.749417,-30.244639,2647)}
mu=np.array([132712440041.27942,22031.868551,324858.592,403503.235625,42828.375816,126712764.1,37940584.8418,5794556.4,6836527.10058])*86400**2/149597870.7**3
bodies='sun mercury venus earth-moon-barycenter mars jupiter saturn uranus neptune'.split()
rows=list(csv.DictReader((root/'astrometry.csv').open()))
data=json.loads((root/'measurements.json').read_bytes())
orbit=data['orbit'];epoch=orbit['epoch_jd_tdb']
if len(rows)!=orbit['n_obs'] or len(set((x['mpc_code'],x['jd_utc']) for x in rows))!=len(rows): raise ValueError('Count or duplicates')
utc=Time([float(x['jd_utc']) for x in rows],format='jd',scale='utc')
station=np.array([x['mpc_code'] for x in rows])
observer=get_body_barycentric('earth',utc).xyz.to_value('au').T.copy()
for code in set(station):
    mask=station==code
    observer[mask]+=EarthLocation.from_geodetic(*sites[code]).get_gcrs_posvel(utc[mask])[0].xyz.to_value('au').T
grid=Time(np.arange(min(epoch,utc.tdb.jd.min())-10,max(epoch,utc.tdb.jd.max())+10,2),format='jd',scale='tdb')
sources=CubicSpline(grid.jd,np.stack([get_body_barycentric(b,grid).xyz.to_value('au').T for b in bodies],axis=1))
def rhs(t,y):
    delta=sources(t)-y[:3]
    return np.r_[y[3:],(mu/np.linalg.norm(delta,axis=1)**3)@delta]
direction=np.empty_like(observer)
for side,stop in [(-1,grid.jd[0]),(1,grid.jd[-1])]:
    fit=solve_ivp(rhs,(epoch,stop),data['state_icrs'],method='DOP853',dense_output=True,rtol=2e-13,atol=1e-15)
    if not fit.success:raise RuntimeError(fit.message)
    idx=(utc.tdb.jd-.25-epoch)*side>=0
    if not idx.any():continue
    emit=utc.tdb.jd[idx]-.25
    for _ in range(5):
        line=fit.sol(emit)[:3].T-observer[idx]
        emit=utc.tdb.jd[idx]-np.linalg.norm(line,axis=1)/173.1446327
    if np.any((emit-epoch)*side<0):raise ValueError('Emission outside integration')
    direction[idx]=line/np.linalg.norm(line,axis=1)[:,None]
ra,dec=np.deg2rad([[float(x[k]) for x in rows] for k in ('ra_deg','dec_deg')])
target=np.array([np.cos(ra)*np.cos(dec),np.sin(ra)*np.cos(dec),np.sin(dec)]).T
errors=np.rad2deg(np.arctan2(np.linalg.norm(np.cross(direction,target),axis=1),(direction*target).sum(axis=1)))*3600
rms=np.sqrt(np.mean(errors**2))
print(data['object'],len(rows),'radial arcsec',np.round(errors,5),'RMS',rms)
if not np.isfinite(rms) or abs(rms-orbit['fit_rms_arcsec'])>.0002:raise ValueError('RMS mismatch')
print('State propagation only. No orbit refit or verification of pixel provenance.')
