"""Fetch one detector, tie it to Gaia, make a matched-filter S/N map of the region of interest, keep only that."""
import sys,io,csv,urllib.request,warnings,time,numpy as np,os
from astropy.io import fits
from astropy.wcs import WCS
from scipy.signal import fftconvolve
from scipy.ndimage import map_coordinates
import sep
warnings.simplefilter('ignore'); G=np.load('gaia.npy')
rob=lambda v:1.4826*np.median(abs(v-np.median(v)))
def get(md5,h):
    for t in range(3):
        try: return urllib.request.urlopen(f'https://astroarchive.noirlab.edu/api/retrieve/{md5}/?hdus=0,{h}',timeout=120).read()
        except Exception as e: err=e; time.sleep(3)
    raise err
def run(r,pad=70,out='cut'):  # archive hdu_idx excludes the primary header, hence +1
    f=f"{out}/{r['obj']}_{float(r['mjd']):.5f}_{r['band']}_{r['hdu']}.npz"
    if os.path.exists(f): return f,'cached'
    b=get(r['md5'],int(r['hdu'])+1); hd=fits.open(io.BytesIO(b)); im=hd[1].data.astype('f4').copy(order='C'); a=hd[0].header; w=WCS(hd[1].header); ny,nx=im.shape
    bad=~np.isfinite(im); im[bad]=0; bk=sep.Background(im,mask=bad,bw=64,bh=64); im-=bk.back(); sg=bk.globalrms
    dt=(float(r['mjd'])-57388.5)/365.25; ra=G[:,0]+G[:,2]/3.6e6*dt/np.cos(np.radians(G[:,1])); de=G[:,1]+G[:,3]/3.6e6*dt
    c=w.pixel_to_world_values(nx/2,ny/2); k=(abs(ra-c[0])<.32)&(abs(de-c[1])<.32); ra,de,gm=ra[k],de[k],G[k,4]
    x,y=w.world_to_pixel_values(ra,de); k=(x>30)&(x<nx-30)&(y>30)&(y<ny-30); x,y,gm=x[k],y[k],gm[k]
    xc,yc=sep.winpos(im,x,y,2.0)[:2]; aper,_,_=sep.sum_circle(im,xc,yc,8.)
    pk=np.array([im[int(j)-2:int(j)+3,int(i)-2:int(i)+3].max() for i,j in zip(xc.clip(5,nx-6),yc.clip(5,ny-6))])
    dx,dy=xc-x,yc-y; ok=(aper>0)&(pk>15*sg)&(pk<25000)&(np.hypot(dx,dy)<6)
    for _ in range(4): ok&=np.hypot(dx-np.median(dx[ok]),dy-np.median(dy[ok]))<max(.5,4*rob(dx[ok]))
    if ok.sum()<8: raise ValueError(f'stars {ok.sum()}')
    A=np.c_[np.ones(len(x)),x/2000,y/2000]; cx=np.linalg.lstsq(A[ok],dx[ok],rcond=None)[0]; cy=np.linalg.lstsq(A[ok],dy[ok],rcond=None)[0]
    res=np.r_[(dx-A@cx)[ok],(dy-A@cy)[ok]]
    Y,X=np.mgrid[-12:13,-12:13]; st=[]
    for i in np.where(ok)[0]:
        s=map_coordinates(im,[Y+yc[i],X+xc[i]],order=3); s/=aper[i]; st.append(s)
    psf=np.median(st,0); psf-=np.median(psf[np.hypot(X,Y)>10]); psf[np.hypot(X,Y)>9]=0; psf/=psf.sum()
    zp=np.median(gm[ok]+2.5*np.log10(aper[ok]))
    # target box in pixels
    cr=[w.world_to_pixel_values(p,q) for p in(float(r['ra_lo']),float(r['ra_hi'])) for q in(float(r['de_lo']),float(r['de_hi']))]; cr=np.array(cr)
    x0,y0=np.maximum(np.floor(cr.min(0)).astype(int)-pad,0); x1,y1=np.minimum(np.ceil(cr.max(0)).astype(int)+pad,[nx,ny])
    e=14; X0,Y0,X1,Y1=max(x0-e,0),max(y0-e,0),min(x1+e,nx),min(y1+e,ny); sub=im[Y0:Y1,X0:X1]; m=bad[Y0:Y1,X0:X1]
    # weight-free matched filter; flux and local noise
    fl=fftconvolve(sub,psf[::-1,::-1],'same')/(psf**2).sum(); mm=fftconvolve(m.astype('f4'),(np.hypot(X,Y)<5).astype('f4'),'same')>.5
    s=slice(y0-Y0,y1-Y0),slice(x0-X0,x1-X0); fl=fl[s]; mm=mm[s]; sf=sg/np.sqrt((psf**2).sum()); v=fl[~mm]; em=rob(v) if v.size>500 else sf
    # keep a small WCS: sample nodes, inverse polynomial lon/lat -> pixel including Gaia shift
    np.savez_compressed(f,fl=fl.astype('f4'),bad=mm,x0=x0,y0=y0,sig=max(sf,em),zp=zp,psf=psf.astype('f4'),cx=cx,cy=cy,hdr=hd[1].header.tostring(),fwhm=2.355/np.sqrt(4*np.pi*(psf**2).sum()),nstar=ok.sum(),ast=rob(res)*.263,mjd=float(r['mjd']),exp=float(r['exp']),band=r['band'],caldat=r['caldat'],raw=sub[s].astype('f2'))
    return f,f"n*={ok.sum()} ast={rob(res)*.263:.3f}\" fwhm={2.355*.263/np.sqrt(4*np.pi*(psf**2).sum()):.2f} zp={zp:.2f} lim5={zp-2.5*np.log10(5*max(sf,em)):.2f} box={fl.shape} MB={len(b)/1e6:.1f}"
