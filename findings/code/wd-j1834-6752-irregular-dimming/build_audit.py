"""Combine identical transit IDs from Gaia DR4 epoch photometry, detector data and astrometry."""
import numpy as np, pandas as pd, sys, warnings
from pathlib import Path
from astropy.io import fits
from astropy.io.votable import parse
if len(sys.argv)!=4:
    raise SystemExit("Usage: python3 build_audit.py astrometry.fits ccd.vot new-directory")
astro,detectors,base=map(Path,sys.argv[1:])
base.mkdir(parents=True,exist_ok=True)
d=Path(__file__).resolve().parent
g=pd.read_csv(d/'gaia_epochs.csv').sort_values('g_obs_time').reset_index(drop=True)
b=pd.read_csv(d/'wd_j1834-6752_brightness.csv')
b=b[b['filter']=='G'].sort_values('mjd_barycentric').reset_index(drop=True)
w=6433161479496767488
nb=6433161479496767616
g['G_relative']=g.g_flux/g.g_flux.median()
assert np.max(abs(b.level-g.G_relative))<.00051
g['date']=b.date
g['RP_relative']=g.rp_flux/g.rp_flux.median()
g['fov']=1+((g.transit_id.values>>15)&3)
with fits.open(astro) as h:
    t=h[1].data
    data=pd.DataFrame({'transit_id':t['transit_id'].astype('int64'),'scan_angle_deg':[np.median(x[np.isfinite(x)]) if np.any(np.isfinite(x)) else np.nan for x in t['scan_pos_angle']],'astrometry_flags_unsigned':t['transit_proc_flags'].astype('uint16'),'astrometry_al_used':[sum(x) for x in t['used_by_agis_al']],'blended':t['blended'].astype('bool'),'multipeak':t['multipeak'].astype('bool')})
g=g.merge(data,on='transit_id',how='left',validate='one_to_one')
assert len(g)==151 and g.astrometry_flags_unsigned.notna().all()
g['attitude_flag']=(g.astrometry_flags_unsigned.to_numpy()&32768)>0
a=parse(detectors,verify='ignore').get_first_table().to_table(use_names_over_ids=True)
a=a[np.isin(a['source_id'],[w,nb])]
def vals(k):return np.array([np.ma.asarray(x,dtype=float).filled(np.nan) for x in a[k]])
with warnings.catch_warnings():
    warnings.simplefilter("ignore", category=RuntimeWarning)
    ccd=vals('af_flux')
    f=np.nanmedian(ccd,axis=1)
    t=np.nanmean(vals('af_obs_time'),axis=1)
ids=np.asarray(a['source_id'])
pair=pd.DataFrame(dict(source_id=ids,transit_id=np.asarray(a['transit_id']),mean_af_time=t,median_af_flux=f))
pair.sort_values(['source_id','mean_af_time']).to_csv(base/'gaia_pair.csv',index=False)
ms=np.nanmedian(f[ids==w]);mn=np.nanmedian(f[ids==nb])
det=[]
for r in g.itertuples():
    i,=np.flatnonzero(np.asarray(a['transit_id'])==r.transit_id)
    j=np.flatnonzero((ids==nb)&(abs(t-t[i])*86400<90))
    flags=np.array(a['phot_ccd_proc_flags'][i])[1:10]
    photflags=int(a['transit_proc_flags'][i])&65535
    v=ccd[i]/ms
    det.append([int(photflags),int(((flags&128)>0).sum()),int(np.isfinite(v).sum()),int((v<.9).sum()),f[i]/ms, f[j[0]]/mn if len(j)==1 else np.nan, (t[j[0]]-t[i])*86400 if len(j)==1 else np.nan])
g[['photometry_transit_flags_unsigned','detectors_bit7','finite_detectors','detectors_below_90pct','median_detector_relative','neighbor_relative','neighbor_dt_sec']]=pd.DataFrame(det)
out=g[['date','transit_id','G_relative','RP_relative','fov','scan_angle_deg','attitude_flag','astrometry_flags_unsigned','astrometry_al_used','photometry_transit_flags_unsigned','finite_detectors','detectors_below_90pct','detectors_bit7','median_detector_relative','neighbor_relative','neighbor_dt_sec']].copy()
for c in ['finite_detectors','detectors_below_90pct','detectors_bit7','photometry_transit_flags_unsigned']:out[c]=out[c].astype(int)
out.to_csv(base/'gaia_visit_audit.csv',index=False,float_format='%.6f')
print(out[out.G_relative<.90].round(4).to_string(index=False))
print('All visits with the attitude flag',g.loc[g.attitude_flag,['date','G_relative']].to_dict('records'))
use=g[~g.attitude_flag].copy()
print('after removing all three',len(use),sum(use.g_flux/use.g_flux.median()<.9),use.g_flux.min()/use.g_flux.median())
field=pd.read_csv(d/'j1834_gaia_field.csv')
med=field.groupby('source_id').median_af_flux.median()
print('brightness ratios',med.drop(w).min()/med.loc[w],med.drop(w).max()/med.loc[w])
print('RP anomaly in G normal',sum((g.G_relative>=.90)&(g.RP_relative>14)),g.RP_relative.max())
