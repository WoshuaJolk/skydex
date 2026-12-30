"""Generate moving-source search planes from native GO 7814 public images.
No input position catalog is needed. Offsets between images come from the field.
"""
from acquisition import *
from physical import *
from scipy.ndimage import map_coordinates, gaussian_filter, maximum_filter, minimum_filter
from scipy.interpolate import RectBivariateSpline
from scipy.spatial import cKDTree
def groups(tag,allow_missing=False):
    d=meta()
    d=d[(d.v+'-'+d.d)==tag].sort_values('mjd').reset_index(drop=True)
    d['path']=[fname(r.obs_id) for r in d.itertuples()]
    d['have']=d.path.map(Path.exists)
    d['index']=np.arange(len(d))
    if not allow_missing:assert len(d)==12 and d.have.all(),tag
    return d
def robust(a):
    q=np.nanpercentile(a,[15.8655,50,84.1345])
    return float(q[1]),float((q[2]-q[0])*.5)
def skyframe(d,n):
    with fits.open(d[d.have].iloc[0].path) as f:
        w=WCS(f[1].header)
    C=w.pixel_scale_matrix
    u,D,v=np.linalg.svd(C)
    cd=(u@v)*np.sqrt(abs(np.linalg.det(C)))
    W=WCS(naxis=2)
    W.wcs.ctype=['RA---TAN','DEC--TAN']
    W.wcs.crval=[d.s_ra.mean(),d.s_dec.mean()]
    W.wcs.crpix=[(n+1)/2,(n+1)/2]
    W.wcs.cd=cd
    return W
