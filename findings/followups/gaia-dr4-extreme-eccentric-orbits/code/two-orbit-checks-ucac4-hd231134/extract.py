"""Extract the measurements from the ESA DataLink CSV ZIPs and TAP tables."""
from pathlib import Path
import pandas as pd
import numpy as np

lead=5919612377352627328
hd=4321078399383548800
zero=2457936.875-2455197.5
def export():
    pd.read_csv("xp.csv")[["source_id","mass_flame","radius_flame","radius_flame_lower","radius_flame_upper"]].to_csv("stellar.csv",index=False)
    n=pd.read_csv("nss.csv")
    s=pd.read_csv("rvs.csv")
    n=n[n.solution_type.isin(['SB1','Orbital'])]
    assert len(n)==2 and s.source_id.tolist()==[hd]
    cols="source_id solution_type period period_error eccentricity eccentricity_error arg_periastron t_periastron center_of_mass_velocity semi_amplitude_primary semi_amplitude_primary_error parallax semi_major_axis inclination obj_func_value significance flags".split()
    # Use the parallax of the astrometric solution when available.
    n=n.copy()
    if 'parallax' not in n: n['parallax']=np.nan
    regions=pd.read_csv('field.csv')
    n.loc[n.source_id==lead,'parallax']=regions[regions.source_id==lead].parallax.iloc[0]
    s["solution_type"]="RV fit"
    pd.concat([n,s],ignore_index=True)[cols].to_csv('orbits.csv',index=False)
    flags=pd.read_csv('flags.zip')
    assert (flags.source_id==lead).all()
    used=flags.transit_id[flags.rv_used]
    for name,sid in [('rv',lead),('hd',hd)]:
        d=pd.read_csv(name+'.zip')
        assert (d.source_id==sid).all() and d.transit_id.is_unique
        q=d[['transit_id','obs_time_rv','obs_time_bary_corr','radial_velocity','radial_velocity_error','rv_validity_flag','rv_invalid_reason','rv_outlier_probability','outlier_status','expected_sig_to_noise']].copy()
        if sid==lead:
            q["used"]=q.transit_id.isin(used)
            assert q.used.sum()==len(used)==19
        q.sort_values('obs_time_rv').to_csv(name+'.csv',index=False)
    g=pd.read_csv('g.zip')
    assert (g.source_id==lead).all()
    g[['transit_id','g_obs_time','g_flux','g_flux_error','g_n_obs']].sort_values('g_obs_time').to_csv("light.csv",index=False)
    import zipfile
    with zipfile.ZipFile("sp.zip") as z:
        ss=pd.concat([pd.read_csv(z.open(n)) for n in z.namelist()])
    assert (ss.source_id==lead).all() and ss.transit_id.nunique()==32
    for key in ['flux','flux_error']:
        a=ss.pivot(index='wavelength',columns='transit_id',values=key)
        a.to_csv(key+'.csv',float_format='%.7g')
if __name__=="__main__": export()
