import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
"""Outlier vetting (frozen RULES.md): local-affine sky position of each latent
pixel in the lag-1 successor catalogue (compact cache), same-sky check in the
predecessor (and lag-2) catalogues over sampled detectors, Skydex index
match within 10 arcsec. No new source is claimed from this table."""
import sys, subprocess, math, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
import pyarrow.parquet as pq
from scipy.spatial import cKDTree
ROOT = "the project root"; W = ROOT + "/work/muse_1043persistence/"
CACHE = ROOT + "/work/muse_1043deepvar/cache/catcompact/"
O = pd.read_csv(W + "outliers_amended.csv", dtype={"pair_id": str})
PAIRS = pd.read_csv(W + "pairs.csv", dtype={"pair_id": str}).set_index("pair_id")
_cache = {}
def getcat(exp, filt, det):
    k = (exp, filt, det)
    if k in _cache: return _cache[k]
    t = pq.read_table(f"{CACHE}{exp}_{filt}.parquet", columns=["ra_psf", "dec_psf", "x_psf", "y_psf", "aper02_flux", "det"])
    m = t.column("det").to_numpy() == det
    x = t.column("x_psf").to_numpy()[m].astype(float); y = t.column("y_psf").to_numpy()[m].astype(float)
    ra = t.column("ra_psf").to_numpy()[m].astype(float); dec = t.column("dec_psf").to_numpy()[m].astype(float)
    ap = t.column("aper02_flux").to_numpy()[m].astype(float)
    ok = np.isfinite(x) & np.isfinite(y) & np.isfinite(ra) & np.isfinite(dec)
    d = dict(x=x[ok], y=y[ok], ra=ra[ok], dec=dec[ok], ap=ap[ok], tree=cKDTree(np.c_[x[ok], y[ok]]))
    _cache[k] = d; return d

def local_sky(cat, x0, y0, k=30):
    dd, j = cat["tree"].query([x0, y0], k=k + 1)
    jj = j[dd > 0.01][:k]
    if len(jj) < 8: return np.nan, np.nan
    dx = cat["x"][jj] - x0; dy = cat["y"][jj] - y0
    A = np.c_[np.ones(len(jj)), dx, dy]
    cra, *_ = np.linalg.lstsq(A, cat["ra"][jj], rcond=None); cdec, *_ = np.linalg.lstsq(A, cat["dec"][jj], rcond=None)
    return float(cra[0]), float(cdec[0])

if len(O):
    r0 = O.iloc[0]; q0 = PAIRS.loc[r0.pair_id]
    cat0 = getcat(str(q0.succ1_exp), str(q0.succ1_filt), int(r0.det))
    rng = np.random.default_rng(5); idx = rng.integers(0, len(cat0["x"]), 300); errs = []
    for i in idx:
        ra, dec = local_sky(cat0, float(cat0["x"][i]), float(cat0["y"][i]))
        if np.isfinite(ra): errs.append(np.hypot((ra - cat0["ra"][i]) * np.cos(np.radians(dec)), dec - cat0["dec"][i]) * 3600)
    print("local-sky validation: median err %.3f arcsec p84 %.3f n=%d" % (np.median(errs), np.percentile(errs, 84), len(errs)), flush=True)
    VAL = f"median affine-sky error {np.median(errs):.3f} arcsec on first outlier successor catalogue (n={len(errs)})"
else:
    VAL = "no outliers; validation not run"

