"""muse_skyflat 00_pilot: reproduce one reused skyslope frame with this pipeline.

Frozen PASS rule (RULES.md): corr(G_new, G_stored) over kept blocks > 0.995
AND median |G_new - G_stored| / a < 2e-4. On FAIL the measurement must not
start; mechanics only may be fixed (no rule/threshold changes).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys
sys.path.insert(0, "code/muse_skyflat")
import numpy as np, pandas as pd
# import 02_measure without triggering main(): load by file path
import importlib.util
spec = importlib.util.spec_from_file_location("m02", "code/muse_skyflat/02_measure.py")
m02 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m02)

EXP, DET, FILT = "r0104901001001001001_0002", "wfi01", "f062"
man = pd.read_csv("work/muse_skyflat/sample.csv", dtype={"exp": str})
r = man[(man["exp"] == EXP) & (man["filt"].str.upper() == FILT.upper())].iloc[0]
row = m02.measure_one(dict(prog=r["prog"], filt=FILT.upper(), date=r["date"], exp=EXP, det=DET,
                           start=r["start"], mjd_mid=r["mjd_mid"], exptime=r["exptime"],
                           roll_ref=r["roll_ref"], dither=r["dither"]))

new = np.load(f"work/muse_skyflat/grids/{EXP}_{DET}_{FILT}.npz")
old = np.load(f"work/muse_skyflat/reuse_grids/{EXP}_{DET}_{FILT}.npz")
Gn, Go = new["G"], old["G"]
both = np.isfinite(Gn) & np.isfinite(Go)
a = float(row["plane_a_njy_as2"])
corr = float(np.corrcoef(Gn[both], Go[both])[0, 1])
medrel = float(np.median(np.abs(Gn[both] - Go[both])) / abs(a))
nblocks = int(both.sum())
nb_new, nb_old = int(np.isfinite(Gn).sum()), int(np.isfinite(Go).sum())
# bright variant check (secondary, informational)
bb = np.isfinite(new["Gb"]) & np.isfinite(old["Gb"])
corr_b = float(np.corrcoef(new["Gb"][bb], old["Gb"][bb])[0, 1]) if bb.sum() > 10 else float("nan")
ok = (corr > 0.995) and (medrel < 2e-4) and (nb_new == nb_old)
out = [f"pilot {EXP} {DET} {FILT}",
       f"kept blocks new/old: {nb_new}/{nb_old} (compared on {nblocks})",
       f"a_new={a:.4f} nJy/as^2  corr(G)={corr:.6f}  median|dG|/a={medrel:.3e}",
       f"bright variant corr(Gb)={corr_b:.6f} (informational)",
       f"PASS={ok} (frozen: corr>0.995 AND medrel<2e-4 AND equal kept-block counts)"]
txt = "\n".join(out)
open("work/muse_skyflat/pilot_report.txt", "w").write(txt + "\n")
print(txt)
sys.exit(0 if ok else 1)
