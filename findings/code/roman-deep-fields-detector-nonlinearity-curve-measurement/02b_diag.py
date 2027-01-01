#!/usr/bin/env python3
"""A4 diagnostic: LINEAR faint-end (19<=mp<21) relation extrapolated to bright
bins; median bright excess, bootstrap SE with faint refits (200 reps);
scramble SD of amplitude A. Reads star_cells_primary.parquet. Kurn, 1 worker."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd

WORK = "work/muse_nonlindeep"
rng = np.random.default_rng(777)
cells = pd.read_parquet(f"{WORK}/star_cells_primary.parquet")

def lin_design(mp, dets, uniq):
    x = np.asarray(mp, float) - 20.0
    cols = [(np.asarray(dets) == u).astype(float) for u in uniq] + [x]
    return np.column_stack(cols)

def excess(g):
    faint = g[(g["mag_pred"] >= 19) & (g["mag_pred"] < 21)]
    if len(faint) < 100:
        return {}
    uniq = np.unique(faint["det"].to_numpy())
    Xf = lin_design(faint["mag_pred"], faint["det"].to_numpy(), uniq)
    coef, *_ = np.linalg.lstsq(Xf, faint["r"].to_numpy(float), rcond=None)
    out = {}
    for a, b in [(17, 18), (18, 19)]:
        s = g[(g["mag_pred"] >= a) & (g["mag_pred"] < b)]
        out[f"n_{a}_{b}"] = len(s)
        if len(s) < 20:
            out[f"excess_{a}_{b}"] = np.nan; out[f"se_{a}_{b}"] = np.nan
            continue
        Xs = lin_design(s["mag_pred"], s["det"].to_numpy(), uniq)
        out[f"excess_{a}_{b}"] = float(np.median(s["r"].to_numpy(float) - Xs @ coef))
        vals = []
        fv = faint.reset_index(drop=True); sv = s.reset_index(drop=True)
        for _ in range(200):
            fb = fv.iloc[rng.integers(0, len(fv), len(fv))]
            sb = sv.iloc[rng.integers(0, len(sv), len(sv))]
            cb, *_ = np.linalg.lstsq(lin_design(fb["mag_pred"], fb["det"].to_numpy(), uniq),
                                     fb["r"].to_numpy(float), rcond=None)
            vals.append(float(np.median(sb["r"].to_numpy(float) -
                                        lin_design(sb["mag_pred"], sb["det"].to_numpy(), uniq) @ cb)))
        out[f"se_{a}_{b}"] = float(np.std(vals))
    return out

rows = []
for (prog, filt), g in cells.groupby(["prog", "filt"], observed=True):
    row = dict(prog=prog, filt=filt, n=len(g))
    row.update(excess(g))
    mp = g["mag_pred"].to_numpy(float); r0 = g["r"].to_numpy(float); dv = g["det"].to_numpy()
    def amp(r):
        b1 = r[(mp >= 17) & (mp < 19)]; b2 = r[(mp >= 20) & (mp < 21)]
        return float(np.median(b1) - np.median(b2)) if len(b1) >= 10 and len(b2) >= 10 else np.nan
    row["A"] = amp(r0)
    avals = []
    for _ in range(200):
        rr = r0.copy()
        for u in np.unique(dv):
            m = dv == u
            rr[m] = rng.permutation(r0[m])
        avals.append(amp(rr))
    row["A_scramble_sd"] = float(np.nanstd(avals))
    rows.append(row)
    print("done", prog, filt, flush=True)
df = pd.DataFrame(rows)
df.to_csv(f"{WORK}/bright_excess_diag.csv", index=False)
print(df.round(4).to_string(index=False))
print("DIAG_DONE")
