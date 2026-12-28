# Measurement 2, ground-based images, step 1
"""Ground images: background, star PSF, flux scale and astrometry against one star list, resample to one grid. Output npz per frame.
python -I ground.py prep <glob> <out dir>"""
import sys,glob,os,re,warnings; warnings.filterwarnings('ignore')
import numpy as np, sep
sep.set_extract_pixstack(3000000)
from astropy.io import fits; from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.spatial import cKDTree
RA,DEC=50.527596,-15.410719
PIX=0.2; HALF=600   # common grid 0.2 arcsec, 1201 px = 240 arcsec, north up, east left
def grid():
    w=WCS(naxis=2); w.wcs.crpix=[HALF+1,HALF+1]; w.wcs.crval=[RA,DEC]; w.wcs.cdelt=[-PIX/3600,PIX/3600]; w.wcs.ctype=['RA---TAN','DEC--TAN']; return w
GW=grid()
def readcat(f):
    r=[l.rstrip('\n').split('\t') for l in open(f) if l.strip() and l[0]!='#']; h=r[0]; d=r[3:]; g=lambda s: float(s) if s.strip() else np.nan
    return {k:np.array([g(x[i]) if i<len(x) else np.nan for x in d]) for i,k in enumerate(h)}
import time
def prep(f,cat,out):
    t0=time.time()
    h=fits.open(f); p=h[0].header; sel=None
    for x in h[1:]:
        w=WCS(x.header); a,b=w.all_world2pix(RA,DEC,0)
        if 20<a<x.header['NAXIS1']-20 and 20<b<x.header['NAXIS2']-20: sel=x; wc=w; break
    if sel is None: print(f,'target not inside'); return
    hd=sel.header; d=sel.data.astype('f8').copy(order='C'); bad=~np.isfinite(d); bad|=d<0.3*np.nanmedian(d) if np.nanmedian(d)>50 else False
    d[bad]=np.nanmedian(d); bk=sep.Background(d,mask=bad,bw=256,bh=256,fw=3,fh=3)
    # galaxy: use the median of the sky far from it
    ny,nx=d.shape; yy,xx=np.mgrid[:ny,:nx]; scale=np.sqrt(abs(np.linalg.det(wc.pixel_scale_matrix)))*3600; far=(np.hypot(xx-a,yy-b)*scale>110)&~bad
    if far.sum()>5e4:
        v=d[far]; m=np.median(v); s=1.4826*np.median(np.abs(v-m)); 
        for _ in range(5): k=np.abs(v-m)<2.5*s; m=np.median(v[k]); s=1.4826*np.median(np.abs(v[k]-m))
        # plane through blocks
        bl=48; by,bx=np.mgrid[0:ny-bl:bl,0:nx-bl:bl]; P=[];Z=[]
        for j,i in zip(by.ravel(),bx.ravel()):
            q=far[j:j+bl,i:i+bl]
            if q.mean()>.7: t=d[j:j+bl,i:i+bl][q]; t=t[np.abs(t-m)<3*s]; P.append((i+bl/2,j+bl/2,1)); Z.append(np.median(t))
        P=np.array(P);Z=np.array(Z); c=np.linalg.lstsq(P,Z,rcond=None)[0]; r=Z-P@c; k=np.abs(r)<2.5*1.4826*np.median(np.abs(r-np.median(r)))+1e-9; c=np.linalg.lstsq(P[k],Z[k],rcond=None)[0]; sky=c[0]*xx+c[1]*yy+c[2]
    else: sky=bk.globalback; s=bk.globalrms
    x=d-sky
    print('sky',round(time.time()-t0),end=' ')
    # stars
    ob=sep.extract(gaussian_filter(x-sep.Background(x,mask=bad,bw=64,bh=64).back(),1.0),3.5,err=s*.29,mask=bad,minarea=5,deblend_nthresh=16,deblend_cont=.01)
    t=cKDTree(np.c_[ob['x'],ob['y']]); px=np.c_[wc.all_world2pix(cat['ra'],cat['de'],0)]; px=px.T if px.shape[0]==2 else px
    XY=np.c_[ob['x'],ob['y']]; inn=(px[:,0]>0)&(px[:,1]>0)&(px[:,0]<nx)&(px[:,1]<ny); pr=t.query_ball_point(px[inn],40); dd=np.concatenate([XY[q_]-px[inn][i] for i,q_ in enumerate(pr) if len(q_)])
    HH,ex,ey=np.histogram2d(dd[:,0],dd[:,1],bins=np.arange(-40,40.1,1.)); HH=gaussian_filter(HH,1.); jj=np.unravel_index(HH.argmax(),HH.shape); o=np.array([ex[jj[0]]+.5,ey[jj[1]]+.5]); ds,ix=t.query(px+o,distance_upper_bound=3); m=np.isfinite(ds)
    O=np.c_[ob['x'],ob['y']][ix[m]]; M=np.c_[px[m],np.ones(m.sum())]; g=np.ones(len(O),bool)
    for _ in range(4): A=np.linalg.lstsq(M[g],O[g],rcond=None)[0]; r=O-M@A; g=(np.abs(r)<3*1.4826*np.median(np.abs(r[g]),0)+.03).all(1)
    rms=(O-M@A)[g].std(0)*scale
    good=lambda q:(q[:,0]>25)&(q[:,1]>25)&(q[:,0]<nx-26)&(q[:,1]<ny-26)
    band=re.search(r'_ooi_([griz])_',f); band=band.group(1) if band else str(hd.get('FILTER') or p.get('FILTER'))[0]
    st=np.c_[px,np.ones(len(px))]@A; ok=good(st)&cat['star']; idx=np.nonzero(ok)[0]
    r=8/scale/2; # 4 arcsec radius
    fl,_,_=sep.sum_circle(x,st[idx,0],st[idx,1],4/scale,mask=bad,subpix=5); an,_,_=sep.sum_circann(x,st[idx,0],st[idx,1],5/scale,8/scale,mask=bad,subpix=3); f3=fl-an*(16/(64-25))
    mg=cat[band+'mag'][idx]; pk=np.array([np.nanmax(d[int(v)-2:int(v)+4,int(u)-2:int(u)+4]) for u,v in st[idx]]); sat=pk>np.nanpercentile(d,99.999)*.9 if np.nanmax(d)<4e4 else pk>3.0e4
    k=(f3>0)&np.isfinite(mg)&~sat; zp=mg[k]+2.5*np.log10(f3[k]); w=(mg[k]>15.8)&(mg[k]<20.3); z0=np.median(zp[w]); zs=1.4826*np.median(np.abs(zp[w]-z0)); w2=w&(np.abs(zp-z0)<3*zs+.02); z0=np.median(zp[w2]); zerr=zp[w2].std()/np.sqrt(w2.sum())
    print('stars',round(time.time()-t0),end=' ')
    # resample to the grid, flux in units of AB zero point 25
    gy,gx=np.mgrid[:2*HALF+1,:2*HALF+1]; cn=np.arange(0,2*HALF+1,40); cy_,cx_=np.meshgrid(cn,cn,indexing='ij'); sk=GW.all_pix2world(cx_.ravel(),cy_.ravel(),0); q=np.c_[wc.all_world2pix(sk[0],sk[1],0)]; q=q.T if q.shape[0]==2 else q; q=np.c_[q,np.ones(len(q))]@A
    from scipy.interpolate import RectBivariateSpline as RBS
    q=np.c_[RBS(cn,cn,q[:,0].reshape(cx_.shape))(np.arange(2*HALF+1),np.arange(2*HALF+1)).ravel(),RBS(cn,cn,q[:,1].reshape(cx_.shape))(np.arange(2*HALF+1),np.arange(2*HALF+1)).ravel()]
    jac=(PIX/scale)**2; x2=x.copy(); x2[bad]=0; im=map_coordinates(x2,[q[:,1],q[:,0]],order=3,cval=np.nan).reshape(gx.shape)*jac*10**(-.4*(z0-25)); bd=map_coordinates((bad|(x2>3e4)).astype('f4'),[q[:,1],q[:,0]],order=1,cval=1).reshape(gx.shape)>.01; bd|=~np.isfinite(im); im[bd]=0
    # PSF on the 0.2 arcsec grid from stars of the whole detector
    ps=[]; H=20
    pick=idx[k][w2&(mg[k]>16)&(mg[k]<20.3)&(f3[k]>400*0)]; 
    for j in pick:
        cx,cy=st[j]; 
        nb=np.hypot(px[:,0]-px[j,0],px[:,1]-px[j,1])*scale; 
        if (nb[nb>0]<6).any(): continue
        oy,ox=np.mgrid[-H:H+1,-H:H+1]*PIX/scale
        # same orientation as the grid: DECam and MegaCam WCS -> use local Jacobian
        J=wc.pixel_scale_matrix; e=np.linalg.inv(J)@np.array([[-PIX/3600,0],[0,PIX/3600]]); X=cx+e[0,0]*np.arange(-H,H+1)[None,:]+e[0,1]*np.arange(-H,H+1)[:,None]; Y=cy+e[1,0]*np.arange(-H,H+1)[None,:]+e[1,1]*np.arange(-H,H+1)[:,None]
        c=map_coordinates(x,[Y,X],order=3,cval=np.nan); rr=np.hypot(*np.mgrid[-H:H+1,-H:H+1])
        if not np.isfinite(c).all(): continue
        c=c-np.median(c[rr>17]); ps.append(c/c[rr<=16].sum())
    ps=np.array(ps); T=np.median(ps,0); q=np.abs(ps-T).max((1,2)); T=np.mean(ps[q<np.median(q)*2],0); T[np.hypot(*np.mgrid[-H:H+1,-H:H+1])>18]=0; T/=T.sum(); fw=2*np.sqrt((T>T.max()/2).sum()/np.pi)*PIX
    xi,yi=GW.all_world2pix(RA,DEC,0); ds=im[HALF-60:HALF+61,HALF-60:HALF+61]
    fr=im[~bd&(np.hypot(*np.mgrid[-HALF:HALF+1,-HALF:HALF+1])>550)]; nz=1.4826*np.median(np.abs(fr-np.median(fr)))*np.sqrt(1/min(jac,1))
    date=(hd.get('DATE-OBS') or p.get('DATE-OBS')); date=date if 'T' in str(date) else f"{date}T{hd.get('UTC-OBS') or p.get('UTC-OBS')}"
    e=hd.get('EXPTIME') or p.get('EXPTIME')
    np.savez_compressed(out+'/'+os.path.basename(f).replace('.fits.fz','').replace('.fits','')+'.npz',im=im.astype('f4'),bad=bd,T=T.astype('f8'),zp=z0,zerr=zerr,nz=nz,fwhm=fw,band=band,date=date,et=e)
    print(os.path.basename(f)[:26],date[:19],band,'exp',round(float(e),1),'match',m.sum(),'rms" %.3f %.3f'%tuple(rms),'zp %.3f+-%.3f n%d'%(z0,zerr,w2.sum()),'fwhm %.2f'%fw,'npsf',len(ps),'noise %.3f'%nz,'5s depth %.2f'%(25-2.5*np.log10(5*nz*np.sqrt(np.pi)*fw/PIX/1.18*1.2)),'bad near',int(bd[HALF-10:HALF+11,HALF-10:HALF+11].sum()),flush=True)
if __name__=='__main__' and sys.argv[1]=='prep':
    c=readcat(sys.argv[4]); c['ra']=c['RAJ2000']; c['de']=c['DEJ2000']; c['star']=(np.abs(c['rmag']-c['rKmag'])<.06)|((c['rmag']<17)&(np.abs(c['imag']-c['iKmag'])<.1)); 
    k=np.isfinite(c['rmag'])&(c['rmag']<21); c={a:b[k] for a,b in c.items()}; os.makedirs(sys.argv[3],exist_ok=True)
    for f in sorted(glob.glob(sys.argv[2])):
        if os.path.exists(sys.argv[3]+'/'+os.path.basename(f).replace('.fits.fz','').replace('.fits','')+'.npz'): continue
        try: prep(f,c,sys.argv[3])
        except Exception as e: print(f,'FAILED',repr(e)[:200],flush=True)
