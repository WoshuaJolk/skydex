"""Positions of every Gaia star on each image: elliptical Moffat with the image's common shape, neighbours fitted together."""
import sys,glob,os,warnings,numpy as np,pandas as pd;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy.wcs import WCS;from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from concurrent.futures import ProcessPoolExecutor
RA,DE=257.41594959,-7.25850239;CUT=os.environ.get('CUTDIR','cut');RAD=7.5;GMAX=19.8
g=pd.read_csv('field.csv');g=g.rename(columns={'phot_g_mean_mag':'G'})
def psf(p,x,y,x0,y0):
    a,b,c,be=p;dx,dy=x-x0,y-y0;return (1+a*dx*dx+b*dy*dy+2*c*dx*dy)**-be
def one(e,p0,name):
    w=WCS(e.header);im=np.asarray(e.data,float);ny,nx=im.shape;xy=w.all_world2pix([[RA,DE]],0,quiet=True)[0]
    if not(3<xy[0]<nx-3 and 3<xy[1]<ny-3):return []
    mjd=e.header.get('MJD-OBS') or p0.get('MJD-OBS');fl=str(p0.get('FILTER') or e.header.get('HIERARCH ESO INS FILT1 NAME') or p0.get('HIERARCH ESO INS FILT1 NAME'));ex=float(p0.get('EXPTIME') or e.header.get('EXPTIME') or 0)
    mjd=float(mjd)+ex/2/86400;t=2000+(mjd-51544.5)/365.25;scale=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
    dt=t-2017.5;ra=g.ra+g.pmra.fillna(0)*dt/3.6e6/np.cos(np.radians(g.dec));de=g.dec+g.pmdec.fillna(0)*dt/3.6e6
    P=w.all_world2pix(np.column_stack([ra,de]),0,quiet=True);ok=np.isfinite(P).all(1)&(P[:,0]>6)&(P[:,0]<nx-7)&(P[:,1]>6)&(P[:,1]<ny-7);G=g[ok].reset_index(drop=True);P=P[ok]
    im[~np.isfinite(im)]=np.nan;med=np.nanmedian(im)
    sh=[]                                                            # global shift from bright stars
    for i in np.flatnonzero(G.G.between(14.5,17.5)):
        a,b=np.round(P[i]).astype(int);k=9;s=im[max(b-k,0):b+k+1,max(a-k,0):a+k+1]
        if s.shape!=(2*k+1,2*k+1) or not np.isfinite(s).all():continue
        j=np.unravel_index(s.argmax(),s.shape);sh.append((a-k+j[1]-P[i,0],b-k+j[0]-P[i,1]))
    sh=np.median(sh,0);P=P+sh;T=cKDTree(P)
    fw=[]                                                            # seeing from half-light widths of bright stars
    for i in np.flatnonzero(G.G.between(15.5,17.5)):
        a,b=np.round(P[i]).astype(int);k=12;s=im[max(b-k,0):b+k+1,max(a-k,0):a+k+1]
        if s.shape!=(2*k+1,2*k+1) or not np.isfinite(s).all():continue
        s=s-np.median(np.r_[s[0],s[-1],s[:,0],s[:,-1]]);fw.append(2*np.sqrt((s>s.max()/2).sum()/np.pi))
    fw=float(np.median(fw));r=int(np.ceil(max(1.25*fw,3)))
    def group(i,shape=None,free=False):
        x0,y0=P[i];ax,ay=int(round(x0)),int(round(y0))
        if ax-r<0 or ay-r<0 or ax+r>=nx or ay+r>=ny:return None
        Y,X=np.mgrid[ay-r:ay+r+1,ax-r:ax+r+1];D=im[ay-r:ay+r+1,ax-r:ax+r+1];m=np.hypot(X-x0,Y-y0)<=r+.3;X,Y,D=X[m],Y[m],D[m]
        if not np.isfinite(D).all() or (D==0).mean()>.2:return None
        nb=[j for j in T.query_ball_point(P[i],r+1.6*fw) if j!=i and G.G[j]<G.G[i]+3.2];nb=sorted(nb,key=lambda j:np.hypot(*(P[j]-P[i])))[:6];J=[i]+nb
        def fun(v):
            sp=(np.exp(v[-4]),np.exp(v[-3]),v[-2]*np.exp((v[-4]+v[-3])/2),v[-1]) if free else shape
            A=np.column_stack([psf(sp,X,Y,*(P[j]+v[:2])) for j in J]+[np.ones(len(X))]);c=np.linalg.lstsq(A,D,rcond=None)[0];return A@c-D,c     # neighbours keep their Gaia offset
        v0=np.zeros(2)
        if free:s0=(2**(1/3.)-1)*4/fw**2;v0=np.r_[v0,np.log(s0),np.log(s0),0,3.]
        q=least_squares(lambda v:fun(v)[0],v0,method='lm',max_nfev=80 if free else 30);rs,c=fun(q.x);dof=max(1,len(rs)-len(v0)-len(J)-1);s2=(rs**2).sum()/dof
        C=np.linalg.pinv(q.jac.T@q.jac)*s2;return q.x,c,np.sqrt(np.diag(C)),np.sqrt(s2),np.nanmax(im[ay-1:ay+2,ax-1:ax+2])
    d,_=T.query(P,2);iso=np.flatnonzero(G.G.between(14.8,17.8)&(d[:,1]>2.2*fw));o=np.argsort(np.hypot(*(P[iso]-xy).T));sp=[]
    for i in iso[o[:120]]:
        try:
            z=group(i,free=True)
            if z and 1.2<z[0][-1]<12:sp.append(z[0][-4:])
        except Exception:pass
    if len(sp)<8:return []
    m=np.median(sp,0);SH=(np.exp(m[0]),np.exp(m[1]),m[2]*np.exp((m[0]+m[1])/2),m[3]);out=[]
    for i in range(len(P)):
        if np.hypot((G.ra[i]-RA)*.992,G.dec[i]-DE)*60>RAD or not(14.5<G.G[i]<GMAX):continue
        try:z=group(i,SH)
        except Exception:z=None
        if z is None or z[1][0]<=0 or np.hypot(*z[0])>1.2*fw:continue
        X=P[i]+z[0];rd=w.all_pix2world([X],0)[0];out.append((name,t,mjd,fl,ex,fw*scale,G.source_id[i],rd[0],rd[1],z[2][0]*scale*1e3,z[2][1]*scale*1e3,z[1][0],z[3],z[4],X[0],X[1],min(X[0],nx-X[0],X[1],ny-X[1])*scale/60))
    return out
def run(f):
    n=os.path.basename(f)[:-5]
    try:
        h=fits.open(f);out=sum([one(e,h[0].header,n) for e in h if e.data is not None and e.data.ndim==2],[])
        pd.DataFrame(out,columns='img t mjd filt exp fwhm source_id ra dec ex ey flux rms peak px py edge'.split()).to_csv('meas/'+n+'.csv',index=False);return (n,len(out),out[0][3][:5],round(out[0][1],2),'fwhm',round(out[0][5],2)) if out else (n,'no coverage or no stars')
    except Exception:
        import traceback;return n,traceback.format_exc()[-300:]
if __name__=='__main__':
    assert os.path.exists('prediction_frozen.csv'),'freeze the Gaia prediction first'
    os.makedirs('meas',exist_ok=True);F=[f for f in sorted(glob.glob(CUT+'/*.fits')) if 'subaru' not in f];F=[f for f in F if not os.path.exists('meas/'+os.path.basename(f)[:-5]+'.csv')]
    with ProcessPoolExecutor(4) as p:
        for z in p.map(run,F):print(*z,flush=True)
