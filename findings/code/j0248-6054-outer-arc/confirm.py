"""Recheck a selected sector in Euclid DR1 VIS frames. Run in a fresh working directory."""
from pathlib import Path
import csv,requests
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, gaussian_filter
from PIL import Image

def fetch(url,start,end):
    assert url.startswith('https://nasa-irsa-euclid-dr1.s3.amazonaws.com/dr1/VIS_QUAD/')
    for attempt in range(3):
        try:
            r=requests.get(url,headers={'Range':f'bytes={start}-{end-1}'},timeout=30)
            r.raise_for_status()
            break
        except requests.RequestException:
            if attempt==2:
                raise
    if r.status_code!=206 or not r.headers['Content-Range'].startswith(f'bytes {start}-{end-1}/'):
        raise RuntimeError('Expected a partial FITS response')
    assert len(r.content)==end-start
    return r.content

def load(row):
    k=row['id']
    p=Path('d'+k+'.fits')
    if not p.exists():
        off,j,lo,hi,left,right=(int(row[n]) for n in ('header_start','data_start','lo','hi','left','right'))
        url=row['url']
        h=fits.Header.fromstring(fetch(url,off,j).decode('ascii'))
        assert h['NAXIS1']==2048 and h['BITPIX']==-32 and h['EXTNAME']==row['ext']
        strip=fetch(url,j+lo*8192,j+hi*8192)
        arr=np.frombuffer(strip,dtype='>f4').reshape(-1,2048)[:,left:right]
        h['CRPIX1']-=left
        h['CRPIX2']-=lo
        h['URL']=url
        fits.writeto(p,arr,h)
    a,h=fits.getdata(p,header=True)
    assert h['URL']==row['url'] and h['EXTNAME']==row['ext'] and abs(h['EXPTIME']-560.52)<.01
    # ECLIPSE VIS tangent grid. The previously selected bright core is (61,62), zero based.
    ref=WCS(naxis=2)
    ref.wcs.crval=[42.6462129,-61.]
    ref.wcs.crpix=[-7047.,-3480.]
    ref.wcs.cdelt=[-1/36000,1/36000]
    ref.wcs.ctype=['RA---TAN','DEC--TAN']
    yy,xx=np.indices((81,81))
    x,y=WCS(h).all_world2pix(*ref.all_pix2world(xx+21,yy+22,0),0)
    return map_coordinates(a,[y,x],order=1,cval=np.nan)

def profile(a,pa,stop=164):
    ang,r=np.meshgrid(np.deg2rad(np.arange(110,stop)+pa),np.arange(19,32))
    sub=map_coordinates(a,[40+r*np.cos(ang),40-r*np.sin(ang)],order=1)
    assert np.isfinite(sub).all()
    return np.median(sub.astype(float),axis=1)

def contrast(p):
    return p[5:8].mean()-(p[1:4].mean()+p[9:12].mean())/2

def plate(a,name):
    # Only for display. Edge fill is outside the measured sectors.
    z=np.nan_to_num(a,nan=0.)
    z=gaussian_filter(z,.8)
    for suffix,display in [('',np.arcsinh(z/2)/3.8),('-detail',.19+(z-gaussian_filter(z,2.8))/9)]:
        im=Image.fromarray(np.clip(display[::-1]*255,0,255).astype('uint8'))
        im.resize((486,486),Image.Resampling.BICUBIC).save(name+suffix+'.webp',lossless=True)

if __name__=='__main__':
    rows=list(csv.DictReader(Path(__file__).with_name('frames.csv').open()))
    frames=[load(row) for row in rows]
    with open('measurements.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['id','visit','quad']+['offset_'+str(i) for i in range(0,360,60)]+['r_'+str(i) for i in range(19,32)]+['trimmed_110_to_146'])
        for row,a in zip(rows,frames):
            values=[contrast(profile(a,pa)) for pa in range(0,360,60)]
            w.writerow([row['id'],row['url'].split('/')[-2],row['ext']]+[round(v,4) for v in values+list(profile(a,0))+[contrast(profile(a,0,147))]])
            print(row['id'],np.round(values,3))
    stack=np.array([a-np.nanmedian(a) for a in frames])
    plate(np.nanmedian(stack,axis=0),'all')
    # Three disjoint exposures per display stack to limit cosmic ray contamination.
    plate(np.nanmedian(stack[[0,2,4]],axis=0),'split-a')
    plate(np.nanmedian(stack[[1,3,5]],axis=0),'split-b')
