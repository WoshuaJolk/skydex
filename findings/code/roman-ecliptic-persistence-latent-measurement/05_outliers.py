import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, subprocess, math, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from catread import read_remote_parquet_columns
from loadgate import gate
from s3util import ls
from scipy.spatial import cKDTree
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticpersistence") + "/"
gate()
O = pd.read_csv(W+"outliers_amended.csv", dtype={"prog": str}) if os.path.exists(W+"outliers_amended.csv") else pd.DataFrame()
Q = pd.read_csv(W+"quads.csv", dtype={"prog": str}).set_index("item_id")
SIZES = {}
for prog in ("1020", "1083"):
    _, keys = ls(f"roman/public/{prog}/L4/")
    for k, m, s in keys:
        if k.endswith("_cat.parquet") and "_p_" not in k: SIZES[k] = s
COLS = ["x_psf", "y_psf", "ra", "dec", "aper04_flux"]
_cache = {}
def getcat(prog, exp, filt, det):
    key = (prog, exp, filt, det)
    if key in _cache: return _cache[key]
    gate()
    k = f"roman/public/{prog}/L4/{exp}_wfi{det:02d}_{filt}_cat.parquet"
    out, meta, nb = read_remote_parquet_columns(k, SIZES[k], COLS)
    x = out["x_psf"].astype(float); y = out["y_psf"].astype(float); ra = out["ra"].astype(float); dec = out["dec"].astype(float); ap = out["aper04_flux"].astype(float)
    ok = np.isfinite(x) & np.isfinite(y) & np.isfinite(ra) & np.isfinite(dec)
    d = dict(x=x[ok], y=y[ok], ra=ra[ok], dec=dec[ok], ap=ap[ok], tree=cKDTree(np.c_[x[ok], y[ok]]))
    _cache[key] = d; return d
def local_sky(cat, x0, y0, k=30):
    dd, j = cat["tree"].query([x0, y0], k=k+1)
    jj = j[dd > 0.01][:k]
    if len(jj) < 8: return np.nan, np.nan
    dx = cat["x"][jj]-x0; dy = cat["y"][jj]-y0
    A = np.c_[np.ones(len(jj)), dx, dy]
    cra, *_ = np.linalg.lstsq(A, cat["ra"][jj], rcond=None); cdec, *_ = np.linalg.lstsq(A, cat["dec"][jj], rcond=None)
    return float(cra[0]), float(cdec[0])

if len(O) == 0:
    open(W+"outliers_table.txt", "w").write("### outliers_vetted.csv\n(none pass the frozen gates)\n")
    print("DONE 0 outliers")
    sys.exit(0)

r0 = O.iloc[0]; q0 = Q.loc[r0.item_id]
cat0 = getcat(str(r0.prog), str(q0.succ1_exp), str(q0.succ1_filt), int(r0.det))
rng = np.random.default_rng(5); idx = rng.integers(0, len(cat0["x"]), 300); errs = []
for i in idx:
    ra, dec = local_sky(cat0, float(cat0["x"][i]), float(cat0["y"][i]))
    if np.isfinite(ra): errs.append(np.hypot((ra-cat0["ra"][i])*np.cos(np.radians(dec)), dec-cat0["dec"][i])*3600)
print(f"local-sky validation: median err {np.median(errs):.3f} arcsec p84 {np.percentile(errs, 84):.3f} n={len(errs)}", flush=True)

rows = []; skyrows = []
for ri, r in enumerate(O.itertuples()):
    q = Q.loc[r.item_id]; detlist = [int(v) for v in str(q.dets).split(",")]
    scat = getcat(str(r.prog), str(q.succ1_exp), str(q.succ1_filt), int(r.det))
    ra, dec = local_sky(scat, float(r.x), float(r.y))
    parts = []
    if np.isfinite(ra):
        cosd = math.cos(math.radians(dec))
        others = [("pred", q.pred_exp, q.pred_filt)]
        if isinstance(q.succ2_exp, str) and q.succ2_exp: others.append(("lag2", q.succ2_exp, q.succ2_filt))
        if isinstance(q.succ3_exp, str) and q.succ3_exp: others.append(("lag3", q.succ3_exp, q.succ3_filt))
        for lab, exp, filt in others:
            best = None
            for det in detlist:
                c = getcat(str(r.prog), str(exp), str(filt), det)
                sep = np.hypot((c["ra"]-ra)*cosd, (c["dec"]-dec))*3600.0
                j = int(np.argmin(sep))
                if best is None or sep[j] < best[0]: best = (float(sep[j]), det, float(c["ap"][j]))
            if best and best[0] <= 1.0: parts.append(f"{lab}:{exp} det{best[1]} sep{best[0]:.2f} aper04={best[2]:.0f}")
    same = "; ".join(parts) if parts else "none in sampled dets of pred/lag2/lag3"
    rows.append(dict(target_row=int(r.target_row), sample=r.sample, item_id=r.item_id, filt=r.filt, det=int(r.det),
                     x=r.x, y=r.y, pred_ra=ra, pred_dec=dec, ab=r.ab, sat=bool(r.sat), fluxcorr=float(r.flux_corr),
                     errcorr=float(r.err_corr), R=float(r.R), ratio_to_median=float(r.ratio_to_median),
                     same_sky=same, skydex=""))
    if np.isfinite(ra): skyrows.append(dict(target_row=int(r.target_row), ra=ra, dec=dec))
    if ri % 25 == 0: print(ri, "/", len(O), flush=True)
R = pd.DataFrame(rows)
try:
    pd.DataFrame(skyrows).to_csv(W+"outlier_sky.csv", index=False)
    out = subprocess.run([ROOT+"/.venv/bin/python", ROOT+"/code/skydex/match.py", "--csv", W+"outlier_sky.csv",
                          "--ra-col", "ra", "--dec-col", "dec", "--id-col", "target_row", "--radius", "10",
                          "--out", W+"skydex_matches.csv"], cwd=ROOT, capture_output=True, text=True, timeout=900)
    print(out.stdout[-1500:], flush=True)
    if os.path.exists(W+"skydex_matches.csv"):
        Mx = pd.read_csv(W+"skydex_matches.csv", dtype={"query": str})
        mp = {}
        for qid, g in Mx.groupby("query"):
            mp[str(qid)] = f"{g.finding_id.iloc[0]} sep{g.sep_arcsec.min():.1f}arcsec"
        R["skydex"] = R.target_row.astype(str).map(mp).fillna("no match within 10arcsec")
    else:
        R["skydex"] = "NOT CHECKED (match.py produced no output file)"
except Exception as e:
    R["skydex"] = f"NOT CHECKED ({e})"
R["classification"] = np.where(R.same_sky.str.startswith(("pred", "lag")), "sky source seen elsewhere", "unexplained latent outlier")
R.to_csv(W+"outliers_vetted.csv", index=False)
with open(W+"outliers_table.txt", "w") as f:
    f.write("### outliers_vetted.csv (frozen gates incl. centre dc>3; sky positions by local catalogue affine interpolation in the successor image)\n")
    f.write(R.to_string(index=False))
print("DONE", len(R), "unexplained", int((R.classification == "unexplained latent outlier").sum()))
