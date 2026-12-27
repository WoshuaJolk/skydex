# Measurement 2, step 1 (written by an AI agent that did not know the other results)
"""Forced PSF photometry of all HAP drizzled cut-outs on one common star list.
Steps: align -> stacks -> star list -> PSF per image -> global linear fit (all stars + smooth sky) -> table.
python -I hst_phot.py <dir of drc files> <output npz/csv prefix> [pattern of excluded files]"""
import sys,glob,os,warnings; warnings.filterwarnings('ignore')
import numpy as np, sep, scipy.sparse as sp, scipy.sparse.linalg as sla
from astropy.io import fits; from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, gaussian_filter, maximum_filter
from scipy.spatial import cKDTree
from scipy.interpolate import RectBivariateSpline
RA,DEC=50.527596,-15.410719
D,OUT=sys.argv[1],sys.argv[2]
SURV=('acs_wfc',)
files=[f for f in sorted(glob.glob(D+'/hst_*_drc.fits')) if 'acs_wfc' in f and os.path.getsize(f)>1e7]
def load(f):
    h=fits.open(f); p=h[0].header; s=h['SCI'].header; d=h['SCI'].data.astype('f8'); w=h['WHT'].data.astype('f8')
    W0=WCS(s); cx,cy=[int(round(float(v))) for v in W0.all_world2pix(RA,DEC,0)]; HC=int(os.environ.get("HC","450")); y0,x0=max(cy-HC,0),max(cx-HC,0); d=d[y0:cy+HC+1,x0:cx+HC+1].copy(); w=w[y0:cy+HC+1,x0:cx+HC+1].copy(); s['CRPIX1']-=x0; s['CRPIX2']-=y0; h.close()
    bad=~np.isfinite(d)|(w<=0); d[bad]=0
    et=s.get('EXPTIME') or p.get('EXPTIME'); 
    return dict(f=os.path.basename(f),d=d.astype('f4'),bad=bad,wcs=WCS(s),et=et,flam=s.get('PHOTFLAM',p.get('PHOTFLAM')),plam=s.get('PHOTPLAM',p.get('PHOTPLAM')),mjd=p.get('EXPSTART') or s.get('EXPSTART') or 0,filt=f.split('acs_wfc_')[1][:5].upper(),prog=os.path.basename(f).split('_')[1],vis=os.path.basename(f).split('_')[2],bunit=s.get('BUNIT'),date=p.get('DATE-OBS'))
def dets(I,thr=5):
    I['d']=I['d'].astype('f4'); b=sep.Background(I['d'].copy(order='C'),mask=I['bad'],bw=24,bh=24,fw=3,fh=3); x=(I['d']-b.back()).astype('f4'); I['sub']=x; I['rms']=b.globalrms
    g=gaussian_filter(x,0.9); s=1.4826*np.median(np.abs(g[~I['bad']]-np.median(g[~I['bad']])))
    pk=(g==maximum_filter(g,5))&(g>thr*s)&~maximum_filter(I['bad'],7); y,xx=np.nonzero(pk)
    # parabola centre on the smoothed image
    k=(y>1)&(y<g.shape[0]-2)&(xx>1)&(xx<g.shape[1]-2); y,xx=y[k],xx[k]
    l,c,r=g[y,xx-1],g[y,xx],g[y,xx+1]; dx=.5*(l-r)/(l-2*c+r); l,r=g[y-1,xx],g[y+1,xx]; dy=.5*(l-r)/(l-2*c+r)
    return np.c_[xx+dx,y+dy,c/s]
