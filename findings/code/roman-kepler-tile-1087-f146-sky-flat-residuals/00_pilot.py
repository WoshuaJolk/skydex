"""muse_kepskyflat 00_pilot: determinism/mechanics pilot (frozen RULES).
Measure one sample det-exposure twice via identical path; PASS iff grids
identical (corr 1.0, max abs diff 0) and kept blocks >= 100."""
import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import sys
sys.path.insert(0,"code/muse_kepskyflat")
import numpy as np, pandas as pd, importlib.util
spec=importlib.util.spec_from_file_location("m02","code/muse_kepskyflat/02_measure.py")
m02=importlib.util.module_from_spec(spec); spec.loader.exec_module(m02)
man=pd.read_csv("work/muse_kepskyflat/sample.csv", dtype={"exp":str})
r=man.iloc[0]; EXP=str(r["exp"]); DET="wfi01"; FILT="F146"; EP=str(r["epoch"])
row=dict(prog=int(r["prog"]), filt=FILT, date=str(r["date"]), epoch=EP, exp=EXP, det=DET,
         start=str(r["start"]), mjd_mid=float(r["mjd_mid"]), exptime=float(r["exptime"]),
         roll_ref=float(r["roll_ref"]) if np.isfinite(r["roll_ref"]) else np.nan, dither=str(r["dither"]))
row1=m02.measure_one(row)
z1=np.load(f"work/muse_kepskyflat/grids/{EXP}_{DET}_f146.npz"); G1=z1["G"].copy(); Gb1=z1["Gb"].copy()
row2=m02.measure_one(row)
z=np.load(f"work/muse_kepskyflat/grids/{EXP}_{DET}_f146.npz"); G2=z["G"]; Gb2=z["Gb"]
both=np.isfinite(G1)&np.isfinite(G2)
corr=float(np.corrcoef(G1[both],G2[both])[0,1]) if both.sum()>10 else np.nan
maxd=float(np.nanmax(np.abs(G1[both]-G2[both]))) if both.sum() else np.nan
bb=np.isfinite(Gb1)&np.isfinite(Gb2)
maxdb=float(np.nanmax(np.abs(Gb1[bb]-Gb2[bb]))) if bb.any() else np.nan
nb=int(both.sum()); nb1=int(row1["nblocks"]); nb2=int(row2["nblocks"])
ok=(corr>0.999999) and (maxd==0.0) and (maxdb==0.0) and (nb>=100) and (nb1==nb2)
lines=[f"pilot {EXP} {DET} {FILT} epoch={EP}",
 f"kept blocks compared={nb} nblocks={nb1}/{nb2}",
 f"corr(G1,G2)={corr} maxabsdG={maxd} maxabsdGb={maxdb}",
 f"det_ra_med={row1.get('det_ra_med')} det_dec_med={row1.get('det_dec_med')} roll_ref={row1.get('roll_ref')}",
 f"PASS={ok} (frozen: corr>0.999999 AND maxdiff==0 (Amendment M1) AND kept>=100)"]
txt="\n".join(lines)
open("work/muse_kepskyflat/pilot_report.txt","w").write(txt+"\n"); print(txt)
sys.exit(0 if ok else 1)
