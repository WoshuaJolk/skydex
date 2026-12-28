"""Measure J1606+5320 on LoTSS DR3 images. See README.md for methods and versions."""
import argparse
import csv
from pathlib import Path
import time
from urllib.request import Request,urlopen

import numpy as np
from astropy.io import fits
from astropy.coordinates import SkyCoord
from astropy.wcs import WCS

BASE = Path(__file__).resolve().parent
RA, DEC, R = 241.5881, 53.3340, 13
FIELDS = [
    {
        "name": "P240+53",
        "date": "2016-04-07",
        "start": 924085620,
        "end": 936230759,
        "url": "https://lofar-surveys.org/public/DR3/fields/P240+53/image_full_ampphase_di_m.NS.int.restored.fits"
    },
    {
        "name": "P241+55",
        "date": "2016-03-11",
        "start": 444392280,
        "end": 456537419,
        "url": "https://lofar-surveys.org/public/DR3/fields/P241+55/image_full_ampphase_di_m.NS.int.restored.fits"
    },
    {
        "name": "P244+53",
        "date": "2016-05-18",
        "start": 925834860,
        "end": 937979999,
        "url": "https://lofar-surveys.org/public/DR3/fields/P244+53/image_full_ampphase_di_m.NS.int.restored.fits"
    }
]

def sample():
    with (BASE/'comparison.csv').open() as f:
        return list(csv.DictReader(f))

def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    def retrieve(name,url,bounds=None):
        dest=root/name
        if dest.exists():
            return
        headers={} if bounds is None else {'Range':'bytes=%d-%d'%bounds}
        with urlopen(Request(url,headers=headers),timeout=100) as response:
            if bounds:
                if response.status!=206 or not response.headers.get('Content-Range','').startswith('bytes %d-%d/'%bounds):
                    raise ValueError('Range not served for '+name)
                count=bounds[1]-bounds[0]+1
                data=response.read(count+1)
                if len(data)!=count:raise ValueError('Short response')
            else:
                data=response.read(2500000)
                if not data.startswith(b'SIMPLE') or len(data)==2500000:
                    raise ValueError('Check cutout service response')
        dest.write_bytes(data)
        time.sleep(1)
    src='https://lofar-surveys.org/dr3-'
    for name,res in [('h1',''),('l1','low-')]:
        retrieve(name+'.fits',src+res+'cutout.fits?pos=241.5881%20%2B53.3340&size=15')
    for item in FIELDS:
        retrieve(item['name']+'.hdr',item['url'],(0,57599))
        retrieve(item['name']+'.bin',item['url'],(item['start'],item['end']))
    for rec in sample():
        retrieve('c'+rec['rank']+'.fits',src+'cutout.fits?pos='+rec['ra_deg']+'%20%2B'+rec['dec_deg']+'&size=6')

def measure(z,x,y,p,r,off=(0,0),rotation=0):
    # Round pixel extraction only. Retain fractional origin from the FITS WCS.
    x,y=x+off[0]/p,y+off[1]/p
    a=int(np.ceil(2*r/p))+1
    i,j=int(y)-a,int(x)-a
    t=z[i:i+2*a+2,j:j+2*a+2]
    v,u=np.indices(t.shape)
    X,Y=(u+j-x)*p,(v+i-y)*p
    d=np.hypot(X,Y)
    center=np.median(t[d<.45*r])
    outer=np.median(t[(d>1.5*r)&(d<2*r)])
    sector=((np.arctan2(-X,Y)+rotation)%(2*np.pi)*6/np.pi).astype(int)
    mask=(d>=.8*r)&(d<=1.2*r)
    rim=np.array([np.median(t[mask&(sector==k)]) for k in range(12)])
    level=max(center,outer)
    return np.r_[center,outer,np.median(rim),np.median(rim)-level,sum(rim>level),np.sort(rim)[3]-level,rim]

