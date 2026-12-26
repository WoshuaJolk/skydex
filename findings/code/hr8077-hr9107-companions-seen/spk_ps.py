"""spk_ps.py FILE...: average power spectrum <|FT I|^2> and directed cross spectrum <conj(FT I^2) FT I> of the short exposures of one Gemini speckle file.
Saves spk/<name>.npz with the sums for 4 blocks of 250 frames, the long-exposure image and frame statistics."""
import sys,numpy as np,os
from astropy.io import fits
from scipy.fft import fft2
D='spk/'
n=256; yy,xx=np.mgrid[:n,:n]
def taper(c,R=118,w=18):          # round window about the star, soft edge
    r=np.hypot(xx-c[0],yy-c[1]); return np.clip((R-r)/w,0,1)**2*(3-2*np.clip((R-r)/w,0,1))
for f in sys.argv[1:]:
    h=fits.open(D+f+'.fits',memmap=True,do_not_scale_image_data=True); H=h[0].header; N=H['NAXIS3']; raw=h[0].data
    mean=np.zeros((n,n)); PS=np.zeros((4,n,n)); CS=np.zeros((4,n,n),complex); st=[]
    for k0 in range(0,N,50): mean+=(np.asarray(raw[k0:k0+50],dtype=np.float32)+32768).sum(0)
    mean/=N; edge=np.r_[mean[:12].ravel(),mean[-12:].ravel(),mean[:,:12].ravel(),mean[:,-12:].ravel()]; bg=np.median(edge); m=np.clip(mean-bg-3*edge.std(),0,None); c=((m*xx).sum()/m.sum(),(m*yy).sum()/m.sum()); W=taper(c)
    for k0 in range(0,N,50):
        a=(np.asarray(raw[k0:k0+50],dtype=np.float32)+32768); b=np.median(np.concatenate([a[:,:10].reshape(len(a),-1),a[:,-10:].reshape(len(a),-1)],1),axis=1)[:,None,None]; a=(a-b)*W
        F=fft2(a,workers=1); F2=fft2(a*a,workers=1); q=min(3,4*k0//N); PS[q]+=(F.real**2+F.imag**2).sum(0); CS[q]+=(np.conj(F2)*F).sum(0)
        st+=[(x.sum(),x.max()) for x in a]
    st=np.array(st); np.savez(D+f+'.npz',PS=PS/(N/4),CS=CS/(N/4),mean=mean,c=c,st=st); prof=m/m.max(); fw=2*np.sqrt((prof>.5).sum()/np.pi)
    print(f,H['OBJECT'],H['FILTER'],H['UTC'],'air %.3f'%H['AIRMASS'],'rot CRPA %.1f PA %.1f IAA %.2f'%(H['CRPA'],H['PA'],H['IAA']),'gain',H['EMGAIN'],'centre',np.round(c,1),'long-exposure FWHM %.1f px'%fw,'flux/frame %.3e rel scatter %.3f, max count %d'%(st[:,0].mean(),st[:,0].std()/st[:,0].mean(),st[:,1].max()),'bg',round(bg,1),flush=True)
