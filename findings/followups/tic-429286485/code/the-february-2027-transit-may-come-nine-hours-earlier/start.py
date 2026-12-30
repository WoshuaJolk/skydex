# end of the transit at the start of sector 36, with 140 neighbour stars taking out the settling of the telescope
import glob,numpy as np, tt as T
from astropy.io import fits
def load(f):
    h=fits.open(f); d=h[1].data; return (h[0].header['CAMERA'],h[0].header['CCD']),d['CADENCENO'],d['TIME'],d['SAP_FLUX'].astype(float),d['QUALITY']
k0,c0,t0,f0,q0=load('lc/TESS-SPOC_36_600.fits'); w=np.isfinite(t0)&(t0<t0[np.isfinite(t0)][0]+.42)&np.isfinite(f0); cad=c0[w]; t=t0[w]; print('points',len(t),'from %.4f'%t[0],'camera and CCD',k0)
S=[]
for f in sorted(glob.glob('nb/*')):
    k,c,tt,y,q=load(f)
    if k!=k0: continue
    m=dict(zip(c,y)); y=np.array([m.get(a,np.nan) for a in cad])
    if np.isfinite(y).all() and np.median(y)>0: S.append(y/np.median(y)-1)
S=np.array(S); y=f0[w]/np.median(f0[w])-1; r=S-np.median(S,0); s=1.4826*np.median(abs(np.diff(S,axis=1)),1); S=S[s<np.percentile(s,85)]; print(len(S),'neighbours on the same detector')
sh=(.00185,.139,.15)
def fit(y,B,mid,free=False):   # depth of the transit template with a given middle
    g=T.trap(t,mid,1.,sh[1],sh[2],600)-1; x=(t-t.mean())/.2; M=np.column_stack([np.ones(len(t)),x,x*x,B.T,g]); c=np.linalg.lstsq(M,y,rcond=None)[0]; return c[-1],(y-M@c).std()
def comps(X,n): X=X-X.mean(1)[:,None]; X=X/X.std(1)[:,None]; return np.linalg.svd(X,full_matrices=False)[2][:n]
for n in(2,4,6):
    print('with %d shared trends:'%n)
    for nm,mid in(('1070 d pattern',2280.8674),('1358 d pattern',2280.8593),('1581 d pattern',2280.8543)):
        d,z=fit(y,comps(S,n),mid); N=np.array([fit(S[i],comps(np.delete(S,i,0),n),mid)[0] for i in range(len(S))]); sc=1.4826*np.median(abs(N-np.median(N))); I=np.array([fit(S[i]-0+sh[0]*(T.trap(t,mid,1.,sh[1],sh[2],600)-1),comps(np.delete(S,i,0),n),mid)[0] for i in range(len(S))])
        print('   %s: depth found %.0f ppm (expected 1850); neighbours without transit %.0f +- %.0f, with a planted one %.0f; neighbours at or above our star %.0f%%; share at or below when planted %.0f%%'%(nm,d*1e6,np.median(N)*1e6,sc*1e6,np.median(I)*1e6,100*(N>=d).mean(),100*(I<=d).mean()))
