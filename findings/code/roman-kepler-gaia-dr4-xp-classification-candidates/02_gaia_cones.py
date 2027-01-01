import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import pathlib, pandas as pd
sys.path.insert(0,"code/muse_kepxp4")
from taplib import tapdf
OUT=pathlib.Path("work/muse_kepxp4"); GD=OUT/"gaia"; GD.mkdir(parents=True,exist_ok=True)
cones=pd.read_csv("work/pm/kepler1087/cones.csv")
print("cones",len(cones),flush=True)
COLS="source_id,ra,dec,ref_epoch,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,bp_rp,ruwe"
status=[]
for i,row in cones.iterrows():
    f=GD/f"cone_{int(row.cone):03d}.csv"
    if f.exists() and f.stat().st_size>50:
        try:
            n=len(pd.read_csv(f,usecols=["source_id"],dtype={"source_id":str}))
            if n!=50000:
                status.append(dict(cone=int(row.cone),status="cached",rows=n)); print(i,"cached",n,flush=True); continue
            print(i,"cached TRUNCATED at 50000, refetching with MAXREC (Amendment A1)",flush=True)
        except Exception as e: print("cache unreadable, refetch",i,e,flush=True)
    adql=f"SELECT {COLS} FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{float(row.ra)},{float(row.dec)},{float(row.radius)}))"
    df=tapdf(adql,dtype={"source_id":str},tries=4,timeout=600,maxrec=200000)
    if df is None:
        status.append(dict(cone=int(row.cone),status="FAILED",rows=0)); print(i,"FAILED",flush=True)
    else:
        df.to_csv(f,index=False); status.append(dict(cone=int(row.cone),status="ok",rows=len(df))); print(i,"ok",len(df),flush=True)
st=pd.DataFrame(status); st.to_csv(OUT/"gaia_cone_status.csv",index=False)
print(st.status.value_counts().to_dict(),"rows total cached",int(st.rows.sum()),flush=True)
frames=[]
for i,row in cones.iterrows():
    f=GD/f"cone_{int(row.cone):03d}.csv"
    if f.exists() and f.stat().st_size>50:
        try: frames.append(pd.read_csv(f,dtype={"source_id":str}))
        except Exception as e: print("skip unreadable",f,e,flush=True)
G=pd.concat(frames,ignore_index=True).drop_duplicates("source_id")
G.to_csv(OUT/"gaia_dr4_cones_union.csv",index=False)
print("union deduped",len(G),flush=True)
print("DONE02")
