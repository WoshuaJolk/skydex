import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Match every Gaia G<18 box star (PM-propagated) to the nearest Roman
detection per exposure-filter within 2.5 arcsec, using the slim _0001
census (01_download.py). No quality cuts beyond psf_flux>0 finite, S/N>=5.
Pointing index per exposure from the visit-index centres (nearest of the
17 F213 _0001 centres). Displaced control C5 (+60 arcsec Dec) matched
identically and counted. Outputs matches.parquet, match_counts.json."""
import sys, json, csv, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from scipy.spatial import cKDTree

W = "work/muse_1007brightflux"
RA0, DEC0 = 294.40, 46.35; COSD = float(np.cos(np.radians(DEC0)))

# --- pointing centres from visit index (F213, _0001 rows) ---
vi = list(csv.DictReader(open("work/transients/followup/CT1_third_roman_visits.csv")))
centres = {}
for r in vi:
    if r["prog"] == "1007" and r["exp"].endswith("_0001"):
        centres.setdefault(r["visit"], (float(r["ra_ref"]), float(r["dec_ref"])))
f213centres = {}
for r in vi:
    if r["prog"] == "1007" and r["filt"] == "f213" and r["exp"].endswith("_0001"):
        f213centres[r["visit"]] = (float(r["ra_ref"]), float(r["dec_ref"]))
pts = sorted(f213centres.values())
assert len(pts) == 17, len(pts)
def pointing_of(visit):
    ra, dec = centres[visit]
    d = [((ra - a) * COSD) ** 2 + (dec - b) ** 2 for a, b in pts]
    return int(np.argmin(d))

g = pd.read_csv(f"{W}/gaia_box.csv")
g = g[np.isfinite(g.ra_p) & np.isfinite(g.dec_p)].reset_index(drop=True)
def xy(ra, dec): return np.column_stack([(np.asarray(ra) - RA0) * COSD, np.asarray(dec) - DEC0]) * 3600.0
gxy = xy(g.ra_p.values, g.dec_p.values)
gxy_shift = xy(g.ra_p.values, g.dec_p.values + 60.0 / 3600.0)

ex = pd.read_csv(f"{W}/exposures.csv")
ex["visit"] = ex.exp.str.rsplit("_", n=1).str[0]
ex["pointing"] = ex.visit.map(pointing_of)
print("exposures", len(ex), "pointings", ex.pointing.nunique(), flush=True)

def match_all(gxy_use, tag):
    rows = []; ndup = 0; nfiles = 0
    for r in ex.itertuples():
        p = f"{W}/cache/catcompact/{r.exp}_{r.filt}.parquet"
        if not os.path.exists(p):
            print("MISSING", p, flush=True); continue
        try: d = pd.read_parquet(p)
        except Exception as e: print("READFAIL", p, e, flush=True); continue
        nfiles += 1
        ok = np.isfinite(d.ra_psf.values) & np.isfinite(d.dec_psf.values) & np.isfinite(d.psf_flux.values) & (d.psf_flux.values > 0)
        d = d[ok]
        if len(d) == 0: continue
        tree = cKDTree(xy(d.ra_psf.values, d.dec_psf.values))
        dist, idx = tree.query(gxy_use, k=1)
        m = dist <= 2.5
        if not m.any(): continue
        sub = d.iloc[idx[m]].copy()
        sub["source_id"] = g.source_id.values[m].astype(np.int64)
        sub["gaia_g"] = g.phot_g_mean_mag.values[m]
        sub["sep_arcsec"] = dist[m]
        sub["exp"] = r.exp; sub["filt"] = r.filt; sub["mjd_mid"] = r.mjd_mid
        sub["visit"] = r.visit; sub["pointing"] = r.pointing
        snr = sub.psf_flux.values / sub.psf_flux_err.values
        sub = sub[snr >= 5]
        if len(sub) == 0: continue
        pf = sub.psf_flux.values
        sub["mag_psf"] = 31.4 - 2.5 * np.log10(np.clip(pf, 1e-9, None))
        for c in ("aper02_flux", "aper08_flux", "aper16_flux"):
            v = sub[c].values.astype(float)
            sub["mag_" + c.replace("_flux", "")] = np.where(v > 0, 31.4 - 2.5 * np.log10(np.where(v > 0, v, 1)), np.nan)
        sub["satbit"] = ((pd.to_numeric(sub.image_flags, errors="coerce").fillna(0).astype(np.int64).values & 2) != 0).astype(np.int8)
        rows.append(sub)
    M = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
    return M, nfiles

M, nfiles = match_all(gxy, "real")
drop = [c for c in M.columns if c not in ("source_id","gaia_g","sep_arcsec","exp","filt","mjd_mid","visit","pointing","det",
        "ra_psf","dec_psf","x_psf","y_psf","psf_flux","psf_flux_err","aper02_flux","aper02_flux_err","aper08_flux","aper16_flux",
        "mag_psf","mag_aper02","mag_aper08","mag_aper16","sharpness","is_extended","image_flags","image_flags2","psf_flags",
        "warning_flags","nn_distance","psf_gof","satbit","label")]
M = M.drop(columns=[c for c in drop if c in M.columns], errors="ignore")
M.to_parquet(f"{W}/matches.parquet", index=False)

Ms, _ = match_all(gxy_shift, "shift60")
c5 = dict(n_shift_matches=int(len(Ms)),
          n_shift_bright=int((Ms.gaia_g < 13).sum()) if len(Ms) else 0,
          n_shift_stars=int(Ms.source_id.nunique()) if len(Ms) else 0,
          n_shift_bright_stars=int(Ms.loc[Ms.gaia_g < 13, "source_id"].nunique()) if len(Ms) else 0)
info = dict(n_files=nfiles, n_matches=int(len(M)),
            n_stars=int(M.source_id.nunique()) if len(M) else 0,
            n_bright_stars=int(M.loc[M.gaia_g < 13, "source_id"].nunique()) if len(M) else 0,
            sep_med=float(M.sep_arcsec.median()) if len(M) else None,
            sep_p90=float(M.sep_arcsec.quantile(0.9)) if len(M) else None,
            C5_displaced=c5)
json.dump(info, open(f"{W}/match_counts.json", "w"), indent=1)
print(info)
if len(M): print(M.groupby("filt").size().to_string())
print("done")
