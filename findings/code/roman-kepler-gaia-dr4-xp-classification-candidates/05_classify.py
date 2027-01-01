import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, pathlib
sys.path.insert(0,"code/muse_kepxp4")
from kepxplib import classify
OUT=pathlib.Path("work/muse_kepxp4")
ap=pd.read_csv(OUT/"apxp_matched.csv",dtype={"source_id":str}) if (OUT/"apxp_matched.csv").exists() else pd.DataFrame(columns=["source_id"])
cl=pd.read_csv(OUT/"apclass_matched.csv",dtype={"source_id":str}) if (OUT/"apclass_matched.csv").exists() else pd.DataFrame(columns=["source_id"])
print("apxp rows",len(ap),"apclass rows",len(cl),flush=True)
m=pd.read_parquet(OUT/"matched_real_1087.parquet")
c=classify(m,ap,cl)
c.to_parquet(OUT/"classified_real.parquet",index=False); c.to_csv(OUT/"classified_real.csv",index=False)
matched=int((c.gaia_source_id.astype(str)!="").sum())
print(f"roman {len(c)} matched {matched} unique_gaia {c.loc[c.gaia_source_id.astype(str)!='', 'gaia_source_id'].nunique()} apxp_matchedrows {int(c.xp_has_apxp.sum())} xp_ok {int((np.isfinite(c.xp_teff)&np.isfinite(c.xp_logg)).sum())}",flush=True)
print(c.xp_class.value_counts().to_dict(),flush=True)
mm=c[c.gaia_source_id.astype(str)!=""]
print("classes among matched:\n",mm.xp_class.value_counts().to_string(),flush=True)
print("claimed_unusual(pre-dedupe/pixel)",int(c.claimed_unusual.sum()),c.loc[c.claimed_unusual,"xp_class"].value_counts().to_dict(),flush=True)
print("hr_wd",int(c.hr_wd_candidate.sum()),"hr_strong_wd",int(c.hr_strong_wd.sum()),"hr_subdwarf_cand",int(c.hr_subdwarf_candidate.sum()),flush=True)
print("plx tiers matched:",mm.plx_tier.value_counts().to_dict(),flush=True)
for lo,hi in [(0,15),(15,17),(17,18),(18,19),(19,20),(20,21),(21,23)]:
    q=mm[(mm.gaia_phot_g_mean_mag>=lo)&(mm.gaia_phot_g_mean_mag<hi)]
    if len(q): print(f" G {lo}-{hi}: n={len(q)} apxp_frac={q.xp_has_apxp.mean():.3f} xp_ok_frac={((np.isfinite(q.xp_teff)&np.isfinite(q.xp_logg)).mean()):.3f}",flush=True)
if mm.xp_has_apxp.any(): print("logg_gspphot max/min matched apxp:",float(np.nanmax(mm.xp_logg)),float(np.nanmin(mm.xp_logg)),flush=True)
# unique-Gaia view: keep smallest gaia_sep per gaia_source_id among matched
u=mm.sort_values("gaia_sep").drop_duplicates("gaia_source_id",keep="first")
u.to_parquet(OUT/"classified_unique_gaia.parquet",index=False)
print("unique-gaia classes:\n",u.xp_class.value_counts().to_string(),flush=True)
print("unique-gaia claimed_unusual",int(u.claimed_unusual.sum()),u.loc[u.claimed_unusual,"xp_class"].value_counts().to_dict(),flush=True)
pd.DataFrame([dict(roman=len(c),matched=matched,unique_gaia=len(u),apxp=int(c.xp_has_apxp.sum()))]).to_csv(OUT/"classify_summary.csv",index=False)
print("DONE05")
