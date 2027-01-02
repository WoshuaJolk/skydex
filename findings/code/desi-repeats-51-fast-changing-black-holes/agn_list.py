import sys;sys.path.insert(0,'.')
import fcol,numpy as np
k='dr1/vac/dr1/agnqso/v1.0/agnqso_desi.fits'
C=['TARGETID','SURVEY','PROGRAM','Z','HALPHA_BROAD_FLUX','HALPHA_BROAD_FLUX_IVAR','HALPHA_BROAD_SIGMA','HBETA_BROAD_FLUX','HBETA_BROAD_FLUX_IVAR','HBETA_BROAD_SIGMA','OIII_5007_FLUX','OIII_5007_FLUX_IVAR','HALPHA_FLUX','NII_6584_FLUX','HBETA_FLUX']
def f(r): return (r['HALPHA_BROAD_FLUX']*np.sqrt(np.maximum(r['HALPHA_BROAD_FLUX_IVAR'],0))>5)|(r['HBETA_BROAD_FLUX']*np.sqrt(np.maximum(r['HBETA_BROAD_FLUX_IVAR'],0))>5)
a=fcol.table(k,'AUXDATA',C,f,workers=16); np.save('data/agn.npy',a); print(len(a))
b=fcol.table(k,'AGNCAT',['TARGETID','Z','OPT_UV_TYPE','AGN_MASKBITS'],lambda r:(r['OPT_UV_TYPE']>0)&(r['Z']<0.95)&(r['ZWARN']==0),workers=16); np.save('data/agntype.npy',b); print(len(b))
