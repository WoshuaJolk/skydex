"""How images.csv was made (that table keeps ten of the columns): brightness of J0155+7644 in single ZTF pictures (science cut-outs from IRSA, 90 or 150 arcsec wide).
Light inside 2 pixels (2 arcsec) at the star's fixed place, minus sky, divided by the same for one steady star 21 arcsec away. usage: photometry.py FOLDER [FOLDER ...]"""
import sys,glob,os,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation; import astropy.units as u; from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'
RA,DE=28.8541295,76.7376984; COMP=(28.8752848,76.7343205); CHECK=(28.7970707,76.7440670); R=2.0; COS=np.cos(np.radians(DE))
loc=EarthLocation.from_geodetic(-116.8650,33.3563,1712); star=SkyCoord(RA*u.deg,DE*u.deg)
def ap(im,x,y,r=R):
    Y,X=np.mgrid[:im.shape[0],:im.shape[1]]; d=np.hypot(X-x,Y-y); w=np.clip(r+.5-d,0,1); a=(d>7)&(d<14)&np.isfinite(im); v=im[a]
    if a.sum()<250 or not np.isfinite(im[w>0]).all(): return np.nan,np.nan
    for _ in range(5): m=np.median(v); s=1.4826*np.median(abs(v-m)); v=v[abs(v-m)<3*s]
    return ((im-v.mean())*w).sum(),s*np.sqrt((w**2).sum()+w.sum()**2/len(v))
rows={}
for d in sys.argv[1:]:
    for p in sorted(glob.glob(d+'/*.fits')):
        b=os.path.basename(p)
        if 'ref_' in b: continue
        try: h=fits.open(p); H=h[0].header; im=h[0].data.astype(float)
        except Exception as e: print(b,e); continue
        W=WCS(H); f=lambda q:[float(v) for v in W.all_world2pix(q[0],q[1],0)]
        c,ec=ap(im,*f(COMP)); k,ek=ap(im,*f(CHECK)); t,et=ap(im,*f((RA,DE)))
        if not c>15*ec or not np.isfinite(t): continue
        T=Time(H['OBSJD']+H['EXPTIME']/2/86400,format='jd',scale='utc',location=loc); bjd=(T.tdb+T.light_travel_time(star,ephemeris='builtin')).jd
        bl=[ap(im,*f((RA+a*np.cos(z)/3600/COS,DE+a*np.sin(z)/3600)))[0]/c for a in(9,) for z in np.arange(8)*np.pi/4]
        rows[(H['FILTER'],round(H['OBSJD'],5))]=(bjd,{'ZTF_g':'g','ZTF_r':'r','ZTF_i':'i'}[H['FILTER']],int(H['FIELDID']),t/c,et/c,k/c,ek/c,np.nanmedian(bl),H.get('SEEING',np.nan),H.get('MAGLIM',np.nan),H.get('INFOBITS',0),b)
out=sorted(rows.values()); print(len(out),'pictures'); f=open('images_new.csv','w'); f.write('bjd_tdb,band,field,ratio,err,check_ratio,check_err,blank_ratio,seeing_px,limit_mag,infobits,file\n')
for r in out: f.write('%.6f,%s,%d,%.5f,%.5f,%.5f,%.5f,%.5f,%.2f,%.2f,%d,%s\n'%r)
