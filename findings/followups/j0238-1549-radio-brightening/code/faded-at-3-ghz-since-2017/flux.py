# 3 GHz brightness of six sources in every VLASS epoch, on the scale set by the other compact sources of the same image
import glob,json,csv,warnings,numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time; from scipy.ndimage import maximum_filter; from concurrent.futures import ProcessPoolExecutor
P=json.load(open('pos.json'))
def load(f): h=fits.open(f,memmap=False)[0]; d=np.squeeze(h.data).astype(float)*1e3; return d,WCS(h.header).celestial,h.header
def meas(d,x,y,ba,box=3):
    i,j=int(round(x)),int(round(y)); r=12
    if min(i-r,j-r)<0 or i+r>=d.shape[1] or j+r>=d.shape[0]: return None
    c=d[j-r:j+r+1,i-r:i+r+1]; yy,xx=np.mgrid[-r:r+1,-r:r+1]; k=np.hypot(xx-(x-i),yy-(y-j)); 
    if not np.isfinite(c).all(): return None
    pk=np.where(k<=box,c,-9); jj,ii=np.unravel_index(pk.argmax(),c.shape); px,py=ii-r,jj-r
    if not(0<ii<2*r and 0<jj<2*r): return None
    f=lambda a,b,e:b-(a-e)**2/(8*(a-2*b+e)) if a-2*b+e<0 else b
    p=c[jj,ii]+(f(c[jj,ii-1],c[jj,ii],c[jj,ii+1])-c[jj,ii])+(f(c[jj-1,ii],c[jj,ii],c[jj+1,ii])-c[jj,ii]); t=c[np.hypot(xx-px,yy-py)<=5].sum()/ba
    return p,t,i+px,j+py
def one(n):
    F=sorted(glob.glob(f'im/{n}_*.fits')); E=[]; r0,d0=P[n]
    for f in F:
        d,w,h=load(f); ba=np.pi*h['BMAJ']*h['BMIN']/(4*np.log(2))/abs(h['CDELT1']*h['CDELT2']); s=1.4826*np.nanmedian(abs(d-np.nanmedian(d))); E.append((f,d,w,ba,Time(h['DATE-OBS']).decimalyear,s,h['BMAJ']*3600))
    d=np.nan_to_num(E[0][1]); m=(maximum_filter(d,25)==d)&(d>2); y,x=np.where(m); q=E[0][2].all_pix2world(np.c_[x,y],0); C=[]
    for (ra,de),a,b in zip(q,x,y):
        if np.hypot((ra-r0)*np.cos(np.radians(d0)),de-d0)*3600<20: continue
        v=[meas(e[1],*e[2].all_world2pix([[ra,de]],0)[0],e[3]) for e in E]
        if any(z is None or z[0]<=0 for z in v): continue
        if v[0][1]/v[0][0]<1.7: C.append([z[0] for z in v]+[z[1] for z in v])
    C=np.array(C); k=len(E); pk=C[:,k:]; ref=np.median(pk,1,keepdims=True); R=pk/ref; g=(ref[:,0]>3)&(pk.min(1)>0); sc=np.median(R[g],0); X=R[g]/sc; me=[meas(e[1],*e[2].all_world2pix([[r0,d0]],0)[0],e[3]) for e in E]
    p=np.array([z[0] for z in me]); t=np.array([z[1] for z in me]); s=np.array([e[5] for e in E]); cal=t/sc; sig=1.4826*np.median(abs(X-1),0)
    return dict(n=n,yr=[e[4] for e in E],ep=[e[0][-8:-5] for e in E],peak=p.tolist(),tot=t.tolist(),cal=cal.tolist(),rms=s.tolist(),scale=sc.tolist(),scat=sig.tolist(),nc=int(g.sum()),ratios=(X.max(1)/X.min(1)).tolist(),mod=X.std(1,ddof=1).tolist(),flux=ref[g,0].tolist(),comp=(pk[g]/sc).tolist())
if __name__=='__main__':
    with ProcessPoolExecutor(6) as p: R=list(p.map(one,P))
    json.dump(R,open('flux.json','w')); M=np.concatenate([r['mod'] for r in R]); Q=np.concatenate([r['ratios'] for r in R]); print('comparison sources',len(M),'median change (std/mean) %.3f, 95%% %.3f; max/min median %.2f, 95%% %.2f, highest %.2f'%(np.median(M),np.percentile(M,95),np.median(Q),np.percentile(Q,95),Q.max()))
    for r in R:
        c=np.array(r['cal']); e=np.hypot(3.1*np.array(r['rms']),c*.05); print(r['n'],'n=%d'%r['nc'],' '.join('%.1f: %.1f+-%.1f (raw %.1f, tot %.1f, scale %.2f)'%(y,a,b,p,t,s) for y,a,b,p,t,s in zip(r['yr'],c,e,r['peak'],r['tot'],r['scale'])),'| std/mean %.3f max/min %.2f; share of comparison sources that change as much %.3f'%(c.std(ddof=1)/c.mean(),c.max()/c.min(),(M>=c.std(ddof=1)/c.mean()).mean()))