rows = []; skyrows = []
for ri, r in enumerate(O.itertuples()):
    q = PAIRS.loc[r.pair_id]; detlist = [int(v) for v in str(q.dets).split(",")]
    scat = getcat(str(q.succ1_exp), str(q.succ1_filt), int(r.det))
    ra, dec = local_sky(scat, float(r.x), float(r.y))
    parts = []
    if np.isfinite(ra):
        cosd = math.cos(math.radians(dec))
        checks = [("pred", q.pred_exp, q.pred_filt)]
        if isinstance(q.succ2_exp, str) and q.succ2_exp:
            checks.append(("lag2", q.succ2_exp, q.succ2_filt))
        for lab, exp, filt in checks:
            best = None
            for det in detlist:
                c = getcat(str(exp), str(filt), det)
                if len(c["ra"]) == 0: continue
                sep = np.hypot((c["ra"] - ra) * cosd, (c["dec"] - dec)) * 3600.0
                j = int(np.argmin(sep))
                if best is None or sep[j] < best[0]: best = (float(sep[j]), det, float(c["ap"][j]))
            if best and best[0] <= 1.0: parts.append(f"{lab}:{exp} det{best[1]} sep{best[0]:.2f} aper02={best[2]:.0f}")
    same = "; ".join(parts) if parts else "none in sampled dets of pred/lag2"
    rows.append(dict(target_row=int(r.target_row), pair_id=r.pair_id, samp=r.samp, det=int(r.det), x=r.x, y=r.y,
                     pred_ra=ra, pred_dec=dec, ab=r.ab, sat=bool(r.sat), fluxcorr=r.pdflux02, errcorr=r.pderr02,
                     R=r.R1, ratio_to_median=r.ratio_to_median, same_sky=same, skydex=""))
    if np.isfinite(ra): skyrows.append(dict(target_row=int(r.target_row), ra=ra, dec=dec))
    if ri % 20 == 0: print(ri, "/", len(O), flush=True)
R = pd.DataFrame(rows, columns=["target_row", "pair_id", "samp", "det", "x", "y", "pred_ra", "pred_dec", "ab", "sat", "fluxcorr", "errcorr", "R", "ratio_to_median", "same_sky", "skydex"])
try:
    pd.DataFrame(skyrows).to_csv(W + "outlier_sky.csv", index=False)
    if skyrows:
        out = subprocess.run([ROOT + "/.venv/bin/python", ROOT + "/code/skydex/match.py", "--csv", W + "outlier_sky.csv",
                              "--ra-col", "ra", "--dec-col", "dec", "--id-col", "target_row", "--radius", "10",
                              "--out", W + "skydex_matches.csv"], cwd=ROOT, capture_output=True, text=True, timeout=900)
        print(out.stdout[-1200:], flush=True)
        if os.path.exists(W + "skydex_matches.csv"):
            Mx = pd.read_csv(W + "skydex_matches.csv", dtype={"query": str}); mp = {}
            for qid, g in Mx.groupby("query"):
                mp[str(qid)] = f"{g.finding_id.iloc[0]} sep{g.sep_arcsec.min():.1f}arcsec"
            if len(R): R["skydex"] = R.target_row.astype(str).map(mp).fillna("no match within 10arcsec")
    else:
        R["skydex"] = "no sky position derived"
except Exception as e:
    R["skydex"] = f"NOT CHECKED ({e})"
if len(R):
    R["classification"] = np.where(R.same_sky.str.startswith(("pred", "lag")), "sky source seen elsewhere", "unexplained latent outlier")
else:
    R["classification"] = pd.Series(dtype=str)
R.to_csv(W + "outliers_vetted.csv", index=False)
with open(W + "outliers_table.txt", "w") as f:
    f.write("### outliers_vetted.csv (frozen gates in RULES.md; sky positions by local catalogue affine interpolation in the lag-1 successor image)\n")
    f.write(VAL + "\n")
    if len(R) > 400:
        f.write("Table truncated to the 400 rows of largest paired-difference flux significance (frozen 450 KB rule); full table in outliers_vetted.csv in the working folder.\n")
        Rt = R.assign(sig=R.fluxcorr / R.errcorr).sort_values("sig", ascending=False).head(400).drop(columns=["sig"])
        f.write(Rt.to_string(index=False) + "\n")
        f.write(f"total vetted rows (full): {len(R)}\n")
    else:
        f.write(R.to_string(index=False) if len(R) else "(none)\n")
nun = int((R.classification == "unexplained latent outlier").sum()) if len(R) else 0
print("DONE outliers vetted", len(R), "unexplained", nun, flush=True)
