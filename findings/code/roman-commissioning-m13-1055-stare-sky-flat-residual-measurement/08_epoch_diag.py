"""muse_m13skyflat 08_epoch_diag: epoch-pure Oct-versus-November diagnostic.

Interpretation only (computed after the frozen analysis; no gate uses it):
for each multi-date (filt,det), Pearson corr between the 2026-10-02 date-mean
arcmin map and the November date-mean map(s) (Nov-04/05 share roll_ref
206.215). For 2-date filters this equals r_xdate; for F146 it separates the
roll epochs that the frozen 3-date split-half mixes. Reads maps_store.npz,
writes epoch_diag.csv.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd

W = "work/muse_m13skyflat"
S = np.load(f"{W}/maps_store.npz")
R = pd.read_csv(f"{W}/maps_summary.csv")


def pear(a, b):
    m = np.isfinite(a) & np.isfinite(b)
    if m.sum() < 8:
        return np.nan
    return float(np.corrcoef(a[m], b[m])[0, 1])


def mean_maps(maps):
    with np.errstate(invalid="ignore"):
        return np.nanmean(np.stack(maps), axis=0)


rows = []
for filt in ["F146", "F087", "F158", "F213"]:
    for det in [f"wfi{d:02d}" for d in range(1, 19)]:
        keys = sorted(k for k in S.files if k.startswith(f"{filt}_{det}_date_"))
        if filt == "F146":
            octm = S[f"{filt}_{det}_date_2026-10-02"]
            novm = mean_maps([S[f"{filt}_{det}_date_2026-11-04"], S[f"{filt}_{det}_date_2026-11-05"]])
        elif len(keys) >= 2:
            octm = S[keys[0]]
            novm = mean_maps([S[k] for k in keys[1:]])
        else:
            continue
        rows.append(dict(filt=filt, det=det, r_epochOct_vs_Nov=pear(octm, novm)))
D = pd.DataFrame(rows)
D.to_csv(f"{W}/epoch_diag.csv", index=False)
M = R.merge(D, on=["filt", "det"], how="left")
pas = M[M["verdict_primary"] == "REPRODUCIBLE-PATTERN"]
print(pas[["filt", "det", "r_xdate", "r_epochOct_vs_Nov", "A8_1e3"]].to_string(index=False))
print("wrote epoch_diag.csv rows:", len(D))
