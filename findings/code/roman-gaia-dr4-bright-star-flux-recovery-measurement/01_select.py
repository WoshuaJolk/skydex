import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import shutil
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
from astropy.time import Time

ROOT = "."
W = f"{ROOT}/work/muse_gaiadr4brightflux"
os.makedirs(W, exist_ok=True)
src_exp = f"{ROOT}/work/muse_satbleed/exposures_selected.csv"
shutil.copy(src_exp, f"{W}/exposures_selected.csv")
exps = pd.read_csv(f"{W}/exposures_selected.csv")
# Amendment 2026-12-13 (catalogue-stage, before any ratio): add next 2 earliest quality-OK exposures
# per (prog,filt) with an L4 cache present (catalogue-only; bright counts in the 12-exposure set were
# only 56 rows and f106/f184 calibration had ~no unsaturated controls in the G<17.5 pool).
added = []
base_keys = {(int(r.prog), str(r.exp)) for r in exps.itertuples()}
for (prog, filt), g in exps.groupby(["prog", "filt"]):
    idx = pd.read_csv(f"{ROOT}/data/index/exposures_{int(prog)}.csv")
    idx = idx[(idx.quality == "OK") & (idx.filt.str.lower() == filt)].sort_values("start")
    n_add = 0
    for r in idx.itertuples():
        if n_add >= 2:
            break
        if (int(prog), str(r.exp)) in base_keys:
            continue
        if not os.path.exists(f"{ROOT}/work/transients/cat/{int(prog)}/{r.exp}_{filt}.parquet"):
            continue
        added.append(dict(prog=int(prog), exp=str(r.exp), filt=filt, exptime=float(r.exptime), start=str(r.start)))
        n_add += 1
if added:
    exps = pd.concat([exps, pd.DataFrame(added)], ignore_index=True)
    exps.to_csv(f"{W}/exposures_selected.csv", index=False)
print(f"exposures total={len(exps)} added={len(added)}", flush=True)
REF_MJD = Time(2017.5, format="decimalyear").mjd

dr4 = {}
for prog in (1049, 1062, 1084):
    d = pd.read_csv(f"{ROOT}/work/muse_gaia4xp/gaia_dr4_box_{prog}.csv")
    dr4[prog] = d
    print("DR4 box", prog, len(d), "G<13", int((d.phot_g_mean_mag < 13).sum()),
          "13<=G<17.5", int(((d.phot_g_mean_mag >= 13) & (d.phot_g_mean_mag < 17.5)).sum()), flush=True)

bright_rows, calib_rows = [], []
log = []
for _, e in exps.iterrows():
    prog, exp, filt, start = int(e.prog), str(e.exp), str(e.filt), str(e.start)
    cat = pd.read_parquet(f"{ROOT}/work/transients/cat/{prog}/{exp}_{filt}.parquet")
    ok = np.isfinite(cat.ra_psf) & np.isfinite(cat.dec_psf) & np.isfinite(cat.x_psf) & np.isfinite(cat.y_psf)
    cat = cat[ok].reset_index(drop=True)
    dec0 = np.deg2rad(np.median(cat.dec_psf))
    xy = np.column_stack([cat.ra_psf * np.cos(dec0) * 3600.0, cat.dec_psf * 3600.0])
    tree = cKDTree(xy)
    dt = (Time(start).mjd - REF_MJD) / 365.25
    d = dr4[prog]
    pool = d[np.isfinite(d.bp_rp) & np.isfinite(d.phot_g_mean_mag) & np.isfinite(d.pmra) &
            np.isfinite(d.pmdec) & np.isfinite(d.ra) & np.isfinite(d.dec)].copy()
    pool["ra_p"] = pool.ra + pool.pmra * dt / (3600e3 * np.cos(np.deg2rad(pool.dec)))
    pool["dec_p"] = pool.dec + pool.pmdec * dt / 3600e3
    q = np.column_stack([pool.ra_p * np.cos(dec0) * 3600.0, pool.dec_p * 3600.0])
    dist, idx = tree.query(q, k=2)
    sep1, sep2 = dist[:, 0], dist[:, 1]
    m = sep1 < 1.5
    sub = pool[m].copy()
    sub["sep_arcsec"] = sep1[m]; sub["sep2_arcsec"] = sep2[m]
    sub["multi_match"] = sep2[m] < 1.5
    crow = cat.iloc[idx[m, 0]].reset_index(drop=True)
    out = pd.concat([sub.reset_index(drop=True), crow], axis=1)
    out["prog"] = prog; out["exp"] = exp; out["filt"] = filt; out["exptime"] = float(e.exptime)
    out["start"] = start
    out = out.rename(columns={"phot_g_mean_mag": "G", "phot_bp_mean_mag": "BP", "phot_rp_mean_mag": "RP"})
    margin = (out.x_psf >= 210) & (out.x_psf <= 3878) & (out.y_psf >= 210) & (out.y_psf <= 3878)
    b = out[(out.G < 13.0) & margin & (~out.multi_match)].copy()
    b["kind"] = "bright"
    bright_rows.append(b)
    c = out[(out.G >= 13.0) & (out.G < 21.0) & margin & (~out.multi_match) &
            ((out.image_flags.astype(int) & 2) == 0) & (out.psf_flux > 0) &
            (out.psf_flux / out.psf_flux_err > 20) & (~out.is_extended)].copy()
    c["kind"] = "control"
    calib_rows.append(c)
    log.append(f"{prog} {exp} {filt}: cat={len(cat)} dr4pool={len(pool)} matched<1.5as={int(m.sum())} "
               f"bright_margin={len(b)} calib={len(c)} multi_excl={int((out.G<13).sum()-len(b))}")
    print(log[-1], flush=True)

bright = pd.concat(bright_rows, ignore_index=True)
calib = pd.concat(calib_rows, ignore_index=True)
cols = ["kind","prog","exp","filt","exptime","start","source_id","ra","dec","ra_p","dec_p","pmra","pmdec",
        "G","BP","RP","bp_rp","sep_arcsec","sep2_arcsec","x_psf","y_psf","det","psf_flux","psf_flux_err",
        "kron_flux","aper01_flux","aper02_flux","aper04_flux","aper08_flux","image_flags","psf_flags",
        "sharpness","is_extended","nn_distance","classprob_dsc_combmod_star"]
bright[cols].to_csv(f"{W}/targets_bright.csv", index=False)
calib[cols].to_csv(f"{W}/controls_calib.csv", index=False)
# Amendment: stamp subset = brightest (smallest G) unsaturated controls per filter (deterministic),
# up to 60/filter - closest in brightness to the saturated regime among unsaturated stars.
parts = []
for filt, g in calib.groupby("filt"):
    parts.append(g.sort_values(["G", "source_id"]).head(60))
cstamp = pd.concat(parts, ignore_index=True)
cstamp[cols].to_csv(f"{W}/controls_stamp.csv", index=False)
with open(f"{W}/select_summary.txt", "w") as f:
    f.write("\n".join(log) + "\n")
    f.write(f"bright rows (per-exposure)={len(bright)} unique sources={bright.source_id.nunique()}\n")
    f.write(f"calib rows={len(calib)} unique={calib.source_id.nunique()}\n")
    f.write(f"control stamp rows={len(cstamp)}\n")
    f.write("per filter calib counts:\n" + calib.groupby("filt").size().to_string() + "\n")
    f.write("per filter bright counts:\n" + bright.groupby("filt").size().to_string() + "\n")
    f.write("bright G describe:\n" + bright.G.describe().to_string() + "\n")
print(open(f"{W}/select_summary.txt").read())