def planes(i,ra,dec,root):
    src=SkyCoord(ra,dec,unit='deg')
    image,h=fits.getdata(root/f'h{i}.fits',header=True)
    x,y=map(float,WCS(h).celestial.world_to_pixel(src))
    yield 'mosaic',image,x,y,h['CDELT2']*3600
    for item in FIELDS:
        if i!=1:continue
        k=item['name']
        h=fits.Header.fromfile(root/(k+'.hdr'))
        x,y=map(float,WCS(h).celestial.world_to_pixel(src))
        lo,rem=divmod(item['start']-len(h.tostring()),4*h['NAXIS1'])
        assert rem==0 and h['DATE-OBS'][:10]==item['date']
        image=np.fromfile(root/(k+'.bin'),'>f4').reshape(-1,h['NAXIS1'])
        x0=round(x)-76
        yield item['date'],image[:,x0:x0+153],x-x0,y-lo,h['CDELT2']*3600

def standard(image,x,y,p,r):
    v,u=np.indices(image.shape)
    a=image[np.hypot(u-x,v-y)*p>max(65,2.5*r)].astype(float)
    med=np.nanmedian(a)
    noise=1.4826*np.nanmedian(abs(a-med))
    return (image.astype(float)-med)/noise,noise

def trial(path,a,d,R):
    t,h=fits.getdata(path,header=True)
    x,y=map(float,WCS(h).celestial.world_to_pixel(SkyCoord(a,d,unit='deg')))
    p=h['CDELT2']*3600
    z,q=standard(t,x,y,p,R*.8)
    stats=[]
    for dx in range(-6,7,3):
        for dy in range(-6,7,3):
            if np.hypot(dx,dy)>6:continue
            for k in range(4,9):
                r=R*k/10
                v=measure(z,x,y,p,r,(dx,dy))
                stats.append((v[5],v[3],v[4],dx,dy,r))
    return max(stats)

def flux(root):
    im,h=fits.getdata(root/'l1.fits',header=True)
    x,y=WCS(h).celestial.world_to_pixel(SkyCoord(RA,DEC,unit='deg'))
    p=3600*h['CDELT2']
    v,u=np.indices(im.shape)
    d=np.hypot(u-x,v-y)*p
    image=im.astype(float)-np.nanmedian(im[d>80])
    factor=1000*p*p/(np.pi/(4*np.log(2))*h['BMAJ']*h['BMIN']*3600**2)
    for radius in (23,28,33):
        mask=d<radius
        total=image[mask].sum()*factor
        other=np.array([image[np.roll(mask,(i*18,j*18),axis=(0,1))].sum()*factor
                        for i in range(-4,5) for j in range(-4,5) if i or j])
        yield radius,total,1.4826*np.median(abs(other-np.median(other)))

def metrics(root):
    for date,image,x,y,p in planes(1,RA,DEC,root):
        z,q=standard(image,x,y,p,R)
        nominal=measure(z,x,y,p,R)
        yield date,q*1e6,nominal
        for offset in (0,1.5,3):
            shifts=[(0,0)] if offset==0 else [(offset,0),(-offset,0),(0,offset),(0,-offset)]
            values=[measure(z,x,y,p,r,s,b) for s in shifts for r in (11.7,13,14.3) for b in (0,np.pi/12)]
            yield date,offset,np.asarray(values)

def run(root):
    for date,k,a in metrics(root):
        if a.ndim==1:
            print(date,'local scale %.1f uJy/beam, center %.2f, outside %.2f, rim %.2f, %d/12 brighter'%(k,*a[:3],a[4]))
        else:
            print('  offset %.1f arcsec, %d/%d trials with 12 brighter, minimum %d sectors'%(k,sum(a[:,4]==12),len(a),a[:,4].min()))
    for r,s,q in flux(root):
        print('20 arcsec map, aperture radius %d, %.2f mJy, control scatter %.2f mJy'%(r,s,q))
    scores=[]
    for rec in sample():
        a,d,r=[float(rec[k]) for k in ('ra_deg','dec_deg','radius_arcsec')]
        best=trial(root/('c'+rec['rank']+'.fits'),a,d,r)
        scores.append(best[0])
        print('search rank',rec['rank'],'score %.2f'%best[0])
        if abs(float(rec['score_remeasured'])-best[0])>.01:print('Check for changed input data')
    print(sum(s>=scores[0] for s in scores[1:]),'of',len(scores)-1,'comparisons score as high as the target')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,default=Path('radio-cache'))
    parser.add_argument('--fetch',action='store_true',help='Download missing cutouts and pointing rows')
    args=parser.parse_args()
    if args.fetch:fetch(args.cache)
    run(args.cache)
