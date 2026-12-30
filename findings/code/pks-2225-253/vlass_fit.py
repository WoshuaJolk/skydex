import numpy as np,glob
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from astropy.coordinates import SkyCoord
ra0,dec0=337.1294,-25.13185
rows=[]
for f in sorted(glob.glob('v?.fits')):
 h=fits.getheader(f);w=WCS(h).celestial
 a=1e3*fits.getdata(f).squeeze()
 y,x=np.indices(a.shape)
 ra,dec=w.pixel_to_world_values(x,y)
 east=(ra-ra0)*3600*np.cos(np.deg2rad(dec0));north=(dec-dec0)*3600
 maj,mi,pa=h['BMAJ']*3600,h['BMIN']*3600,np.deg2rad(h['BPA'])
 noise=np.nanmedian(abs(a-np.nanmedian(a)))*1.4826
 k=np.hypot(east,north)<7
 def model(p):
  u,v=east[k]-p[0],north[k]-p[1]
  return p[2]*np.exp(-4*np.log(2)*(((u*np.sin(pa)+v*np.cos(pa))/maj)**2+((u*np.cos(pa)-v*np.sin(pa))/mi)**2))
 r=least_squares(lambda p:model(p)-a[k],[0,0,1])
 newra=ra0+r.x[0]/(np.cos(np.deg2rad(dec0))*3600);newdec=dec0+r.x[1]/3600
 rows.append([newra,newdec,*r.x,noise])
 print(f,h['DATE-OBS'],maj,mi,np.degrees(pa),noise,r.x,newra,newdec)
rows=np.array(rows)
p=np.average(rows[:,:2],axis=0,weights=(rows[:,4]/rows[:,5])**2)
print('weighted RA, Dec',p)
for ra,dec in [(337.13083335,-25.12527779),(337.12929164,-25.13155558),(337.12940934,-25.13152569)]:
 print('east and north offsets',np.array([t.arcsec for t in SkyCoord(ra,dec,unit='deg').spherical_offsets_to(SkyCoord(*p,unit='deg'))]))
