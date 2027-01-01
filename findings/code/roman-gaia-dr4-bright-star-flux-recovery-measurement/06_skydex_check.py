import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import subprocess, sys
import pandas as pd

W = "./work/muse_gaiadr4brightflux"
unk = pd.read_csv(f"{W}/UNKNOWN-OBJECTS.csv")
tgt = pd.read_csv(f"{W}/targets_bright.csv", usecols=["source_id", "ra", "dec"])
pos = tgt.groupby("source_id").first().reset_index()
m = unk.merge(pos, on="source_id", how="left")
lines = []
for sid, g in m.groupby("source_id"):
    ra, dec = float(g.ra.iloc[0]), float(g.dec.iloc[0])
    r = subprocess.run([sys.executable, "code/skydex/match.py", str(ra), str(dec), "10"],
                       capture_output=True, text=True, timeout=120)
    out = (r.stdout + r.stderr).strip().replace("\n", " | ")[:300]
    lines.append(f"source_id={sid} ra={ra:.6f} dec={dec:.6f} disp={g.disposition.iloc[0]} n_flag={int(g.n_flag.iloc[0])} match10as: {out}")
    print(lines[-1], flush=True)
open(f"{W}/skydex_check.txt", "w").write("\n".join(lines) + "\n")
print("done", len(lines))
