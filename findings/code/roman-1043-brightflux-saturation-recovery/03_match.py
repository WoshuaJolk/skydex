import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Match every Gaia G<18 box star (PM-propagated) to nearest Roman detection per
exposure-filter within 2.5 arcsec. No quality cuts beyond psf_flux>0 finite, S/N>=5
(saturation diagnostics ride along: image_flags SATURATED bit=2, sharpness, ...).
One row per (star, exposure-filter): nearest kept, duplicates counted.
Input compact caches: our F213 (+any downloaded) and sibling deepvar F062/F158 cache.
Output: work/muse_1043brightflux/matches.parquet, match_counts.json"""
import sys, json, glob, warnings
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from scipy.spatial import cKDTree

W = "work/muse_1043brightflux"
LOAD = lambda: float(os.getloadavg()[0])
RA0, DEC0 = 294.37, 46.32
COSD = np.cos(np.radians(DEC0))

g = pd.read_csv(f"{W}/gaia_box.csv")
g = g[np.isfinite(g.ra_p) & np.isfinite(g.dec_p)].reset_index(drop=True)
gx = (g.ra_p.values - RA0) * COSD; gy = g.dec_p.values - DEC0
gxy = np.column_stack([gx, gy]) * 3600.0  # arcsec

ex = pd.read_csv(f"{W}/exposures.csv")
def cat_path(exp, filt):
    for base in (f"{W}/cache/catcompact", "work/muse_1043deepvar/cache/catcompact"):
        p = f"{base}/{exp}_{filt}.parquet"
        if os.path.exists(p): return p
    return None

rows = []; ndup = 0; nfiles = 0
for r in ex.itertuples():
    p = cat_path(r.exp, r.filt)
    if p is None:
        print("MISSING", r.exp, r.filt, flush=True); continue
    try:
        d = pd.read_parquet(p)
    except Exception as e:
        print("READFAIL", p, e, flush=True); continue
    nfiles += 1
    ok = np.isfinite(d.ra_psf.values) & np.isfinite(d.dec_psf.values) & np.isfinite(d.psf_flux.values) & (d.psf_flux.values > 0)
    d = d[ok].copy()
    if len(d) == 0: continue
    dxy = np.column_stack([(d.ra_psf.values - RA0) * COSD, d.dec_psf.values - DEC0]) * 3600.0
    tree = cKDTree(dxy)
    dist, idx = tree.query(gxy, k=1)
    m = dist <= 2.5
    if not m.any(): continue
    # duplicates: same star in overlapping detector already nearest-only (k=1); count stars matched twice impossible per file
    sub = d.iloc[idx[m]].copy()
    sub["source_id"] = g.source_id.values[m].astype(np.int64)
    sub["gaia_g"] = g.phot_g_mean_mag.values[m]
    sub["sep_arcsec"] = dist[m]
    sub["exp"] = r.exp; sub["filt"] = r.filt; sub["mjd_mid"] = r.mjd_mid; sub["date"] = r.date
    snr = sub.psf_flux.values / sub.psf_flux_err.values
    sub = sub[snr >= 5]
    if len(sub) == 0: continue
    sub["snr"] = sub.psf_flux.values / sub.psf_flux_err.values
    sub["mag_psf"] = 31.4 - 2.5 * np.log10(sub.psf_flux.values.clip(min=1e-9))
    sub["mag_aper02"] = 31.4 - 2.5 * np.log10(sub.aper02_flux.values.clip(min=1e-9))
    sub["satbit"] = ((sub.image_flags.fillna(0).astype(np.int64).values & 2) != 0).astype(np.int8)
    keep = ["source_id", "gaia_g", "sep_arcsec", "exp", "filt", "mjd_mid", "date", "det",
            "ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err", "snr",
            "mag_psf", "mag_aper02", "aper02_flux", "sharpness", "is_extended",
            "image_flags", "psf_flags", "warning_flags" if "warning_flags" in sub.columns else "psf_flags",
            "nn_distance", "satbit"]
    keep = [k for k in dict.fromkeys(keep) if k in sub.columns]
    rows.append(sub[keep])
    if r.Index % 40 == 0: print(r.Index, r.exp, r.filt, "matchedcum", sum(len(x) for x in rows), "load", round(LOAD(),1), flush=True)

M = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
M.to_parquet(f"{W}/matches.parquet", index=False)
info = dict(n_files=nfiles, n_matches=len(M),
            n_stars=int(M.source_id.nunique()) if len(M) else 0,
            sep_med=float(M.sep_arcsec.median()) if len(M) else None,
            sep_p90=float(M.sep_arcsec.quantile(0.9)) if len(M) else None)
json.dump(info, open(f"{W}/match_counts.json", "w"), indent=1)
print(info)
print(M.groupby("filt").size().to_string() if len(M) else "EMPTY")
