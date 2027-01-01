import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
"""Per-exposure scan -> (source, detector) units. Frozen RULES 2026-12-14.
Match radius 1.0 arcsec; unit mag = median psf mag; flags recorded per RULES."""
import glob
import numpy as np, pandas as pd, pyarrow.parquet as pq
from scipy.spatial import cKDTree

W = "work/muse_kepnonlin"
S = pd.read_parquet(f"{W}/sources.parquet")
fp = pd.read_csv("work/pm/kepler1087/footprint_det.csv", usecols=["exp", "mjd"])
exp_mjd = fp.groupby("exp")["mjd"].first().to_dict()
files = sorted(glob.glob("work/pm/kepler1087/roman/*_f146.parquet"))
print("files", len(files), "sources", len(S), flush=True)

ra0 = np.radians(np.median(S["ra"])); dec0 = np.radians(np.median(S["dec"]))
def unit_vec(ra_deg, dec_deg):
    r = np.deg2rad(np.asarray(ra_deg, float)); d = np.deg2rad(np.asarray(dec_deg, float))
    return np.column_stack([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)])
cand_xyz = unit_vec(S["ra"], S["dec"])
MAXD = np.tan(np.radians(1.0 / 3600.0))  # chord ~ angle for 1 arcsec
COLS = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
        "aper08_flux", "sharpness", "image_flags", "det"]
CACHE = f"{W}/detections_matched.parquet"
if os.path.exists(CACHE):
    print("reusing cached matched detections:", CACHE, flush=True)
    D = pd.read_parquet(CACHE)
    parts = None
else:
    parts = []
for i, f in enumerate(files if parts is not None else []):
    exp = os.path.basename(f)[:-len("_f146.parquet")]
    t = pq.read_table(f, columns=COLS).to_pandas()
    flux = t["psf_flux"].to_numpy(float)
    ok = np.isfinite(t["ra_psf"]) & np.isfinite(t["dec_psf"]) & np.isfinite(flux) & (flux > 0)
    t = t.loc[ok].reset_index(drop=True)
    if len(t) == 0:
        continue
    tree = cKDTree(unit_vec(t["ra_psf"], t["dec_psf"]))
    d, j = tree.query(cand_xyz, k=1, distance_upper_bound=MAXD)
    hit = np.isfinite(d)
    if not hit.any():
        continue
    jj = j[hit]
    r = pd.DataFrame({
        "sidx": np.where(hit)[0].astype(np.int64),
        "exp": exp, "mjd": exp_mjd.get(exp, np.nan),
        "det": t["det"].to_numpy(float)[jj].astype(int),
        "mag": 31.4 - 2.5 * np.log10(t["psf_flux"].to_numpy(float)[jj]),
        "snr": (t["psf_flux"] / t["psf_flux_err"]).to_numpy(float)[jj],
        "sharp": t["sharpness"].to_numpy(float)[jj],
        "iflag": t["image_flags"].to_numpy(np.int64)[jj],
        "aper_ratio": (t["aper08_flux"] / t["psf_flux"]).to_numpy(float)[jj],
        "x": t["x_psf"].to_numpy(float)[jj], "y": t["y_psf"].to_numpy(float)[jj],
    })
    parts.append(r)
    if i % 100 == 0:
        print(i, len(r), flush=True)
if parts is not None:
    D = pd.concat(parts, ignore_index=True)
    print("matched detections:", len(D), flush=True)
    D.to_parquet(CACHE, index=False)
else:
    print("matched detections (cached):", len(D), flush=True)

D["sat"] = (D["iflag"].values & 2) != 0
D["nonlin"] = (D["iflag"].values & 65536) != 0
D["oct"] = D["mjd"].values < 61340.0
D["aper_ratio_c"] = np.where(np.isfinite(D["aper_ratio"]) & (D["aper_ratio"] > 0), D["aper_ratio"], np.nan)

def agg(g):
    bi = g["snr"].idxmax()
    b = g.loc[bi]
    return pd.Series({
        "n_unit": len(g),
        "mag_unit": g["mag"].median(),
        "n_dates": int(len(set(np.floor(g["mjd"].dropna().values).astype(int)))),
        "sharp_med": g["sharp"].median(),
        "sat_frac": g["sat"].mean(),
        "nonlin_frac": g["nonlin"].mean(),
        "aper_ratio": g["aper_ratio_c"].median(),
        "mag_oct": g.loc[g["oct"], "mag"].median() if g["oct"].sum() >= 2 else np.nan,
        "n_oct": int(g["oct"].sum()),
        "mag_nov": g.loc[~g["oct"], "mag"].median() if (~g["oct"]).sum() >= 2 else np.nan,
        "n_nov": int((~g["oct"]).sum()),
        "best_exp": b["exp"], "best_x": b["x"], "best_y": b["y"], "best_mag": b["mag"],
        "best_snr": b["snr"],
    })

U = D.groupby(["sidx", "det"], sort=True).apply(agg, include_groups=False).reset_index()
U = U[U["n_unit"] >= 2].reset_index(drop=True)  # Amendment A4 (>=2)
U = U.merge(S[["rid", "dr4_id", "dr4_gmag", "dr4_bp_rp", "dr4_d_prop", "nn_arcsec", "ra", "dec"]],
            left_on="sidx", right_index=True, how="left")
U.to_parquet(f"{W}/units.parquet", index=False)
print("units (>=3 det):", len(U))
print("units sat_frac==0:", int((U["sat_frac"] == 0).sum()))
print("DONE 02_scan")
