"""muse_1007skyflat 01_manifest: build the frozen 1007 sample (RULES.md).

Per filter: visits in chronological order; pointing indices
unique(round(linspace(0,16,4))) = [0,5,11,16]; repeats 2 and 3 of each
selected visit. 8 exposures per filter, 64 total.
Reads work/muse_1007persistence/exposures_1007_full.csv (metadata-only
WCS inventory, read-only) + writes work/muse_1007skyflat/sample.csv and
manifest_report.txt. Fails loudly if the inventory is absent."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
OUT = "work/muse_1007skyflat"
INV = "work/muse_1007persistence/exposures_1007_full.csv"
POINT_IDX = [0, 5, 11, 16]  # unique(round(linspace(0,16,4)))
REPEATS = [2, 3]

if not os.path.exists(INV):
    raise SystemExit(f"inventory not found: {INV} (see RULES.md; not rebuilt here)")
df = pd.read_csv(INV, dtype={"exp": str, "visit": str})
ok = df[df["quality"] == "OK"].copy()
os.makedirs(OUT, exist_ok=True)
rows = []
for filt, g in sorted(ok.groupby("filt")):
    filt_u = str(filt).upper()
    visits = sorted(g["visit"].unique(), key=lambda v: g.loc[g["visit"] == v, "start"].min())
    chosen_idx = [i for i in POINT_IDX if i < len(visits)]
    for pi in chosen_idx:
        vis = visits[pi]
        half = "early" if pi in POINT_IDX[:2] else "late"
        gv = g[g["visit"] == vis].sort_values("start").reset_index(drop=True)
        for _, r in gv.iterrows():
            rep = int(r["repeat"]) if str(r["repeat"]).strip() not in ("", "nan") else None
            # repeat number in start order within the visit (1-based), from file order
            if rep not in REPEATS:
                continue
            rows.append(dict(prog=1007, filt=filt_u, date=str(r["start"])[:10], exp=str(r["exp"]),
                             start=r["start"], mjd_mid=r["mjd_mid"], exptime=r["exptime"],
                             roll_ref=r["roll_ref"], visit=str(vis), pointing_idx=pi,
                             pointing_half=half, repeat=rep,
                             target_ra=r["ra_ref"], target_dec=r["dec_ref"],
                             n_visits_filt=len(visits)))
man = pd.DataFrame(rows).sort_values(["filt", "start", "exp"]).reset_index(drop=True)
man.to_csv(f"{OUT}/sample.csv", index=False)
report = [f"manifest built {pd.Timestamp.utcnow().isoformat()}",
          f"source inventory: {INV} ({len(df)} rows, {len(ok)} OK)",
          f"exposures: {len(man)} (expected 64 = 8 filters x 4 pointings x 2 repeats)",
          f"det-exposures planned: {len(man) * 18} (expected 1152)",
          f"pointing indices (0-based per filter): {POINT_IDX}; repeats: {REPEATS}"]
for filt, g in man.groupby("filt"):
    report.append(f"{filt}: n={len(g)} pointings={sorted(g.pointing_idx.unique())} "
                  f"repeats={sorted(g.repeat.unique())} roll {g.roll_ref.min():.3f}-{g.roll_ref.max():.3f} "
                  f"dates={sorted(g.date.unique())}")
txt = "\n".join(report)
open(f"{OUT}/manifest_report.txt", "w").write(txt + "\n")
print(txt)
