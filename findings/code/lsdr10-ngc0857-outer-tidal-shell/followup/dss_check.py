import numpy as np,json,hashlib
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter,binary_dilation
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
file=Path('DSS2-Red.fits');im=fits.getdata(file).astype(float);h=fits.getheader(file);w=WCS(h)
ra0,dec0=33.15396537650555,-31.944630212617
y,x=np.indices(im.shape);ra,dec=w.all_pix2world(x,y,0);e=(ra-ra0)*np.cos(np.deg2rad(dec0))*3600;n=(dec-dec0)*3600;r=np.hypot(e,n);p=np.degrees(np.arctan2(e,n))%360
hp=im-gaussian_filter(im,4);sg=(r>190)&(r<235);s=1.4826*np.median(np.abs(hp[sg]-np.median(hp[sg])))
out=[]
fig,axs=plt.subplots(2,2,figsize=(11,9))
for row,rad in enumerate([15,30]):
 mask=binary_dilation((hp>5*s)&(r>30),iterations=3)|~np.isfinite(im)
 for ra1,dec1,g in [(33.187364,-32.011827,15.87),(33.210383,-31.968418,15.37),(33.087220,-31.924590,16.22),(33.084996,-31.925568,16.17),(33.135405,-31.900876,13.84),(33.159108,-31.876181,16.21)]:
  mask |= np.hypot((ra-ra1)*np.cos(np.deg2rad(dec1))*3600,(dec-dec1)*3600)<rad
 sky=(r>190)&(r<235)&~mask
 A=np.c_[np.ones(sky.sum()),e[sky],n[sky]];v=im[sky];q=np.ones(len(v),bool)
 for _ in range(5):
  b=np.linalg.lstsq(A[q],v[q],rcond=None)[0];res=v-A@b;ss=1.4826*np.median(abs(res[q]-np.median(res[q])));q=abs(res-np.median(res[q]))<3.5*ss
 z=im-(b[0]+b[1]*e+b[2]*n)
 regions={}
 def reg(a,lo,hi,p0,p1):return (r>=lo)&(r<hi)&(((p-p0)%360)<((p1-p0)%360))&~mask
 for k,lo,hi,p0,p1 in [('rim',142,168,102,128),('full',128,170,98,132),('nw',142,168,282,308),('se-inner',125,142,104,126),('se-peak',150,160,104,126),('se-outer',168,180,104,126)]:
  sel=reg(z,lo,hi,p0,p1)
  nr=sel.sum();ap=np.sqrt(nr/np.pi)*1.009
  # fixed radius from valid region area, 180-ish pixels? independently document
  # use largest number not overlapping while remaining inside image
  N=min(24,int(np.floor(np.pi/np.arcsin(min(ap/205,.99)))))
  ctr=[]
  for idx in range(N):
   ang=2*np.pi*idx/N;selb=(np.hypot(e-205*np.cos(ang),n-205*np.sin(ang))<=ap)
   # require >=80% nominal disc sampled, and >=50% unmasked
   if selb.sum()<.8*np.pi*(ap/1.009)**2 or (selb&~mask).sum()<.5*selb.sum():continue
   ctr.append(z[selb&~mask].mean())
  mean=float(z[sel].mean());sd=float(np.std(ctr,ddof=1))
  regions[k]=dict(n=int(nr),mean=mean,median=float(np.median(z[sel])),ap_radius=ap,N_geom=N,N_valid=len(ctr),blank_sd=sd,ratio=mean/sd,blank_mean=float(np.mean(ctr)))
 prof={}
 mids=np.arange(116,191,3)
 for k,p0,p1 in [('SE',104,126),('NW',284,306)]:
  vals=[float(np.median(z[reg(z,rr-1.5,rr+1.5,p0,p1)])) for rr in mids];prof[k]=vals;axs[row,1].plot(mids,vals,marker='.',label=k)
 axs[row,1].legend();axs[row,1].axvspan(142,168,color='gray',alpha=.15);axs[row,1].set_xlabel('Radius (arcsec)');axs[row,1].set_ylabel('Plate scanner values, sky-plane subtracted');axs[row,1].set_title(f'{rad}″ star mask')
 sm=gaussian_filter(np.where(mask,0,z),2)/np.maximum(gaussian_filter((~mask).astype(float),2),.01)
 axs[row,0].imshow(sm,origin='lower',vmin=-80,vmax=500,cmap='gray_r',extent=[248,-248,-249,249]);axs[row,0].set_xlim(220,-220);axs[row,0].set_ylim(-220,220);axs[row,0].set_xlabel('East (arcsec)');axs[row,0].set_ylabel('North (arcsec)');axs[row,0].set_title(f'1997 AAO-SES plate, mask {rad}″')
 out.append(dict(star_mask_arcsec=rad,source_id=h.get('PLATEID'),date=h.get('DATE-OBS'),highpass_scatter=s,sky_plane=b.tolist(),regions=regions,profile=prof,bins=mids.tolist(),mask_coverage=float(np.mean(~mask[r<180]))))
fig.suptitle('NGC 0857: Independent DSS2-Red plate check (no host subtraction)');fig.tight_layout();fig.savefig('NGC0857-DSS2-independent.png',dpi=150)
Path('dss-results.json').write_text(json.dumps(out,indent=2))
for d in out:
 print(d['star_mask_arcsec'],d['mask_coverage'])
 for k,v in d['regions'].items():print(k,v)
