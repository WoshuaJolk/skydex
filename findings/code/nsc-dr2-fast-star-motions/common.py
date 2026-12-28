"""Geometry and eligibility shared by every step. Nothing here reads an NSC object identifier."""
import numpy as np,math,csv,io,functools
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
C='cache/'; T0=57388.5; YR=365.25   # Gaia DR3 epoch 2016.0
RTRACK=0.5; MAGTOL=0.7; NMIN=6; NNIGHT=3; SPANMIN=365.; SPMMAX=10.; SYS=0.015; BRIGHT=15.0
BINS=[(0,.02),(.02,.05),(.05,.1),(.1,.2),(.2,.3),(.3,.4),(.4,.5),(.5,.6),(.6,.8),(.8,1.2),(1.2,2),(2,99)]
@functools.lru_cache(1)
def _earth():
    m=np.arange(56100,58900,2.); p=get_body_barycentric('earth',Time(m,format='mjd',scale='tdb')).xyz.to_value('au'); return m,p
def path(s,mjd):
    """offsets in arcsec (east, north) from the Gaia 2016.0 position at each date, with proper motion and parallax"""
    mjd=np.asarray(mjd,float); a,d=math.radians(s['ra']),math.radians(s['dec']); m,p=_earth(); X,Y,Z=[np.interp(mjd,m,q) for q in p]; t=(mjd-T0)/YR; w=(s['parallax'] or 0)/1000
    return s['pmra']/1000*t+w*(X*math.sin(a)-Y*math.cos(a)), s['pmdec']/1000*t+w*(X*math.cos(a)*math.sin(d)+Y*math.sin(a)*math.sin(d)-Z*math.cos(d))
def off(s,ra,dec):
    dx=(np.asarray(ra,float)-s['ra']+180)%360-180; return dx*math.cos(math.radians(s['dec']))*3600,(np.asarray(dec,float)-s['dec'])*3600
def ontrack(s,M,r=RTRACK,shift=(0,0)):
    """indices of measurements on the star's path: within r, one per exposure (nearest), magnitude within MAGTOL of the median in its band"""
    if not len(M['mjd']): return np.array([],int)
    x,y=off(s,M['ra'],M['dec']); px,py=path(s,M['mjd']); d=np.hypot(x-px-shift[0],y-py-shift[1]); I=np.where(d<r)[0]; I=I[np.argsort(d[I],kind='stable')]
    seen=set(); I=np.array([i for i in I if not(M['exposure'][i] in seen or seen.add(M['exposure'][i]))],int)
    keep=[i for i in I if abs(M['mag_auto'][i]-np.median([M['mag_auto'][j] for j in I if M['filter'][j]==M['filter'][i]]))<=MAGTOL]
    return np.array(sorted(keep,key=lambda i:M['mjd'][i]),int)
def sigma_pm(mjd,err):
    w=1/(np.asarray(err)**2+SYS**2); t=np.asarray(mjd)/YR; tb=(w*t).sum()/w.sum(); q=(w*(t-tb)**2).sum(); return 1000/math.sqrt(q) if q>0 else 1e9
def eligible(s,M,depth,r=RTRACK):
    """(ok, reason, number of detections, span in days). depth: exposure -> depth95"""
    I=ontrack(s,M,r); n=len(I)
    if n<NMIN: return False,'under 6 detections',n,0
    t=M['mjd'][I]; sp=float(np.ptp(t))
    if len(set(np.floor(t-.2)))<NNIGHT: return False,'under 3 nights',n,sp
    if sp<SPANMIN: return False,'under 1 year',n,sp
    if max(sigma_pm(t,M['raerr'][I]),sigma_pm(t,M['decerr'][I]))>SPMMAX: return False,'motion error over 10 mas/yr',n,sp
    dm=[depth[M['exposure'][i]]-M['mag_auto'][i] for i in I if M['exposure'][i] in depth]
    if np.median(M['mag_auto'][I])<BRIGHT: return False,'too bright',n,sp
    if not dm or np.median(dm)<.5: return False,'too faint for its exposures',n,sp
    return True,'ok',n,sp
def meas(rows):
    g=lambda k:np.array([float(r[k] or 'nan') for r in rows]); f=dict(exposure=np.array([r['exposure'] for r in rows]),filter=np.array([r['filter'] for r in rows]))
    return dict(f,**{k:g(k) for k in('mjd','ra','dec','raerr','decerr','mag_auto')})
def blended(s,N,mjd):
    """a Gaia neighbour less than 3 mag fainter comes within 1.5 arcsec of the star at any date in mjd"""
    px,py=path(s,mjd)
    for n in N:
        if n['source_id']==s['source_id'] or not n['phot_g_mean_mag'] or float(n['phot_g_mean_mag'])>s['phot_g_mean_mag']+3: continue
        x,y=off(s,n['ra'],n['dec']); t=(np.asarray(mjd)-T0)/YR
        if np.hypot(x+float(n['pmra'] or 0)/1000*t-px,y+float(n['pmdec'] or 0)/1000*t-py).min()<1.5: return True
    return False
def spbin(pm): return next(i for i,(a,b) in enumerate(BINS) if a<=pm/1000<b)