def affine(I,ref_sky,ref_xy,Rw):
    X=I['det']; pred=np.c_[I['wcs'].all_world2pix(ref_sky[:,0],ref_sky[:,1],0)]
    if pred.shape[0]==2 and pred.shape[1]!=2: pred=pred.T
    t=cKDTree(X[:,:2])
    # coarse offset from the pair histogram
    RM=45; prs=t.query_ball_point(pred,RM); dd=np.concatenate([X[p,:2]-pred[i] for i,p in enumerate(prs) if len(p)])
    H,ex,ey=np.histogram2d(dd[:,0],dd[:,1],bins=np.arange(-RM,RM+.1,.5)); H=gaussian_filter(H,1); H=H-gaussian_filter(H,8); j=np.unravel_index(H.argmax(),H.shape); o=np.array([ex[j[0]]+.25,ey[j[1]]+.25])
    A=None
    for rad in (1.5,1,.7,.5,.5):
        q=pred+o if A is None else np.c_[ref_xy,np.ones(len(ref_xy))]@A
        ds,ix=t.query(q,distance_upper_bound=rad); m=np.isfinite(ds); M=np.c_[ref_xy[m],np.ones(m.sum())]; Y=X[ix[m],:2]
        A=np.linalg.lstsq(M,Y,rcond=None)[0]; r=Y-M@A; g=(np.abs(r)<3*1.4826*np.median(np.abs(r),0)+.02).all(1); A=np.linalg.lstsq(M[g],Y[g],rcond=None)[0]
    r=(Y-M@A)[g]; return A,o,g.sum(),r.std(0)
ims=[load(f) for f in files]
for I in ims: I['det']=dets(I)
R=ims[0]; Rw=R['wcs']; b=R['det'][R['det'][:,2]>12]; rxy=b[:,:2]; rsky=np.c_[Rw.all_pix2world(rxy[:,0],rxy[:,1],0)]; rsky=rsky.T if rsky.shape[1]!=2 else rsky
print('reference',R['f'],len(rxy))
for I in ims:
    I['A'],o,n,rs=affine(I,rsky,rxy,Rw); print(I['f'][4:36],I['date'],round(float(I['et'])),I['filt'],I['bunit'],'offset',o,'n',n,'rms',rs.round(3),flush=True)
    I['nm']=n
ims=[I for I in ims if I['nm']>=150 or print('DROPPED, no match:',I['f'],I['nm'])]
yy,xx=np.mgrid[:R['d'].shape[0],:R['d'].shape[1]]; P=np.c_[xx.ravel(),yy.ravel(),np.ones(xx.size)]
for I in ims:
    q=P@I['A']; I['rs']=map_coordinates(I['sub'],[q[:,1],q[:,0]],order=3,cval=0).reshape(xx.shape).astype('f4'); s=I['rs']; I['nz']=1.4826*np.median(np.abs(s-np.median(s))); del I['sub']
ep={'10497':'2005','10711':'2005','10802':'2006','13757':'2016','15205':'2019','17907':'2025'}
for I in ims: I['ep']=ep[I['prog']]; 
for I in ims:
    if I['prog']=='15205' and I['vis'] in('05','55'): I['ep']='2018'
groups={}
for I in ims: groups.setdefault((I['ep'],I['filt']),[]).append(I)
stk={}
for k,v in groups.items():
    w=np.array([1/i['nz']**2 for i in v]); stk[k]=sum(i['rs']*ww for i,ww in zip(v,w))/w.sum()
for I in ims: I.pop('rs')
np.savez_compressed(OUT+'_stacks.npz',**{f'{k[0]}_{k[1]}':v.astype('f4') for k,v in stk.items()})
def peaks(g,thr,rad):
    s=1.4826*np.median(np.abs(g-np.median(g))); pk=(g==maximum_filter(g,rad))&(g>thr*s); y,x=np.nonzero(pk); k=(y>8)&(y<g.shape[0]-9)&(x>8)&(x<g.shape[1]-9); y,x=y[k],x[k]
    l,c,r=g[y,x-1],g[y,x],g[y,x+1]; dx=.5*(l-r)/(l-2*c+r); l,r=g[y-1,x],g[y+1,x]; dy=.5*(l-r)/(l-2*c+r); return np.c_[x+dx,y+dy,c/s]
tot=sum(gaussian_filter(v/ (1.4826*np.median(np.abs(v-np.median(v)))),.8) for v in stk.values())
L=peaks(tot,4,3); L=L[np.argsort(-L[:,2])]
for k,v in stk.items():
    q=peaks(gaussian_filter(v,.8),6,3); t=cKDTree(L[:,:2]); ds,_=t.query(q[:,:2]); new=q[ds>1.5]; L=np.r_[L,new]; print('stack',k,len(groups[k]),'peaks',len(q),'added',len(new))
