"""Plate photometry of WR 106 against neighbours, with the same measurement of every neighbour as a control.
usage: measure.py OUTDIR plate_list.txt (needs numpy, scipy, astropy, requests; downloads public plate cutouts)"""
import sys,os,io,gzip,base64,csv,time,warnings,requests,numpy as np;warnings.simplefilter('ignore')
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
U='https://api.starglass.cfa.harvard.edu/public/dasch/dr7/';RA,DE,AP,M0=271.18192,-21.15853,12.,13.0;OUT=sys.argv[1]
def post(e,**k):
    for t in range(5):
        try:
            r=requests.post(U+e,json=k,timeout=90)
            if r.ok:return r.json()
        except Exception:pass
        time.sleep(3*(t+1))
P=[l.split() for l in open(sys.argv[2]) if l.strip()]
R=list(csv.DictReader(post('querycat',refcat='apass',ra_deg=RA,dec_deg=DE,radius_arcsec=560)));R=[r for r in R if r['stdmag'] and r['num_matches']]
A=np.array([[float(r['ra_deg']),float(r['dec_deg']),float(r['stdmag'])] for r in R]);c=np.cos(np.radians(DE));x,y=(A[:,0]-RA)*c*3600,(A[:,1]-DE)*3600;r0=np.hypot(x,y)
me=np.argmin(np.where(r0<6,A[:,2],99));iso=np.array([not np.any((np.hypot(x-x[i],y-y[i])<2.2*AP)&(np.arange(len(x))!=i)&(A[:,2]<A[i,2]+2)) for i in range(len(x))])
C=np.where((abs(A[:,2]-M0)<1.8)&iso&(abs(x)<520)&(abs(y)<520)&(r0>10))[0]
os.makedirs('/tmp/cut',exist_ok=True)
def get(p):
    f=f'/tmp/cut/{p}_{RA:.4f}_{DE:.4f}.fits'
    if not os.path.exists(f):
        b=post('cutout',plate_id=p,solution_number=0,center_ra_deg=RA,center_dec_deg=DE)
        if not b:return None
        open(f,'wb').write(gzip.decompress(base64.b64decode(b)))
    return fits.open(f)[0]
with ThreadPoolExecutor(3) as E:H=list(E.map(get,[p[0] for p in P]))
g=np.arange(-3*AP,3*AP+.1,1.5);X,Y=np.meshgrid(g,g);rr=np.hypot(X,Y);rows=[];K=[]
def fit(F,m):
    k=np.ones(len(m),bool);u=np.log10(F)
    for _ in range(6):q=np.polyfit(u[k],m[k],2);e=m-np.polyval(q,u);k=abs(e)<2.5*max(1.48*np.median(abs(e[k])),.08)
    return q,np.std(e[k]),k.sum(),e
for (p,jd),h in zip(P,H):
    if h is None:print(p,'no image');continue
    w=WCS(h.header);D=np.nan_to_num(h.data.astype(float));v=D[D!=0];b=np.median(v)
    if np.percentile(v,99.7)-b<b-np.percentile(v,.3):D=-D
    def fl(i):
        a,b=w.all_world2pix(A[i,0]+X/3600/c,A[i,1]+Y/3600,0);v=map_coordinates(D,[b,a],order=1,cval=np.nan);return np.sum(v[rr<AP]-np.median(v[(rr>1.8*AP)&(rr<3*AP)])) if np.isfinite(v).all() else np.nan
    F=np.array([fl(i) for i in C]);k=np.isfinite(F)&(F>0);f=fl(me)
    if k.sum()<20 or not f>0:print(p,'unusable',k.sum());continue
    q,s,n,e=fit(F[k],A[C[k],2]);mag=np.polyval(q,np.log10(f));rows.append([p,jd,'%.4f'%(2000+(float(jd)-2451545)/365.25),'%.2f'%mag,'%.2f'%s,n])
    z=np.full(len(C),np.nan);z[k]=-e;K.append(z)          # neighbour: plate magnitude minus catalogue magnitude
os.makedirs(OUT,exist_ok=True);wr=csv.writer(open(f'{OUT}/plates.csv','w'));wr.writerow('plate jd year mag_blue scatter_mag comparison_stars'.split());wr.writerows(rows)
wr=csv.writer(open(f'{OUT}/neighbours.csv','w'));wr.writerow(['ref','ra_deg','dec_deg','mag_catalogue']+[r[0] for r in rows]);K=np.array(K).T
for i,z in zip(C,K):wr.writerow([R[i]['ref_text'],A[i,0],A[i,1],A[i,2]]+['' if np.isnan(v) else '%.2f'%v for v in z])
for r in rows:print(*r)
