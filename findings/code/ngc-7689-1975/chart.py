"""Rebuild the finder chart and angular separations. Requires numpy, scipy,
astropy, matplotlib, pillow, curl and uncompress. Run in an empty directory.
Coordinates in order: candidate, Benetti et al. Table 3, AAVSO Notice 224.
https://arxiv.org/pdf/1512.01002
https://archive.aavso.org/aavso-alert-notice-224/
"""
from pathlib import Path
import subprocess
urls={
'dss.fits':'https://archive.stsci.edu/cgi-bin/dss_search?v=poss2ukstu_blue&r=353.3112&d=-54.091&e=J2000&h=3&w=3&f=fits&c=none',
'modern.fits':'https://www.legacysurvey.org/viewer/fits-cutout?ra=353.3112&dec=-54.091&layer=ls-dr10&pixscale=0.35&size=480&bands=grz',
'rawha452.fits':'https://dataportal.eso.org/dataportal_new/file/FORS2.2002-06-16T06:34:39.452'}
for name,url in urls.items():
 if not Path(name).exists():
  b=subprocess.check_output(['curl','-fsSL','--retry','2',url])
  if b.startswith(bytes([31,157])):
   b=subprocess.check_output(['uncompress','-c'],input=b)
  assert b.startswith(b'SIMPLE')
  Path(name).write_bytes(b)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
import numpy as np
from astropy.coordinates import SkyCoord
assert fits.getheader("dss.fits")["PLTLABEL"].strip()=="J1839"
c=SkyCoord([353.3112,353.317875,353.317083],[-54.0979,-54.0832472,-54.083889],unit='deg')
print(c[0].separation(c[1:]).arcsec)
w=WCS(fits.getheader('modern.fits')).celestial
y,x=np.indices((480,480))
def project(f):
 a=fits.getdata(f); ww=WCS(fits.getheader(f)).celestial
 return map_coordinates(a.astype(float),ww.world_to_pixel_values(*w.pixel_to_world_values(x,y))[::-1],order=1)
d=project('dss.fits')
h=project('rawha452.fits')
g,r,z=fits.getdata('modern.fits')
u,v=w.world_to_pixel(c)
from scipy.ndimage import shift
# Register the ESO frame using three field stars relative to Legacy DR10.
h=shift(h,(-1.4,1.0),order=1)
fig,axs=plt.subplots(1,3,figsize=(13.8,5.8),facecolor='#101924')
col=['#ffc65a','#71ecff']
fig.text(.026,.925,'NGC 7689',size=19,weight='bold',color='white')
for i,label in enumerate(['1975 candidate','SN 1996al position']):
 fig.text(.34+.31*i,.93,'○  '+label,color=col[i],size=15,weight='bold')
fig.subplots_adjust(left=.024,right=.976,bottom=.155,top=.85,wspace=.032)
for ax,a,title,lo,hi in zip(axs,[(d/19000)**14,np.arcsinh((h-495)/180),np.arcsinh((r-.015)/.12)],['5 Oct 1975  ·  Blue plate','16 Jun 2002  ·  Hα filter','Modern  ·  Red light'],[-.04,-.25,-.15],[1.03,3.15,2.9]):
 ax.imshow(a,origin='lower',cmap='gray',vmin=lo,vmax=hi)
 for X,Y,color in zip(u,v,col):
  ax.add_patch(plt.Circle((X,Y),16,fill=False,color=color,lw=1.7))
 ax.plot([55,55+20/.35],[88,88],lw=2,c='white')
 ax.text(55,96,'20″',color='white',size=11)
 ax.set(xlim=(35,385),ylim=(66,416))
 ax.axis('off')
 ax.text(0,-.07,title,transform=ax.transAxes,color='white',size=14)
fig.text(.026,.022,'North up  ·  East left      |      UK Schmidt / STScI DSS     •     ESO VLT / FORS2     •     DESI Legacy Imaging Surveys DR10',color='#becbdb',size=11)
plt.savefig('figure.webp',dpi=120,pil_kwargs={'quality':88})
