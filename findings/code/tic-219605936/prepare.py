"""Builds the small tables of this folder from the public raw data (needs astropy, scipy, numpy). Usage: prepare.py <folder with the raw files>
  snad.json                 ZTF light curves of the star from the SNAD mirror (db.ztf.snad.space, all object ids within 2 arcsec); its times are heliocentric already
  epoch.csv                 Gaia DR4 epoch photometry of source 1816934070031522688
  *s0081*a_fast-lc.fits, *s0082*a_fast-lc.fits, *s_lc.fits, hlsp_tars_*_lc.fits     TESS light curves of TIC 219605936 from MAST
Every time written out is a barycentric Julian date (TDB) minus 2457000, the zero point used by TESS."""
import sys,glob,json,csv,os,numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
from scipy.ndimage import median_filter,uniform_filter1d
R=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); P=SkyCoord(306.13104*u.deg,20.47729*u.deg); PAL=EarthLocation.from_geodetic(-116.8597*u.deg,33.3563*u.deg,1712*u.m)
def out(name,head,rows): open(f'{H}/{name}','w').write(head+'\n'+'\n'.join(rows)+'\n'); print(name,len(rows))
# ZTF: heliocentric UTC -> barycentric TDB
r=[]
for k,v in json.load(open(f'{R}/snad.json')).items():
    t=np.array([p['mjd'] for p in v['lc']]); q=Time(t,format='mjd',scale='utc',location=PAL); o=Time(t-q.light_travel_time(P,'heliocentric').to_value('day'),format='mjd',scale='utc',location=PAL); b=(o.tdb+o.light_travel_time(P,'barycentric')).jd-2457000
    r+=[(b[i],f"{v['meta']['filter'][1]},{k},{b[i]:.6f},{p['mag']:.4f},{p['magerr']:.4f}") for i,p in enumerate(v['lc'])]
out('ztf.csv','band,ztf_object,bjd_tdb_minus_2457000,mag,mag_error',[x[1] for x in sorted(r)])
# Gaia: TCB days since 2010 -> TDB
r=[]
for e in csv.DictReader(open(f'{R}/epoch.csv')):
    if e['g_obs_time'] and e['g_flux']: j=2455197.5+float(e['g_obs_time']); j-=1.550519768e-8*(j-2443144.5003725); r.append(f"{j-2457000:.6f},{float(e['g_flux']):.2f},{float(e['g_flux_error']):.2f}")
out('gaia_g.csv','bjd_tdb_minus_2457000,g_flux,g_flux_error',r)
# TESS 20 s: good frames only (QUALITY 0), 72-minute running mean divided out, other stars' light in the aperture taken out (CROWDSAP).
# One row per minute: time of the middle frame, then the three frames (20 s apart, blank if missing)
for s in (81,82):
    h=fits.open(glob.glob(f'{R}/*s{s:04d}*a_fast-lc.fits')[0])[1]; d=h.data; g=np.isfinite(d['TIME'])&np.isfinite(d['SAP_FLUX'])&(d['QUALITY']==0); t=d['TIME'][g].astype(float); y=d['SAP_FLUX'][g].astype(float); c=d['CADENCENO'][g].astype(int); f=np.full(len(t),np.nan)
    for q in np.split(np.arange(len(t)),np.where(np.diff(t)>.02)[0]+1):
        if len(q)<300: continue
        m=uniform_filter1d(uniform_filter1d(median_filter(y[q],9,mode='nearest'),217,mode='nearest'),217,mode='nearest'); f[q]=(y[q]/m-1)/h.header['CROWDSAP']
    g=np.isfinite(f); g[g]=abs(f[g])<5*1.4826*np.median(abs(f[g])); t,f,c=t[g],f[g],c[g]; r={}
    for a,b,k in zip(t,f,c): z=r.setdefault(k//3,[0,'','','']); z[0]=a-(k%3-1)*20/86400; z[1+k%3]=f'{1e3*b:.0f}'
    r=[f'{z[0]:.5f},'+','.join(z[1:]) for _,z in sorted(r.items())]; m=len(r)//2; print(s,len(t),'frames')
    for p,x in ((1,r[:m]),(2,r[m:])): out(f'tess_fast_{s}_{p}.csv','bjd_tdb_minus_2457000,flux_a_1e-3,flux_b_1e-3,flux_c_1e-3',x)
# TESS slow: 20-minute means, variations slower than a day taken out with cosines
def slow(t,y):
    k=np.floor(t*72).astype(int); _,i=np.unique(k,return_inverse=True); n=np.bincount(i); g=n>=max(1,.4*np.median(n)); t=(np.bincount(i,t)/n)[g]; y=(np.bincount(i,y)/n)[g]; T,X=[],[]
    for q in np.split(np.arange(len(t)),np.where(np.diff(t)>.3)[0]+1):
        if np.ptp(t[q])<2: continue
        a=t[q]; L=np.ptp(a); B=np.cos(np.pi*np.outer(a-a[0],np.arange(int(2*L)+1))/L); m=np.ones(len(q),bool)
        for _ in range(5): z=y[q]-B@np.linalg.lstsq(B[m],y[q][m],rcond=None)[0]; m=abs(z)<4*1.4826*np.median(abs(z[m]-np.median(z[m])))
        T.append(a[m]); X.append(z[m]/np.median(y[q]))
    return np.concatenate(T),np.concatenate(X)
r=[]
for f in sorted(glob.glob(f'{R}/*lc.fits')):
    if 'fast' in f: continue
    h=fits.open(f); d=h[1].data; s=h[0].header['SECTOR']; c='FLUX' if 'tars' in f else 'SAP_FLUX'; g=np.isfinite(d[c])&np.isfinite(d['TIME'])
    if c!='FLUX': g&=(d['QUALITY']&~np.int64(4096))==0
    t,x=slow(d['TIME'][g].astype(float),d[c][g].astype(float)); x=x/(1 if c=='FLUX' else h[1].header['CROWDSAP']); r+=[(s,a,f'{s},{a:.4f},{1e3*b:.2f}') for a,b in zip(t,x)]
out('tess_slow.csv','sector,bjd_tdb_minus_2457000,flux_1e-3',[q[2] for q in sorted(r)])
