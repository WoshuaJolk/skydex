"""muse_1043skyflat 01_manifest: build the frozen 1043 sample (RULES.md).

Per (filter in {F062,F158}, epoch in {E1,E2,E3}): earliest and latest
date of the epoch in the sibling exposure list; per selected date take
exposure #2 in start order, plus the overlap-pointing (segment 002)
second exposure if present else exposure #3. Reads
work/muse_1043deepvar/exposures.csv only (metadata). No pixel statistic.
Outputs work/muse_1043skyflat/sample.csv + manifest_report.txt.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
OUT = "work/muse_1043skyflat"
EPOCHS = {"E1": ("2026-09-20", "2026-10-08"), "E2": ("2026-10-14", "2026-11-06"),
          "E3": ("2026-11-11", "2026-12-06")}
FILTS = ["f062", "f158"]

df = pd.read_csv("work/muse_1043deepvar/exposures.csv", dtype={"exp": str, "filt": str})
df["date"] = df["date"].astype(str)
rows = []
for epoch, (d0, d1) in EPOCHS.items():
    for filt in FILTS:
        g = df[(df.filt == filt) & (df.date >= d0) & (df.date <= d1)]
        dates = sorted(g.date.unique())
        for slot, date in enumerate([dates[0], dates[-1]]):
            gg = g[g.date == date].sort_values("start").reset_index(drop=True)
            picks = []
            if len(gg) >= 2:
                picks.append((2, gg.iloc[1], "main"))
            ov = gg[gg.exp.str[8:11] == "002"].reset_index(drop=True)
            if len(ov) >= 2:
                picks.append((2, ov.iloc[1], "overlap"))
            elif len(gg) >= 3:
                picks.append((3, gg.iloc[2], "repeat3"))
            seen = set()
            for _p, r, t in picks:
                if r["exp"] in seen:
                    continue
                seen.add(r["exp"])
                rows.append(dict(prog=1043, filt=str(r["filt"]).upper(), epoch=epoch,
                                 date_slot=slot, date=date, exp=str(r["exp"]),
                                 start=str(r["start"]), mjd_mid=float(r["mjd_mid"]),
                                 pointing=t, seg=str(r["exp"])[8:11],
                                 n_on_date_filt=int(len(gg))))
man = pd.DataFrame(rows).sort_values(["epoch", "filt", "date", "start"]).reset_index(drop=True)
man.to_csv(f"{OUT}/sample.csv", index=False)
report = [f"manifest built {pd.Timestamp.utcnow().isoformat()}",
          f"exposures: {len(man)} (expected 24 = 2 filters x 3 epochs x 2 dates x 2)",
          f"det-exposures planned: {len(man) * 18} (expected 432)"]
for (epoch, filt), g in man.groupby(["epoch", "filt"]):
    report.append(f"{epoch} {filt}: n={len(g)} dates={sorted(g.date.unique())} "
                  f"pointings={g.pointing.value_counts().to_dict()} exps={list(g.exp)}")
txt = "\n".join(report)
open(f"{OUT}/manifest_report.txt", "w").write(txt + "\n")
print(txt)
