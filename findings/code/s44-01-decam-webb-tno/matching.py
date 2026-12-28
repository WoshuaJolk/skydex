"""Empirical subpixel registration and locally matched image subtraction for DECam."""
from detect import *
import ctypes as c
lib=c.CDLL('./image.so')
F=np.ctypeslib.ndpointer(dtype='float32',flags='C_CONTIGUOUS')
D=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
I=np.ctypeslib.ndpointer(dtype='int32',flags='C_CONTIGUOUS')
lib.resample.argtypes=[c.c_int,c.c_int,F,D,F];lib.resample.restype=None
lib.combine.argtypes=[c.c_int,c.c_int,c.c_int,c.c_int,F,F,F,I,F];lib.combine.restype=None
lib.extrema.argtypes=[c.c_int,c.c_int,F,F,c.c_float,c.c_float,c.c_float,c.c_float,c.c_int,I];lib.extrema.restype=c.c_int
def norm(x):return np.linalg.norm(x,axis=-1)
def mad(x):return np.nanmedian(abs(x-np.nanmedian(x)))*1.482602
def cross(a,b):return np.column_stack([a,b])
def matrix(points):
 x,y=(points.T-np.array([[1024],[2048]]))/np.array([[1024],[2048]])
 return np.column_stack([x*0+1,x,y,x*x,x*y,y*y,x*x*x,x*x*y,x*y*y,y*y*y])
def clean(pic):
 bad=~np.isfinite(pic)
 if np.any(bad):pic[bad]=0
 b=sep.Background(pic,bw=96,bh=96)
 b.subfrom(pic)
 return b.globalrms
lib.centers.argtypes=[c.c_int,c.c_int,F,c.c_float,c.c_float,c.c_int,D];lib.centers.restype=c.c_int
def stars(pic,sig):
 buf=np.zeros((50000,3),'f8')
 n=lib.centers(*pic.shape,pic,sig*20,1.6,len(buf),buf)
 a=buf[:n];a=a[np.argsort(-a[:,2])[:6800]]
 return a[:,:2],a[:,2]
def align(rp,rf,rw,sp,sf,sw):
 tree=cKDTree(rp)
 approx=rw.all_world2pix(sw.all_pix2world(sp,0),0)
 sep,idx=tree.query(approx)
 i=(sep<3)&(rf[idx]>.05*sf)&(rf[idx]<20*sf)
 if i.sum()<30:raise ValueError('insufficient stars for alignment')
 B=matrix(sp);val=rp[idx]-sp
 for rad in [0.75,0.35,0.20,0.15]:
    co=np.linalg.lstsq(B[i],val[i],rcond=None)[0]
    err=norm(B@co-val)
    i&=err<max(rad,3*mad(err[i]))
 if i.sum()<30:raise ValueError('insufficient tie stars')
 co=np.linalg.lstsq(B[i],val[i],rcond=None)[0]
 return np.ascontiguousarray(co.T),np.median(sf[i]/rf[idx[i]]),np.median(err[i]),i.sum()
# Use stars with no closer neighbors for an empirical normalized PSF.
def empirical(pic,xy,sig,n=220):
 neigh=cKDTree(xy).query(xy,k=2)[0][:,1]
 v=xy[neigh>14][:n]
 if len(v)<8:v=xy[:n]
 g=np.arange(-11,12)
 pts=v[:,::-1,None,None]+np.stack(np.meshgrid(g,g,indexing='ij'),axis=0)[None,:,:,:]
 z=ndi.map_coordinates(pic,pts.transpose(1,0,2,3),order=1)
 r2=g[:,None]**2+g[None,:]**2
 z-=np.median(z[:,r2>=86],axis=1)[:,None,None]
 w=z[:,r2<70].sum(axis=1)
 ok=(w>200*sig)&(z[:,11,11]>12*sig)
 if ok.sum()<8:ok=w>0
 psf=np.median(z[ok]/w[ok,None,None],axis=0)
 psf=np.maximum(psf,0);psf[r2>92]=0
 psf/=psf.sum()
 return psf
def nearby(w,example):
 # Only project injections around the actual CCD, avoiding pathologies in TPV extrapolation.
 a,b=w.all_pix2world([[1024,2048]],0)[0]
 m=np.abs(example.dec-b)<.24
 lam=(example.ra-a+180)%360-180
 m&=np.abs(lam*np.cos(np.deg2rad(b)))<.26
 return example[m].copy()
def planted(pic,w,psf,magzero,example):
 if example is None or not len(example):return
 example=nearby(w,example)
 if not len(example):return
 xy=w.all_world2pix(example[['ra','dec']].to_numpy(),0)
 for (x,y),z in zip(xy,example.itertuples()):
    if not (12<x<pic.shape[1]-13 and 12<y<pic.shape[0]-13):continue
    a,b=int(round(x)),int(round(y))
    stamp=ndi.shift(psf,(y-b,x-a),order=3,cval=0)
    counts=10**((magzero-z.mag)*.4)
    pic[b-11:b+12,a-11:a+12]+=stamp/stamp.sum()*counts
