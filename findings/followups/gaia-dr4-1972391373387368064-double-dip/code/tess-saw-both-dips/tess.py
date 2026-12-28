"""TESS light of the star during the double dip: each image minus the middle image, fitted with one star image, pointing shifts and a sloping sky"""
import zipfile,io,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
g=pd.read_csv('g3.csv');RA,DE=319.859783,46.676304;TID=1972391373387368064
g['F']=15000*10**(-.4*(g.phot_rp_mean_mag.fillna(g.phot_g_mean_mag-1)-10))
def run(s,bin_=.25):
    z=zipfile.ZipFile(f'tc/{s}.zip');h=fits.open(io.BytesIO(z.read([n for n in z.namelist() if n.endswith('fits')][0])));d=h[1].data;q=d['QUALITY']==0;t=d['TIME'][q].astype(float)+56999.5;x=d['FLUX'][q].astype(float);ok=np.isfinite(t)&np.isfinite(x.sum((1,2)))&(abs(x).sum((1,2))>0);t,x=t[ok],x[ok]
    w=WCS(h[2].header);px,py=w.all_world2pix(g.ra.values,g.dec.values,0);n=x.shape[1];yy,xx=np.mgrid[:n,:n]
    k=np.floor(t/bin_);u=np.unique(k);T=np.array([t[k==i].mean() for i in u]);I=np.array([np.mean(x[k==i],0) for i in u]);c=np.array([(k==i).sum() for i in u]);sky=np.median(I,(1,2))
    ref=np.median(I,0)
    # real shift of the star field: fit a common offset of the predicted places on the middle image
    def psf(a,b,sg):return np.exp(-((xx-a)**2+(yy-b)**2)/2/sg**2)/(2*np.pi*sg**2)
    dx=dy=0.;sg=.85;sc=1.   # the coordinates in the TESS header match the image (see im.py)
    print('sector',s,'images',len(t),'bins',len(u))
    gy,gx=np.gradient(ref);out={}
    for i in g[(g.source_id==TID)|((g.phot_rp_mean_mag<16.9)&(g.phot_rp_mean_mag>14))].index:
        a,b=px[i]+dx,py[i]+dy
        if not(3.5<a<n-4.5 and 3.5<b<n-4.5):continue
        X,Y=int(round(a)),int(round(b));S=(slice(Y-3,Y+4),slice(X-3,X+4));P=psf(a,b,sg)[S].ravel();A=np.c_[P,np.ones(49),xx[S].ravel()-X,yy[S].ravel()-Y,gx[S].ravel(),gy[S].ravel()]
        f=np.array([np.linalg.lstsq(A,(m-ref)[S].ravel(),rcond=None)[0][0] for m in I]);out[i]=f
    return T,out,sky,c
R={}
rows=[]
for s in(55,56):
    T,o,sky,c=run(s);i0=g.index[g.source_id==TID][0]
    print('  target expected %.0f e/s; its change, 0.25 d bins: error from scatter of steps %.1f'%(g.F[i0],np.median(abs(np.diff(o[i0])))*1.05))
    print('  controls: RP, expected e/s, scatter of the curve, scatter of steps:',[(round(g.phot_rp_mean_mag[i],1),int(g.F[i]),round(float(np.std(f)),1),round(float(np.median(abs(np.diff(f)))*1.05),1)) for i,f in o.items() if i!=i0])
    for i,f in o.items():
        for a,b,e in zip(T,f,sky):rows.append((s,g.source_id[i],round(a,3),round(b,2),int(g.F[i]),round(e,1)))
pd.DataFrame(rows,columns='sector source_id mjd df expected sky'.split()).to_csv('tess_curves.csv',index=False)
