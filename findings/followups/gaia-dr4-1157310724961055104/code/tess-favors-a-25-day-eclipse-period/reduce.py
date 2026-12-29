"""Reduce a 17x17 MAST TESScut and four ESA DataLink ZIPs. See README.md."""
import io, zipfile
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS

sid=1157310724961055104
def epochs(kind):
    df=pd.read_csv('EPOCH_'+kind+'.zip')
    assert (df.source_id==sid).all()
    return df
def btjd(day):
    return Time(np.asarray(day)+2455197.5,format='jd',scale='tcb').tdb.jd-2457000
def save(df,name):
    df.to_csv(name+'.csv',index=False,float_format='%.10f')
def vals(s):
    return np.array([float(x) if x.strip().lower() not in ('','null','nan') else np.nan for x in s.strip('()').split(',')])
g=epochs('PHOTOMETRY').sort_values('g_obs_time')
g['t']=btjd(g.g_obs_time)
save(g[['transit_id','t','g_mag','g_flux','g_flux_error','bp_mag','rp_mag']],'phot')
rv=epochs('PARAMETERS_RVS_SINGLE')
rv=rv.loc[rv.rv_validity_flag & rv.radial_velocity.notna()].copy()
rv['t']=btjd(rv.obs_time_rv+rv.obs_time_bary_corr/86400e9)
save(rv[['transit_id','t','radial_velocity','radial_velocity_error','outlier_status']],'rv')
n=epochs('FLAGS_NSS')
assert not n.rv_used.any()
flags=dict(zip(n.transit_id,n.al_ccd_used))
al=[]
for a in epochs('ASTROMETRY').itertuples():
    if a.transit_id not in flags: continue
    k=np.array([v.strip()=='true' for v in flags[a.transit_id].strip('()').split(',')])
    if not k.any(): continue
    w,err,t,theta=[vals(v)[k] for v in (a.centroid_pos_al,a.centroid_pos_error_al,a.obs_time_tcb,a.scan_pos_angle)]
    wt=err**-2
    mean=lambda v: np.average(v,weights=wt)
    al.append([a.transit_id,btjd((mean(t)+a.obs_time_bary_corr)/86400e9),mean(w),wt.sum()**-.5,
               mean(np.unwrap(np.deg2rad(theta))),a.parallax_factor_al,len(w)])
save(pd.DataFrame(al,columns='transit_id t w err theta pf nccd'.split()).sort_values('t'),'position')

z=zipfile.ZipFile('s51.zip')
h=fits.open(io.BytesIO(z.read(next(name for name in z.namelist() if name.endswith('.fits')))))
d=h[1].data
f=d['FLUX'].astype(float)
ok=np.isfinite(d['TIME']) & np.isfinite(f).all(axis=(1,2)) & (f[:,0,0]!=0)
t,q,f=d['TIME'][ok].astype(float),d['QUALITY'][ok].astype(int),f[ok]
assert h[1].header['TIMESYS']=='TDB' and h[1].header['BJDREFI']==2457000 and f.shape[1:]==(17,17)
# Fixed sky mask, robust spatial plane, no correction based on the target time series.
y,x=np.indices((17,17))
A=np.stack([np.ones_like(x),x-8,y-8],axis=-1)
med=np.median(f[q==0],axis=0)
sky=(med<np.percentile(med,40)) & ((x-9)**2+(y-8)**2>12)
Z=f[:,sky]
X=A[sky]
for _ in range(3):
    if _==0: co=np.linalg.lstsq(X,Z.T,rcond=None)[0].T
    r=Z-co@X.T
    good=np.abs(r-np.median(r,axis=1)[:,None])<4*np.maximum(np.median(np.abs(r),axis=1)[:,None],1)
    co=np.linalg.solve(np.einsum('ni,ij,ik->njk',good,X,X),((Z*good)@X)[...,None])[...,0]
F=f-(co@A.reshape(-1,3).T).reshape(f.shape)
def ap(i,j):
    return F[:,j-1:j+2,i-1:i+2].sum(axis=(1,2))
o=pd.DataFrame(dict(t=t.round(7),q=q,sky=co[:,0],target=ap(9,8),core=F[:,8:10,9].sum(1),
                    a=ap(6,11),b=ap(4,8),c=ap(6,6)))
o.round(dict(t=7,**{k:3 for k in list(o)[2:]})).to_csv('tess.csv',index=False)
# Cutout coordinates are zero based. Propagate the Gaia position from J2017.5.
field=pd.read_csv('allfield.csv')
tar=field[field.source_id==sid].iloc[0]
dt=Time(t.mean()+2457000,format='jd',scale='tdb').jyear-2017.5
target=WCS(h[2].header,naxis=2).all_world2pix(tar.ra+dt*tar.pmra/3.6e6/np.cos(np.deg2rad(tar.dec)),tar.dec+dt*tar.pmdec/3.6e6,0)
print('Predicted pixel',target)
images=[]
for label,t0,inner,edge in [('deep',2714.989,.025,.11),('possible',2698.405,.05,.18)]:
    for width in [.32,.46]:
        k=(np.abs(t-t0)>edge)&(np.abs(t-t0)<width)&np.isin(q,[0,2048])
        m=(np.abs(t-t0)<inner)&np.isin(q,[0,2048])
        L=np.column_stack((np.ones_like(t),t-t0))
        baseline=np.linalg.lstsq(L[k],F[k].reshape(k.sum(),-1),rcond=None)[0]
        loss=(L[m]@baseline).mean(axis=0).reshape(17,17)-F[m].mean(axis=0)
        images.append(pd.DataFrame(dict(event=label,width=width,x=x.ravel(),y=y.ravel(),loss=loss.ravel().round(4),
                                        x0=round(float(target[0]),5),y0=round(float(target[1]),5))))
pd.concat(images).to_csv('difference.csv',index=False)
