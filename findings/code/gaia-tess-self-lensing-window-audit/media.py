"""Regenerate sky context for HIP 64568. DSS red plates and a PS1 color image."""
from pathlib import Path
import io,os,requests,numpy as np
from PIL import Image
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from urllib.parse import urlencode
root=Path(__file__).resolve().parent
dest=Path(os.environ['M']) if 'M' in os.environ else root.parent.parent/'assets'/root.name
dest.mkdir(parents=True,exist_ok=True)
def retrieve(n,u):
 if not Path(n).exists():
  r=requests.get(u,timeout=90);r.raise_for_status();Path(n).write_bytes(r.content)
def save(im,n):im.save(dest/(n+'.webp'),'WEBP',quality=90,method=6)
ra,dec=198.517411,38.301093
def dss(v):return 'https://archive.stsci.edu/cgi-bin/dss_search?'+urlencode(dict(v=v,r=ra,d=dec,e='J2000',h='4.0',w='4.0',f='fits',c='none'))
retrieve('ps4.jpg','https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urlencode({'hips':'CDS/P/PanSTARRS/DR1/color-z-zg-g','width':512,'height':512,'projection':'TAN','coordsys':'icrs','fov':.066666667,'ra':ra,'dec':dec,'format':'jpg'}))
save(Image.open('ps4.jpg').convert('RGB'),'ps1')
ref=WCS(naxis=2);ref.wcs.ctype=['RA---TAN','DEC--TAN'];ref.wcs.cdelt=[-240/512/3600]*2
ref.wcs.crpix=[256.5]*2;ref.wcs.crval=[ra,dec]
xx,yy=np.meshgrid(np.arange(512),np.arange(512))
sky=ref.all_pix2world(xx,yy,0)
for filename,band,yr in [('wa.fits','poss1_red','red1950'),('wr.fits','poss2ukstu_red','red1990')]:
 retrieve(filename,dss(band));h=fits.open(filename)[0]
 x,y=WCS(h.header).all_world2pix(*sky,0)
 img=map_coordinates(h.data.astype(float),[y,x],order=1,mode='constant',cval=0)
 med=np.median(img);mad=1.4826*np.median(abs(img-med))
 v=np.arcsinh((img-med+1.0*mad)/(3.0*mad));v=np.clip(v/np.arcsinh((img.max()-med+mad)/(3.0*mad)),0,1)
 out=Image.fromarray((255*v).astype('uint8'))
 print(yr,h.header['DATE-OBS'],mad);save(out,yr)
