import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Selection Amendment A3 (2026-12-13, before any ratio): seeded preselection + footprint-covering
exposure scan for bright stars; controls from sample_1087 best detections (margin-eligible).
Bright cap 64 applied among eligible preselected; controls cap 40 among margin-eligible pool.
Frozen gates/estimator unchanged."""
import glob, json, numpy as np, pandas as pd
from scipy.spatial import cKDTree

W = "work/muse_kepbrightflux"
ARCSEC = 206264.80624709636

def unit(ra_deg, dec_deg):
    ra = np.deg2rad(np.asarray(ra_deg, dtype=float)); dec = np.deg2rad(np.asarray(dec_deg, dtype=float))
    return np.column_stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)])

def roundrobin(df, strata_col, cap, seed):
    rng = np.random.default_rng(seed)
    groups = []
    for key, g in df.groupby(strata_col, sort=True):
        groups.append(list(rng.permutation(g.index.to_numpy())))
    out = []
    while len(out) < cap and any(groups):
        for gi in range(len(groups)):
            if groups[gi] and len(out) < cap:
                out.append(groups[gi].pop(0))
    return df.loc[out].copy()

bright = pd.read_csv(f"{W}/gaia_bright.csv")
fit = json.load(open(f"{W}/calib_fit.json"))
bcand = bright[(bright["obj_sep_arcsec"] <= 1.0) & (bright["nn_gaia_arcsec"] >= 10.0) & (bright["obj_nn_arcsec"] >= 10.0)].copy()
bcand["gbin"] = pd.cut(bcand["phot_g_mean_mag"], [-99, 11, 12, 13], labels=["lt11", "11-12", "12-13"]).astype(str)
bpre = roundrobin(bcand.reset_index(drop=True), "gbin", 192, seed=20261213)
print("bright isolation candidates:", len(bcand), "preselected:", len(bpre), flush=True)

# footprint bbox covering exposures per preselected candidate (expanded 0.02 deg)
fp = pd.read_csv("work/pm/kepler1087/footprint_det.csv")
ras = fp[["ra1", "ra2", "ra3", "ra4"]].to_numpy(); decs = fp[["dec1", "dec2", "dec3", "dec4"]].to_numpy()
ra_min, ra_max = ras.min(axis=1) - 0.02, ras.max(axis=1) + 0.02
dec_min, dec_max = decs.min(axis=1) - 0.02, decs.max(axis=1) + 0.02
exp_of_row = fp["exp"].to_numpy()
cand_exp = {}
for _, r in bpre.iterrows():
    m = (r["ra_prop"] >= ra_min) & (r["ra_prop"] <= ra_max) & (r["dec_prop"] >= dec_min) & (r["dec_prop"] <= dec_max)
    cand_exp[int(r["source_id"])] = sorted(set(exp_of_row[m].tolist()))
union_exps = sorted({e for v in cand_exp.values() for e in v})
print("union covering exposures:", len(union_exps), flush=True)

tree = cKDTree(unit(bpre["ra_prop"], bpre["dec_prop"]))
pre_ids = bpre["source_id"].to_numpy()
kept = []
for i, exp in enumerate(union_exps):
    fpname = f"work/pm/kepler1087/roman/{exp}_f146.parquet"
    if not os.path.exists(fpname):
        print("missing file", fpname, flush=True); continue
    d = pd.read_parquet(fpname, columns=["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err", "det"])
    ok = np.isfinite(d["ra_psf"]) & np.isfinite(d["dec_psf"])
    d = d[ok]
    if len(d) == 0:
        continue
    dist, ix = tree.query(unit(d["ra_psf"], d["dec_psf"]), k=1)
    m = dist * ARCSEC <= 1.0
    if m.any():
        sub = d.loc[m].copy()
        sub["source_id"] = pre_ids[ix[m]]
        sub["exp"] = exp
        sub["sep_arcsec_det"] = dist[m] * ARCSEC
        # keep only candidates expected in this exposure (bbox)
        exp_set = {sid for sid, exps in cand_exp.items() if exp in exps}
        sub = sub[sub["source_id"].isin(exp_set)]
        if len(sub):
            kept.append(sub)
    if (i + 1) % 50 == 0:
        print(f"scan {i+1}/{len(union_exps)} kept={sum(len(k) for k in kept)}", flush=True)
det = pd.concat(kept, ignore_index=True) if kept else pd.DataFrame(columns=["source_id", "exp", "det", "x_psf", "y_psf", "psf_flux", "psf_flux_err"])
det["snr"] = det["psf_flux"] / det["psf_flux_err"]
det.to_csv(f"{W}/detections_kept.csv", index=False)
print("detections kept:", len(det), flush=True)

elig = det[(det["x_psf"] >= 320) & (det["x_psf"] <= 3768) & (det["y_psf"] >= 320) & (det["y_psf"] <= 3768)].copy()
def best_two(g):
    g = g.sort_values("snr", ascending=False)
    b = g.iloc[0]; rest = g[g["exp"] != b["exp"]]
    s = rest.iloc[0] if len(rest) else None
    return b, s
rows = []
for sid, g in elig.groupby("source_id"):
    b, s = best_two(g)
    r = bpre[bpre["source_id"] == sid].iloc[0].to_dict()
    r.update(dict(exp=b["exp"], det=int(b["det"]), x=float(b["x_psf"]), y=float(b["y_psf"]), snr_best=float(b["snr"]),
                  n_det_elig=int(len(g)), exp2=(s["exp"] if s is not None else ""), det2=(int(s["det"]) if s is not None else -1),
                  x2=(float(s["x_psf"]) if s is not None else np.nan), y2=(float(s["y_psf"]) if s is not None else np.nan),
                  snr2=(float(s["snr"]) if s is not None else np.nan)))
    rows.append(r)
bt = pd.DataFrame(rows)
print("preselected bright with eligible detection:", len(bt), flush=True)
bt["bp_rp_val"] = bt["phot_bp_mean_mag"] - bt["phot_rp_mean_mag"]
bt["colour_extrap"] = ~bt["bp_rp_val"].between(fit["colour_lo"], fit["colour_hi"])
bt["gbin"] = pd.cut(bt["phot_g_mean_mag"], [-99, 11, 12, 13], labels=["lt11", "11-12", "12-13"]).astype(str)
bsel = roundrobin(bt.reset_index(drop=True), "gbin", 64, seed=20261214) if len(bt) > 64 else bt.copy()
# restore gbin order columns lost? keep all
print("bright selected:", len(bsel), "colour_extrap:", int(bsel["colour_extrap"].sum()), flush=True)

# controls: margin-eligible sample best detections from pool
pool = pd.read_csv(f"{W}/control_pool.csv")
need = ["best_exp", "best_det", "best_x", "best_y"]
assert all(c in pool for c in need), f"pool missing {need}: {list(pool.columns)}"
pool_m = pool[(pool["best_x"] >= 320) & (pool["best_x"] <= 3768) & (pool["best_y"] >= 320) & (pool["best_y"] <= 3768)].copy()
print("control pool margin-eligible (sample best):", len(pool_m), "of", len(pool), flush=True)
pool_m["gbin"] = np.where(pool_m["phot_g_mean_mag"] <= 16.5, "g14-16.5", "g16.5-19")
pool_m["ctert"] = pd.qcut(pool_m["bp_rp"], 3, labels=["c1", "c2", "c3"], duplicates="drop").astype(str)
pool_m["strata"] = pool_m["gbin"] + "/" + pool_m["ctert"]
csel = roundrobin(pool_m.reset_index(drop=True), "strata", 40, seed=20261213)
print("controls selected:", len(csel), flush=True)

b_out = bsel.copy()
b_out["kind"] = "bright"
c_out = pd.DataFrame(dict(
    source_id=csel["source_id"], kind="control",
    phot_g_mean_mag=csel["phot_g_mean_mag"], phot_bp_mean_mag=csel["phot_bp_mean_mag"],
    phot_rp_mean_mag=csel["phot_rp_mean_mag"], bp_rp=csel["bp_rp"],
    ra_prop=csel["ra_prop"], dec_prop=csel["dec_prop"],
    exp=csel["best_exp"], det=csel["best_det"].astype(int), x=csel["best_x"], y=csel["best_y"],
    exp2="", det2=-1, x2=np.nan, y2=np.nan, snr_best=np.nan, snr2=np.nan, n_det_elig=np.nan,
    colour_extrap=False, obj_sep_arcsec=np.nan, nn_gaia_arcsec=np.nan, obj_nn_arcsec=np.nan,
    parallax=np.nan, ruwe=np.nan))
keepb = ["source_id", "kind", "phot_g_mean_mag", "phot_bp_mean_mag", "phot_rp_mean_mag", "bp_rp", "ra_prop", "dec_prop",
         "exp", "det", "x", "y", "exp2", "det2", "x2", "y2", "snr_best", "snr2", "n_det_elig", "obj_sep_arcsec",
         "nn_gaia_arcsec", "obj_nn_arcsec", "parallax", "ruwe", "colour_extrap"]
for c in keepb:
    if c not in b_out:
        b_out[c] = np.nan
targets = pd.concat([b_out[keepb], c_out[keepb]], ignore_index=True)
targets.to_csv(f"{W}/targets.csv", index=False)
summary = dict(n_bright_candidates_isolation=int(len(bcand)), n_bright_preselected=int(len(bpre)),
               n_bright_eligible_preselected=int(len(bt)), n_bright_selected=int(len(bsel)),
               n_bright_colour_extrap_selected=int(bsel["colour_extrap"].sum()),
               n_union_exposures_scanned=int(len(union_exps)),
               n_control_pool=int(len(pool)), n_control_margin_eligible=int(len(pool_m)), n_control_selected=int(len(csel)),
               amendment="A3 seeded preselection 192 + covering-exposure scan; controls from sample best margin-eligible")
print(summary, flush=True)
json.dump(summary, open(f"{W}/select_summary.json", "w"), indent=1)
