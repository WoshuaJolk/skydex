"""photometry.py OUT.csv STARS.csv IMAGE [IMAGE ...]
Adds up the light in a circle at the place of every star of STARS.csv (Gaia DR4 places, moved to the date of the image), on any image with sky coordinates:
Pan-STARRS single-exposure warps (with their mask files), CFHT MegaPrime, Isaac Newton Telescope, Palomar (PTF, ZTF).
Circle: radius 0.8 of the image sharpness (FWHM); sky from a ring of 3 to 6 FWHM without the Gaia stars in it. Error: scatter of the same measurement at 200 empty places near the star.
Nothing is scaled here; measure.py turns the raw sums into shares of normal light with the help of the comparison stars."""
import numpy as np,pandas as pd,sys,re,os,warnings
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time
warnings.filterwarnings('ignore')
STAR=441232710559724032
def load(f):
    """data (bad pixels = nan), WCS, date, band, arcsec per pixel"""
    H=fits.open(f); S=[h for h in H if h.data is not None and getattr(h.data,'ndim',0)==2]
    if '.wrp.' in f:
        h=S[0]; m=re.search(r'wrp\.([grizy])\.(\d+)_(\d+)',f); im=h.data.astype(np.float32); ms=np.nan_to_num([q.data for q in fits.open(f.replace('.fits','.mask.fits')) if q.data is not None][0]).astype(int)
        im[(ms&0x217F)!=0]=np.nan; hd=h.header; w=WCS(naxis=2); w.wcs.ctype=['RA---TAN','DEC--TAN']; w.wcs.crval=[hd['CRVAL1'],hd['CRVAL2']]; w.wcs.crpix=[hd['CRPIX1'],hd['CRPIX2']]; w.wcs.cdelt=[-abs(hd['CDELT1']),abs(hd['CDELT2'])]
        x,y=[int(round(float(v))) for v in w.all_world2pix(44.8993969,53.1795820,0)]; a,b=max(0,x-1700),max(0,y-1700); im=im[b:y+1700,a:x+1700].copy(); w.wcs.crpix=[hd['CRPIX1']-a,hd['CRPIX2']-b]; return im,w,int(m[2])+int(m[3])/1e5,m[1],.25   # 7 arcmin around the star
    best=None
    for h in S:                                             # the detector that holds the star
        w=WCS(h.header); x,y=w.all_world2pix(44.8993969,53.1795820,0); m=min(x,y,h.data.shape[1]-x,h.data.shape[0]-y)
        if best is None or m>best[0]: best=(m,h,w)
    _,h,w=best; hd=h.header; g=lambda *k:next((v for q in k for v in (hd.get(q),H[0].header.get(q)) if v is not None),None)
    mj=g('OBSMJD','MJD-OBS'); mj=float(mj) if mj is not None else Time(g('DATE-OBS') if 'T' in str(g('DATE-OBS')) else f"{g('DATE-OBS')}T{g('UTSTART','UTC-OBS')}").mjd
    im=h.data.astype(np.float32); im[im<=0]=np.nan if 'CFHT' in str(g('TELESCOP','ORIGIN')).upper() or re.search(r'\d{7}p',f) else im[im<=0]
    return im,w,mj,str(g('WFFBAND','FILTER')).strip(),np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
def places(st,w,yr):
    dt=yr-2017.5; return w.all_world2pix(st.ra+st.pmra.fillna(0)*dt/3.6e6/np.cos(np.radians(st.dec)),st.dec+st.pmdec.fillna(0)*dt/3.6e6,0)
def peaks(im):
    from scipy.ndimage import maximum_filter,uniform_filter
    b=np.nanmedian(im); s=1.4826*np.nanmedian(abs(im-b)); q=np.where(np.isfinite(im),im,b); u=uniform_filter(q,3)-b; y,x=np.where((u==maximum_filter(u,11))&(u>8*s)); o=np.argsort(-u[y,x])[:1500]; return x[o],y[o]
