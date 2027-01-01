import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, pyarrow.parquet as pq, pathlib, glob
from scipy.spatial import cKDTree
OUT=pathlib.Path("work/muse_kepxp4")
def sph(ra,dec):
    r=np.radians(np.asarray(ra,float)); d=np.radians(np.asarray(dec,float))
    return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
def load_rd(f):
    try:
        if f.endswith(".parquet"): df=pq.read_table(f).to_pandas()
        else: df=pd.read_csv(f,low_memory=False)
    except Exception as e: print("load fail",f,e,flush=True); return None
    if "ra" in df and "dec" in df: return df[["ra","dec"]].dropna().copy()
    for a,b in [("ra_deg","dec_deg"),("rra","rdec"),("raMean","decMean"),("ra_psf","dec_psf")]:
        if a in df and b in df: return pd.DataFrame({"ra":df[a],"dec":df[b]}).dropna()
    print("no ra/dec in",f,list(df.columns)[:12],flush=True); return None
U=pd.read_parquet(OUT/"classified_unique_gaia.parquet").copy()
print("unique gaia rows",len(U),flush=True)
lists={}
for f in sorted(glob.glob("work/muse_wdseq/results/passers_*.parquet")): lists[f"wdseq_{pathlib.Path(f).stem}"]=f
for n,f in [("metalpoor_final","work/muse_metalpoorstars/final_claims.csv"),("metalpoor_gaia","work/muse_metalpoorstars/gaia_passers.csv"),("metalpoor_box","work/muse_metalpoorstars/box_passers.csv"),("bluecompact_cand","work/muse_bluecompact/candidates.csv"),("bluecompact_passed","work/muse_bluecompact/passed_candidates.csv"),("bluecompact_point","work/muse_bluecompact/point_tier.csv"),("gaia4xp_unique","work/muse_gaia4xp/classified_unique_dedupe.parquet"),("pm_kep_candidates","work/pm/kepler1087/products/kepler_candidates.csv"),("pm_kep_confirmed","work/pm/kepler1087/products/kepler_confirmed_all.csv"),("pm_kep_known","work/pm/kepler1087/list_known.csv")]:
    lists[n]=f
# kepgaia4new / kepnss4 outputs if present at dedupe time (rechecked here)
for pat in ["work/muse_kepgaia4new/*.csv","work/muse_kepgaia4new/*.parquet","work/muse_kepgaia4new/**/*.csv","work/muse_kepgaia4new/**/*.parquet"]:
    for f in sorted(glob.glob(pat,recursive=True)):
        if any(k in f for k in ["candidate","new_cand","final","claimed","pixel","results"]): lists[f"kepgaia4new_{pathlib.Path(f).stem}"]=f
for pat in ["work/muse_kepnss4/*.csv","work/muse_kepnss4/*.parquet","work/muse_kepnss4/results/*.csv","work/muse_kepnss4/results/*.parquet","work/muse_kepnss4/**/*.csv"]:
    for f in sorted(glob.glob(pat,recursive=True)):
        if any(k in f for k in ["final","candidate","claimed","host"]): lists[f"kepnss4_{pathlib.Path(f).stem}"]=f
print("dedupe lists:",lists,flush=True)
q=sph(U.ra.values,U.dec.values)
overlap_cols=[]
for name,f in lists.items():
    col="overlap_"+name.replace("/","_").replace(".","_")
    U[col]=False; overlap_cols.append(col)
    if not pathlib.Path(f).exists(): print(name,"MISSING",f,flush=True); continue
    tab=load_rd(f)
    if tab is None or len(tab)==0: print(name,"empty/no-ra-dec",f,flush=True); continue
    tr=cKDTree(sph(tab.ra.values,tab.dec.values)); dist,_=tr.query(q,k=1); sep=dist*206265
    U[col]=sep<2.0; print(name,f,"rows",len(tab),"overlap<2as",int((sep<2.0).sum()),flush=True)
    # record nearest sep for claimed rows in a side column for the main lists only
# Skydex DR4 WD object specific
dwd=np.hypot((U.ra.values-295.602784)*np.cos(np.radians(U.dec.values)),U.dec.values-46.336754)*3600
U["overlap_skydex_wd2080412755816404224"]=dwd<2.0; overlap_cols.append("overlap_skydex_wd2080412755816404224")
print("skydex wd2080 overlap",int((dwd<2.0).sum()),"minsep",float(dwd.min()) if len(dwd) else None,flush=True)
U["overlap_any_prior"]=U[overlap_cols].any(axis=1)
U.to_parquet(OUT/"classified_unique_dedupe.parquet",index=False); U.to_csv(OUT/"classified_unique_dedupe.csv",index=False)
print("\nunique classes:\n",U.xp_class.value_counts().to_string(),flush=True)
cl=U[U.claimed_unusual]
print("claimed_unusual unique",len(cl),cl.xp_class.value_counts().to_dict(),flush=True)
print("claimed non-overlap",int((cl.claimed_unusual&~cl.overlap_any_prior).sum()),cl.loc[~cl.overlap_any_prior,"xp_class"].value_counts().to_dict(),flush=True)
print("overlap breakdown claimed:",{c:int(cl[c].sum()) for c in overlap_cols},flush=True)
print("hr_wd non-overlap",int((U.hr_wd_candidate&~U.overlap_any_prior).sum()),"hr_strong non-overlap",int((U.hr_strong_wd&~U.overlap_any_prior).sum()),flush=True)
U[(U.claimed_unusual&~U.overlap_any_prior)].to_csv(OUT/"claimed_nonoverlap.csv",index=False)
# lists present/absent inventory
inv=[]
for name,f in lists.items(): inv.append(dict(list=name,path=f,exists=pathlib.Path(f).exists()))
pd.DataFrame(inv).to_csv(OUT/"dedupe_inventory.csv",index=False)
print("DONE07")
