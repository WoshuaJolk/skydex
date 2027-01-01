import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, math, collections, time
import numpy as np, pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_1007persistence")+os.sep; os.makedirs(W,exist_ok=True)
sys.path.insert(0, os.path.join(ROOT,"code")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s3util import ls, get
def load():
    try: return float(os.getloadavg()[0])
    except Exception: return 0.0
def gate():
    while load()>=40.0:
        print("GATE WAIT load",load(),flush=True); time.sleep(15)
    if load()>=48.0: raise SystemExit("load>=48 never start")
gate()
pre,keys=ls("roman/public/1007/L2/")
wcs=[k for k,m,s in keys if "_wfi01_" in k and k.endswith("_wcs.asdf")]
print("wfi01 wcs keys",len(wcs),flush=True)
rows=[]
cache=os.path.join(W,"wcs_rows.csv")
have={}
if os.path.exists(cache):
    try:
        d=pd.read_csv(cache); have={str(r["exp"]):r for r in d.to_dict("records")}
    except Exception: pass
import warnings; warnings.simplefilter("ignore")
import asdf
from astropy.time import Time
for i,k in enumerate(sorted(wcs)):
    exp=os.path.basename(k).split("_wfi")[0]
    if exp in have: rows.append({k:have[exp][k] for k in ("exp","filt","mjd_mid","start","exptime","ra_ref","dec_ref","roll_ref","quality") if k in have[exp]}); continue
    if i%50==0: gate()
    dest=get(k, os.path.join(W,"wcs",os.path.basename(k)))
    try:
        with asdf.open(dest) as af:
            m=af["roman"]["meta"]
            t0=Time(str(m["exposure"]["start_time"]),scale="utc"); t1=Time(str(m["exposure"]["end_time"]),scale="utc")
            rows.append(dict(exp=exp,filt=str(m["instrument"]["optical_element"]).lower(),
                mjd_mid=(t0.mjd+t1.mjd)/2, start=str(m["exposure"]["start_time"]), exptime=float(m["exposure"]["effective_exposure_time"]),
                ra_ref=float(m["wcsinfo"]["ra_ref"]), dec_ref=float(m["wcsinfo"]["dec_ref"]), roll_ref=float(m["wcsinfo"]["roll_ref"]),
                quality=str(m["exposure"].get("engineering_quality",""))))
    except Exception as e:
        print("FAIL",k,e,flush=True)
    try: os.remove(dest)
    except OSError: pass
    if i%100==99 or i==len(wcs)-1:
        pd.DataFrame(rows).to_csv(cache,index=False); print(i+1,"/",len(wcs),"load",load(),flush=True)
E=pd.DataFrame(rows).drop_duplicates("exp").sort_values("mjd_mid").reset_index(drop=True)
E["visit"]=E.exp.str.rsplit("_",n=1).str[0]
E["repeat"]=E.exp.str[-4:].astype(int)
E["gap_min"]=pd.to_datetime(E.start).diff().dt.total_seconds()/60.0
E["shift_as"]=np.hypot(E.ra_ref.diff()*np.cos(np.radians(E.dec_ref))*3600, E.dec_ref.diff()*3600)
E["roll_diff"]=E.roll_ref.diff().abs()
E.to_csv(W+"exposures_1007_full.csv",index=False)
lines=[]
lines.append(f"n_exp={len(E)} visits={E.visit.nunique()} dates {E.start.min()} .. {E.start.max()}")
lines.append(f"filters={E.groupby(['filt','exptime']).size().to_dict()}")
lines.append(f"repeats per visit={E.groupby('visit').size().value_counts().to_dict()}")
lines.append(f"quality={collections.Counter(E.quality)}")
lines.append(f"gap_min pct={np.nanpercentile(E.gap_min,[0,25,50,75,90,99,100])}")
lines.append(f"shift_as pct={np.nanpercentile(E.shift_as,[0,25,50,75,90,99,100])}")
for name,m in [
 ("within-visit repeat step (same visit as prev)",(E.visit==E.visit.shift())),
 ("visit jump (new visit, same filt)",(E.visit!=E.visit.shift())&(E.filt==E.filt.shift())),
 ("filter boundary (new visit, new filt)",(E.visit!=E.visit.shift())&(E.filt!=E.filt.shift())),
]:
    lines.append(f"{name}: {int(m.sum())} gap_min med={float(E.loc[m,'gap_min'].median()) if m.sum() else np.nan:.2f} shift_as med={float(E.loc[m,'shift_as'].median()) if m.sum() else np.nan:.1f} min={float(E.loc[m,'shift_as'].min()) if m.sum() else np.nan:.1f} max={float(E.loc[m,'shift_as'].max()) if m.sum() else np.nan:.1f}")
# within-visit shifts summary
w=E[E.visit==E.visit.shift()]
lines.append(f"within-visit shift_as: n={len(w)} median={float(w.shift_as.median()):.2f} p90={float(np.percentile(w.shift_as,90)):.2f} max={float(w.shift_as.max()):.2f}; gap_min median={float(w.gap_min.median()):.2f}")
# visit centres
V=E.groupby("visit").agg(filt=("filt","first"),exptime=("exptime","first"),ra_ref=("ra_ref","mean"),dec_ref=("dec_ref","mean"),start=("start","first"),repeat=("repeat",lambda s: tuple(sorted(s)))).reset_index().sort_values("start").reset_index(drop=True)
V["pointing_id"]=""
# mosaic pointing id: cluster visit centres within 0.01 deg
centres=[]; pids=[]
for _,r in V.iterrows():
    found=None
    for j,c in enumerate(centres):
        if math.hypot((r.ra_ref-c[0])*math.cos(math.radians(r.dec_ref)),r.dec_ref-c[1])*3600<36: found=j; break
    if found is None: centres.append((r.ra_ref,r.dec_ref)); found=len(centres)-1
    pids.append(found)
V["pointing_id"]=pids
V.to_csv(W+"visits.csv",index=False)
lines.append(f"visits={len(V)} distinct pointing centres (36arcsec clusters)={len(centres)}")
lines.append(f"visits per filter={V.groupby('filt').size().to_dict()}")
lines.append(f"visits per pointing={V.groupby('pointing_id').size().value_counts().to_dict()}")
# primary candidates: predecessor = repeat4 of a visit; next 4 exps = repeats 1-4 of next visit, same filt/exptime, gaps<15, visit-centre shift>60
cand=[]; cross=[]
Ed={r.exp:r for r in E.itertuples()}
for vi in range(len(V)-1):
    a=V.iloc[vi]; b=V.iloc[vi+1]
    ea=E[(E.visit==a.visit)&(E.repeat==4)].iloc[0]; eb1=E[(E.visit==b.visit)&(E.repeat==1)].iloc[0]
    shift=math.hypot((b.ra_ref-a.ra_ref)*math.cos(math.radians(a.dec_ref)),b.dec_ref-a.dec_ref)*3600
    gap=(eb1.mjd_mid-ea.mjd_mid)*1440
    rec=dict(pred_visit=a.visit,pred_exp=ea.exp,succ_visit=b.visit,succ_filt=b.filt,pred_filt=a.filt,exptime=float(a.exptime),shift_as=shift,gap_min=gap,pred_pointing=int(a.pointing_id),succ_pointing=int(b.pointing_id))
    if a.filt==b.filt and float(a.exptime)==float(b.exptime) and shift>60 and gap<15: cand.append(rec)
    elif a.filt!=b.filt: cross.append(rec)
lines.append(f"primary predecessor candidates (repeat4 -> next visit repeats 1-4, same filt/expt, shift>60, gap<15): n={len(cand)} by filt={collections.Counter(r['pred_filt'] for r in cand)}")
for r in cand[:8]: lines.append(f"  cand {r['pred_exp']} {r['pred_filt']} -> {r['succ_visit']} shift={r['shift_as']:.0f} gap={r['gap_min']:.2f}min pointing {r['pred_pointing']}->{r['succ_pointing']}")
lines.append(f"cross-filter boundary pairs (repeat4 of last visit in block -> repeat1 of next filter first visit): n={len(cross)}")
for r in cross: lines.append(f"  cross {r['pred_exp']} {r['pred_filt']} -> {r['succ_visit']} {r['succ_filt']} shift={r['shift_as']:.0f} gap={r['gap_min']:.1f}min")
pd.DataFrame(cand).to_csv(W+"primary_candidates.csv",index=False)
pd.DataFrame(cross).to_csv(W+"crossfilter_candidates.csv",index=False)
open(W+"inventory_summary.txt","w").write("\n".join(lines)+"\n")
print("\n".join(lines)); print("DONE inventory")
