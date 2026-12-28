"""ZTF images: light at the star (A) and at the Pan-STARRS neighbour 1.55 arcsec west (B), both fitted at fixed places in every image.
Star shape from field stars. All images are put on one scale with field stars. Same fit on field stars with a made-up B."""
import glob,json,sys,numpy as np,warnings;warnings.filterwarnings('ignore')
from multiprocessing import Pool
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
def fv(s):
    try:return float(s)
    except ValueError:return np.nan
T=open('field_oph.tbl').read().split('\n');hd=[c.strip() for c in [l for l in T if l[:1]=='|'][0].strip().strip('|').split('|')];S=[dict(zip(hd,map(fv,l.split()))) for l in T if l and l[0] not in'\\|']
RA=np.array([s['ra'] for s in S]);DE=np.array([s['dec'] for s in S]);G=np.array([s['phot_g_mean_mag'] for s in S]);RP=np.array([s['phot_rp_mean_mag'] for s in S]);cd=np.cos(np.radians(9.66288))
i0=int(np.argmin(np.hypot((RA-263.00261)*cd,DE+9.66288)));sep=np.hypot((RA[:,None]-RA)*cd,DE[:,None]-DE)*3600;R=7
BX,BY=-1.59,.31  # B minus A, arcsec east and north, from the Pan-STARRS stack list
CT=[i for i in range(len(S)) if i!=i0 and 17<G[i]<18.6 and sep[i,i0]<48 and all(G[j]>G[i]+2 for j in range(len(S)) if j!=i and sep[i,j]<3.5)and all(G[j]>G[i]-1.5 for j in range(len(S)) if j!=i and sep[i,j]<7)]
def mof(x,y,p):return (1+p[0]*x*x+p[1]*y*y+p[2]*x*y)**-p[3]
def run(f):
    h=fits.open(f)[0];d=h.data.astype(float);w=WCS(h.header);sky=np.nanmedian(d);sg=1.48*np.nanmedian(abs(d-sky));px,py=w.all_world2pix(RA,DE,0);M=np.linalg.inv(w.pixel_scale_matrix*3600);yy,xx=np.mgrid[:d.shape[0],:d.shape[1]];K=d.shape
    inn=lambda i,r=R:r<px[i]<K[1]-r-1 and r<py[i]<K[0]-r-1
    def cut(i):X,Y=int(round(px[i])),int(round(py[i]));s=np.s_[Y-R:Y+R+1,X-R:X+R+1];return xx[s],yy[s],d[s]
    st=[i for i in np.argsort(G) if inn(i) and 14.3<G[i]<17.6 and i!=i0 and all(G[j]>G[i]+2.5 for j in range(len(S)) if j!=i and sep[i,j]<6)][:12]
    if len(st)<4 or not inn(i0):return None
    W=lambda c:1/np.sqrt(sg**2+np.clip(c-sky,0,None)/6+(.02*np.clip(c-sky,0,None))**2).ravel()
    def nb(i):return [j for j in range(len(S)) if j!=i and sep[i,j]<(R+4) and G[j]<20.9]
    def fit(i,O,P,extra=()):
        X,Y,c=cut(i);A=[mof(X-px[j]-O[0],Y-py[j]-O[1],P).ravel() for j in [i]+nb(i)]
        for e in extra:q=M@np.array(e);A.insert(1,mof(X-px[i]-O[0]-q[0],Y-py[i]-O[1]-q[1],P).ravel())
        A=np.array(A+[np.ones(c.size)]).T;w_=W(c);ok=np.isfinite(c.ravel());A,w_,v=A[ok],w_[ok],c.ravel()[ok];q=np.linalg.lstsq(A*w_[:,None],v*w_,rcond=None)[0];return q,(v-A@q)*w_
    s=least_squares(lambda v:np.concatenate([np.clip(fit(i,v[:2],v[2:])[1],-6,6) for i in st]),[0,0,.25,.25,0,2.5],bounds=([-2,-2,.01,.01,-.5,1.3],[2,2,3,3,.5,10]));O,P=s.x[:2],s.x[2:]
    out=dict(f=f,ph=f.split('/')[1].split('_')[0],b=f.split('/')[-1].split('_')[1],mjd=h.header['OBSMJD'],fw=2*np.sqrt((2**(1/P[3])-1)/np.sqrt(P[0]*P[1]))*1.01)
    out['ref']={int(i):float(fit(i,O,P)[0][0]) for i in st+[c for c in CT if inn(c)]}
    out['one']=float(fit(i0,O,P)[0][0]);out['c1']=float((fit(i0,O,P)[1]**2).sum())
    q,r=fit(i0,O,P,[(BX,BY)]);out['A'],out['B'],out['c2']=float(q[0]),float(q[1]),float((r**2).sum());q,r=fit(i0,O,P,[(-BX,-BY)]);out['Am'],out['Bm'],out['c2m']=float(q[0]),float(q[1]),float((r**2).sum())
    q=[fit(i0,O,P,[(a,b)]) for a,b in((0,1.6),(0,-1.6))];out['others']=[float(x[0][1]) for x in q]
    out['ctl']={int(i):[float(v) for v in fit(i,O,P,[(BX,BY)])[0][:2]] for i in CT if inn(i)}
    return out
if __name__=='__main__':
    with Pool(8) as p:json.dump([o for o in p.map(run,sorted(glob.glob(sys.argv[1]+'/*.fits')),chunksize=4) if o],open(sys.argv[2],'w'))
