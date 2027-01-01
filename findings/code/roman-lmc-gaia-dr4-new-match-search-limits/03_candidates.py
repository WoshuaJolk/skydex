import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# Dedupe C1-C3 subset vs gaiadr4lmcpm finalists + gaiadr4varlmc ranked tables,
# Skydex match.py cones (10arcsec) per candidate. Frozen gates C5/C6.
import warnings, subprocess, json; warnings.simplefilter("ignore")
import numpy as np, pandas as pd
W="work/muse_lmcdr4new"
fg=pd.read_csv(W+"/fg_c1c3.csv",dtype={"dr4_id":np.int64})
print("C1-C3 n=",len(fg),flush=True)
# Amendment A2 plausibility flag: errors <0.1x G-bin median (in-hull DR4 cache)
d4=pd.read_parquet(W+"/gaia/dr4_prop.parquet",columns=["phot_g_mean_mag","parallax_error","pmra/pmra_error" if False else "pmra_error","in_hull"])
d4=d4[d4.in_hull]
bins=[18,19,20,20.5,21,21.5,22,23]
d4["gb"]=pd.cut(d4.phot_g_mean_mag,bins)
med=d4.groupby("gb",observed=True).agg(med_plxerr=("parallax_error","median"),med_pmerr=("pmra_error","median"))
print(med.to_string(),flush=True)
fg["gb"]=pd.cut(fg.dr4_G,bins)
fg=fg.join(med,on="gb")
fg["implausible"]=(fg.dr4_parallax_error<0.1*fg.med_plxerr)|(fg.dr4_pmra_error<0.1*fg.med_pmerr)
fg["implausible"]=fg.implausible.fillna(False)
print("implausible-flagged",int(fg.implausible.sum()),"of",len(fg),flush=True)
fg.to_csv(W+"/fg_c1c3.csv",index=False)
# lmcpm finalists
fin=pd.read_csv("work/muse_gaiadr4lmcpm/results/finalists_final.csv",usecols=["source_id","verdict"] if False else None,dtype={"source_id":np.int64})
print("lmcpm finalists cols",list(fin.columns)[:20],"n=",len(fin),flush=True)
vcol=[c for c in fin.columns if "verdict" in c.lower() or "class" in c.lower()]
print("verdict-like cols",vcol,flush=True)
finmap={}
for c in vcol[:1]:
    finmap=dict(zip(fin.source_id.values.astype(np.int64),fin[c].astype(str).values))
# varlmc ranked unknowns
var=pd.read_csv("work/muse_gaiadr4varlmc/results/unknown_objects_ranked.csv",dtype={"source_id":np.int64})
print("varlmc ranked n=",len(var),"cols",list(var.columns)[:12],flush=True)
varset=set(var.source_id.values.astype(np.int64))
rows=[]
for _,r in fg.iterrows():
    sid=int(r.dr4_id)
    rows.append(dict(dr4_id=sid,sid_roman=int(r.sid),
        in_lmcpm_finalist=sid in finmap,
        lmcpm_verdict=finmap.get(sid,""),
        in_varlmc_ranked=sid in varset))
# Skydex cones: one batch --csv call (10 arcsec), parse per-object min sep
fg[["ra","dec"]].assign(qid=fg.dr4_id.values).to_csv(W+"/fg_cone_input.csv",index=False)
out=subprocess.run([".venv/bin/python","code/skydex/match.py","--csv",W+"/fg_cone_input.csv","ra","dec","qid","10"],
                   capture_output=True,text=True,timeout=900)
txt=out.stdout+out.stderr
open(W+"/skydex_cones.txt","w").write(txt)
print("skydex batch rc",out.returncode,"chars",len(txt),flush=True)
print(txt[:1500],flush=True)
minsep={}
for l in txt.splitlines():
    toks=l.split()
    if len(toks)<3: continue
    try:
        q=int(toks[0]); v=float(toks[1])
    except Exception:
        continue
    if q not in minsep or v<minsep[q]: minsep[q]=v
for i,row in enumerate(rows):
    row["skydex_min_sep"]=minsep.get(i,np.nan)
    row["skydex_index_line"]=txt.splitlines()[0] if txt.splitlines() else ""
    print(row["dr4_id"],"minsep",row["skydex_min_sep"],"lmcpm",row["in_lmcpm_finalist"],"varlmc",row["in_varlmc_ranked"],flush=True)
dd=pd.DataFrame(rows).rename(columns={"sid_roman":"sid"})
fg2=fg.merge(dd,on=["dr4_id","sid"],how="left")
# fg sid column is romansid named 'sid'
fg2.to_csv(W+"/fg_candidates_full.csv",index=False)
dd.to_csv(W+"/fg_dedupe.csv",index=False)
print(dd.to_string(),flush=True)
print("CANDIDATES DONE")
