import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import pandas as pd, pathlib
sys.path.insert(0,"code/muse_kepxp4")
from kepxplib import classify
OUT=pathlib.Path("work/muse_kepxp4")
ap=pd.read_csv(OUT/"apxp_matched.csv",dtype={"source_id":str}); cl=pd.read_csv(OUT/"apclass_matched.csv",dtype={"source_id":str})
rows=[]
for label in ["shift_ra60","shift_dec_60"]:
    m=pd.read_parquet(OUT/f"matched_{label}_1087.parquet")
    c=classify(m,ap,cl); vc=c.xp_class.value_counts().to_dict()
    print(label,"matched_rows",len(c),"unique_ids",c.gaia_source_id.nunique(),vc,"claimed",int(c.claimed_unusual.sum()),"hr_wd",int(c.hr_wd_candidate.sum()),flush=True)
    rows.append(dict(control=label,matched_rows=len(c),unique_ids=int(c.gaia_source_id.nunique()),WDlike=int(vc.get("WD-like",0)),giantlike=int(vc.get("giant-like",0)),subdwarflike=int(vc.get("subdwarf-like",0)),dwarflike=int(vc.get("dwarf-like",0)),unclassified=int(vc.get("unclassified",0)),claimed_unusual=int(c.claimed_unusual.sum()),hr_wd=int(c.hr_wd_candidate.sum()),hr_strong_wd=int(c.hr_strong_wd.sum())))
    c.to_parquet(OUT/f"classified_{label}.parquet",index=False)
pd.DataFrame(rows).to_csv(OUT/"controls_class_counts.csv",index=False)
print("DONE06")
