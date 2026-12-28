"""Re-measure the candidate near SPICY 1992. Python 3.12, numpy, astropy,
requests, scipy and Pillow. Use a fresh empty working directory for output.
No fitted source classification. Measurements are in each archive's own units.
"""
import csv
from pathlib import Path
import numpy as np
import requests
from astropy.io import fits
from astropy.coordinates import SkyCoord
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates
from PIL import Image

center = SkyCoord(133.932050, -44.312997, unit='deg')
# SPICY table 1, object 1992. Gaia DR3 5331600709941543552 is a field control.
spicy = SkyCoord(133.934057, -44.312635, unit='deg')
star = SkyCoord(133.93569106163, -44.30326201333, unit='deg')
print('Projected SPICY 1992 offset (arcsec)', center.separation(spicy).arcsec)
dc = ('https://www.legacysurvey.org/viewer/fits-cutout?ra=133.932050'
      '&dec=-44.312997&pixscale=0.262&size=800&layer=')
cds = 'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS/P/'
params = ('&ra=133.932050&dec=-44.312997&width=720&height=720&fov=0.10'
          '&projection=TAN&coordsys=icrs&format=fits')
urls = {k: dc+k+'&bands=gri' for k in ('decaps2','decaps2-model','decaps2-resid')}
for key, survey in [('v','VPHAS/DR4/i'), ('red','DSS2/red'), ('nir','DSS2/NIR')]:
    urls[key] = cds + survey + params

def get(key):
    file = Path(key+'.fits')
    if not file.exists():
        r = requests.get(urls[key], timeout=150)
        r.raise_for_status()
        assert r.content.startswith(b'SIMPLE')
        file.write_bytes(r.content)
    a, h = fits.getdata(file, header=True)
    if key.startswith('decaps'):
        assert a.shape == (3,800,800)
        a = a[h['BANDS'].index('i')]
        pitch = .262
    else:
        assert a.shape == (720,720)
        pitch = .5
    w = WCS(h,naxis=2)
    assert w.pixel_to_world(*(w.wcs.crpix-1)).separation(center).arcsec < .01
    assert np.allclose(w.pixel_scale_matrix*3600, np.diag([-pitch,pitch]),atol=1e-6)
    x,y = [(np.arange(len(a))+1-p)*pitch for p in w.wcs.crpix]
    return a.astype(float), x,y,w

def measure(key, a,x,y,w):
    # Nominal tangent-plane offsets in arcsec, west and north positive.
    # Each box pixel is used once, left edge inclusive. No interpolation.
    def med(u,v,width):
        z = a[np.ix_((y>=v-2)&(y<v+2), (x>=u-width/2)&(x<u+width/2))]
        return np.median(z) if z.size and np.isfinite(z).all() else np.nan
    def diff(u,v,width=25):
        return med(u,v,width) - .5*(med(u,v-8,width)+med(u,v+8,width))
    full = diff(0,0)
    segments = [diff(t,0,5) for t in (-10,-5,0,5,10)]
    assert np.all(np.isfinite([full]+segments))
    # Largest centered symmetric nonoverlapping grid fitting all boxes.
    nx = int((min(-x[0],x[-1])-12.5)//30)
    ny = int((min(-y[0],y[-1])-10)//22)
    grid = [diff(30*i,22*j) for i in range(-nx,nx+1)
            for j in range(-ny,ny+1) if (i,j)!=(0,0)]
    ctl = np.array([q for q in grid if np.isfinite(q)])
    # Post-hoc repeat with nearby Gaia DR3 5331600709943048576 since
    # the brighter control has a broad, potentially saturated core.
    peaks={}
    for prefix,source in [('star',star),('nearby',SkyCoord(133.93884276575,-44.31091299441,unit='deg'))]:
        peaks.update(check_star(prefix,source,a,x,w))
    return dict(layer=key,contrast=full,positive=sum(s>0 for s in segments),
                **{'segment_'+str(i+1):s for i,s in enumerate(segments)},
                controls=len(ctl),dropped=len(grid)-len(ctl),equal_or_above=sum(ctl>=full),
                median=np.median(ctl),mad=np.median(abs(ctl-np.median(ctl))),**peaks)

def check_star(prefix,source,a,x,w):
    # Reference star. Find the brightest pixel within 3 arcsec, then
    # subtract a 5-8 arcsec median annulus. No proper motion correction.
    xc,yc = w.world_to_pixel(source)
    yy,xx = np.indices(a.shape)
    d = np.hypot(xx-xc,yy-yc)*(x[1]-x[0])
    ij = np.unravel_index(np.argmax(np.where(d<3,a,-np.inf)),a.shape)
    peak = a[ij]-np.median(a[(d>5)&(d<8)])
    return {prefix+'_peak':peak, prefix+'_offset_arcsec':d[ij]}

def render(key,a,x,y,w):
    # Display only. Centered 52 arcsec field cropped after smoothing.
    z = gaussian_filter(a,1.25)
    tt = ((np.arange(512)+.5)/512-.5)*52
    row,col = np.meshgrid((-tt-y[0])/(y[1]-y[0]),(tt-x[0])/(x[1]-x[0]),indexing='ij')
    p = map_coordinates(z,[row,col],order=1)
    p -= np.median(p)
    p = np.arcsinh(p/(1.4826*np.median(abs(p))))
    p = np.clip((p+.75)/5.2,0,1)
    Image.fromarray(np.uint8(255*p)).convert('RGB').save(key+'.webp',quality=88,method=6)

rows = []
images = {}
for name in urls:
    args = get(name)
    rows.append(measure(name,*args))
    if name.startswith('decaps'):
        images[name] = args[0]
    if name in ('decaps2','decaps2-resid','v'):
        render(name,*args)
    print(name, *[rows[-1][i] for i in ['contrast','positive','controls','dropped',
                                      'equal_or_above','mad','star_peak','star_offset_arcsec']])
err = images['decaps2'] - images['decaps2-model'] - images['decaps2-resid']
print('Median absolute pixel mismatch',np.median(abs(err)))
assert np.allclose(images['decaps2']-images['decaps2-model'],images['decaps2-resid'],atol=2e-5)
for key in ['contrast','star_peak','nearby_peak']:
    print(key,'residual/original',rows[2][key]/rows[0][key])
with open('measurements.csv','w',newline='') as f:
    out = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
