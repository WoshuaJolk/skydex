"""Hidden second star in an APOGEE spectrum. Data - best single-star fit = f x (companion - star), at every speed and for six companion types.
The usual leftovers of such fits are learned from similar stars (principal components) and removed; each control star is left out of its own set."""
import numpy as np,pandas as pd,os
from astropy.io import fits
from scipy.ndimage import median_filter as mf
KIND=os.environ.get('KIND','giant')     # giant or hip
D=pd.read_csv('list.csv').rename(columns={'APOGEE':'apogee_id'});D=D[D.set.isin([KIND,'c'+KIND])|D.set.str.startswith('T')];D=D[[os.path.exists(f'sp/{i}.fits') for i in D.apogee_id]].drop_duplicates('apogee_id').reset_index(drop=True)
D['set']=D.set.replace({KIND:'target','c'+KIND:'control'})
def load(i):
    h=fits.open(f'sp/{i}.fits');return h[1].data.astype(float),h[2].data.astype(float),h[3].data.astype(float)
KMS=299792.458*np.log(10)*6e-6
N=8575;SH=np.arange(-60,61)            # pixels of 4.14 km/s
S=D[D.set.isin(['target','control'])].reset_index(drop=True);X=[load(i) for i in S.apogee_id];O,E,M=(np.array([x[k] for x in X]) for k in range(3))
OK=(np.isfinite(O)&np.isfinite(E)&(E>0)&(E<.1)&(M>0)&(O>.2)&(O<1.3)).mean(0)>.9
OK[:60]=OK[-60:]=False
def hp(y):  # level out slow trends in each chip
    y=np.where(OK,y,np.nan);k=np.ones(301);g=np.isfinite(y);z=np.where(g,y,0);return np.where(g,z-np.convolve(z,k,'same')/np.maximum(np.convolve(g*1.,k,'same'),1),0)
T={}
for s,g in D[D.set.str.startswith('T')].groupby('set'):
    m=[load(i)[2] for i in g.apogee_id];T[s]=np.mean([np.where(a>0,a,1.) for a in m],0)
R=np.array([hp(np.clip(np.where(OK,o-m,0),-.15,.15)) for o,m in zip(O,M)]);ER=np.where(OK,np.clip(E,.003,None),1e9)
def temps(m):   # companion minus star, slow trend removed, for all types and speeds
    return np.array([[hp(np.roll(t,s)-m) for s in SH] for t in T.values()])
NPC=int(os.environ.get('NPC',12))
ABS=int(os.environ.get('ABS',0))   # also remove this many patterns by which the star's own model can change (temperature, gravity, metals, line width)
HM=np.array([hp(np.where(OK,m,1)) for m in M]) if ABS else None
class Star:
    def __init__(z,i,NPC=NPC):
        c=np.flatnonzero((S.set=='control')&(np.arange(len(S))!=i));z.w=1/ER[i];z.U=np.linalg.svd(R[c]*z.w,full_matrices=False)[2][:NPC]
        if ABS:
            q=HM[c]-HM[c].mean(0);u=np.linalg.svd(q*z.w,full_matrices=False)[2][:ABS];z.U=np.linalg.qr(np.r_[z.U,u,((HM[i])*z.w)[None]].T)[0].T
        A=(temps(M[i])*z.w).reshape(-1,N);A-=(A@z.U.T)@z.U;z.A=A;z.n=(A*A).sum(1)
    def search(z,r):
        y=r*z.w;y=y-z.U.T@(z.U@y);sc=1.4826*np.median(abs(y[OK]));f=(z.A@y)/z.n;return f.reshape(-1,len(SH)),(f/(sc/np.sqrt(z.n))).reshape(-1,len(SH))
