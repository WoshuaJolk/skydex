import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_bulgehotpixels")+os.sep; os.makedirs(W,exist_ok=True); os.makedirs(W+"chunks",exist_ok=True)
sys.path.insert(0, os.path.join(ROOT,"code")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s3util import ls, get
FIELD_RA=np.array([266.61,267.55,267.79,268.03,268.27,268.50]); FIELD_DEC=np.array([-29.20,-30.13,-29.77,-29.42,-29.07,-28.72])
EXPECTED={5:"r0105402002001002001_0002",4:"r0105402002001002002_0002",3:"r0105402002001002003_0002",
          2:"r0105402002001002004_0002",1:"r0105402002001002005_0002",0:"r0105402002001002006_0002"}
def main():
    pre,keys=ls("roman/public/1054/L2/")
    keyset=set(k for k,m,s in keys)
    ncal=sum(1 for k in keyset if k.endswith("_cal.asdf")); nwcs=sum(1 for k in keyset if k.endswith("_wcs.asdf"))
    print("L2 keys _cal",ncal,"_wcs",nwcs,flush=True)
    import asdf
    from astropy.time import Time
    rows=[]; ok=True
    for sf in range(6):
        exp=EXPECTED[sf]
        # every detector cal key must exist in the listing
        missing=[d for d in range(1,19) if f"roman/public/1054/L2/{exp}_wfi{d:02d}_f146_cal.asdf" not in keyset]
        dest=get(f"roman/public/1054/L2/{exp}_wfi01_f146_wcs.asdf", W+"wcs_"+exp+".asdf")
        with asdf.open(dest) as af:
            m=af["roman"]["meta"]
            t0=Time(str(m["exposure"]["start_time"]),scale="utc"); t1=Time(str(m["exposure"]["end_time"]),scale="utc")
            filt=str(m["instrument"]["optical_element"]).lower(); exptime=float(m["exposure"]["effective_exposure_time"])
            ra=float(m["wcsinfo"]["ra_ref"]); dec=float(m["wcsinfo"]["dec_ref"]); qual=str(m["exposure"].get("engineering_quality",""))
        dd=np.hypot((ra-FIELD_RA)*np.cos(np.radians(-29.4)), dec-FIELD_DEC); sf_here=int(dd.argmin()); fdist=float(dd.min())
        good=(sf_here==sf and fdist<0.35 and filt=="f146" and abs(exptime-66.41188)<0.01 and str(m["exposure"]["start_time"])[:10]=="2026-09-29" and not missing)
        ok = ok and good
        rows.append(dict(exp=exp,sf=sf,sf_wcs=sf_here,fdist_deg=fdist,filt=filt,exptime=exptime,start=str(m["exposure"]["start_time"]),end=str(m["exposure"]["end_time"]),ra_ref=ra,dec_ref=dec,quality=qual,n_missing_det=len(missing),missing=str(missing),verified=bool(good)))
        print(rows[-1],flush=True)
    S=pd.DataFrame(rows).sort_values("sf"); S.to_csv(W+"sample.csv",index=False)
    lines=[f"L2 1054 listing: _cal={ncal} _wcs={nwcs}", f"primary sample verified={ok} (6 exp x 18 det = 108 det-exp if all verified)"]
    for r in rows: lines.append(str(r))
    lines.append("separations between subfield pointings (arcsec):")
    R=S.sort_values("sf")
    for i in range(6):
        for j in range(i+1,6):
            d=float(np.hypot((R.ra_ref.iloc[i]-R.ra_ref.iloc[j])*np.cos(np.radians(-29.4)), R.dec_ref.iloc[i]-R.dec_ref.iloc[j])*3600)
            lines.append(f" sf{i}-sf{j}: {d:.0f}")
    open(W+"inventory.txt","w").write("\n".join(lines)+"\n")
    print("INVENTORY DONE verified=",ok,flush=True)
    if not ok: sys.exit(2)
if __name__=="__main__": main()