tx,ty=[float(v) for v in Rw.all_world2pix(RA,DEC,0)]; ds=np.hypot(L[:,0]-tx,L[:,1]-ty); i0=ds.argmin(); print('target list entry',i0,L[i0],'distance px',ds[i0],'n stars',len(L))
# ---- PSF per image and global fit
OS=4; H=8; G=np.arange(-H*OS,H*OS+1)/OS
def evalp(T,dx,dy): return RectBivariateSpline(G,G,T,kx=3,ky=3,s=0).ev(dy,dx)
def samples(x,y,rad,shape):
    ix=np.round(x).astype(int); iy=np.round(y).astype(int); r=int(np.ceil(rad)); oy,ox=np.mgrid[-r:r+1,-r:r+1]; X=ix[:,None]+ox.ravel(); Y=iy[:,None]+oy.ravel()
    dx=X-x[:,None]; dy=Y-y[:,None]; ok=(np.hypot(dx,dy)<=rad)&(X>=0)&(Y>=0)&(X<shape[1])&(Y<shape[0]); return X,Y,dx,dy,ok
def fit(I,T,xy,rad=5.,node=16):
    ny,nx=I['d'].shape; good=~I['bad']; e=np.maximum(I['d'],0)
    var=I['rms']**2+np.maximum(gaussian_filter(I['d'],1)-np.median(I['d'][good]),0)/I['et']; W=np.where(good,1/np.sqrt(var),0)
    X,Y,dx,dy,ok=samples(xy[:,0],xy[:,1],rad,(ny,nx)); n=len(xy); v=evalp(T,dx[ok],dy[ok]); rows=(Y[ok]*nx+X[ok]); cols=np.broadcast_to(np.arange(n)[:,None],ok.shape)[ok]
    gx=np.arange(0,nx+node,node); gy=np.arange(0,ny+node,node); yi,xi=np.mgrid[:ny,:nx]; fx=xi.ravel()/node; fy=yi.ravel()/node; jx=fx.astype(int); jy=fy.astype(int); tx_=fx-jx; ty_=fy-jy; m=len(gx)
    rr=np.arange(nx*ny); S=sp.csr_matrix((np.r_[(1-tx_)*(1-ty_),tx_*(1-ty_),(1-tx_)*ty_,tx_*ty_],(np.r_[rr,rr,rr,rr],np.r_[jy*m+jx,jy*m+jx+1,(jy+1)*m+jx,(jy+1)*m+jx+1])),shape=(nx*ny,m*len(gy)))
    M=sp.hstack([sp.csr_matrix((v,(rows,cols)),shape=(nx*ny,n)),S]).tocsr(); w=W.ravel(); MW=sp.diags(w)@M; N=(MW.T@MW).tocsc(); N=N+sp.diags(np.full(N.shape[0],1e-9*N.diagonal().max())); b=MW.T@(w*I['d'].ravel())
    lu=sla.splu(N); s=lu.solve(b); model=(M@s).reshape(ny,nx); sky=(S@s[n:]).reshape(ny,nx); err=1/np.sqrt(np.maximum(N.diagonal()[:n],1e-30)); return s[:n],err,I['d']-model,sky
def buildpsf(I,T,xy,fl,err,res,nst=120):
    t=cKDTree(xy); sn=fl/err; pk=np.array([I['d'][int(np.clip(round(y),0,I['d'].shape[0]-1)),int(np.clip(round(x),0,I['d'].shape[1]-1))] for x,y in xy])
    cand=np.argsort(-sn); use=[]
    for c in cand:
        if sn[c]<25 or len(use)>=nst: break
        nb=[j for j in t.query_ball_point(xy[c],6) if j!=c]
        if len(nb) and max(fl[nb])>.15*fl[c]: continue
        if min(xy[c][0],xy[c][1],I['d'].shape[1]-1-xy[c][0],I['d'].shape[0]-1-xy[c][1])<12: continue
        use.append(c)
    use=np.array(use); X,Y,dx,dy,ok=samples(xy[use,0],xy[use,1],H-.5,I['d'].shape); resn=np.where(ok,res[np.clip(Y,0,res.shape[0]-1),np.clip(X,0,res.shape[1]-1)],0)/fl[use][:,None]
    q=np.where(ok&(np.hypot(dx,dy)<3),np.abs(resn),0).max(1); keep=q<np.median(q)*2.5; use=use[keep]; dx,dy,resn,ok=dx[keep],dy[keep],resn[keep],ok[keep]
    t2=cKDTree(np.c_[dx[ok],dy[ok]]); r=resn[ok]; gy,gx=np.meshgrid(G,G,indexing='ij'); rad=np.hypot(gx,gy); dT=np.zeros_like(T)
    near=t2.query_ball_point(np.c_[gx.ravel(),gy.ravel()],.36); dT.flat[:]=[np.median(r[n]) if len(n)>4 else 0 for n in near]
    dT=gaussian_filter(dT,.8+0*rad[0,0]); T=T+dT*(rad<H-.7); 
    # keep the core centred
    c=rad<2.5; cx=(T*gx)[c].sum()/T[c].sum(); cy=(T*gy)[c].sum()/T[c].sum(); T=RectBivariateSpline(G,G,T)(np.clip(G+cy,-H,H),np.clip(G+cx,-H,H))
    T=T/(T[rad<=4].sum()/OS**2); return T,use
