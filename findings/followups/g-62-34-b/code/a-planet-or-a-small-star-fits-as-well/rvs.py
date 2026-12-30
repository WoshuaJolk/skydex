# own speeds from the public HARPS spectra: each 25 A piece against a template made of the OTHER exposures
import glob,json
import numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter,gaussian_filter1d
from multiprocessing import Pool
C=299792458.; dl=2e-6                      # 600 m/s steps in ln(wave)
G=np.arange(np.log(4000),np.log(6860),dl); W=np.exp(G)
def load(f):
    h=fits.open(f); H=h[0].header; w=h[1].data['WAVE'][0].astype(float); y=h[1].data['FLUX'][0].astype(float)
    v=np.interp(G,np.log(w),y); 
    return dict(bjd=H['MJD-OBS']+H['EXPTIME']/2/86400,snr=H['SNR'],berv=H['HIERARCH ESO DRS BERV'],f=v,w=w,y=y)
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
def job(a):
    k,S,v0=a; T=np.zeros(len(G)); w=0
    for j,s in enumerate(S):
        if j==k: continue
        ww=min(s['snr'],45)**2; T+=ww*np.interp(G+v0[j]/C,G,s['n']); w+=ww
    T/=w; r=[piece((S[k]['n'],T,1/S[k]['snr']**2,p)) for p in P]; return np.array(r)
if __name__=='__main__':
    with Pool(8) as p:
        S=p.map(load,sorted(glob.glob('sp/*.fits'))); S=[s for s in S if s['snr']>5]; S.sort(key=lambda s:s['bjd'])
        for s in S: s['n']=filt(s['f']); 
        v=np.zeros(len(S)); slim=[dict(n=s['n'],snr=s['snr']) for s in S]
        for it in range(3):
            R=np.array(p.map(job,[(k,slim,v) for k in range(len(S))])); V,E=R[:,:,0],R[:,:,1]
            ok=np.isfinite(V)&(E<np.nanmedian(E,0)*6); w=np.where(ok,1/(E**2+4**2),0); Vz=np.where(ok,V,0); 
            off=np.zeros(V.shape[1]); vn=(w*Vz).sum(1)/w.sum(1)
            for _ in range(20):
                z=Vz-vn[:,None]-off; w2=w*(abs(z)<4*np.sqrt(E**2+16)); off=(w2*(Vz-vn[:,None])).sum(0)/np.maximum(w2.sum(0),1e-12); vn=(w2*(Vz-off)).sum(1)/w2.sum(1)
            dv=np.abs(vn-v).max(); v=vn-vn.mean(); print('round',it,'change',round(dv,2))
        z=Vz-vn[:,None]-off; err=np.sqrt((w2**2*z**2).sum(1))/w2.sum(1)
    mid=np.array([a+12 for a,_ in P]); out=[]
    for k,s in enumerate(S):
        x=np.log(mid/5200); g=w2[k]>0; A=np.c_[np.ones(g.sum()),x[g]]; W_=w2[k][g]; N=np.linalg.inv(A.T@(A*W_[:,None])); q=N@(A.T@(W_*(Vz[k]-off)[g])); crx=(q[1],np.sqrt(N[1,1]))
        w_,y=s['w'],s['y']; sh=1  # indices, star speed taken out by template shift is negligible here
        halves=[(w2[k][m]*(Vz[k]-off)[m]).sum()/w2[k][m].sum()-vn.mean() for m in(mid<4900,mid>=4900)]
        out.append(dict(mjd=s['bjd'],snr=s['snr'],rv=v[k],err=err[k],crx=crx[0],crx_e=crx[1],blue=halves[0],red=halves[1]))
        print('%.3f %6.1f snr %.0f rv %.1f +- %.1f  crx %.0f +- %.0f blue %.1f red %.1f'%(2000+(s['bjd']-51544.5)/365.25,s['bjd'],s['snr'],v[k],err[k],*crx,*halves))
    json.dump(out,open('rvs.json','w'),default=float,indent=1)
