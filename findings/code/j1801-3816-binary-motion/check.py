"""Offline analysis of CRTS J180110.2+381629. Distances in kpc, speeds in km/s."""
import csv
from pathlib import Path
import numpy as np
import astropy.units as u
from astropy.coordinates import SkyCoord, EarthLocation
from astropy.time import Time
from astropy.utils import iers
from scipy.optimize import minimize_scalar
from scipy.stats import chi2

HERE = Path(__file__).resolve().parent
iers.conf.auto_download = False
with (HERE / 'gaia.csv').open() as f:
    raw = next(csv.DictReader(f))
assert raw['source_id'] == '4609973602084394752'
assert raw['radial_velocity_single_is_valid'] == raw['has_systemic_rv'] == 'false'
def col(k):
    return float(raw[k])
star = SkyCoord(col('ra')*u.deg, col('dec')*u.deg)
a, b = star.ra.rad, star.dec.rad
rotation = np.array([[-.05487556,-.87343709,-.48383502],
                     [.49410943,-.44482963,.74698224],
                     [-.86766615,-.19807637,.45598378]])
n = rotation @ star.cartesian.xyz.value
n /= np.linalg.norm(n)
east = rotation @ [-np.sin(a),np.cos(a),0.]
north = np.cross(n,east)
sun = np.array([12.9,245.6,7.78])
optimum = -sun @ n
def transverse(distance, mu_a, mu_d):
    return 4.74047 * np.asarray(distance)[...,None] * (
        np.asarray(mu_a)[...,None]*east + np.asarray(mu_d)[...,None]*north)
def speed(distance, gamma):
    return np.linalg.norm(sun + transverse(distance,col('pmra'),col('pmdec'))
                          + np.asarray(gamma)[...,None]*n,axis=-1)
par = col('parallax') - col('tentative_parallax_bias')
dist = 1/par

def propagate():
    labels = ['parallax','pmra','pmdec']
    s = np.array([col(k+'_error') for k in labels])
    corr = np.eye(3)
    for i in range(3):
        for j in range(i+1,3):
            corr[i,j] = corr[j,i] = col(labels[i]+'_'+labels[j]+'_corr')
    rng = np.random.default_rng(4609)
    p, ma, md = rng.multivariate_normal([par,col('pmra'),col('pmdec')],
                                        np.outer(s,s)*corr,100000).T
    t = transverse(1/p,ma,md)
    floor = np.linalg.norm(sun+t+optimum*n,axis=1)
    for name,x in [('distance',1/p),('transverse',np.linalg.norm(t,axis=1)),('minimum',floor)]:
        print(name, '16/50/84 percentiles', np.percentile(x,[16,50,84]).round(2))

def lightcurve():
    z = np.genfromtxt(HERE/'ztf_r.csv',delimiter=',',names=True)
    z = z[(z['catflags']==0)&(z['magerr']>0)&(z['magerr']<.05)]
    z = z[abs(z['mag']-np.median(z['mag']))<.35]
    t, y, err = z['hjd']-2459400, z['mag'].copy(), z['magerr']
    for oid in np.unique(z['oid']):
        m = z['oid']==oid
        y[m] -= np.median(y[m])
    def design(ph):
        arg = 2*np.pi*ph[:,None]*np.arange(1,5)
        return np.column_stack([np.ones(len(ph)),np.sin(arg),np.cos(arg)])
    for i in range(3):
        e = np.hypot(err,.01)
        def solve(freq, full=False):
            x = design(t*freq)
            coeff = np.linalg.lstsq(x/e[:,None],y/e,rcond=None)[0]
            r = y-x@coeff
            return (coeff,r) if full else np.sum((r/e)**2)
        result = minimize_scalar(lambda df:solve(2.91956+df),bounds=(-.00013,.00013),
                                 method='bounded',options={'xatol':1e-12})
        freq = result.x+2.91956
        coeff, residual = solve(freq,True)
        if i<2:
            keep = abs(residual)<np.maximum(5*err,.07)
            t,y,err = t[keep],y[keep],err[keep]
    grid = np.arange(10000)*.0001
    zero = grid[np.argmax(design(grid)@coeff)]
    return freq,zero,(freq*t-zero)%1,y

def phases(freq,zero):
    site = EarthLocation.from_geodetic(117.58*u.deg,40.39*u.deg,960*u.m)
    start = data['sexprv_mjm']/1440-8/24
    mid = Time(start+duration/172800,format='mjd',scale='utc',location=site)
    hjd = mid.jd+mid.light_travel_time(star,'heliocentric').to_value('d')
    tc = (mid.tdb+mid.light_travel_time(star,'barycentric')).tcb.jd-2455197.5
    primary = (tc-col('reference_time'))*col('frequency')-col('derived_primary_ecl_phase')
    return ((hjd-2459400)*freq-zero)%1,primary%1

data = np.genfromtxt(HERE/'exposures.csv',delimiter=',',names=True)
duration = data['exptime_s']
def scenario(phase,freq,k):
    shift = -k*np.sin(2*np.pi*phase)*np.sinc(duration*freq/86400)
    gamma = np.average(data['sexprv_rv']-shift,weights=data['sexprv_rverr']**-2)
    return gamma,speed(dist,gamma)

if __name__=='__main__':
    print('corrected parallax, distance, optimum RV, speed minimum',par,dist,optimum,speed(dist,optimum))
    propagate()
    f,zero,ph,y = lightcurve()
    zphase,gphase = phases(f,zero)
    print('ZTF r N and period (min)',len(y),1440/f)
    print('ZTF r and Gaia phases',zphase,gphase)
    assert len(y)==1427 and abs(1440/f-493.22829)<.0001
    assert abs(speed(dist,optimum)-312.5)<.1
    for key,err in [('sexprv_rv','sexprv_rverr'),('balmer_rv','fit_scale')]:
        v, e = data[key],data[err]
        avg = np.average(v,weights=e**-2)
        chi = np.sum(((v-avg)/e)**2)
        print(key,'constant RV fit, chi2, p(df=2)',avg,chi,chi2.sf(chi,2))
    for k in [0,100,200,250]:
        print('K, gamma, Galactocentric speed',k,*scenario(zphase,f,k))
    for d in [4.13543945,col('distance_gspphot')/1000,dist,1/col('parallax')]:
        print('distance, minimum speed, speed at -488.81', d,speed(d,optimum),speed(d,-488.81))
