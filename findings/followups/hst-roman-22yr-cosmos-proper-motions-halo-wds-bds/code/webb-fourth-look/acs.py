"one question to IRSA's table service: Hubble's COSMOS list (Leauthaud et al. 2007): compact galaxies 20 to 24.5 mag without warning, and all star-like sources"
import subprocess,sys,os,csv,io
import numpy as np
from urllib.parse import urlencode
f='data/acs.csv'
if not os.path.exists(f):
    q="SELECT ra,dec,mag_auto,flux_radius,mu_class,flags FROM acs_iphot_sep07 WHERE dec>1.6 AND dec<2.95 AND ra>149.35 AND ra<150.85 AND ((mu_class=1 AND flags=0 AND mag_auto>20 AND mag_auto<24.5 AND flux_radius<14) OR mu_class=2)"
    r=subprocess.run(['curl','-sSL','-m','900','-w','\n%{http_code}','https://irsa.ipac.caltech.edu/TAP/sync?'+urlencode(dict(QUERY=q,FORMAT='csv'))],capture_output=True); b,c=r.stdout.rsplit(b'\n',1); print(c.decode(),len(b),b[:200],r.stderr[:200])
    if c!=b'200' or not b.startswith(b'ra'): sys.exit(1)
    open(f,'wb').write(b)
A=np.array([[float(v) if v else np.nan for v in l.split(',')] for l in open(f).read().strip().split('\n')[1:]]); g=A[A[:,4]==1]; s=A[A[:,4]==2]; m=np.median(g[:,3]); print(len(A),'galaxies',len(g),'median radius',m,'stars',len(s)); np.savez('data/acs.npz',gal=g[g[:,3]<m],star=s)