def align(im,x,y,G,px):
    """header places against peaks: first the common shift (up to 40 arcsec), then a plane fitted to the matched stars"""
    X,Y=peaks(im); k=(G>15)&(G<19)&(x>0)&(y>0)&(x<im.shape[1])&(y<im.shape[0]); a,b=x[k],y[k]; R=40/px; dx=(X[:,None]-a).ravel(); dy=(Y[:,None]-b).ravel(); m=(abs(dx)<R)&(abs(dy)<R); st=max(1.,.6/px); n=int(2*R/st)
    h,ex,ey=np.histogram2d(dx[m],dy[m],bins=n,range=[[-R,R]]*2); from scipy.ndimage import uniform_filter; h=uniform_filter(h,3); i=np.unravel_index(h.argmax(),h.shape); sx,sy=ex[i[0]]+st/2,ey[i[1]]+st/2
    from scipy.spatial import cKDTree; T=cKDTree(np.c_[X,Y]); cx=cy=0; A=lambda u,v:np.c_[np.ones(len(u)),(u-x.mean())/1000,(v-y.mean())/1000]; px_=np.array([sx,0,0]); py_=np.array([sy,0,0]); tol=2.5/px
    for it in range(8):
        d,j=T.query(np.c_[a+A(a,b)@px_,b+A(a,b)@py_]); ok=d<tol; px_=np.linalg.lstsq(A(a,b)[ok],(X[j]-a)[ok],rcond=None)[0]; py_=np.linalg.lstsq(A(a,b)[ok],(Y[j]-b)[ok],rcond=None)[0]; tol=max(tol*.7,.6/px)
    return x+A(x,y)@px_,y+A(x,y)@py_,(sx*px,sy*px),int(ok.sum())
def cen(im,x,y,r):
    for _ in range(5):
        i,j=int(round(x)),int(round(y)); d=im[j-r:j+r+1,i-r:i+r+1]
        if d.shape!=(2*r+1,2*r+1) or not np.isfinite(d).all(): return np.nan,np.nan
        q,p=np.mgrid[j-r:j+r+1,i-r:i+r+1]; e=np.r_[d[0],d[-1],d[:,0],d[:,-1]]; w=np.clip(d-np.median(e)-.1*(d.max()-np.median(e)),0,None)*(np.hypot(p-x,q-y)<=r)
        if w.sum()<=0: return np.nan,np.nan
        x,y=(w*p).sum()/w.sum(),(w*q).sum()/w.sum()
    return x,y
def aper(im,x,y,ra,r1,r2,sx,sy):
    """sum in a circle with soft edge minus sky; sx,sy = other stars, cut out of the ring"""
    h=int(np.ceil(r2)); i,j=int(round(x)),int(round(y)); 
    if i-h<0 or j-h<0 or i+h>=im.shape[1] or j+h>=im.shape[0]: return np.nan,np.nan
    d=im[j-h:j+h+1,i-h:i+h+1]; q,p=np.mgrid[j-h:j+h+1,i-h:i+h+1]; r=np.hypot(p-x,q-y); w=np.clip(ra+.5-r,0,1); k=(r>r1)&(r<r2)&np.isfinite(d)
    for a,b in zip(sx,sy): k&=np.hypot(p-a,q-b)>ra*2
    if k.sum()<60 or not np.isfinite(d[w>0]).all(): return np.nan,np.nan
    v=d[k]
    for _ in range(4): m=np.median(v); s=1.4826*np.median(abs(v-m)); v=v[abs(v-m)<3*s]
    return float(((d-v.mean())[w>0]*w[w>0]).sum()),float(d[w>0].max())
