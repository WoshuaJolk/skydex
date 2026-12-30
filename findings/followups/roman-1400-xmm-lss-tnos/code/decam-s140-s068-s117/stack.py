"""Weighted stacks of the plain (unfiltered) images centred on the frozen prediction, against a control 20 arcsec away."""
import sys,glob,pickle,numpy as np,warnings; from orb import *; from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
warnings.simplefilter('ignore'); import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ids=sys.argv[2:]; N=22; px=.27; g=np.arange(-N,N+1)*px
def stack(o,p,fs,dx=0,dy=0):
    S=[];Wt=[]
    for f in fs:
        z=np.load(f); t=np.array([float(z['mjd'])]); c=o.proj(o.sky(p,utc2tdb(t),obs_ctio(t))[0])[0]+[dx,dy]; X,Y=np.meshgrid(c[0]+g,c[1]+g); v=o.h+X[...,None]/206264.806*o.e+Y[...,None]/206264.806*o.n
        ra=np.degrees(np.arctan2(v[...,1],v[...,0]))%360; de=np.degrees(np.arctan2(v[...,2],np.hypot(v[...,0],v[...,1]))); x,y=WCS(fits.Header.fromstring(str(z['hdr']))).world_to_pixel_values(ra,de); q=np.stack([np.ones_like(x),x/2000,y/2000],-1); x=x+q@z['cx']-z['x0'];y=y+q@z['cy']-z['y0']; r=z['raw'].astype('f4'); ny,nx=r.shape
        if x.min()<1 or y.min()<1 or x.max()>nx-2 or y.max()>ny-2: continue
        s=10**(-.4*(float(z['zp'])-25)); im=map_coordinates(r,[y,x],order=1)*s; k=1.4826*np.median(abs(im-np.median(im))); im-=np.median(im); 
        if k<=0: continue
        S.append(np.clip(im,-6*k,6*k)); Wt.append(1/k**2)
    S=np.array(S);W=np.array(Wt)[:,None,None]; return (S*W).sum(0)/W.sum(),len(S)
fig,ax=plt.subplots(len(ids),4,figsize=(8.4,2.25*len(ids)+.4),squeeze=False)
for r,i in enumerate(ids):
    o=objs([i])[i]; p=pickle.load(open(f'orbit_{i}.pkl','rb'))[0]; A=[f for f in glob.glob(f'cut/{i}_*.npz')]; H=[f for f in glob.glob(f'hold/{i}_*.npz')]
    A=[f for f in A if f.rsplit('_',2)[1] in 'ri']; H=[f for f in H if f.rsplit('_',2)[1] in 'ri' and float(f.split('_')[1])<60750]
    P=[stack(o,p,A),stack(o,p,A,14,14),stack(o,p,H),stack(o,p,H,14,14)]
    for k,(im,n) in enumerate(P):
        a=ax[r,k]; sd=1.4826*np.median(abs(im-np.median(im))); a.imshow((im/sd)[:,::-1],origin='lower',extent=[g[0],g[-1],g[0],g[-1]],cmap='gray',vmin=-3,vmax=9); a.invert_xaxis() if False else None; a.set_xlim(g[0],g[-1]); a.set_xticks([]);a.set_yticks([])
        for s in((-2.6,-1.4),(1.4,2.6)): a.plot(s,(0,0),c='#ffb000',lw=1.6)
        a.text(.04,.04,f'{n} images',transform=a.transAxes,color='w',fontsize=8)
        if r==0: a.set_title(['2025–26 at the fitted path','2025–26, 20″ away','2024 at the predicted path','2024, 20″ away'][k],fontsize=9)
    ax[r,0].set_ylabel(i,fontsize=10)
fig.tight_layout(pad=.4); fig.savefig(sys.argv[1],dpi=130); print('ok')
