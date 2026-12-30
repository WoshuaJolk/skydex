"""Optional full TESS check. Run fetch_tess.py --fetch or --cache DIR with original TESScut ZIPs."""
from pathlib import Path
import csv,sys,zipfile,io
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
root=Path(__file__).resolve().parent
meta=next(csv.DictReader((root/'target.csv').open()))
sid=meta['source_id']
ra,dec=map(float,[meta['ra_deg'],meta['dec_deg']])
f,alt=map(float,[meta['tdb_frequency'],meta['test_frequency']])
def extract(sec,cache,download):
    file=cache/(sid+'_'+str(sec)+'.zip')
    if not file.exists() and download:
        import requests
        url='https://mast.stsci.edu/tesscut/api/v0.1/astrocut'
        r=requests.get(url,params=dict(ra=round(ra,7),dec=round(dec,7),x=5,y=5,units='px',sector=sec),timeout=120)
        r.raise_for_status()
        if not zipfile.is_zipfile(io.BytesIO(r.content)):
            raise ValueError('Expected TESScut ZIP')
        file.write_bytes(r.content)
    with zipfile.ZipFile(file) as z:
        buf=io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith('.fits'))))
    with fits.open(buf) as fitsfile:
        a=fitsfile[1].data
        x,y=WCS(fitsfile[2].header).all_world2pix([[ra,dec]],0)[0]
        keep=(a['QUALITY']==0)&np.isfinite(a['TIME'])&np.isfinite(a['FLUX']).all(axis=(1,2))
        t=a['TIME'][keep].astype(float)
        dat=a['FLUX'][keep].astype(float)
    iy,ix=np.indices((5,5))
    d=np.hypot(iy-y,ix-x)
    bg=np.median(dat[:,d>2.1],axis=1)
    width=2*int(.125/np.median(np.diff(t)))+1
    for name,m in [('pixel',d==d.min()),('circle',d<=1.35)]:
        a=dat[:,m].sum(axis=1)-m.sum()*bg
        v=a-median_filter(a,size=width,mode='nearest')
        good=abs(v)<=7*1.4826*np.median(abs(v))
        u,vv=t[good],v[good]
        yield name,u,vv-vv.mean()
def peak(t,y,e):
    t=t-t.min()
    ls=LombScargle(t,y,e)
    g,p=ls.autopower(minimum_frequency=.002,maximum_frequency=30,samples_per_peak=8,method='fast')
    i=np.where((p[1:-1]>p[2:])&(p[1:-1]>p[:-2]))[0]+1
    def local(k):
        res=minimize_scalar(lambda x:-ls.power(x,method='cython'),bounds=(g[k-1],g[k+1]),method='bounded',options={'xatol':1e-10})
        return -res.fun,res.x
    power,freq=max(local(k) for k in i[np.argsort(-p[i])[:12]])
    return 1440/freq,power
def summ(t,v,freq):
    a=2*np.pi*freq*t
    X=np.c_[np.cos(a),np.sin(a)]
    X-=X.mean(axis=0)
    xx=X.T@X/np.var(v)
    xy=X.T@v/np.var(v)
    return [xx[0,0],xx[0,1],xx[1,1],xy[0],xy[1]]
def main():
    fetch='--fetch' in sys.argv
    cache=Path(sys.argv[sys.argv.index('--cache')+1]) if '--cache' in sys.argv else Path('tess_cache')
    if fetch:cache.mkdir(exist_ok=True)
    rows=[]; groups={'pixel':[],'circle':[]}
    for sec in map(int,meta['sectors'].split()):
        for name,t,v in extract(sec,cache,fetch):
            e=np.full(len(v),np.std(v))
            groups[name].append((t,v,e))
            p,po=peak(t,v,e)
            rows.append([sec,name,len(t),p,po,*summ(t,v,f),*summ(t,v,alt)])
    with open('recomputed_'+sid+'.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['sector','aperture','n','peak_min','peak_power']+[a+b for a in ('f_','alt_') for b in ['cc','cs','ss','cy','sy']])
        w.writerows(rows)
    for name,parts in groups.items():
        t,v,e=map(np.concatenate,zip(*parts))
        print(name,len(t),'pooled blind period and power',peak(t,v,e))
if __name__=='__main__':main()

