# own speeds from the public HARPS spectra: each 25 A piece against a template made of the OTHER exposures
import glob,json
import numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter,gaussian_filter1d
from multiprocessing import Pool
C=299792458.; dl=3e-6                      # 600 m/s steps in ln(wave)
G=np.arange(np.log(4000),np.log(6860),dl); W=np.exp(G)
def load(f):
    h=fits.open(f); H=h[0].header; w=h[1].data['WAVE_AIR'][0].astype(float); y=h[1].data['FLUX'][0].astype(float)
    v=np.interp(G,np.log(w),y); 
    return dict(bjd=H['HIERARCH ESO QC BJD'],snr=H['SNR'],berv=H['HIERARCH ESO QC BERV'],qc=H['HIERARCH ESO QC CCF RV']*1000,f=v,w=w,y=y)
def filt(v,n=1500):
    c=gaussian_filter1d(np.maximum(v,0),n)+1e-9; return v/c
edges=np.arange(4000,6850,25.)
telluric=lambda l:(5860<l<6010)or(6270<l<6330)or(6440<l<6610)or l>6800 or(5300<l<5345)   # air bands, chip gap, H-alpha
P=[(a,a+25) for a in edges if not telluric(a+12)]
def piece(a):
    f,F,s,(lo,hi)=a; i=np.where((W>lo-1)&(W<hi+1))[0]; t=F[i]; dt=np.gradient(t,dl); d2=np.gradient(dt,dl); v=0.; o=f[i]; m=slice(60,-60)
    if (o<=0).mean()>.05: return np.nan,np.nan
    sig=np.sqrt(np.maximum(s,1e-3))
    for _ in range(5):
        x=G[i]-v/C; tt=np.interp(x,G[i],t); dd=np.interp(x,G[i],dt); u=np.linspace(-1,1,len(i)); A=np.c_[tt,tt*u,-dd/C][m]
        q=np.linalg.lstsq(A,o[m],rcond=None)[0]; r=o[m]-A@q; ok=abs(r)<4*r.std(); q=np.linalg.lstsq(A[ok],o[m][ok],rcond=None)[0]; r=(o[m]-A@q)[ok]; v+=q[2]/q[0]
        if abs(q[2])<.01: break
    cov=np.linalg.inv(A[ok].T@A[ok])*r.var(); return v,np.sqrt(cov[2,2])*1.4/q[0]
N_=None
def load2(f): s=load(f); s['n']=filt(s.pop('f')).astype(np.float32); s.pop('w'); s.pop('y'); return s
def shifted(k): s=S[k]; return min(s['snr'],45)**2*np.interp(G+v[k]/C,G,s['n']).astype(np.float32)
def job(k):      # template without the exposure itself; one template for all three states of the instrument
    s=S[k]; ww=min(s['snr'],45)**2; T=(TOT-shifted(k))/(WT-ww); return np.array([piece((s['n'].astype(float),T,1/s['snr']**2,p)) for p in P])
if __name__=='__main__':
    with Pool(8) as p: S=p.map(load2,sorted(glob.glob('sp/ADP.2026*.fits')),chunksize=4)
    S=[s for s in S if s['snr']>5]; S.sort(key=lambda s:s['bjd']); q=np.array([s['qc'] for s in S]); v=q-np.median(q); v=np.clip(v,-200,200); n=len(S); st=np.searchsorted([2454272.,2456975.],[s['bjd'] for s in S])
    for it in range(2):
        TOT=np.zeros(len(G),np.float64); WT=0
        for k in range(n): TOT+=shifted(k); WT+=min(S[k]['snr'],45)**2
        with Pool(8) as p: R=np.array(p.map(job,range(n),chunksize=2))
        V,E=R[:,:,0],R[:,:,1]; good=np.isfinite(V).mean(0)>.8; ok=np.isfinite(V)&(E<np.nanmedian(E,0)*6)&good; w=np.where(ok,1/(E**2+10**2),0); Vz=np.where(ok,V,0); vn=(w*Vz).sum(1)/w.sum(1); off=np.zeros((3,V.shape[1]))
        for _ in range(20):
            z=Vz-vn[:,None]-off[st]; w2=w*(abs(z)<4*np.sqrt(E**2+100)); vn=(w2*(Vz-off[st])).sum(1)/w2.sum(1)
            for j in range(3): m=st==j; off[j]=(w2[m]*(Vz[m]-vn[m][:,None])).sum(0)/np.maximum(w2[m].sum(0),1e-12); off[j]-=off[j][good].mean()
        print('round',it,'change',round(np.abs(vn-v).max(),1),'pieces used',int(good.sum())); v=vn
    z=Vz-vn[:,None]-off[st]; err=np.sqrt((w2**2*z**2).sum(1))/w2.sum(1); mid=np.array([a+12 for a,_ in P]); out=[]
    sets=[mid<4600,(mid>=4600)&(mid<5200),(mid>=5200)&(mid<5800),mid>=5800]
    for k,s in enumerate(S):
        b=[]
        for m in sets: W_=w2[k][m]; b+=[(W_*(Vz[k]-off[st[k]])[m]).sum()/W_.sum(),np.sqrt((W_**2*z[k][m]**2).sum())/W_.sum()]
        out.append(dict(bjd=s['bjd'],snr=s['snr'],header=s['qc'],rv=v[k],err=err[k],bands=b)); print('%.4f snr %.0f header %.1f ours %.1f +- %.1f bands'%(s['bjd'],s['snr'],s['qc'],v[k],err[k]),*['%.0f'%x for x in b])
    json.dump(out,open('rvs.json','w'),default=float)
