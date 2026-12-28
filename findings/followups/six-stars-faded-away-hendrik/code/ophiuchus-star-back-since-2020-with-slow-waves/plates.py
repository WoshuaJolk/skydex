"""Sky survey plates (DSS): is the star at normal light? Light in a small box against neighbours with Pan-STARRS magnitudes"""
import numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter
p=pd.read_csv('ps1f.csv');cd=np.cos(np.radians(9.663))
for f,b in(('poss1_red','r'),('poss1_blue','g'),('poss2ukstu_blue','g'),('poss2ukstu_red','r'),('poss2ukstu_ir','i')):
    try:h=fits.open(f'dss_{f}.fits')[0]
    except Exception:print(f,'no plate');continue
    h=h;d=gaussian_filter(h.data.astype(float),1);w=WCS(h.header);q=p.dropna(subset=[b]).copy();sep=np.hypot((q.ra.values[:,None]-q.ra.values)*cd,q.dec.values[:,None]-q.dec.values)*3600;m=q[b].values;iso=np.array([all(m[j]>m[i]+1.2 for j in np.where((sep[i]<7)&(sep[i]>0))[0]) for i in range(len(q))]);q=q[iso&(m<21.6)&(m>14.5)]
    a,c=w.all_world2pix(q.ra,q.dec,0);k=(a>12)&(c>12)&(a<d.shape[1]-13)&(c<d.shape[0]-13);q,a,c=q[k],a[k],c[k]
    def meas(x,y):
        X,Y=int(round(float(x))),int(round(float(y)));s=d[Y-12:Y+13,X-12:X+13];return d[Y-1:Y+2,X-1:X+2].max()-np.percentile(s,35)
    # shift of the plate
    v=np.array([meas(x,y) for x,y in zip(a,c)]);tx,ty=w.all_world2pix(263.00261,-9.66288,0);t=meas(tx,ty);rng=np.random.default_rng(1);sky=np.array([meas(x,y) for x,y in rng.uniform(14,min(d.shape)-14,(2000,2))])
    M=q[b].values;t0={'g':19.96,'r':19.23,'i':18.78}[b]
    print(f,h.header['DATE-OBS'][:10],'star signal %.0f;'%t,'random places: %.0f%% are lower'%(100*np.mean(sky<t)),'| neighbours by magnitude:',{'%.1f-%.1f'%(l,l+.6):(int(((M>=l)&(M<l+.6)).sum()),*np.percentile(v[(M>=l)&(M<l+.6)],[16,50,84]).round(0).tolist()) for l in np.arange(t0-1.5,t0+2.8,.6) if ((M>=l)&(M<l+.6)).sum()>3})
