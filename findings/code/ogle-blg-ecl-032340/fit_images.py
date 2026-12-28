"""fit_images.py out.json N I file...: program 4. Brightness of the star and of every other star in a 45 arcsec box of a DECam image (one detector, instrument-calibrated "ooi" file from the NOIRLab archive; names in frames.csv).
All Gaia DR4 stars, and one star 0.9 arcsec south that Gaia does not list, are fitted at once at fixed places. Star image = two elliptical Moffat profiles with a common centre, fitted to the same box. Free: brightness of every star, tilted sky, one shift of the whole star list.
N I: do every N-th file from the I-th on (use 1 0 for all). Then run combine.py. Needs numpy, scipy, astropy."""
import sys,csv,numpy as np
from astropy.io import fits; from astropy.wcs import WCS
from scipy import sparse; from scipy.sparse.linalg import spsolve; from scipy.optimize import least_squares
RA0,DE0=263.4961131366919,-28.45943597488291; T=4060399684359090688; N=4060399688724744192; SX=(263.49617633,-28.45965820); H=85; R=16
G=[r for r in csv.DictReader(open('gaia_stars.csv')) if float(r['phot_g_mean_mag'] or 99)<21.4]
gi=np.array([int(r['source_id']) for r in G]); v=lambda k,d:np.array([float(r[k] or d) for r in G]); ra,de,pr,pd,g=v('ra',0),v('dec',0),v('pmra',-3),v('pmdec',-5),v('phot_g_mean_mag',99); rp=v('phot_rp_mean_mag',99)
def psf(p,dx,dy): q=p[0]*dx*dx+p[1]*dy*dy+p[2]*dx*dy; return (1+q)**-p[3]+p[4]*(1+q*p[5])**-2.
def one(fn):
    h=fits.open(fn); D=h[1].data.astype(float); q=h[1].header; w=WCS(q); mjd=h[0].header['MJD-OBS']+h[0].header['EXPTIME']/172800; dt=(mjd-57936)/365.25; out=[]
    X0,Y0=w.all_world2pix(RA0,DE0,0); x0,y0=int(round(float(X0)))-H,int(round(float(Y0)))-H; a0,b0=max(0,x0),max(0,y0); im=D[b0:y0+2*H+1,a0:x0+2*H+1]; ny,nx=im.shape
    if min(ny,nx)<100: return []
    sat=.7*min(q.get('SATURATE',4e4),q.get('SATURATA',4e4)); bad=~np.isfinite(im)|(im>sat)|(im<=0); from scipy.ndimage import binary_dilation; bad=binary_dilation(bad,iterations=2); im=np.where(np.isfinite(im),im,0)
    sky=np.percentile(im[~bad],15); d=np.diff(im,axis=1)[(im[:,1:]<np.percentile(im,25))]; rms=1.4826*np.median(abs(d-np.median(d)))/2**.5; gain=sky/rms**2
    for extra in (1,0):
        A=np.r_[ra+pr*dt/3.6e6/np.cos(np.radians(DE0)),[SX[0]]*extra]; B=np.r_[de+pd*dt/3.6e6,[SX[1]]*extra]; I=np.r_[gi,np.ones(extra,dtype=np.int64)]; x,y=w.all_world2pix(A,B,0); x=x-a0; y=y-b0; k=(x>-8)&(x<nx+8)&(y>-8)&(y<ny+8); x,y,I=x[k],y[k],I[k]
        Yy,Xx=np.mgrid[0:ny,0:nx]; sk=np.stack([np.ones(im.size),(Xx.ravel()-nx/2)/nx,(Yy.ravel()-ny/2)/ny],1); wt=1/(np.maximum(im,sky)/gain+(.02*np.maximum(im-sky,0))**2); wt[bad]=0; W=wt.ravel().copy(); gr=np.arange(-R,R+1)
        idx=[]
        for a,b in zip(x,y):
            X,Y=np.meshgrid(gr+int(round(a)),gr+int(round(b))); m=(X>=0)&(X<nx)&(Y>=0)&(Y<ny); idx.append((X[m],Y[m]))
        J=np.concatenate([np.full(len(i[0]),j) for j,i in enumerate(idx)]); PX=np.concatenate([i[0] for i in idx]); PY=np.concatenate([i[1] for i in idx]); rows=PY*nx+PX
        def model(p,full=False):
            V=psf(p,PX-x[J]-p[6],PY-y[J]-p[7]); M=sparse.hstack([sparse.csr_matrix((V,(rows,J)),shape=(im.size,len(x))),sparse.csr_matrix(sk)]).tocsr(); S=M.multiply(np.sqrt(W)[:,None]).tocsr(); L=(S.T@S+sparse.diags(np.r_[np.full(len(x),1e-9),0,0,0])).tocsc(); s=spsolve(L,S.T@(im.ravel()*np.sqrt(W)))
            return (s,M,L) if full else np.sqrt(W)*(M@s-im.ravel())
        fw=float(q.get('FWHM',4.5)) or 4.5; s2=4*(2**(1/3)-1)/fw**2
        if extra: p=np.array([s2,s2,0,3.,.02,.15,0,0])
        for it in range(2):
            r=least_squares(model,p,x_scale=np.array([s2/5,s2/5,s2/5,.5,.02,.1,.3,.3]),diff_step=1e-3,bounds=([s2/20,s2/20,-s2*3,1.5,0,.01,-4,-4],[s2*20,s2*20,s2*3,12,.3,1,4,4]),loss='soft_l1',max_nfev=12); p=r.x
            if it==0: res=model(p); W=np.where(abs(res)>7,0,W)
        s,M,L=model(p,True); cov=np.sqrt(np.maximum(sparse.linalg.inv(L).diagonal(),0)); norm=sum(psf(p,*np.meshgrid(gr,gr)).ravel()); chi=np.mean(model(p)[W>0]**2)
        F=dict(zip(I.tolist(),s[:len(x)]*norm)); E=dict(zip(I.tolist(),cov[:len(x)]*norm*max(1,chi)**.5)); fwhm=2*np.sqrt((2**(1/p[3])-1)/np.sqrt(p[0]*p[1]-p[2]**2/4))
        out.append((fn,mjd,fn.split('_ooi_')[1][0],extra,fwhm,chi,p[6],p[7],F,E))
    return out
if __name__=='__main__':
    import json,os
    o=open(sys.argv[1],'a'); done={l.split('"')[3] for l in open(sys.argv[1])} if os.path.exists(sys.argv[1]) else set(); n,i=int(sys.argv[2]),int(sys.argv[3])
    for f in sorted(sys.argv[4:])[i::n]:
        b=os.path.basename(f)
        if b in done: continue
        try:
            for r in one(f): o.write(json.dumps(dict(file=b,mjd=r[1],band=r[2],extra=r[3],fwhm=r[4],chi=r[5],dx=r[6],dy=r[7],F={str(k):round(v,2) for k,v in r[8].items()},E={str(k):round(v,2) for k,v in r[9].items() if k in(T,N,1)}))+'\n'); o.flush()
        except Exception as ex: print('fail',b,ex,flush=True)
