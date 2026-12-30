"""Build the compact epoch tables from ESA's Gaia DR4 DataLink archives."""
from pathlib import Path
import numpy as np
import pandas as pd

SID=1629472560168891520
def table(name):
    f=pd.read_csv("EPOCH_"+name+".zip")
    assert (f.source_id==SID).all()
    return f
def vec(s):
    return np.array([float(v) if v.strip().lower() not in ('','null','nan') else np.nan for v in s.strip('()').split(',')])
def mask(s):
    return np.array([v.strip().lower()=='true' for v in s.strip('()').split(',')])
def save(frame,name):
    frame.sort_values("t").to_csv(name+".csv",index=False,float_format="%.11g")
flags=table("FLAGS_NSS")
sb=flags[flags.solution_type=='SB1']
multi=flags[flags.solution_type=="OrbitalAlternativeMultiple"]
rv=table("PARAMETERS_RVS_SINGLE")
rv["t"]=rv.obs_time_rv+rv.obs_time_bary_corr/86400e9-2739.375
rv["sb1"]=rv.transit_id.isin(sb.loc[sb.rv_used,"transit_id"])
assert (rv.rv_validity_flag & (rv.outlier_status==0)).equals(rv.sb1)
assert not multi.rv_used.any()
save(rv[['transit_id','t','radial_velocity','radial_velocity_error','sb1','outlier_status']],"velocity")
flags_by_id=dict(zip(multi.transit_id,multi.al_ccd_used))
rows=[]
for a in table("ASTROMETRY").itertuples():
    w,s,t,angle=map(vec,[a.centroid_pos_al,a.centroid_pos_error_al,a.obs_time_tcb,a.scan_pos_angle])
    ok=np.isfinite(w+s+t+angle)&(s>0)&(np.arange(len(w))>0)
    agis=mask(a.used_by_agis_al)
    for label in ['NSS','AGIS']:
        if label=="NSS":
            if a.transit_id not in flags_by_id:continue
            use=ok&mask(flags_by_id[a.transit_id])
        else:use=ok&agis
        if use.sum()<3:continue
        if label!='NSS':
            median=np.median(w[use])
            use &= abs(w-median)<4*np.maximum(s,0.001)
        if use.sum()<3:continue
        iv=s[use]**-2
        mean=lambda q:np.average(q[use],weights=iv)
        time=(mean(t)+a.obs_time_bary_corr)/86400e9-2739.375
        rows.append([a.transit_id,label,time,mean(w),sum(iv)**-.5,np.average(np.unwrap(np.deg2rad(angle[use])),weights=iv),a.parallax_factor_al,use.sum(),a.transit_proc_flags])
frame=pd.DataFrame(rows,columns="transit selection t w err theta plxf nccd flags".split())
assert sum(frame[frame.selection=='NSS'].nccd)==473
save(frame,"positions")
print(frame.groupby('selection').nccd.agg(['count','sum']))
print("Velocity epochs",rv.groupby("sb1").size())
