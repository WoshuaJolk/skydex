import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import time, io, pathlib, pandas as pd
sys.path.insert(0,"code/muse_kepxp4")
from taplib import tap
OUT=pathlib.Path("work/muse_kepxp4")
allids=set()
for lab in ["real","shift_ra60","shift_dec_60"]:
    f=OUT/f"matched_ids_{lab}.txt"
    allids.update([x.strip() for x in f.read_text().splitlines() if x.strip()])
allids=sorted(allids)
ap_cols="source_id,teff_gspphot,teff_gspphot_lower,teff_gspphot_upper,logg_gspphot,logg_gspphot_lower,logg_gspphot_upper,mh_gspphot,feh_gspphot,absmag_g_gspphot,radius_gspphot,distance_gspphot,libname_gspphot"
cl_cols="source_id,classprob_dsc_combmod_star,classprob_dsc_combmod_galaxy,classprob_dsc_combmod_quasar"
for tbl,cols,fname in [("gaiadr4.ap_xp",ap_cols,"apxp_matched.csv"),("gaiadr4.ap_class",cl_cols,"apclass_matched.csv")]:
    cur=pd.read_csv(OUT/fname,dtype={"source_id":str}) if (OUT/fname).exists() else pd.DataFrame(columns=["source_id"])
    have=set(cur.source_id.astype(str)) if len(cur) else set()
    missing=sorted(set(allids)-have)
    print(tbl,"have",len(have),"missing to retry",len(missing),flush=True)
    new=[]
    CH=100
    for i in range(0,len(missing),CH):
        chunk=missing[i:i+CH]
        txt=tap(f"SELECT {cols} FROM {tbl} WHERE source_id IN ({','.join(chunk)})",tries=4,timeout=600)
        if txt is not None:
            try:
                d=pd.read_csv(io.StringIO(txt),dtype={"source_id":str})
                if len(d): new.append(d)
            except Exception as e: print("parse",e,flush=True)
        else: print("FAILED retry chunk",tbl,i//CH,chunk[:2],flush=True)
        if (i//CH)%10==0: print(tbl,"chunk",i//CH,flush=True)
        time.sleep(0.5)
    if new:
        add=pd.concat(new,ignore_index=True); print(tbl,"recovered rows",len(add),flush=True)
        cur=pd.concat([cur,add],ignore_index=True).drop_duplicates("source_id")
    cur.to_csv(OUT/fname,index=False); print(fname,"now",len(cur),flush=True)
print("DONE04b")