def native(r,inject=None):
    with fits.open(r.path) as f:
        h=f[1].header
        z=f[1].data.astype('f4')
        w=WCS(h)
        pixsr=float(h['PIXAR_SR'])
        t=f[0].header['EXPMID']
        assert abs(t-r.mjd)<1.2/86400
    if inject is not None:inject(z,w,pixsr,r)
    # SCI NaNs, residual large outliers and first-order row structure, four readout sectors
    z[abs(z)>1000]=np.nan
    for c in range(4):
        a=z[:,512*c:512*(c+1)]
        b=np.nanmedian(a,axis=1)
        a-=np.nan_to_num(b)[:,None]
    z-=np.nan_to_num(np.nanmedian(z,axis=0))[None,:]
    sky,s=robust(z[::5,::3])
    z-=sky
    ok=np.isfinite(z)
    z[~ok]=0
    sig=[.70,.76,.81,.88][r.index//3]
    u=gaussian_filter(ok.astype('f4'),sig,truncate=3)
    im=gaussian_filter(z,sig,truncate=3)
    im/=np.maximum(u,.45)
    amp,dn=robust(im[::3,::5])
    im-=amp
    return im,u,w,(pixsr,s,dn,sig)
def peaks(im,u,w,ns,W):
    a=im[3:-3,3:-3]
    iy,ix=np.where((a>8*ns)&(a==maximum_filter(a,size=7))&(u[3:-3,3:-3]>.96))
    ix+=3;iy+=3
    sy,sx=np.mgrid[-3:4,-3:4].reshape(2,-1)
    c=im[iy[:,None]+sy,ix[:,None]+sx]
    k=(sx*sx+sy*sy)<8
    vals=np.maximum(0,c-np.median(c[:,~k],axis=1)[:,None])*k
    x=ix+(vals@sx)/np.maximum(.01,vals.sum(1))
    y=iy+(vals@sy)/np.maximum(.01,vals.sum(1))
    return W.all_world2pix(w.all_pix2world(np.stack([x,y],axis=1),0),0)
def register(pts,ref):
    ds,ii=cKDTree(ref).query(pts,distance_upper_bound=2.2)
    ok=np.isfinite(ds)
    diff=pts[ok]-ref[ii[ok]]
    if len(diff)<10:return np.zeros(2),len(diff),1.5
    mu=np.median(diff,axis=0)
    for _ in range(3):
        err=np.linalg.norm(diff-mu,axis=1)
        p=err<max(.28,2.25*np.median(err))
        mu=np.median(diff[p],axis=0)
    return mu,int(p.sum()),float(np.median(err[p]))
def warp(img,u,w,W,shift,n):
    v1=np.linspace(0,n-1,41)
    xx,yy=np.meshgrid(v1+shift[0],v1+shift[1])
    x,y=w.all_world2pix(*W.all_pix2world(xx,yy,0),0)
    sy=RectBivariateSpline(v1,v1,y);sx=RectBivariateSpline(v1,v1,x)
    rng=np.random.default_rng(145)
    xr,yr=rng.uniform(0,n-1,(2,400))
    ux,uy=w.all_world2pix(*W.all_pix2world(xr+shift[0],yr+shift[1],0),0)
    er=np.sqrt((sx.ev(yr,xr)-ux)**2+(sy.ev(yr,xr)-uy)**2)
    assert er.max()<.01,er.max()
    cv=np.arange(n)
    Y=np.empty((n,n),'f4');ok=np.empty((n,n),bool)
    for i in range(0,n,256):
        l=cv[i:i+256]
        coords=np.array([sy(l,cv),sx(l,cv)],dtype='f4')
        Y[i:i+256]=map_coordinates(img,coords,order=1)
        ok[i:i+256]=map_coordinates(u,coords,order=1)>.835
    Y[~ok]=0
    return Y,ok
def create(tag,n=2048,allow_missing=False,inject=None):
    d=groups(tag,allow_missing)
    W=skyframe(d,n)
    z=np.zeros((12,n,n),dtype='f4')
    good=np.zeros((12,n,n),dtype=bool)
    rows=[];ref=None;ts=time.monotonic()
    for r in d[d.have].itertuples(index=False):
        a,u,w,(px,s,dn,sig)=native(r,inject)
        pts=peaks(a,u,w,dn,W)
        if ref is None:ref=pts
        shift,count,spread=register(pts,ref)
        b,ok=warp(a,u,w,W,shift,n)
        m,noise=robust(b[::5,::4][ok[::5,::4]])
        z[r.index]=b-m;good[r.index]=ok
        z[r.index,~ok]=0
        rows.append(dict(index=r.index,obs_id=r.obs_id,npeak=len(pts),nref=count,dx=shift[0],dy=shift[1],mederr=spread,rms=s,rms1=dn,noise=noise,sig=sig,px=px,coverage=ok.mean()))
        print('warp',r.index,count,round(spread,3),shift.round(3),round(noise,4),round(ok.mean(),4),round(time.monotonic()-ts,2),flush=True)
    qa=pd.DataFrame(rows).set_index('index').reindex(range(12)).reset_index()
    qa['mjd']=d.mjd
    return z,good,W,qa
def project(z,good,qa,clip=13.,stationary=42):
    # Project out the stationary sky *within each band*.
    # Regime of high flux or mismatch is handled separately.
    shape=z.shape
    scores=np.zeros_like(z)
    scatter=[]
    for i in [0,3,6,9]:
        obj=z[i:i+3]
        ok=good[i:i+3]
        k=ok.sum(0,dtype=np.float32)
        f=(obj*ok).sum(0)/np.maximum(k,1)
        s=np.nanmedian(qa.noise.values[i:i+3])
        # Disable exceptionally bright, undersampled stationary features,
        # which give structured subtraction residuals. Keep ordinary galaxies.
        h=(f>stationary*s)|(f<-10*s)
        block=maximum_filter(h,size=5)
        for j in range(3):
            v=i+j
            loc=ok[j]&(k>=2)&(~block)
            u=(obj[j]-f)*loc
            cal=loc[::5,::4]
            if not cal.any():scatter.append(np.nan);continue
            mu,ss=robust(u[::5,::4][cal])
            scatter.append(ss)
            scores[v]=np.clip((u-mu)/ss,-clip,clip)
            scores[v,~loc]=0
    return scores,np.array(scatter)
def save(tag):
    z,g,w,qa=create(tag)
    root=Path('runs')/tag;root.mkdir(parents=True,exist_ok=True)
    y,ss=project(z,g,qa)
    qa['diff']=ss
    qa.to_csv(root/'warps.csv',index=False)
    w.to_header().totextfile(root/'sky.hdr',overwrite=True)
    print('sky',w.wcs.crval,w.pixel_scale_matrix*3600)
    return z,g,w,qa,y
if __name__=='__main__':save(sys.argv[1])
