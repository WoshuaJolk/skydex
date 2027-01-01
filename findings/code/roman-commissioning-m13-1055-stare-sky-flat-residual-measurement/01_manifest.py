"""muse_m13skyflat 01_manifest: frozen sample per RULES.md (program 1055 only).

Reads data/index/exposures_1055.csv only. Outputs work/muse_m13skyflat/
sample.csv and manifest_report.txt. Deviations from expected counts are
printed/written, never patched.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
OUT = "work/muse_m13skyflat"

df = pd.read_csv("data/index/exposures_1055.csv", dtype={"exp": str})
df["date"] = df["start"].str[:10]
ok = df[df["quality"] == "OK"].copy()

def pick(g, k):
    g = g.sort_values("start").reset_index(drop=True)
    n = len(g)
    if n <= k:
        return g
    idx = []
    for i in range(k):
        j = int(round(i * (n - 1) / (k - 1)))
        if j not in idx:
            idx.append(j)
    return g.iloc[idx]

rows = []
for filt, gf in ok.groupby("filt"):
    pool = gf[gf["dither"] == "NONE"] if filt == "F146" else gf
    k = 4 if filt == "F146" else 3
    for date, g in pool.groupby("date"):
        sel = pick(g, k)
        for r in sel.itertuples():
            rows.append(dict(prog=1055, filt=filt, date=date, exp=r.exp, start=r.start,
                             mjd_mid=r.mjd_mid, exptime=r.exptime, roll_ref=r.roll_ref,
                             dither=r.dither, n_pool=int(len(g)), k=k, source="new"))
man = pd.DataFrame(rows).sort_values(["filt", "date", "start"]).reset_index(drop=True)
os.makedirs(OUT, exist_ok=True)
man.to_csv(f"{OUT}/sample.csv", index=False)

lines = ["manifest built " + pd.Timestamp.utcnow().isoformat(),
         "exposures: %d (expected 42)" % len(man),
         "det-exposures: %d (expected 756)" % (len(man) * 18),
         man.groupby(["filt", "date"]).size().to_string()]
txt = "\n".join(lines)
open(f"{OUT}/manifest_report.txt", "w").write(txt + "\n")
print(txt)