def one(f,st):
    im,w,mj,band,px=load(f); yr=2000+(mj-51544.5)/365.25; x,y=map(np.asarray,places(st,w,yr)); G=st.G.values; big=8/px*6
    k=(x>-40)&(y>-40)&(x<im.shape[1]+40)&(y<im.shape[0]+40); st=st[k].reset_index(drop=True); x,y,G=x[k],y[k],G[k]; t=int(st.index[st.source_id==STAR][0])
    x,y,sh,nm=align(im,x,y,G,px); D=lambda i:np.hypot(x-x[i],y-y[i])*px
    lone=[i for i in np.argsort(G) if 15.5<G[i]<18.8 and i!=t and not((D(i)>0)&(D(i)<6)&(G<G[i]+3)).any()]; r=int(np.ceil(1.8/px)); C=[]
    for i in lone[:250]:
        a,b=cen(im,x[i],y[i],r) if r<x[i]<im.shape[1]-r-1 and r<y[i]<im.shape[0]-r-1 else (np.nan,)*2
        if np.hypot(a-x[i],b-y[i])*px<1: C.append((i,a,b))
    C=np.array(C); i=C[:,0].astype(int); A=lambda u,v:np.c_[np.ones(len(u)),(u-x[t])/1000,(v-y[t])/1000,(u-x[t])**2/1e6,(v-y[t])**2/1e6,(u-x[t])*(v-y[t])/1e6]; ok=np.ones(len(i),bool)
    for _ in range(5): cx=np.linalg.lstsq(A(x[i],y[i])[ok],(C[:,1]-x[i])[ok],rcond=None)[0]; cy=np.linalg.lstsq(A(x[i],y[i])[ok],(C[:,2]-y[i])[ok],rcond=None)[0]; e=np.hypot(C[:,1]-x[i]-A(x[i],y[i])@cx,C[:,2]-y[i]-A(x[i],y[i])@cy); ok=e<max(3*np.median(e[ok]),.1)
    nx,ny=x+A(x,y)@cx,y+A(x,y)@cy; x,y=nx,ny; rms=np.sqrt(np.mean(e[ok]**2)/2)*px
    # sharpness: radius that holds half of the light within 4 arcsec would mix seeing and wings; use the half-peak width of the summed profile
    prof=[]; R=int(np.ceil(4/px)); rb=np.arange(0,4/px,.5)
    for i in lone[:80]:
        a,b=int(round(x[i])),int(round(y[i])); d=im[b-R:b+R+1,a-R:a+R+1]
        if d.shape!=(2*R+1,)*2 or not np.isfinite(d).all(): continue
        q,p=np.mgrid[b-R:b+R+1,a-R:a+R+1]; rr=np.hypot(p-x[i],q-y[i]); z=np.median(d[rr>3.2/px]); v=[np.mean((d-z)[(rr>=u)&(rr<u+1)]) if ((rr>=u)&(rr<u+1)).any() else np.nan for u in rb]; prof.append(np.array(v)/v[0] if v[0]>0 else np.full(len(rb),np.nan))
    P=np.nanmedian(prof,0); hw=np.interp(-.5,-P[:np.argmax(P<.3)+1],rb[:np.argmax(P<.3)+1]+.5); fw=2*hw; ra=max(.8*fw,1.5); r1,r2=max(3*fw,3/px),max(6*fw,6/px)
    near=lambda a,b,s=-1:[j for j in np.where(np.hypot(x-a,y-b)<r2+3*fw)[0] if j!=s]
    rng=np.random.default_rng(1); B=[]; n=0
    while len(B)<200 and n<8000:
        n+=1; a,b=x[t]+rng.uniform(-90,90)/px,y[t]+rng.uniform(-90,90)/px
        if np.hypot(x-a,y-b).min()<max(3*fw,3/px): continue
        j=near(a,b); v=aper(im,a,b,ra,r1,r2,x[j],y[j])[0]
        if np.isfinite(v): B.append(v)
    B=np.array(B); e0=1.4826*np.median(abs(B-np.median(B))) if len(B)>30 else np.nan
    O=[]
    for i in range(len(st)):
        if D(t)[i]>330: continue
        d=D(i); cont=bool(((d>0)&(d<max(2.2*fw*px,2))&(G<G[i]+3)).any()); j=near(x[i],y[i],i); F,pk=aper(im,x[i],y[i],ra,r1,r2,x[j],y[j]); O.append((os.path.basename(f),band,round(mj,5),round(yr,4),st.source_id[i],F,e0,pk,cont))
    q=O[[o[4] for o in O].index(STAR)]; hi=(B>q[5]).mean() if len(B) else np.nan
    print(f"{os.path.basename(f)[-42:]:42s} {band:8s} {yr:.3f} shift {sh[0]:+.1f} {sh[1]:+.1f} matched {nm} centring rms {rms:.3f} FWHM {fw*px:.2f} star {q[5]:.1f} +- {e0:.1f} blank median {np.median(B) if len(B) else np.nan:.1f} n {len(B)} higher {hi:.3f}",flush=True)
    return O
if __name__=='__main__':
    st=pd.read_csv(sys.argv[2]); R=[]
    for f in sys.argv[3:]:
        try: R+=one(f,st)
        except Exception as e: print(os.path.basename(f)[-42:],'not usable:',repr(e)[:110],flush=True)
    pd.DataFrame(R,columns='image band mjd year source_id sum err peak blended'.split()).to_csv(sys.argv[1],index=False)
