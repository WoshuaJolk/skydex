"""ztf_phot.py: forced photometry on ZTF science cut-outs with an empirical star shape from field stars in each image. Fits target + catalogued neighbours + tilted plane inside 6 arcsec. Same for blank control places and constant faint stars.
-> data/ztf_forced.csv (flux in units where 25.0 mag = 1; Pan-STARRS scale through field stars, colour term of ZTF applied as linear fit per image)"""
import sys,os,glob,warnings,numpy as np,pandas as pd; warnings.simplefilter('ignore'); from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates,shift
T='./'; A,B=24.1652533,60.7990933; cd=np.cos(np.radians(B))
p=pd.read_csv(T+'data/ps1mean60.csv').replace(-999,np.nan); p=p[p.nDetections>=6][['objID','raMean','decMean','gMeanPSFMag','rMeanPSFMag','iMeanPSFMag']]; p.columns=['id','ra','de','g','r','i']; p=p.reset_index(drop=True); X=((p.ra-A)*cd*3600).values; Y=((p.de-B)*3600).values
bx,by=(24.178162-A)*cd*3600,(60.800512-B)*3600                                  # bright star, 23 arcsec east
def isolated(k,b): m=p[b].values; s=np.hypot(X-X[k],Y-Y[k]); return not ((s>.5)&(s<8)&(np.nan_to_num(m,nan=99)<m[k]+3)).any()
CAL={b:[k for k in range(len(p)) if 14.3<p[b][k]<19.2 and np.isfinite(p.g[k]-p.r[k]) and np.hypot(X[k]-bx,Y[k]-by)>22 and isolated(k,b)] for b in 'gri'}; TG=int(np.argmin(np.hypot(X,Y)))
PSFST={b:[k for k in CAL[b] if p[b][k]<18.6 and k!=TG] for b in 'gri'}
# control places: same distance from the bright star as the target, other angles, at least 5 arcsec from any PS1 source; faint constant stars
th0=np.arctan2(-by,-bx); R0=np.hypot(bx,by); BL=[]
for a in np.arange(0,360,4):
    x,y=bx+R0*np.cos(np.radians(a)),by+R0*np.sin(np.radians(a))
    if np.hypot(X-x,Y-y).min()>4.5 and (not BL or min(np.hypot(x-u,y-v) for u,v in BL)>5) and abs(x)<44 and abs(y)<44: BL.append((x,y))
r_=np.random.default_rng(3); 
while len(BL)<14:
    x,y=r_.uniform(-40,40,2)
    if np.hypot(X-x,Y-y).min()>5 and np.hypot(x-bx,y-by)>18: BL.append((x,y))
FT=[k for k in range(len(p)) if 20<p.r[k]<21.6 and np.hypot(X[k]-bx,Y[k]-by)>18 and isolated(k,'r') and max(abs(X[k]),abs(Y[k]))<42][:8]
print('calibration stars',{b:len(v) for b,v in CAL.items()},'psf stars',{b:len(v) for b,v in PSFST.items()},'blank places',len(BL),'faint stars',[(round(p.g[k],2),round(p.r[k],2)) for k in FT],flush=True)
H=9; OS=np.arange(-H,H+1)
def fit(I,V,P,x,y,nb,rad=6.):
    """linear least squares: PSF at (x,y), PSFs at nb, plane. pixels within rad"""
    xi,yi=int(round(x)),int(round(y)); 
    if not (H<=xi<I.shape[1]-H and H<=yi<I.shape[0]-H): return np.nan,np.nan,np.nan
    S=I[yi-H:yi+H+1,xi-H:xi+H+1]; v=V[yi-H:yi+H+1,xi-H:xi+H+1]; gx,gy=np.meshgrid(OS,OS); u=(np.hypot(gx-(x-xi),gy-(y-yi))<rad)&np.isfinite(S)&(v>0)
    if u.sum()<60: return np.nan,np.nan,np.nan
    C=[P(gx-(x-xi),gy-(y-yi)),np.ones_like(gx,float),gx*1.,gy*1.]+[P(gx-(a-xi),gy-(b-yi)) for a,b in nb]; M=np.array([c[u] for c in C]); w=1/v[u]; N=(M*w)@M.T
    try: c=np.linalg.solve(N,(M*w)@S[u]); E=np.linalg.inv(N)
    except np.linalg.LinAlgError: return np.nan,np.nan,np.nan
    return c[0],E[0,0]**.5,((S[u]-c@M)**2*w).sum()/(u.sum()-len(c))
