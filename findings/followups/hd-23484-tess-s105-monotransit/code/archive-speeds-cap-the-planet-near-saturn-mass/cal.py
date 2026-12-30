# drift of each FEROS exposure from the lamp lines of the second fibre; same wavelength pieces as the star
import json,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from multiprocessing import Pool
C=299792458.; dl=3e-6; G=np.arange(np.log(4150),np.log(6800),dl); W=np.exp(G); R=json.load(open('fe.json'))
def load(r):
    try: h=fits.open('lamp/'+r['f'].replace('sp/',''))
    except Exception: return None
    H=h[0].header; y=np.nan_to_num(h[0].data.astype(float)); w=H['CRVAL1']+H['CDELT1']*np.arange(1,len(y)+1); return w,y,H['HIERARCH ESO DRS BARYCORR']*1000
def reg(a):   # line list from exposure 0-type template, gaussian centre by parabola-free least squares against the template
    k,V=a; o=np.interp(G,np.log(D[k][0]),D[k][1]); out=[]
    for lo,hi in P:
        i=np.arange(np.searchsorted(W,lo),np.searchsorted(W,hi)); t=T[i]; q=o[i]; v=V
        th=np.percentile(t,99.5)*.05; 
        for _ in range(8):
            x=G[i]-v/C; tt=np.interp(x,G,T); dd=np.interp(x,G,DT); A=np.c_[tt,np.ones(len(i)),-dd/C]; 
            sc=np.sqrt(np.maximum(tt,0)+.02*np.median(np.sort(tt)[-60:]))      # bright lines do not rule
            ok=np.isfinite(q); r0=None
            for _2 in range(4):
                B=(A/sc[:,None])[ok]; p=np.linalg.lstsq(B,(q/sc)[ok],rcond=None)[0]; r=(q-A@p)/sc; ok=abs(r)<4*1.4826*np.median(abs(r[abs(tt)>th]))+1e-9 if (abs(tt)>th).sum()>20 else ok
            dv=p[2]/p[0] if p[0] else np.nan; v+=dv
            if not abs(dv)>.1 or not abs(v-V)<3000: break
        out.append(v if abs(v-V)<3000 else np.nan)
    return out
P=[(a,a+50) for a in np.arange(4200,6750,50.)]
if __name__=='__main__':
    D=[load(r) for r in R]; n=len(D); have=[k for k in range(n) if D[k] is not None]; print(len(have),'lamp spectra of',n); raw=[np.interp(G,np.log(D[k][0]),D[k][1]) for k in have]; f=[np.percentile(x,99) for x in raw]; print('lamp brightness, 99%% point: %.2f to %.2f'%(min(f),max(f)))
    T=np.median([x/np.maximum(q,1e-6) for x,q in zip(raw[::4],f[::4])],0); DT=np.gradient(T,dl); V=np.zeros(len(have))
    for it in range(3):
        with Pool(8) as p: Q=np.array(p.map(reg,[(k,V[j]) for j,k in enumerate(have)],chunksize=3))
        off=np.nanmedian(Q-np.nanmedian(Q,1)[:,None],0); z=Q-off; V=np.nanmedian(z,1); e=1.4826*np.nanmedian(abs(z-V[:,None]),1)*1.25/np.sqrt(len(P)); print('round',it,'spread of drift %.1f, error median %.1f m/s'%(V.std(),np.median(e)))
        Y=np.array([np.interp(G+V[j]/C,G,raw[j]/max(f[j],1e-6)) for j in range(len(have))][::2]); T=np.median(Y,0); DT=np.gradient(T,dl)
    V-=np.median(V); lo=np.array([p[0] for p in P])<5400
    for j,k in enumerate(have): R[k].update(lamp=V[j],elamp=e[j],lampb=np.nanmedian(z[j][lo])-np.nanmedian(z[:,lo]),lampr=np.nanmedian(z[j][~lo])-np.nanmedian(z[:,~lo]))
    json.dump(R,open('cal.json','w'),default=float); m=lambda x:1.4826*np.median(abs(x-np.median(x))); s=np.array([R[k]['star'] for k in have]); a=np.array([R[k]['ox'] for k in have]); d=s-V
    print('star minus lamp: spread %.1f, corr %.4f; air minus lamp: spread %.1f'%(m(d),np.corrcoef(s,V)[0,1],m(a-V)))
    for j,k in enumerate(have): print('%.3f star %.1f lamp %.1f +- %.1f blue-red %.0f  diff %.1f'%(R[k]['t'],s[j],V[j],e[j],R[k]['lampb']-R[k]['lampr'],d[j]-np.median(d)))
