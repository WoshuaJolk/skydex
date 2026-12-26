"""The lunar occultation of 71 Tau on 5 August 1980: from which observatories could it be seen, and along which direction did the Moon's edge cross the star? Usage: python occultation_1980.py   (numpy, astropy; about a minute)
PA is the direction from the Moon's centre to the star, north through east. An occultation measures the separation of a double star along this direction."""
import warnings; warnings.filterwarnings('ignore')
import numpy as np, astropy.units as u; from astropy.time import Time; from astropy.coordinates import EarthLocation,get_body,SkyCoord,AltAz,get_sun; from astropy.utils import iers; iers.conf.auto_download=False
S={'Kitt Peak':(-111.6,31.96,2100),'McDonald':(-104.02,30.67,2070),'Cloudcroft':(-105.73,32.98,2800),'Palomar':(-116.86,33.36,1700),'Lick':(-121.64,37.34,1280),'Mauna Kea':(-155.47,19.83,4200),'Stony Brook':(-73.12,40.91,20),'Ithaca':(-76.47,42.45,300),'Westford':(-71.48,42.61,100),'Cerro Tololo':(-70.8,-30.17,2200)}
star=SkyCoord(ra=(66.58613202+114.2/3.6e6*(1980.595-1991.25)/np.cos(np.radians(15.6)))*u.deg,dec=(15.61834634-20.25/3.6e6*(1980.595-1991.25))*u.deg)   # Hipparcos place moved to 1980
T=Time('1980-08-05T06:00:00')+np.arange(0,180,.5)*u.min
for n,(lo,la,h) in S.items():
    loc=EarthLocation.from_geodetic(lo*u.deg,la*u.deg,h*u.m); m=get_body('moon',T,loc,ephemeris='builtin'); s=star.transform_to(m.frame); s=SkyCoord(s.ra,s.dec); c=SkyCoord(m.ra,m.dec); sep=c.separation(s).to_value(u.arcmin); pa=c.position_angle(s).to_value(u.deg); R=np.degrees(np.arcsin(1737.4/m.distance.to_value(u.km)))*60
    aa=AltAz(obstime=T,location=loc); alt=star.transform_to(aa).alt.to_value(u.deg); sun=get_sun(T).transform_to(aa).alt.to_value(u.deg); ins=sep<R; k=np.where(np.diff(ins.astype(int))!=0)[0]
    print(f'{n:13s}','not hidden; closest %.1f arcmin, Moon radius %.1f'%(sep.min(),R[sep.argmin()]) if len(k)==0 else '; '.join('%s %s UT at PA %.0f, star %.0f deg high, Sun %.0f'%('hidden' if ins[i+1] else 'back',T[i].iso[11:16],pa[i],alt[i],sun[i]) for i in k))
