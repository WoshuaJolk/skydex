import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Build Gaia bright (G<13) sample + catalogue colour-transform calibration (unsaturated controls only).
Frozen in RULES.md. Inputs read-only: kepgaia4new gaia4_1087.csv + sample_1087.parquet, pm obj.parquet.
No L2, no flux ratios."""
import json, numpy as np, pandas as pd
from scipy.spatial import cKDTree

W = "work/muse_kepbrightflux"
ARCSEC = 206264.80624709636

def unit(ra_deg, dec_deg):
    ra = np.deg2rad(np.asarray(ra_deg, dtype=float)); dec = np.deg2rad(np.asarray(dec_deg, dtype=float))
    return np.column_stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)])

def propagate(df, year):
    df = df.copy()
    ref = np.where(np.isfinite(df["ref_epoch"]), df["ref_epoch"], 2017.5)
    dt = year - ref
    pmra = np.where(np.isfinite(df["pmra"]), df["pmra"], 0.0)
    pmdec = np.where(np.isfinite(df["pmdec"]), df["pmdec"], 0.0)
    decr = np.deg2rad(df["dec"].to_numpy(dtype=float))
    df["ra_prop"] = df["ra"] + pmra * dt / (3.6e6 * np.cos(decr))
    df["dec_prop"] = df["dec"] + pmdec * dt / 3.6e6
    return df

def nn_arcsec(tree_pts, query_pts, self_ids=None, tree_ids=None, k=4):
    d, idx = tree_pts.query(query_pts, k=k)
    d = np.atleast_2d(d); idx = np.atleast_2d(idx)
    if d.shape[0] != len(query_pts):
        d = d.T; idx = idx.T
    out = np.full(len(query_pts), np.nan)
    for i in range(len(query_pts)):
        for j in range(idx.shape[1]):
            if self_ids is not None and tree_ids is not None and tree_ids[idx[i, j]] == self_ids[i]:
                continue
            out[i] = d[i, j] * ARCSEC
            break
    return out

fp = pd.read_csv("work/pm/kepler1087/footprint_det.csv", usecols=["mjd"])
roman_year = float(2000 + (fp["mjd"].median() - 51544.5) / 365.25)
print("roman_year", roman_year, flush=True)

cols = ["source_id", "ra", "dec", "pmra", "pmra_error", "pmdec", "pmdec_error", "parallax",
        "parallax_error", "phot_g_mean_mag", "phot_bp_mean_mag", "phot_rp_mean_mag", "ruwe", "ref_epoch"]
bright_parts, nn_parts, calib_parts = [], [], []
for ch in pd.read_csv("work/muse_kepgaia4new/gaia/gaia4_1087.csv", usecols=cols, chunksize=200000):
    g = ch["phot_g_mean_mag"].to_numpy(dtype=float)
    bright_parts.append(ch[g < 13.0])
    nn_parts.append(ch[g < 17.0][["source_id", "ra", "dec"]])
    calib_parts.append(ch[(g >= 13.0) & (g <= 20.0)])
bright = propagate(pd.concat(bright_parts).drop_duplicates("source_id"), roman_year)
nnpool = pd.concat(nn_parts).drop_duplicates("source_id")
calibpool = propagate(pd.concat(calib_parts).drop_duplicates("source_id"), roman_year)
del bright_parts, nn_parts, calib_parts
print("bright", len(bright), "nnpool", len(nnpool), "calibpool", len(calibpool), flush=True)

bright["bp_rp"] = bright["phot_bp_mean_mag"] - bright["phot_rp_mean_mag"]
calibpool["bp_rp"] = calibpool["phot_bp_mean_mag"] - calibpool["phot_rp_mean_mag"]

nn_tree = cKDTree(unit(nnpool["ra"], nnpool["dec"]))
bright["nn_gaia_arcsec"] = nn_arcsec(nn_tree, unit(bright["ra_prop"], bright["dec_prop"]),
                                     bright["source_id"].to_numpy(), nnpool["source_id"].to_numpy())

# obj.parquet matching (schema-adaptive column pick, logged)
import pyarrow.parquet as pq
osch = pq.read_schema("work/pm/kepler1087/obj.parquet").names
print("obj columns:", osch, flush=True)
ra_c = next(c for c in osch if c.lower() in ("ramean", "ra_mean", "ra"))
dec_c = next(c for c in osch if c.lower() in ("decmean", "dec_mean", "dec"))
mag_c = next((c for c in osch if c.lower() == "mag"), None)
obj = pd.read_parquet("work/pm/kepler1087/obj.parquet", columns=[ra_c, dec_c] + ([mag_c] if mag_c else []))
obj = obj[np.isfinite(obj[ra_c]) & np.isfinite(obj[dec_c])].reset_index(drop=True)
print("obj rows used:", len(obj), "ra/dec cols:", ra_c, dec_c, "mag col:", mag_c, flush=True)
obj_tree = cKDTree(unit(obj[ra_c], obj[dec_c]))
d, _ = obj_tree.query(unit(bright["ra_prop"], bright["dec_prop"]), k=1)
bright["obj_sep_arcsec"] = d * ARCSEC
d2, _ = obj_tree.query(unit(bright["ra_prop"], bright["dec_prop"]), k=2)
bright["obj_nn_arcsec"] = d2[:, 1] * ARCSEC
if mag_c:
    ix = obj_tree.query(unit(bright["ra_prop"], bright["dec_prop"]), k=1)[1]
    bright["obj_mag"] = obj[mag_c].to_numpy()[ix]
bright.to_csv(f"{W}/gaia_bright.csv", index=False)
matched = bright[bright["obj_sep_arcsec"] <= 1.0]
print("bright matched obj<=1as:", len(matched), "median sep all:", float(np.median(bright['obj_sep_arcsec'])),
      "median sep matched:", float(np.median(matched['obj_sep_arcsec'])) if len(matched) else None, flush=True)
print("bright isolated (gaia>=10 & objnn>=10 & matched):",
      int(((bright['obj_sep_arcsec'] <= 1.0) & (bright['nn_gaia_arcsec'] >= 10) & (bright['obj_nn_arcsec'] >= 10)).sum()), flush=True)
bright.to_csv(f"{W}/gaia_bright.csv", index=False)

# --- catalogue calibration set: sample_1087 matched to calibpool (G 14-19) ---
samp = pd.read_parquet("work/muse_kepgaia4new/sample_1087.parquet")
calib_tree = cKDTree(unit(calibpool["ra_prop"], calibpool["dec_prop"]))
d, ix = calib_tree.query(unit(samp["ra"], samp["dec"]), k=1)
samp["sep_arcsec"] = d * ARCSEC
samp["gaia_idx"] = ix
m = (samp["sep_arcsec"] <= 1.0).to_numpy()
matched_s = samp.loc[m].copy()
gaia_cols = ["source_id", "phot_g_mean_mag", "phot_bp_mean_mag", "phot_rp_mean_mag", "bp_rp",
             "pmra", "pmdec", "parallax", "parallax_error", "ruwe", "ra_prop", "dec_prop"]
_g = calibpool.iloc[matched_s["gaia_idx"].to_numpy()]
for _c in gaia_cols:
    matched_s[_c] = _g[_c].to_numpy()  # positional (A2 fix: index-join misaligned)
matched_s["nn_gaia_arcsec"] = nn_arcsec(nn_tree, unit(matched_s["ra_prop"], matched_s["dec_prop"]),
                                        matched_s["source_id"].to_numpy(), nnpool["source_id"].to_numpy())
cal = matched_s[(matched_s["phot_g_mean_mag"] >= 14.0) & (matched_s["phot_g_mean_mag"] <= 19.0)
                & (matched_s["mag_f146"] >= 16.0) & (matched_s["mag_f146"] <= 20.5)
                & np.isfinite(matched_s["bp_rp"]) & (matched_s["nn_gaia_arcsec"] >= 5.0)].copy()
print("calibration candidates:", len(cal), flush=True)

def design(df):
    u = df["phot_g_mean_mag"].to_numpy(dtype=float) - 16.0
    c = df["bp_rp"].to_numpy(dtype=float) - 1.0
    return np.column_stack([np.ones(len(df)), u, c, c * c])

X = design(cal); y = cal["mag_f146"].to_numpy(dtype=float)
keep = np.ones(len(cal), dtype=bool)
coef = None
for it in range(3):
    coef, *_ = np.linalg.lstsq(X[keep], y[keep], rcond=None)
    resid = y - X @ coef
    sig = 1.4826 * np.median(np.abs(resid[keep] - np.median(resid[keep])))
    keep = np.abs(resid - np.median(resid[keep])) <= 3 * sig
    print(f"fit iter {it}: coef={coef} sig_mag={sig:.4f} keep={keep.sum()}/{len(cal)}", flush=True)
cal["cal_inlier"] = keep
cal["cal_resid_mag"] = y - X @ coef
colour_lo, colour_hi = [float(v) for v in np.percentile(cal.loc[cal["cal_inlier"], "bp_rp"], [1, 99])]
fit = dict(a=float(coef[0]), b=float(coef[1]), c=float(coef[2]), d=float(coef[3]),
           roman_epoch_year=roman_year, n_cal=int(len(cal)), n_inlier=int(keep.sum()),
           resid_mad_mag=float(1.4826 * np.median(np.abs(cal.loc[keep, 'cal_resid_mag'] - np.median(cal.loc[keep, 'cal_resid_mag'])))),
           colour_lo=colour_lo, colour_hi=colour_hi,
           obj_ra_col=ra_c, obj_dec_col=dec_c, obj_mag_col=mag_c)
print("fit:", fit, flush=True)
cal.to_csv(f"{W}/calib_catalogue.csv", index=False)
pool = cal[cal["cal_inlier"] & (cal["nn_gaia_arcsec"] >= 10.0) & (cal["nn_arcsec"] >= 10.0)].copy()
pool.to_csv(f"{W}/control_pool.csv", index=False)
print("control pool (inlier, gaia nn>=10, sample nn>=10):", len(pool), flush=True)
with open(f"{W}/calib_fit.json", "w") as fh:
    json.dump(fit, fh, indent=1)
