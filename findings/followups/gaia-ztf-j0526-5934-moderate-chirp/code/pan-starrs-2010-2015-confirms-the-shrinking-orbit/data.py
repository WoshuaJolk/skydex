"""Reads Gaia DR4, ZTF and Pan-STARRS (2010-2015) brightness; all times to BJD(TDB) - 2457000, middle of the exposure"""
import csv,numpy as np
from astropy.time import Time,TimeDelta
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
from astropy.utils import iers;iers.conf.auto_download=False;iers.conf.auto_max_age=None
PAL=EarthLocation.from_geodetic(-116.863*u.deg,33.356*u.deg,1700*u.m);HAL=EarthLocation.from_geodetic(-156.2559*u.deg,20.7071*u.deg,3055*u.m)
def bary(mjd,scale,loc,c):t=Time(mjd,format='mjd',scale=scale,location=loc);return (t.tdb+t.light_travel_time(c)).jd-2457000
def gaia(f='gph.csv',b='g'):
    o=[]
    for r in csv.DictReader(open(f)):
        try:t,y,e=[float(r[b+k]) for k in('_obs_time','_flux','_flux_error')]
        except ValueError:continue
        if b=='g' and int(r['g_n_obs'] or 0)<5:continue
        J=t+2455197.5;o.append((J-1.550519768e-8*(J-2443144.5003725)-7.58e-10-2457000,y,e))
    return np.array(o).T
def ztf(f,c):
    R=[r for r in csv.DictReader(open(f)) if int(r['catflags'])<32768 and float(r['magerr'])<.1];o={}
    for b in('zg','zr','zi'):
        q=[(float(r['mjd'])+float(r['exptime'])/2/86400,10**(-.4*(float(r['mag'])-16)),float(r['magerr'])*.921*10**(-.4*(float(r['mag'])-16))) for r in R if r['filtercode']==b]
        if len(q)>20:a=np.array(q).T;o[b]=(bary(a[0],'utc',PAL,c),a[1],a[2])
    return o
def ps1(f,c,scale='tai'):    # obsTime: middle of the exposure, TAI (checked with a clock star)
    R=[r for r in csv.DictReader(open(f)) if float(r['psfFlux'])>0 and float(r['psfQfPerfect'])>.95];o={}
    for b,n in zip('12345','grizy'):
        a=np.array([(float(r['obsTime']),float(r['psfFlux']),float(r['psfFluxErr'])) for r in R if r['filterID']==b]).T
        if len(a):o['P'+n]=(bary(a[0],scale,HAL,c),a[1],a[2])
    return o
