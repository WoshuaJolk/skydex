# own speeds from the public CORALIE spectra: each 25 A piece against a template made of the OTHER exposures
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
def go(sel,tag,own):   # own=True: template only from the same instrument era
    global S,v,TOT,WT
    S=[load2(f) for f in sorted(glob.glob('sp/ADP*.fits'))]; S=[s for s in S if s['snr']<80 and sel(s['bjd'])]; S.sort(key=lambda s:s['bjd']); q=np.array([s['qc'] for s in S]); n=len(S); st=np.array([int(s['bjd']>2457000) for s in S]); v=q-np.median(q); 
    for it in range(4):
        TOT=np.zeros(len(G)); WT=0
        for k in range(n): TOT+=shifted(k); WT+=min(S[k]['snr'],45)**2
        with Pool(8) as p: R=np.array(p.map(job,range(n)))
        V,E=R[:,:,0],R[:,:,1]; good=np.isfinite(V).mean(0)>.8; ok=np.isfinite(V)&(E<np.nanmedian(E,0)*6)&good; w=np.where(ok,1/(E**2+15**2),0); Vz=np.where(ok,V,0); vn=(w*Vz).sum(1)/w.sum(1); off=np.zeros((2,V.shape[1])); eras=[j for j in(0,1) if (st==j).any()]
        for _ in range(20):
            z=Vz-vn[:,None]-off[st]; w2=w*(abs(z)<4*np.sqrt(E**2+225)); vn=(w2*(Vz-off[st])).sum(1)/w2.sum(1)
            for j in eras: m=st==j; off[j]=(w2[m]*(Vz[m]-vn[m][:,None])).sum(0)/np.maximum(w2[m].sum(0),1e-12); off[j]-=np.median(off[j][good])
        ch=np.abs((vn-v)-np.median(vn-v)).max(); v=vn; print(tag,'round',it,'change %.1f'%ch,'pieces',good.sum())
    z=Vz-vn[:,None]-off[st]; err=np.sqrt((w2**2*z**2).sum(1))/w2.sum(1); mid=np.array([a+12 for a,_ in P]); out=[]
    for k,s in enumerate(S):
        b=[]
        for m in(mid<5100,mid>=5100): W_=w2[k][m]; b.append((W_*(Vz[k]-off[st[k]])[m]).sum()/W_.sum())
        out.append(dict(bjd=s['bjd'],snr=s['snr'],header=s['qc'],rv=v[k],err=err[k],blue=b[0],red=b[1]))
        print('%.3f snr %.0f header %.1f ours %.1f +- %.1f blue %.0f red %.0f'%(s['bjd'],s['snr'],s['qc'],v[k],err[k],*b))
    return out
if __name__=='__main__':
    json.dump(dict(all=go(lambda t:True,'all',0),C98=go(lambda t:t<2457000,'C98',1),C14=go(lambda t:t>2457000,'C14',1)),open('rvs.json','w'),default=float)