def ap(d,x,y,r,sub=10):
    f,_,_=sep.sum_circle(d.copy(order='C'),x,y,r,subpix=sub); return f
rows=[]; psfs={}
for I in ims:
    xy=np.c_[L[:,:2],np.ones(len(L))]@I['A']; ny,nx=I['d'].shape; inb=(xy[:,0]>3)&(xy[:,0]<nx-4)&(xy[:,1]>3)&(xy[:,1]<ny-4); ii=np.nonzero(inb)[0]; q=xy[ii]
    gy,gx=np.meshgrid(G,G,indexing='ij'); T=(1+(gx**2+gy**2)/1.6**2)**-2.6; T/=T[np.hypot(gx,gy)<=4].sum()/OS**2
    for it in range(5):
        fl,er,res,sky=fit(I,T,q); T,use=buildpsf(I,T,q,fl,er,res)
    fl,er,res,sky=fit(I,T,q)
    # aperture correction 4 px -> 10 px on clean stars with neighbours removed
    clean=res.copy(); X,Y,dx,dy,ok=samples(q[use,0],q[use,1],H-.5,I['d'].shape); cors=[]
    for u in use:
        a4=ap(I['d']-sky,np.array([q[u,0]]),np.array([q[u,1]]),4.)[0]
        x0,y0=q[u]; Xs,Ys,dX,dY,o2=samples(np.array([x0]),np.array([y0]),5.,I['d'].shape); m=np.zeros_like(res); m[Ys[o2],Xs[o2]]=fl[u]*evalp(T,dX[o2],dY[o2]); c=res+m
        a10=ap(c,np.array([x0]),np.array([y0]),10.)[0]; a4=ap(c,np.array([x0]),np.array([y0]),4.)[0]; cors.append(a10/a4)
    ap2=ap(I['d']-sky,q[:,0],q[:,1],2.); 
    fw=2*np.sqrt((T>T.max()/2).sum()/OS**2/np.pi); j0=list(ii).index(i0) if i0 in ii else None
    # local chi of the target
    print(I['f'][4:36],I['ep'],I['filt'],'npsf',len(use),'fwhm px %.2f'%fw,'ap4->10 %.3f'%np.median(cors),'target',None if j0 is None else (round(fl[j0],4),round(er[j0],4),round(ap2[j0],4)),flush=True)
    psfs[I['f']]=T; F=np.full(len(L),np.nan); E=F.copy(); A2=F.copy(); F[ii]=fl; E[ii]=er; A2[ii]=ap2; rows.append((F,E,A2,np.median(cors)))
np.savez_compressed(OUT+'_phot.npz',L=L,i0=i0,F=np.array([r[0] for r in rows]),E=np.array([r[1] for r in rows]),A2=np.array([r[2] for r in rows]),cor=np.array([r[3] for r in rows]),f=np.array([I['f'] for I in ims]),ep=np.array([I['ep'] for I in ims]),filt=np.array([I['filt'] for I in ims]),flam=np.array([I['flam'] for I in ims],float),plam=np.array([I['plam'] for I in ims],float),mjd=np.array([I['mjd'] for I in ims],float),et=np.array([I['et'] for I in ims],float),A=np.array([I['A'] for I in ims]),sky=np.c_[Rw.all_pix2world(L[:,0],L[:,1],0)],psf=np.array([psfs[I['f']] for I in ims]))
