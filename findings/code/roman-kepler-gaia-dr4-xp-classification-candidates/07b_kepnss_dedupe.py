import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, pathlib
from scipy.spatial import cKDTree
OUT=pathlib.Path("work/muse_kepxp4")
def sph(ra,dec):
    r=np.radians(np.asarray(ra,float)); d=np.radians(np.asarray(dec,float))
    return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
U=pd.read_parquet(OUT/"classified_unique_dedupe.parquet")
flag=np.zeros(len(U),dtype=bool)
files=[("work/muse_kepnss4/flagged_positions.csv","roman_ra","roman_dec"),("work/muse_kepnss4/matches_all.csv","roman_ra","roman_dec"),("work/muse_kepnss4/matches_all.csv","gaia_ra","gaia_dec"),("work/muse_kepnss4/pixel_subset.csv","gaia_ra","gaia_dec")]
for f,ra,dec in files:
    if not pathlib.Path(f).exists(): print("missing",f,flush=True); continue
    df=pd.read_csv(f,low_memory=False,dtype={"source_id":str})
    if "source_id" in df and ra=="gaia_ra":
        m=U.gaia_source_id.astype(str).isin(set(df.source_id.astype(str))).values
        print(f,"source_id overlap unique rows",int(m.sum()),flush=True); flag|=m
    if ra in df and dec in df:
        t=df[[ra,dec]].dropna(); tr=cKDTree(sph(t[ra].values,t[dec].values)); dist,_=tr.query(sph(U.ra.values,U.dec.values),k=1)
        m=dist*206265<2.0; print(f,ra,"overlap<2as",int(m.sum()),flush=True); flag|=m
U["overlap_kepnss4"]=flag
prev_cols=[c for c in U.columns if c.startswith("overlap_") and c not in ("overlap_any_prior",)]
U["overlap_any_prior"]=U[prev_cols].any(axis=1)
U.to_parquet(OUT/"classified_unique_dedupe.parquet",index=False); U.to_csv(OUT/"classified_unique_dedupe.csv",index=False)
cl=U[U.claimed_unusual]
print("kepnss4 overlap unique all",int(flag.sum()),"claimed",int(cl.overlap_kepnss4.sum()),flush=True)
print("claimed non-overlap now",int((cl.claimed_unusual&~cl.overlap_any_prior).sum()),cl.loc[~cl.overlap_any_prior,"xp_class"].value_counts().to_dict(),flush=True)
U[U.claimed_unusual&~U.overlap_any_prior].to_csv(OUT/"claimed_nonoverlap.csv",index=False)
print("DONE07b")