def run(fn):
    h=fits.open(fn)[0]; I=h.data.astype(float); hd=h.header; b=os.path.basename(fn).split('_z')[1][0]; w=WCS(hd); x,y=w.all_world2pix(p.ra.values,p.de.values,0); ny,nx=I.shape; I[(I<-500)]=np.nan
    if np.isfinite(I).mean()<.6: return None
    sat=float(hd.get('SATURATE',45000)); I0=I.copy(); I[I>.8*sat]=np.nan; med=np.nanmedian(I); sd=1.4826*np.nanmedian(np.abs(I-med)); g=float(hd.get('GAIN',6.2)); V=np.where(np.isfinite(I),sd**2+np.maximum(I-med,0)/g,0)
    gx,gy=np.meshgrid(OS,OS); st=[]; 
    for k in PSFST[b]:
        xi,yi=int(round(x[k])),int(round(y[k])); 
        if not (H<=xi<nx-H and H<=yi<ny-H): continue
        S=I[yi-H:yi+H+1,xi-H:xi+H+1]
        if not np.isfinite(S).all(): continue
        rr=np.hypot(gx,gy); D=S-np.median(S[(rr>7.5)]); f=D[rr<4].sum()
        if f<20*sd: continue
        st.append(shift(D/f,(yi-y[k],xi-x[k]),order=3,mode='nearest'))
    if len(st)<4: return None
    q=np.median(st,0); rr=np.hypot(gx,gy); q=q-np.median(q[rr>7.5]); q[rr>8.5]=0; q/=q.sum(); P=lambda a,c: map_coordinates(q,[c+H,a+H],order=3,mode='constant',cval=0.)
    m=p[b].values; near=lambda k0x,k0y,me: [(x[j],y[j]) for j in range(len(p)) if j!=me and np.hypot(x[j]-k0x,y[j]-k0y)<8 and m[j]<21.8]
    z=[]; 
    for k in CAL[b]:
        if k==TG: continue
        f,e,c2=fit(I,V,P,x[k],y[k],near(x[k],y[k],k)); 
        if np.isfinite(f) and f>10*e: z.append((m[k]+2.5*np.log10(f),(p.g-p.r)[k],1.086*e/f,k,f))
    if len(z)<6: return None
    z=np.array(z); ct={'g':-.05,'r':.10,'i':.2}[b]; zz=z[:,0]-0*z[:,1]; good=np.ones(len(z),bool)
    for _ in range(3): 
        M=np.c_[np.ones(good.sum()),z[good,1]-.8]; c=np.linalg.lstsq(M,zz[good],rcond=None)[0] if good.sum()>=10 and np.ptp(z[good,1])>.5 else np.array([np.median(zz[good]),0]); r=zz-c[0]-c[1]*(z[:,1]-.8); s=max(1.4826*np.median(np.abs(r[good])),.005); good=np.abs(r)<4*s
    zp=c[0]; k25=10**(.4*(25-zp)); meta=dict(file=os.path.basename(fn),band=b,mjd=hd.get('OBSMJD'),field=int(os.path.basename(fn).split('_')[2]),seeing=hd.get('SEEING'),maglim=hd.get('MAGLIM'),zp=zp,zpcol=c[1],zpsd=s,nz=int(good.sum())); O=[]
    def add(kind,i,a,c_,me=None): f,e,c2=fit(I,V,P,a,c_,near(a,c_,me)); O.append(dict(kind=kind,i=i,f=f*k25,e=e*k25,chi2=c2,**meta))
    add('target',0,x[TG],y[TG],TG)
    for k in FT: add('faint',k,x[k],y[k],k)
    for k in CAL[b][:0]: pass
    for i,(u,v) in enumerate(BL): a,c_=w.all_world2pix(A+u/cd/3600,B+v/3600,0); add('blank',i,float(a),float(c_))
    for zq in z: O.append(dict(kind='cal',i=int(zq[3]),f=zq[4]*k25,e=zq[2]*zq[4]*k25/1.086,chi2=np.nan,**meta))
    return O
if __name__=='__main__':
    R=[]; F=sorted(glob.glob(T+'data/ztf/*.fits')); 
    for n,f in enumerate(F):
        try: o=run(f)
        except Exception as e: print(os.path.basename(f),repr(e)[:120]); continue
        if o: R+=o
        if n%100==0: print(n,len(F),flush=True)
    d=pd.DataFrame(R); d.to_csv(T+'data/ztf_forced.csv',index=False); print(len(d),'rows',d.file.nunique(),'images')
