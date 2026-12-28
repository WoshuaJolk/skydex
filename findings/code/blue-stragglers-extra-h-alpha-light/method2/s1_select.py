import fitsio, numpy as np, pandas as pd
fn='mwsall-pix-iron.fits'  # DESI DR1 stellar catalogue
f=fitsio.FITS(fn)
def nat(a): return a.astype(a.dtype.newbyteorder('=')) if a.dtype.byteorder=='>' else a
c=['TEFF','LOGG','FEH','SN_R','SN_B','RVS_WARN','RR_SPECTYPE','PRIMARY','SUCCESS']
r=f['RVTAB'].read(columns=c)
sp=np.char.strip(r['RR_SPECTYPE'].astype(str))
base=(r['TEFF']>=6800)&(r['TEFF']<=9500)&(r['FEH']<-1)&(r['SN_R']>10)
print('teff/feh/sn',base.sum(),'primary',(base&r['PRIMARY']).sum(),'warn0',(base&r['PRIMARY']&(r['RVS_WARN']==0)).sum(),'star',(base&r['PRIMARY']&(r['RVS_WARN']==0)&(sp=='STAR')).sum())
m=base&r['PRIMARY']&(r['RVS_WARN']==0)&(sp=='STAR')
ix=np.where(m)[0]
rv=f['RVTAB'].read(rows=ix,columns=['VRAD','VRAD_ERR','TEFF','LOGG','FEH','ALPHAFE','TEFF_ERR','LOGG_ERR','FEH_ERR','VSINI','CHISQ_TOT','CHISQ_C_TOT','SN_B','SN_R','SN_Z','RR_SPECTYPE','TARGETID','TARGET_RA','TARGET_DEC','HEALPIX','SURVEY','PROGRAM'])
g=f['GAIA'].read(rows=ix,columns=['SOURCE_ID','RA','DEC','PARALLAX','PARALLAX_ERROR','PMRA','PMDEC','RUWE','PHOT_G_MEAN_MAG','PHOT_BP_MEAN_MAG','PHOT_RP_MEAN_MAG','PHOT_BP_RP_EXCESS_FACTOR','PHOT_VARIABLE_FLAG','L','B'])
fm=f['FIBERMAP'].read(rows=ix,columns=['EBV','COADD_NUMEXP','COADD_NUMNIGHT','COADD_FIBERSTATUS','FLUX_G','FLUX_R','FLUX_Z','FLUX_W1','FLUX_W2'])
d={}
for a in (rv,g,fm):
    for n in a.dtype.names:
        x=nat(a[n]); d[n if n not in d else n+'_2']=np.char.strip(x.astype(str)) if x.dtype.kind in 'SU' else x
df=pd.DataFrame(d); df=df[df.TARGETID.duplicated()==False]
df['row']=ix[:len(df)] if len(df)==len(ix) else -1
df.to_parquet('data/sample.parquet'); print(len(df)); print(df.describe().T.to_string())
print(df.groupby(['SURVEY','PROGRAM']).size())
print(np.histogram(df.LOGG,bins=np.arange(0,6.6,0.25)))
print('dup gaia',(df.SOURCE_ID.duplicated()&(df.SOURCE_ID>0)).sum())
