import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import pathlib, pandas as pd
sys.path.insert(0,"code/muse_kepxp4")
from taplib import tapdf
OUT=pathlib.Path("work/muse_kepxp4"); GD=OUT/"gaia"
cones=pd.read_csv("work/pm/kepler1087/cones.csv"); st=pd.read_csv(OUT/"gaia_cone_status.csv")
COLS="source_id,ra,dec,ref_epoch,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,bp_rp,ruwe"
changed=False
for cone in st.loc[st.status=="FAILED","cone"].tolist():
    row=cones[cones.cone==cone].iloc[0]
    adql=f"SELECT {COLS} FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{float(row.ra)},{float(row.dec)},{float(row.radius)}))"
    df=tapdf(adql,dtype={"source_id":str},tries=4,timeout=600,maxrec=200000)
    if df is not None and len(df):
        df.to_csv(GD/f"cone_{int(cone):03d}.csv",index=False)
        st.loc[st.cone==cone,"status"]="ok_retry"; st.loc[st.cone==cone,"rows"]=len(df); changed=True
        print("cone",cone,"retry ok",len(df),flush=True)
    else: print("cone",cone,"retry FAILED again",flush=True)
if changed:
    st.to_csv(OUT/"gaia_cone_status.csv",index=False)
    frames=[]
    for _,row in cones.iterrows():
        f=GD/f"cone_{int(row.cone):03d}.csv"
        if f.exists() and f.stat().st_size>50:
            try: frames.append(pd.read_csv(f,dtype={"source_id":str}))
            except Exception as e: print("skip",f,e,flush=True)
    G=pd.concat(frames,ignore_index=True).drop_duplicates("source_id"); G.to_csv(OUT/"gaia_dr4_cones_union.csv",index=False)
    print("union rebuilt",len(G),flush=True)
print(st.status.value_counts().to_dict())
print("DONE02b")
