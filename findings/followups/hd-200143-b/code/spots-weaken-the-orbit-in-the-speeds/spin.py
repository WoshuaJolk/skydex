# spin of the star: TESS light, and the speeds of 2004
import glob,json,re
import numpy as np
from astropy.io import fits
from astropy.timeseries import LombScargle
fr=1/np.linspace(3,16,1500)
def best(t,y,e=None,n=1): p=LombScargle(t,y,e,nterms=n).power(fr); return 1/fr[p.argmax()],p.max()
T=[]
for f in sorted(glob.glob('lc/*tess-spoc*'))+sorted(glob.glob('lc/*qlp*s0095*')):
    d=fits.open(f)[1].data; s=int(re.search(r's(\d{4})[-_]',f)[1]); t=d['TIME'].astype(float); q=d['QUALITY']==0
    for col in [c for c in('SAP_FLUX','PDCSAP_FLUX') if c in d.names]:
        y=d[col].astype(float); k=q&np.isfinite(t)&np.isfinite(y); a,b=t[k],y[k]/np.median(y[k]); g=np.floor((a-a[0])/.1); u=np.unique(g); a=np.array([a[g==i].mean() for i in u]); b=np.array([np.median(b[g==i]) for i in u]); b/=np.polyval(np.polyfit(a-a.mean(),b,1),a-a.mean())
        P,pw=best(a,b); print('sector %d %s: period %.2f d, power %.2f, light range %.2f%%'%(s,col,P,pw,100*(np.percentile(b,97.5)-np.percentile(b,2.5))))
R=json.load(open('rvs.json')); t=np.array([r['mjd'] for r in R]); v=np.array([r['rv'] for r in R]); e=np.hypot([r['err'] for r in R],3)
for nm,k in(('May-Aug 2004',(t<53230)),('September 2004',(t>53260)&(t<53280)),('all 2004-05',t<53600)): P,pw=best(t[k],v[k],e[k]); print('speeds %s: %d points, period %.2f d, power %.2f, scatter %.1f m/s'%(nm,k.sum(),P,pw,v[k].std(ddof=1)))
