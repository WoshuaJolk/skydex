"""muse_skyflat 01_manifest: build the frozen sample and stage reused grids.

Implements exactly the RULES.md sample algorithm. Read-only inputs:
data/index/exposures_<prog>.csv, work/muse_skyslope/{sample.csv,frames.csv,
blocks/*.npz}. Outputs (own folder only):
  work/muse_skyflat/sample.csv          one row per (prog,filt,date) exposure
  work/muse_skyflat/frames_reuse.csv    skyslope frame rows for reused exposures
  work/muse_skyflat/reuse_grids/*.npz   copies of the 234 reused grids
Deviations from the expected counts are printed and written to
work/muse_skyflat/manifest_report.txt; nothing is patched silently.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import shutil, glob
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
OUT = "work/muse_skyflat"

rows = []
for p in ("1049", "1062", "1084"):
    df = pd.read_csv(f"data/index/exposures_{p}.csv")
    df["date"] = df["start"].str[:10]
    ok = df[df["quality"] == "OK"]
    for filt, g in ok.groupby("filt"):
        if filt == "PRISM":
            continue
        dates = sorted(g["date"].unique())
        if len(dates) > 4:
            pos = {0, len(dates) - 1}
            for q in (1 / 3, 2 / 3):
                pos.add(min(range(len(dates)), key=lambda i: abs(i - q * (len(dates) - 1))))
            dates = sorted(set(dates[i] for i in pos))
        for d in dates:
            gg = g[g["date"] == d].sort_values("start")
            r = gg.iloc[1] if len(gg) >= 2 else gg.iloc[0]
            rows.append(dict(prog=int(p), filt=filt, date=d, exp=r["exp"],
                             start=r["start"], mjd_mid=r["mjd_mid"], exptime=r["exptime"],
                             roll_ref=r["roll_ref"], dither=r["dither"],
                             n_on_date=len(gg), second_ok=bool(len(gg) >= 2)))
man = pd.DataFrame(rows).sort_values(["prog", "filt", "date"]).reset_index(drop=True)

sky = pd.read_csv("work/muse_skyslope/sample.csv", dtype={"exp": str})
reuse_exps = set(sky["exp"].unique())
man["source"] = np.where(man["exp"].isin(reuse_exps), "reuse", "new")

os.makedirs(f"{OUT}/reuse_grids", exist_ok=True)
ncopied = 0
for e in reuse_exps:
    for f in glob.glob(f"work/muse_skyslope/blocks/{e}_*.npz"):
        shutil.copy(f, f"{OUT}/reuse_grids/{os.path.basename(f)}")
        ncopied += 1

fr = pd.read_csv("work/muse_skyslope/frames.csv", dtype={"exp": str})
fr = fr[fr["exp"].isin(reuse_exps)].copy()
fr["source"] = "reuse"
fr.to_csv(f"{OUT}/frames_reuse.csv", index=False)

man.to_csv(f"{OUT}/sample.csv", index=False)

n_exp = len(man)
n_reuse_exp = int((man["source"] == "reuse").sum())
n_new_exp = int((man["source"] == "new").sum())
expected = dict(n_exposures=34, reuse_exposures=13, new_exposures=21,
                reuse_det_exposures=234, new_det_exposures=378)
report = [
    f"manifest built {pd.Timestamp.utcnow().isoformat()}",
    f"exposures: {n_exp} (expected {expected['n_exposures']})",
    f"reuse exposures: {n_reuse_exp} (expected {expected['reuse_exposures']})",
    f"new exposures: {n_new_exp} (expected {expected['new_exposures']})",
    f"reuse grids copied: {ncopied} (expected {expected['reuse_det_exposures']})",
    f"new det-exposures to read: {n_new_exp * 18} (expected {expected['new_det_exposures']})",
    f"frames_reuse.csv rows: {len(fr)}",
    "dates not using second-OK exposure: " + str(int((~man['second_ok']).sum())),
]
txt = "\n".join(report)
open(f"{OUT}/manifest_report.txt", "w").write(txt + "\n")
print(txt)
