"""Brightness of the star and of comparison stars on the public VVV and VVVX images (J, H, Ks) -> nir_J.csv, nir_H.csv, nir_Ks.csv, comparison_stars.csv

    uv run --with numpy,pandas,scipy,astropy python measure_images.py IMAGE_FOLDER 2MASS.csv

IMAGE_FOLDER: cut-outs of 0.05 degrees around the star from ESO's cut-out service, one per line of images.csv, named <image>.fits
  (https://dataportal.eso.org/dataPortal/soda/sync?ID=ivo://eso.org/ID?<product>&CIRCLE=266.320266 -27.006922 0.05)
2MASS.csv: 2MASS point sources within 4 arcmin with columns RAJ2000,DEJ2000,Jmag,Hmag,Kmag,Qflg (VizieR II/246).
J: light inside 0.8 arcsec. H and Ks, where the core of the star is burnt out: light between 1.2 and 2.0 arcsec, only on the half of the ring that faces away
from the two bright neighbours. Comparison stars: 2MASS stars of similar brightness with no neighbour within 5 arcsec that is brighter than their own magnitude + 2.5; same recipe.
The tables hold raw magnitudes (no zero point); check_numbers.py compares the star with the comparison stars image by image."""
import glob,os,sys,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
FOLDER,CAT=sys.argv[1:3]; RA,DE=266.320266,-27.006922; cd=np.cos(np.radians(DE)); M=pd.read_csv(CAT); stars=[]
for B,col,t0,r1,r2 in (('J','Jmag',12.9,0,.8),('H','Hmag',11.0,1.2,2.0),('Ks','Kmag',9.0,1.2,2.0)):
    keep=[]
    for r in M[(abs(M[col]-t0)<1)&(M.Qflg=='AAA')].itertuples():
        s=np.hypot((M.RAJ2000-r.RAJ2000)*cd,M.DEJ2000-r.DEJ2000)*3600; o=np.hypot((r.RAJ2000-RA)*cd,r.DEJ2000-DE)*3600
        if o>8 and not ((s>.5)&(s<5)&(M[col]<getattr(r,col)+2.5)).any(): keep.append(r.Index)
    ra=np.r_[RA,M.RAJ2000[keep]]; de=np.r_[DE,M.DEJ2000[keep]]; names=['star']+[f'c{i}' for i in keep]; rows=[]
    for f in sorted(glob.glob(f'{FOLDER}/*_{B}_*.fits')):
        h=fits.open(f); e=next(x for x in h if x.data is not None); im=e.data.astype(float); w=WCS(e.header); g=lambda k:h[0].header.get(k,e.header.get(k)); im=np.where(np.isfinite(im),im,np.nanmedian(im))
        ny,nx=im.shape; ps=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; x,y=w.all_world2pix(ra,de,0); ok=(x>20)&(x<nx-21)&(y>20)&(y<ny-21); d=[]
        for i,j in zip(x[ok],y[ok]):      # common shift of the image against the catalogue
            a,b=int(round(i)),int(round(j)); q=im[b-6:b+7,a-6:a+7]; q=np.clip(q-np.percentile(q,40),0,None); yy,xx=np.mgrid[-6:7,-6:7]; d.append((a+(q*xx).sum()/q.sum()-i,b+(q*yy).sum()/q.sum()-j))
        dx,dy=np.median(d,0); x=x+dx; y=y+dy
        def rings(a,b,th): r=np.arange(a+.05,b,.1); return map_coordinates(im,[y[:,None,None]+r[None,:,None]/ps*np.sin(th),x[:,None,None]+r[None,:,None]/ps*np.cos(th)],order=1,cval=np.nan),r
        full=np.arange(0,2*np.pi,2*np.pi/72); sky=np.nanpercentile(rings(3.2,5.,full)[0].reshape(len(x),-1),25,axis=1)
        if B=='J': v,r=rings(r1,r2,full); F=(np.nanmean(v,2)-sky[:,None])@(2*np.pi*r*.1/ps**2)
        else:                             # position angles 180 to 360 degrees (south over west to north)
            ex,ey=w.all_world2pix([RA,RA+1/3600/cd,RA],[DE,DE,DE+1/3600],0); pa=np.radians(np.arange(180,361,5)); vx=np.sin(pa)*(ex[1]-ex[0])+np.cos(pa)*(ex[2]-ex[0]); vy=np.sin(pa)*(ey[1]-ey[0])+np.cos(pa)*(ey[2]-ey[0])
            v,r=rings(r1,r2,np.arctan2(vy,vx)); F=(np.nanmedian(v,2)-sky[:,None])@(r/r.sum())
        rows.append([os.path.basename(f)[:-5],round(g('MJD-OBS'),4),round(float(g('PSF_FWHM') or np.nan),2)]+list(np.round(-2.5*np.log10(np.where(ok&(F>0),F,np.nan)),3)))
    t=pd.DataFrame(rows,columns=['image','mjd','seeing']+names).sort_values('mjd'); t=t.drop(columns=[c for c in names[1:] if t[c].notna().mean()<.9]); t.to_csv(f'nir_{B}.csv',index=False)   # stars on at least 90% of the images
    stars+=[dict(band=B,name=f'c{i}',ra=M.RAJ2000[i],dec=M.DEJ2000[i],mag_2mass=M[col][i]) for i in keep if f'c{i}' in t]; print(B,len(t),'images',t.shape[1]-4,'comparison stars',flush=True)
pd.DataFrame(stars).round(5).to_csv('comparison_stars.csv',index=False)
