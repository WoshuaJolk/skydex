import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import time, pathlib, pandas as pd
sys.path.insert(0,"code/muse_kepxp4")
from taplib import tap
OUT=pathlib.Path("work/muse_kepxp4")
allids=set()
for lab in ["real","shift_ra60","shift_dec_60"]:
    f=OUT/f"matched_ids_{lab}.txt"
    if f.exists(): allids.update([x.strip() for x in f.read_text().splitlines() if x.strip()])
allids=sorted(allids); print("unique ids real+controls",len(allids),flush=True)
ap_cols="source_id,teff_gspphot,teff_gspphot_lower,teff_gspphot_upper,logg_gspphot,logg_gspphot_lower,logg_gspphot_upper,mh_gspphot,feh_gspphot,absmag_g_gspphot,radius_gspphot,distance_gspphot,libname_gspphot"
cl_cols="source_id,classprob_dsc_combmod_star,classprob_dsc_combmod_galaxy,classprob_dsc_combmod_quasar"
def fetch(tbl,cols,ids):
    # pre-stated split-on-failure: 500 -> 200 -> 100
    out=[]
    def one(chunk,depth):
        txt=tap(f"SELECT {cols} FROM {tbl} WHERE source_id IN ({','.join(chunk)})",tries=2,timeout=600)
        if txt is not None:
            try:
                import io; out.append(pd.read_csv(io.StringIO(txt),dtype={"source_id":str})); return True
            except Exception as e: print("parse",tbl,e,flush=True)
        if depth>=2: print("FAILED chunk",tbl,len(chunk),chunk[:2],flush=True); return False
        h=len(chunk)//2
        print(f"split {tbl} {len(chunk)}->{h}",flush=True)
        return one(chunk[:h],depth+1)&one(chunk[h:],depth+1)
    CH=500
    for i in range(0,len(ids),CH):
        ok=one(ids[i:i+CH],0); print(tbl,f"chunk {i//CH+1}/{(len(ids)+CH-1)//CH} ok={ok}",flush=True); time.sleep(0.5)
    return out
for tbl,cols,fname in [("gaiadr4.ap_xp",ap_cols,"apxp_matched.csv"),("gaiadr4.ap_class",cl_cols,"apclass_matched.csv")]:
    frames=fetch(tbl,cols,allids)
    if frames:
        df=pd.concat(frames,ignore_index=True).drop_duplicates("source_id"); df.to_csv(OUT/fname,index=False); print(fname,len(df),flush=True)
    else:
        pd.DataFrame(columns=["source_id"]).to_csv(OUT/fname,index=False); print(fname,"EMPTY",flush=True)
print("DONE04")
