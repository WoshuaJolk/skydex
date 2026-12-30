# the dip in our own light curve from the TESS images, and a search for dips of this size and length in all six sectors
import glob,numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter
T0=4223.88895; mad=lambda x:1.4826*np.median(abs(x-np.median(x)))
def ffi(s):
    f=glob.glob('tc/tess-s%04d*.fits'%s)[0]; h=fits.open(f); d=h[1].data; c=d['FLUX'].astype(float); t=d['TIME'].astype(float); ok=np.isfinite(t)&(d['QUALITY']==0)&(np.nansum(c,(1,2))>0); return t[ok],c[ok]
def ap(c,r=4.5):
    im=np.median(c,0); n=im.shape[0]; y,x=np.mgrid[:n,:n]; g=np.hypot(x-n//2,y-n//2)<4; cy,cx=(im*g*y).sum()/(im*g).sum(),(im*g*x).sum()/(im*g).sum(); rr=np.hypot(x-cx,y-cy); a=(rr<r)|(abs(x-cx)<1.6)&(rr<9); b=(rr>7)&(abs(x-cx)>4)&(im<np.percentile(im,40)); bg=np.median(c[:,b],1); return (c[:,a]-bg[:,None]).sum(1),bg
def spoc(f):
    d=fits.open(f)[1].data; ok=(d['QUALITY']==0)&np.isfinite(d['PDCSAP_FLUX']); return d['TIME'][ok].astype(float),d['PDCSAP_FLUX'][ok].astype(float),d['SAP_FLUX'][ok].astype(float)
def box(t,f,name,dur=4.0/24):   # depth of a box at each time against 5 hours on both sides
    o=[]; 
    for c in np.arange(t.min()+.15,t.max()-.15,1/24):
        i=abs(t-c)<dur*.35; s=(abs(t-c)>2.6/24)&(abs(t-c)<8/24); l=(s&(t<c)).sum(); r=(s&(t>c)).sum(); n=dur*.7/np.median(np.diff(t))
        if i.sum()<.6*n or l<.5*n or r<.5*n: o.append((c,np.nan)); continue
        p=np.polyfit(t[s]-c,f[s],1); o.append((c,(np.polyval(p,t[i]-c).mean()-f[i].mean())*1e6))
    o=np.array(o); g=np.isfinite(o[:,1]); q=o[g]; tr=abs(q[:,0]-T0)<.4; z=q[~tr]; k=np.argsort(-z[:,1])[:1]; print('%s: %.1f-%.1f BTJD, %d hourly positions tested of %d; spread %.0f ppm; deepest %.0f ppm at %.2f'%(name,t.min(),t.max(),g.sum(),len(o),mad(z[:,1]),z[k[0],1],z[k[0],0]),'' if not tr.any() else '| the dip: %.0f ppm'%q[tr,1].max()); return o
if __name__=='__main__':
    O={}
    for s in(105,):   # sector 4: the star is off the edge of the detector, no light in the cutout
        t,c=ffi(s); 
        for r in(3.5,4.5,6): 
            f,bg=ap(c,r); f=f/np.median(f); o=box(t,f,'FFI sector %d aperture %.1f'%(s,r)); O['ffi%d'%s]=o
        if s==105: i=abs(t-T0)<.06; w=(abs(t-T0)>.12)&(abs(t-T0)<.35); print('  background during the dip against around it: %+.1f%%'%(100*(np.median(bg[i])/np.median(bg[w])-1)))
    for f in sorted(glob.glob('lc/*s_lc.fits')):
        t,p,sap=spoc(f); s=int(f.split('-s')[1][:4]); O['s%d'%s]=box(t,p/np.median(p),'SPOC sector %d'%s); box(t,sap/np.median(sap),'   uncorrected %d'%s)
    np.savez('win.npz',**O)
    # periods still allowed: no covered time at a predicted transit
    C=np.concatenate([o[np.isfinite(o[:,1])] for k,o in O.items() if k!='ffi105']); C=C[abs(C[:,0]-T0)>.4]; cov=np.sort(C[:,0]); P=np.arange(10,1000,.02); al=np.ones(len(P),bool)
    for i,p in enumerate(P):
        n=np.arange(-int(2900/p)-1,int(140/p)+2); tt=T0+n[n!=0]*p; j=np.searchsorted(cov,tt); d=np.minimum(abs(cov[np.clip(j,0,len(cov)-1)]-tt),abs(cov[np.clip(j-1,0,len(cov)-1)]-tt)); al[i]=not(d<1.2/24).any()
    np.save('allowed.npy',np.c_[P,al]); e=np.flatnonzero(np.diff(np.r_[0,al,0])); W=[(P[a],P[b-1]) for a,b in zip(e[::2],e[1::2])]; print('allowed periods, windows wider than 2 d:',' '.join('%.0f-%.0f'%w for w in W if w[1]-w[0]>2)); 
    for lo,hi in((20,67),(67,118),(118,145),(145,175),(175,300)): m=(P>=lo)&(P<hi); print('allowed share %d-%d d: %.1f%%'%(lo,hi,100*al[m].mean()))
