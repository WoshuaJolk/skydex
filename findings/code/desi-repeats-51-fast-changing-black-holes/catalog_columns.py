import sys,time;sys.path.insert(0,'.')
import fcol,numpy as np,os
P='dr1/spectro/redux/iron/zcatalog/v1/ztile-%s-cumulative.fits'
C=['TARGETID','Z','ZWARN','SPECTYPE','DELTACHI2','PETAL_LOC','FIBER','COADD_FIBERSTATUS','TARGET_RA','TARGET_DEC','LASTNIGHT','TILEID','MIN_MJD','MAX_MJD','MEAN_MJD','COADD_EXPTIME','FLUX_R','FIBERFLUX_R','FLUX_W1','FLUX_W2','MORPHTYPE','TSNR2_LRG','TSNR2_QSO','MEAN_PSF_TO_FIBER_SPECFLUX']
def f(r): return (r['Z']>0.005)&(r['Z']<0.95)&(r['SPECTYPE']!=b'STAR')&(r['OBJTYPE']==b'TGT')
for s in sys.argv[1:]:
    t=time.time()
    k=P%s; a=fcol.table(k,'ZCATALOG',C,f,workers=16)
    np.save(f'data/{s}.npy',a); print(s,len(a),round(time.time()-t),flush=True)
