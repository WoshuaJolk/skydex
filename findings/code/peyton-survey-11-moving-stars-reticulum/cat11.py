"""Peyton Survey, round eleven: Roman's object lists of the field in Reticulum against Euclid's positions.
usage: cat11.py KEYS.pkl EUCLID.npz OUT.npz THREADS
KEYS: dict cell -> S3 key of the mosaic. EUCLID: ra, dec (degrees) of every source of Euclid's catalog in the field.
For each source of Roman with a signal-to-noise above 10 and a magnitude below 25.0 (PSF or 0.2 arcsec aperture): the nearest Euclid source.
Kept: everything without a Euclid source within 0.25 arcsec, and everything that looks like a point."""
import sys,os,io,time,pickle,numpy as np,concurrent.futures as cf,pyarrow.parquet as pq
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data_release_1','code')); from pslib import s3get
from scipy.spatial import cKDTree
COL=['label','ra_psf','dec_psf','ra_psf_err','dec_psf_err','x_psf','y_psf','x_centroid','y_centroid','ra_centroid','dec_centroid','psf_flux','psf_flux_err','aper01_flux','aper02_flux','aper02_flux_err','aper04_flux','segment_flux','segment_area','semimajor','fwhm','ellipticity','sharpness','roundness1','is_extended','fluxfrac_radius_50','nn_distance','det_significance','warning_flags','image_flags','psf_flags','psf_gof','psf_cfit']
D=np.pi/180
def one(c):
    k=KEY[c].replace('/L3/','/L4/').replace('_coadd.asdf','_cat.parquet')
    for n in range(4):
        try:
            T=pq.read_table(io.BytesIO(s3get('stpubdata',k))); d=T.select([x for x in COL if x in T.column_names]).to_pandas().reindex(columns=COL); break
        except Exception as e:
            print("EXC",c,n,repr(e)[:300],flush=True)
            if n==3: return c,None,repr(e)[:120]
            time.sleep(1.5+2*n)
    f=np.fmax(d.psf_flux.values,d.aper02_flux.values); sn=d.aper02_flux.values/np.where(d.aper02_flux_err.values>0,d.aper02_flux_err.values,np.nan)
    q=(f>363)&(sn>10)&np.isfinite(d.ra_psf.values)&np.isfinite(d.dec_psf.values); d=d[q]
    if not len(d): return c,None,'empty'
    r0,d0=float(np.median(d.ra_psf)),float(np.median(d.dec_psf)); cd=np.cos(d0*D)
    X=np.c_[(d.ra_psf.values-r0)*cd,(d.dec_psf.values-d0)]*3600; e=(np.abs(EU[1]-d0)<.06)&(np.abs(EU[0]-r0)*cd<.06); i=np.where(e)[0]
    if len(i)<20: return c,None,'no Euclid here'
    # the small cos(dec) term over a cell of 4.6 arcmin
    E=np.c_[(EU[0][i]-r0)*np.cos(EU[1][i]*D),(EU[1][i]-d0)]*3600; X[:,0]=(d.ra_psf.values-r0)*np.cos(d.dec_psf.values*D)*3600
    t=cKDTree(E); s,j=t.query(X,k=1); ok=s<.2; dx=X-E[j]; m=np.median(dx[ok],0) if ok.sum()>50 else np.zeros(2); s,j=t.query(X-m,k=1); dx=X-m-E[j]
    d=d.assign(cell=c,sep=s,ex=dx[:,0],ey=dx[:,1],eid=i[j],mx=m[0],my=m[1],nok=int(ok.sum()))
    pt=~d.is_extended.values.astype(bool)
    return c,d[(d.sep.values>.25)|pt],(len(d),int((d.sep.values>.25).sum()),int(pt.sum()))
if __name__=='__main__':
    KEY=pickle.load(open(sys.argv[1],'rb')); z=np.load(sys.argv[2]); EU=(z['ra'],z['dec']); NT=int(sys.argv[4]); h,n=(int(x) for x in sys.argv[5].split('/')); C=sorted(KEY)[h::n]; t0=time.time(); R=[]; B={}; S=np.zeros(3,int)
    for k,c in enumerate(C):
        c,d,i=one(c)
        if d is None: B[c]=i
        else: R.append(d); S+=np.array(i)
        if k%100==99: print(k+1,'of',len(C),round(time.time()-t0),'s; sources, without Euclid, points:',S.tolist(),'failed',len(B),flush=True)
    import pandas as pd
    A=pd.concat(R,ignore_index=True); A.to_pickle(sys.argv[3]); print('DONE',len(A),S.tolist(),len(B),list(B.items())[:3],round(time.time()-t0),'s',flush=True)
