"""Brightness of a star in public ATLAS cutouts (o filter), fitted together with its Gaia neighbours and the sky.
usage: python3 atlas_photometry.py STAR RA DEC      e.g.  python3 atlas_photometry.py Gaia19edi 262.009950 -29.228147      needs numpy, scipy, astropy, pandas
STAR/SITE_MJDSTART_o.fits : cutouts of 0.11 degrees from https://catch-api.astro.umd.edu/fixed?ra=..&dec=..&sources=atlas_haleakela (atlas_mauna_loa, atlas_rio_hurtado, atlas_sutherland)
STAR_gaia.tsv             : Gaia DR3 stars within 4.5 arcmin, G < 18.5 (VizieR I/355/gaiadr3): Source, RA, Dec, G, RP, BP
Stars closer than 3 arcsec to the target cannot be separated by ATLAS: their light stays in the result (Gaia19edi: a star 2.45 arcsec away, Pan-STARRS r 16.75, i 16.21).
Magnitudes are on the Gaia RP scale plus a colour term (see the printout); only changes are used in the entry."""
import glob,os,sys,warnings,logging
import numpy as np, pandas as pd
warnings.filterwarnings('ignore'); logging.disable(50)
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
N,RA,DE=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); G=[]
fl=lambda s: float(s) if s.strip() else np.nan
for l in open(f'{N}_gaia.tsv'):
    q=l.rstrip('\n').split('\t')
    try: G.append((float(q[1]),float(q[2]),float(q[3]),fl(q[4]),fl(q[5])))
    except (ValueError,IndexError): pass
ra,de,g,rp,bp=np.array(G).T; rp=np.where(np.isfinite(rp),rp,g-1.4); col=bp-rp; cd=np.cos(np.radians(DE))
r0=np.hypot((ra-RA)*cd,de-DE)*3600; ME=int(np.argmin(r0)); CLOSE=[i for i in range(len(ra)) if i!=ME and r0[i]<3]
sep=lambda i: np.hypot((ra-ra[i])*cd,de-de[i])*3600
COMP=[i for i in np.where((rp>11.8)&(rp<14.6)&(r0>25)&np.isfinite(col))[0] if not ((sep(i)>.1)&(sep(i)<9)&(rp<rp[i]+1.8)).any()]
shape=lambda dx,dy,p:(1+np.maximum(p[0]*dx*dx+p[1]*dy*dy+2*p[2]*dx*dy,0))**-p[3]
def measure(f):
    h=fits.open(f)[0]; D=h.data.astype(float); n,m=D.shape; X,Y=WCS(h.header).all_world2pix(ra,de,0); sky=np.median(D); rms=1.4826*np.median(abs(D[D<sky]-sky)); C=[i for i in COMP if 9<X[i]<m-10 and 9<Y[i]<n-10]; B={}
    for i in C+[ME]:
        cx,cy=int(round(X[i])),int(round(Y[i])); s=(slice(cy-6,cy+7),slice(cx-6,cx+7)); yy,xx=np.mgrid[s]; Z=D[s]; up=np.clip(Z-sky,0,None)
        near=[j for j in range(len(ra)) if j!=i and not (i==ME and j in CLOSE) and abs(X[j]-X[i])<9 and abs(Y[j]-Y[i])<9 and rp[j]<16.6]
        B[i]=xx,yy,Z,np.sqrt(rms**2+up/2+(.015*up)**2),near
    def lin(i,p,full=False):
        xx,yy,Z,v,near=B[i]; A=np.array([shape(xx-X[j]-p[4],yy-Y[j]-p[5],p).ravel() for j in [i]+near]+[np.ones(Z.size)]).T/v.ravel()[:,None]; z=Z.ravel()/v.ravel(); c=np.linalg.lstsq(A,z,rcond=None)[0]; return (c,np.linalg.pinv(A.T@A)) if full else z-A@c
    use=[i for i in sorted(C,key=lambda i:rp[i]) if B[i][2].max()<30000][:10]
    if len(use)<5: return []
    p=least_squares(lambda p:np.clip(np.concatenate([lin(i,p) for i in use]),-8,8),[.25,.25,0,3.,0,0],bounds=([.01,.01,-1,1.3,-1.6,-1.6],[3,3,1,9,1.6,1.6]),max_nfev=25).x; det=p[0]*p[1]-p[2]**2
    if det<=0: return []
    area=np.pi/(p[3]-1)/np.sqrt(det); o=[]
    for i in [ME]+C: c,V=lin(i,p,True); o.append((os.path.basename(f),i,c[0]*area,V[0,0]**.5*area,B[i][2].max()))
    return o
d=pd.DataFrame([r for f in sorted(glob.glob(f'{N}/*.fits')) for r in measure(f)],columns='img star F e pk'.split()); d['m']=np.where(d.F>0,-2.5*np.log10(d.F.clip(lower=1e-9)),np.nan)
P=d[(d.star!=ME)&(d.pk<35000)].pivot_table(index='img',columns='star',values='m'); P=P.loc[:,P.notna().mean()>.6]; M=P.sub(P.median(axis=1),axis=0).median()
for _ in range(15): z=P.sub(M).median(axis=1); M=P.sub(z,axis=0).median()
sc=1.4826*(P.sub(z,axis=0)-M).abs().median(); k=[i for i in P if sc[i]<.06]; z=P[k].sub(M[k]).median(axis=1); sd=1.4826*(P[k].sub(z,axis=0)-M[k]).abs().median(axis=1)
A=np.array([np.ones(len(k)),col[k]],float).T; y=M[k].values.astype(float)-rp[k]; w=np.ones(len(k),bool)
for _ in range(5): c=np.linalg.lstsq(A[w],y[w],rcond=None)[0]; q=y-A@c; w=abs(q)<3*1.4826*np.median(abs(q-np.median(q)))+.02
print(N,'comparison stars',len(k),'| magnitude = RP + %.3f (BP - RP)'%c[1],'| scatter %.3f'%np.std(q[w]))
S=d[d.star==ME].set_index('img'); S['sd']=sd; S['n']=P[k].notna().sum(axis=1); S['mag']=S.m-z-c[0]; S['err']=np.hypot(1.0857*S.e/S.F,S.sd/np.sqrt(S.n)); S=S[(S.n>=6)&(S.sd<.08)&(S.F>0)]
S['mjd']=[float(i.split('_')[1])+15/86400 for i in S.index]; S['site']=[{'hko':'Haleakala','mlo':'Mauna Loa','rio':'Rio Hurtado','sut':'Sutherland'}[i.split('_')[0]] for i in S.index]; S['star']=N
S.sort_values('mjd')[['star','mjd','site','mag','err','n']].to_csv(f'atlas_{N}.csv',index=False,float_format='%.4f'); print(len(S),'images')
