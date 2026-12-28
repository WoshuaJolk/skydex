"""Own light curves of V344 Cen from the raw TESS images, all seven sectors. No use of the light curves in the entry."""
import zipfile,io,sys,numpy as np,pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from multiprocessing import Pool
F=15000*10**(-.4*(11.85-10))   # expected electrons per second from Gaia RP
def one(s):
    z=zipfile.ZipFile(f'tc/{s}.zip');h=fits.open(io.BytesIO(z.read([n for n in z.namelist() if n.endswith('fits')][0])));d=h[1].data;q=(d['QUALITY']==0);t=d['TIME'][q].astype(float)+2457000;x=d['FLUX'][q].astype(float)
    ok=np.isfinite(t)&np.isfinite(x.sum((1,2)));t,x=t[ok],x[ok];w=WCS(h[2].header);px,py=w.all_world2pix(170.8456,-60.86065,0);px,py=float(px),float(py);yy,xx=np.mgrid[:13,:13];r=np.hypot(xx-px,yy-py)
    med=np.median(x,0);edge=(r>4)&(med<np.percentile(med[r>4],35));bg=np.median(x[:,edge]-med[edge],1);x=x-bg[:,None,None]
    b=np.floor((t-t[0])*48);u=np.unique(b);T=np.array([t[b==k].mean() for k in u]);G=np.array([bg[b==k].mean() for k in u]);o={}
    for a in(1.5,2.1,2.9):o[a]=np.array([x[b==k][:,r<a].sum(1).mean() for k in u])
    v=pd.DataFrame(dict(sector=s,bjd=T,bg=G,f15=o[1.5],f21=o[2.1],f29=o[2.9]));return v,(s,px,py,len(T),float(np.median(o[2.1])),F)
if __name__=='__main__':
    with Pool(4) as p:R=p.map(one,(10,11,37,38,64,99,100))
    for r in R:print(r[1])
    pd.concat([r[0] for r in R]).round(5).to_csv('tess_own.csv',index=False)
