"""muse_bulgeskyflat 01_manifest: build the frozen 1054 sample (RULES.md).

Per filter: 4 quality-OK exposures (Amendment T1, timing); slots round-robin by date; within
(filter,date) drop the first OK exposure, pick allocated count equally
spaced in start order. Reads data/index/exposures_1054.csv only.
Outputs work/muse_bulgeskyflat/sample.csv + manifest_report.txt.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
OUT = "work/muse_bulgeskyflat"
NPER = 4  # Amendment T1 (was 6; timing mechanics only)

df = pd.read_csv("data/index/exposures_1054.csv")
df["date"] = df["start"].str[:10]
ok = df[df["quality"] == "OK"]
rows = []
for filt, g in sorted(ok.groupby("filt")):
    dates = sorted(g["date"].unique())
    alloc = {d: 0 for d in dates}
    for k in range(NPER):
        alloc[dates[k % len(dates)]] += 1
    chosen = []
    for d in dates:
        gg = g[g["date"] == d].sort_values("start").reset_index(drop=True)
        gg = gg.iloc[1:]  # drop first OK exposure per (filter,date): trailed-visit guard
        m = min(alloc[d], len(gg))
        if m == 0:
            continue
        idx = np.unique(np.round(np.linspace(0, len(gg) - 1, m)).astype(int))
        for i in idx:
            r = gg.iloc[i]
            chosen.append(dict(prog=1054, filt=filt, date=d, exp=r["exp"], start=r["start"],
                               mjd_mid=r["mjd_mid"], exptime=r["exptime"], roll_ref=r["roll_ref"],
                               dither=r["dither"], target_ra=r["target_ra"], target_dec=r["target_dec"],
                               slot_date_alloc=alloc[d], n_on_date_filt=int(len(g[g["date"] == d]))))
    # top up to 6 if a date pool was short (mechanical, reported)
    if len(chosen) < NPER:
        extra = []
        used = set(c["exp"] for c in chosen)
        pool = g.sort_values("start")
        pool = pool[~pool["exp"].isin(used)]
        dates_seen = set(c["date"] for c in chosen)
        pool = pool[pool.apply(lambda r: r["exp"] != g[g.date == r["date"]].sort_values("start").iloc[0]["exp"], axis=1)]
        for _, r in pool.iterrows():
            if len(chosen) + len(extra) >= NPER:
                break
            extra.append(dict(prog=1054, filt=filt, date=r["date"], exp=r["exp"], start=r["start"],
                              mjd_mid=r["mjd_mid"], exptime=r["exptime"], roll_ref=r["roll_ref"],
                              dither=r["dither"], target_ra=r["target_ra"], target_dec=r["target_dec"],
                              slot_date_alloc=0, n_on_date_filt=int(len(g[g["date"] == r["date"]]))))
        chosen += extra
    chosen.sort(key=lambda c: c["start"])
    rows += chosen

man = pd.DataFrame(rows).sort_values(["filt", "date", "start"]).reset_index(drop=True)
man.to_csv(f"{OUT}/sample.csv", index=False)
report = [f"manifest built {pd.Timestamp.utcnow().isoformat()}",
          f"exposures: {len(man)} (expected 32 = 8 filters x 4, Amendment T1)",
          f"det-exposures planned: {len(man) * 18} (expected 576)"]
for filt, g in man.groupby("filt"):
    report.append(f"{filt}: n={len(g)} dates={sorted(g.date.unique())} "
                  f"roll {g.roll_ref.min():.2f}-{g.roll_ref.max():.2f} "
                  f"tgt_ra {g.target_ra.min():.3f}-{g.target_ra.max():.3f} tgt_dec {g.target_dec.min():.3f}-{g.target_dec.max():.3f}")
txt = "\n".join(report)
open(f"{OUT}/manifest_report.txt", "w").write(txt + "\n")
print(txt)