def solve_local(tpl,img,r,sig,step=512):
 H,W=tpl.shape
 shifts=np.array([0,-1,1,-W,W,-1-W,-1+W,1-W,1+W,-3,3,-3*W,3*W,-3-3*W,-3+3*W,3-3*W,3+3*W],np.int32)
 nc=(W+step-1)//step;nr=(H+step-1)//step
 p=len(shifts)
 co=np.zeros((nr,nc,p+1),np.float32);co[:,:,0]=r
 t=tpl.ravel();s=img.ravel()
 for by in range(nr):
    for bx in range(nc):
        loc=(np.arange(by*step+8,min(H,(by+1)*step)-8,8)[:,None]*W+np.arange(bx*step+8,min(W,(bx+1)*step)-8,8)[None,:]).ravel()
        X=t[loc[:,None]+shifts[None,:]].astype('f8');y=s[loc].astype('f8')
        k=np.max(np.abs(X),axis=1)
        a=(k<6000)&(np.abs(y)<6000)&np.isfinite(X.sum(axis=1))
        if a.sum()<200:continue
        X=np.column_stack([X[a],np.ones(a.sum())]);y=y[a];k=k[a]
        w=1/(sig*sig+.08*r*k+(.008*r*k)**2)
        penalty=np.diag(np.r_[np.full(p,len(y)*.20),.1])
        z=co[by,bx].astype(float)
        wt=w
        for _ in range(3):
            A=X.T*wt
            c0=np.linalg.solve(A@X+penalty,A@y+penalty@z)
            chi2=(X@c0-y)**2*w
            wt=w/np.maximum(1.,chi2/9.)
        if .72*r<c0[:-1].sum()<1.28*r and np.all(np.abs(c0)<8):co[by,bx]=c0
 return shifts,co
def diff(f,g,n,fake=None,debug=False,ref_fake=None,calibrate=True,idx=None):
 t0=time.monotonic()
 msg=[]
 def t(s):
    if debug:msg.append((s,round(time.monotonic()-t0,3)))
 ref,rh,rw=get(f,n);im,h,w=get(g,n if idx is None else idx)
 if h['CCDNUM']!=rh['CCDNUM']:raise ValueError('mismatched CCDs')
 assert im.shape==ref.shape
 H,W=im.shape
 sz=float(g[0].read_header()['MAGZERO']);rz=float(f[0].read_header()['MAGZERO'])
 t('read')
 sr,si=clean(ref),clean(im);t('clean')
 rp,rf=stars(ref,sr);sp,sf=stars(im,si)
 t('stars')
 co,ratio,err,used=align(rp,rf,rw,sp,sf,w)
 t('align')
 psf=empirical(im,sp,si);planted(im,w,psf,sz,fake)
 if ref_fake is not None:planted(ref,rw,empirical(ref,rp,sr),rz,ref_fake)
 # Symmetrize seeing. Each convolution is followed by a residual spatial kernel fit.
 rs=np.clip(float(rh.get('FWHM',3.6))/2.355,1.03,3.5);ss=np.clip(float(h.get('FWHM',3.6))/2.355,1.03,3.5)
 r=ndi.gaussian_filter(ref,ss,truncate=3.4)
 s=ndi.gaussian_filter(im,rs,truncate=3.4)
 t('smooth')
 tpl=np.empty_like(s);lib.resample(H,W,r,co,tpl)
 oldratio=ratio
 ratio_n=0
 if calibrate:
    # Median core ratio of registered, seeing-symmetrized, unsaturated tie stars.
    ip=sp.round().astype(int)
    ip=ip[(ip[:,0]>18)&(ip[:,0]<W-18)&(ip[:,1]>18)&(ip[:,1]<H-18)]
    ux,uy=ip.T
    P=tpl[uy,ux];Q=s[uy,ux]
    good=(P>max(6*sr,60))&(Q>max(6*si,60))&(P<4800)&(Q<4800)
    ratio_n=int(good.sum())
    if ratio_n>=25:ratio=np.nanmedian(Q[good]/P[good])
    else:ratio=10.**(.4*(sz-rz))
 noise=((ratio*sr/ss)**2+(si/rs)**2)**.5/np.sqrt(4*np.pi)
 sh,coef=solve_local(tpl,s,ratio,noise)
 t('fit')
 d=np.zeros_like(s);lib.combine(H,W,512,len(sh),tpl,s,d,sh,coef)
 sig=mad(d[::6,::7])
 kernel=ndi.gaussian_filter(psf,rs,truncate=3.4)
 meta=dict(hdu=n,ccd=int(h['CCDNUM']),magzero=sz,ratio=ratio,peakratio_old=oldratio,ratio_n=ratio_n,gain=np.median(coef[:,:,:-1].sum(2)),tie=used,err=err,sigma=sig,pred=noise,sky_science=si,sky_ref=sr,psf=ss,psfr=rs,peak=kernel[11,11],depth=sz-2.5*np.log10(5*sig/kernel[11,11]),coef_min=coef[:,:,:-1].sum(2).min(),coef_max=coef[:,:,:-1].sum(2).max())
 t('sub')
 if debug:print(msg);print(pd.Series(meta).round(4).to_string())
 return d,s,tpl,w,kernel,meta
def peaks(d,s,tpl,w,kernel,meta,cutoff=4.65,signs=True):
 H,W=d.shape
 buf=np.zeros(30000,'i4')
 sig=meta['sigma'];ratio=meta['ratio']
 n=lib.extrema(H,W,d,tpl,sig,.10*ratio,.013*ratio,cutoff,len(buf),buf)
 j=buf[:n];y,x=divmod(j,W)
 amp=d[y,x]
 z=tpl[y,x]
 sc=amp/np.sqrt(sig**2+.10*ratio*abs(z)+(.013*ratio*z)**2)
 return pd.DataFrame(dict(x=x,y=y,amp=amp,sc=sc,background=z,mag=meta['magzero']-2.5*np.log10(abs(amp)/kernel[11,11])))
if __name__=='__main__':
 f,g=[openimg(k) for k in ('c4d_250504_075138','c4d_250506_071046')]
 for arg in sys.argv[1:]:
    rec=diff(f,g,int(arg),debug=True)
    a=peaks(*rec);print(len(a),len(a[a.sc>5]),len(a[a.sc< -5]),a.nlargest(5,'sc').round(2).to_string(index=False))
