# own speeds from the public FEROS spectra: star against a shared template, air lines (oxygen, water) for the drift of the instrument
import glob,json,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
from scipy.ndimage import gaussian_filter1d
from multiprocessing import Pool
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'
C=299792458.; dl=3e-6; loc=EarthLocation.from_geodetic(-70.7346,-29.2584,2335); sc=SkyCoord(56.038221*u.deg,-38.281770*u.deg,pm_ra_cosdec=208.6*u.mas/u.yr,pm_dec=289.5*u.mas/u.yr,obstime=Time(2016.,format='jyear'),distance=16.16*u.pc)
G1=np.arange(np.log(4150),np.log(6800),dl); G2=np.arange(np.log(6270),np.log(7710),dl)
def filt(v,n=1500): c=gaussian_filter1d(np.maximum(v,0),n)+1e-9; return v/c
def load(f):
    h=fits.open(f); H=h[0].header; w=h[1].data['WAVE'][0].astype(float); y=np.nan_to_num(h[1].data['FLUX'][0].astype(float)); t=Time(H['MJD-OBS']+H['EXPTIME']/172800,format='mjd'); bc=H['HIERARCH ESO DRS BARYCORR']*1000; b=sc.apply_space_motion(new_obstime=t).radial_velocity_correction(obstime=t,location=loc).to(u.m/u.s).value
    w0=w/(1+bc/C)      # back to the frame of the telescope
    s=np.interp(G1,np.log(w0*(1+b/C)),y); a=np.interp(G2,np.log(w0),y); return dict(f=f[3:],t=t.tdb.jd-2457000,snr=H['SNR'],bc=bc,berv=b,prog=H.get('HIERARCH ESO OBS PROG ID','')[:12],mode=H.get('HIERARCH ESO INS CALMIRR2 ID',''),tech=H.get('HIERARCH ESO DPR TYPE',H.get('OBSTECH','')),s=filt(s).astype(np.float32),a=filt(a).astype(np.float32),exp=H['EXPTIME'],air=H.get('HIERARCH ESO TEL AIRM START',0))
def piece(o,T,G,lo,hi):
    W=np.exp(G); i=np.arange(np.searchsorted(W,lo-1),np.searchsorted(W,hi+1)); t=T[i].astype(float); dt=np.gradient(t,dl); o=o[i].astype(float); v=0.; m=slice(80,-80)
    if (o<=.02).mean()>.05 and hi<6850: return np.nan,np.nan
    for _ in range(6):
        x=G[i]-v/C; tt=np.interp(x,G[i],t); dd=np.interp(x,G[i],dt); q0=np.linspace(-1,1,len(i)); A=np.c_[tt,tt*q0,-dd/C][m]; q=np.linalg.lstsq(A,o[m],rcond=None)[0]; r=o[m]-A@q; ok=abs(r)<4*r.std(); q=np.linalg.lstsq(A[ok],o[m][ok],rcond=None)[0]; r=(o[m]-A@q)[ok]; v+=q[2]/q[0]
        if abs(q[2])<.05: break
    cv=np.linalg.inv(A[ok].T@A[ok])*r.var(); return v,np.sqrt(cv[2,2])*2/abs(q[0])
bad=lambda l:(5860<l<6010)or(6270<l<6340)or(6440<l<6610)or l>6800
P1=[(a,a+25) for a in np.arange(4200,6790,25.) if not bad(a+12)]
P2=[(6276,6300),(6868,6885),(6885,6905),(6905,6930),(7165,7200),(7200,7240),(7240,7280),(7280,7320),(7320,7350),(7595,7620),(7620,7650),(7650,7690)]
def job(a):
    k,key=a; G,P=(G1,P1) if key=='s' else (G2,P2); w=min(S[k]['snr'],120)**2; T=(TOT[key]-w*np.interp(G+V0[key][k]/C,G,S[k][key]))/(WT-w); return [piece(S[k][key],T,G,*p) for p in P]
def comb(R,floor):
    V,E=R[:,:,0],R[:,:,1]; ok=np.isfinite(V)&(E<6*np.nanmedian(E,0)); w=np.where(ok,1/(E**2+floor**2),0); Vz=np.where(ok,V,0); v=(w*Vz).sum(1)/w.sum(1); off=np.zeros(V.shape[1])
    for _ in range(20): z=Vz-v[:,None]-off; w2=w*(abs(z)<4*np.sqrt(E**2+floor**2)); off=(w2*(Vz-v[:,None])).sum(0)/np.maximum(w2.sum(0),1e-12); v=(w2*(Vz-off)).sum(1)/w2.sum(1)
    z=Vz-v[:,None]-off; return v-np.median(v),np.sqrt((w2**2*z**2).sum(1))/w2.sum(1),Vz-off,w2
if __name__=='__main__':
    fs=[f for f in sorted(glob.glob('sp/ADP*.fits')) if '2026-11' not in f]
    with Pool(8) as p: S=p.map(load,fs,chunksize=4)
    S=[s for s in S if s['snr']>20]; S.sort(key=lambda s:s['t']); n=len(S); V0={'s':np.zeros(n),'a':np.zeros(n)}; d=np.array([s['bc']-s['berv'] for s in S]); print(n,'spectra; Earth correction of the pipeline minus ours: median %.1f, spread %.1f, range %.1f to %.1f m/s'%(np.median(d),d.std(),d.min(),d.max()))
    for it in range(3):
        TOT={}; WT=sum(min(s['snr'],120)**2 for s in S)
        for key,G in(('s',G1),('a',G2)): TOT[key]=sum(min(s['snr'],120)**2*np.interp(G+v/C,G,s[key]) for s,v in zip(S,V0[key]))
        with Pool(8) as p: R1=np.array(p.map(job,[(k,'s') for k in range(n)],chunksize=4)); R2=np.array(p.map(job,[(k,'a') for k in range(n)],chunksize=4))
        a=comb(R1,15); b=comb(R2,15); print('round',it,'change star %.1f air %.1f'%(abs(a[0]-V0['s']).max(),abs(b[0]-V0['a']).max()),flush=True); V0={'s':a[0],'a':b[0]}
    mid=np.array([p[0] for p in P1]); h=[(a[3][:,m]*a[2][:,m]).sum(1)/a[3][:,m].sum(1) for m in(mid<5000,mid>=5000)]; om=np.array([p[0] for p in P2]); ox=(om<7000)|(om>7500); hb=[(b[3][:,m]*b[2][:,m]).sum(1)/b[3][:,m].sum(1) for m in(ox,~ox)]
    out=[dict(f=s['f'],t=s['t'],snr=s['snr'],exp=s['exp'],berv=s['berv'],star=a[0][k],estar=a[1][k],air=b[0][k],eair=b[1][k],blue=h[0][k],red=h[1][k],ox=hb[0][k],wat=hb[1][k],pipe=S[k]['bc'],prog=s['prog']) for k,s in enumerate(S)]
    json.dump(out,open('fe.json','w'),default=float)
    for r in out: print('%.3f snr %.0f exp %.0f star %.1f +- %.1f air %.1f +- %.1f (ox %.0f water %.0f) diff %.1f'%(r['t'],r['snr'],r['exp'],r['star'],r['estar'],r['air'],r['eair'],r['ox'],r['wat'],r['star']-r['air']))
