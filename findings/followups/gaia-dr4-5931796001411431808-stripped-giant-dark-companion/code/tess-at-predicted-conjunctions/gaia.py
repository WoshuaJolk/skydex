"""Read ESA archive files. Use TDB days from JD 2457000 for timing comparisons."""
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.time import Time
sid=5931796001411431808
near=["5931796001411431552","5931795996986100096","5931796001411444736","5931796001411449216","5931795245497169280"]
def tdb(t):
    return Time(np.asarray(t)+2455197.5,format='jd',scale='tcb').tdb.jd-2457000
def reduce():
    stars=[]
    for star,file in [(sid,'EPOCH_PHOTOMETRY.zip')]+[(int(s),'g'+s+'.zip') for s in near]:
        g=pd.read_csv(file)
        assert (g.source_id==star).all()
        g=g[g.g_mag.notna()&g.g_obs_time.notna()].copy()
        g['time']=tdb(g.g_obs_time)
        g['err']=2.5/np.log(10)/g.g_flux_over_error
        stars.append(g[['source_id','transit_id','time','g_n_obs','g_mag','err']])
    pd.concat(stars).sort_values(['source_id','time']).to_csv('gaia.csv',index=False,float_format='%.10f')
    r=pd.read_csv('EPOCH_PARAMETERS_RVS_SINGLE.zip')
    assert (r.source_id==sid).all()
    v=r[r.rv_validity_flag & r.radial_velocity.notna()].copy()
    v['time']=tdb(v.obs_time_rv+v.obs_time_bary_corr/86400e9)
    v[['transit_id','time','radial_velocity','radial_velocity_error','outlier_status']].sort_values('time').to_csv('rv.csv',index=False,float_format='%.10f')
if __name__=='__main__':reduce()
