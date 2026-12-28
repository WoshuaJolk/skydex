"""Own calculation of the correction for the Earth's motion (km/s): speed of the telescope around the centre of the solar system, seen along the direction to the star. astropy for the Earth, everything else written here."""
import numpy as np,warnings; warnings.filterwarnings('ignore')
import astropy.units as u; from astropy.time import Time; from astropy.coordinates import EarthLocation,get_body_barycentric_posvel; from astropy.utils import iers
iers.conf.auto_download=False; iers.conf.auto_max_age=None; iers.conf.iers_degraded_accuracy='ignore'  # the Earth's turning is needed to a second only
C=299792.458; AU=149597870.7
PLACE={'CORALIE':(-70.7313,-29.2594,2375),'HARPS':(-70.7313,-29.2612,2400),'NIRPS':(-70.7313,-29.2612,2400),'ESPRESSO':(-70.4045,-24.6276,2635),'HARPN':(-17.8890,28.7540,2387),'SOPHIE':(5.7122,43.9308,650)}
def unit(ra,de): a,d=np.radians(ra),np.radians(de); return np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)])
def earth(rjd,ra,de,inst='CORALIE'):
    """rjd = barycentric date minus 2,400,000. Returns speed (3,n) in km/s and years since 2000, at the time on the ground."""
    lo,la,h=PLACE[inst]; loc=EarthLocation.from_geodetic(lo*u.deg,la*u.deg,h*u.m); n=unit(ra,de)
    t=Time(np.asarray(rjd)+2400000.,format='jd',scale='tdb')
    for _ in range(2):
        p,v=get_body_barycentric_posvel('earth',t); late=(n@p.xyz.to_value(u.km))/C; t=Time(np.asarray(rjd)+2400000.-late/86400,format='jd',scale='tdb')
    p,v=get_body_barycentric_posvel('earth',t); g=loc.get_gcrs_posvel(t.utc)[1]
    V=v.xyz.to_value(u.km/u.s)+g.xyz.to_value(u.km/u.s); return V,(np.asarray(rjd)-51544.5)/365.25
def direction(ra,de,pa,pd,y):
    """pa, pd: arcseconds a year toward east (true angle) and north; straight path on the sky plane, then made one long"""
    a,d=np.radians(ra),np.radians(de); n=unit(ra,de); e=np.array([-np.sin(a),np.cos(a),0.]); q=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)]); k=np.radians(1/3600.)
    N=n[:,None]+k*(pa*e+pd*q)[:,None]*y; return N/np.sqrt((N**2).sum(0))
def berv(V,y,ra,de,pa=0.,pd=0.): b=(V*direction(ra,de,pa,pd,y)).sum(0); return b
