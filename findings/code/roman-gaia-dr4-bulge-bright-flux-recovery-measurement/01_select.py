import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import sys, re, glob
import numpy as np, pandas as pd
sys.path.insert(0, "./code/muse_bulgebrightflux")
from l4io import read_remote_parquet_columns
from scipy.spatial import cKDTree

ROOT = "."
W = f"{ROOT}/work/muse_bulgebrightflux"
os.makedirs(f"{W}/gaia", exist_ok=True)
rng = np.random.default_rng(20261213)
# 6 core bulge field centres (code/bulge/common.py FIELD_RA/FIELD_DEC, read-only prior, values copied here)
FIELD_RA = np.array([266.61, 267.55, 267.79, 268.03, 268.27, 268.50])
FIELD_DEC = np.array([-29.20, -30.13, -29.77, -29.42, -29.07, -28.72])

# ---------- exposures (frozen rule in RULES.md) ----------
exall = pd.read_csv(f"{ROOT}/data/index/exposures_1054.csv", dtype={"exp": str})
exall = exall[exall.quality == "OK"].copy()
ddist = np.hypot((exall.ra_ref.values[:, None] - FIELD_RA[None]) * np.cos(np.radians(-29.4)),
                 exall.dec_ref.values[:, None] - FIELD_DEC[None])
exall["field_near"] = ddist.argmin(1); exall["field_dist"] = ddist.min(1)
sel = []
for field in range(6):
    for filt in ("F146", "F087", "F213"):
        g = exall[(exall.filt == filt) & (exall.field_near == field) & (exall.field_dist < 0.05)].sort_values("start")
        if len(g):
            r = g.iloc[0]; sel.append(dict(exp=str(r.exp), filt=str(r.filt).lower(), subfield=int(field),
                                           kind_exp="core", mjd_mid=float(r.mjd_mid), start=str(r.start), field_dist=float(r.field_dist), exptime=float(r.exptime)))
for filt in ("F062", "F106", "F129", "F158", "F184"):
    g = exall[exall.filt == filt].sort_values("start")
    r = g.iloc[0]
    # nearest-field distances for this row
    j = int(np.argmin(np.hypot((r.ra_ref - FIELD_RA) * np.cos(np.radians(-29.4)), r.dec_ref - FIELD_DEC)))
    sel.append(dict(exp=str(r.exp), filt=filt.lower(), subfield=int(j), kind_exp="otherfilter",
                    mjd_mid=float(r.mjd_mid), start=str(r.start), exptime=float(r.exptime),
                    field_dist=float(np.hypot((r.ra_ref - FIELD_RA[j]) * np.cos(np.radians(-29.4)), r.dec_ref - FIELD_DEC[j]))))
exps = pd.DataFrame(sel).sort_values(["start", "exp"]).reset_index(drop=True)
exps.to_csv(f"{W}/exposures_selected.csv", index=False)
print(f"selected exposures={len(exps)} (expect 23 if all rules fire)", flush=True)
print(exps.to_string(index=False), flush=True)

# ---------- Gaia DR4 pool from cached bulgenew tiles (read-only, no new TAP) ----------
tile_re = re.compile(r"dr4_c([\d.]+)_m(-?[\d.]+)_s")
excerpt_path = f"{W}/gaia/gaia_DR4_bulge_Glt17p5_excerpt.csv"
if os.path.exists(excerpt_path) and os.path.getsize(excerpt_path) > 1000000:
    gaia = pd.read_csv(excerpt_path)
    print(f"gaia excerpt reused: {len(gaia)} rows (tile rebuild skipped; delete excerpt to rebuild from tiles)", flush=True)
else:
    ctr = exall[exall.exp.isin(exps.exp)][["ra_ref","dec_ref"]].drop_duplicates().values
    tiles = []
    for f in sorted(glob.glob(f"{ROOT}/work/muse_gaiadr4bulgenew/gaia_dr4/dr4_*.csv")):
        m = tile_re.search(os.path.basename(f))
        if not m: continue
        cra, cdec = float(m.group(1)), float(m.group(2))
        dmin = float(np.min(np.hypot((cra-ctr[:,0])*np.cos(np.radians(-29.0)), cdec-ctr[:,1])))
        if dmin <= 0.75:
            tiles.append(f)
    print(f"DR4 tiles in box: {len(tiles)}", flush=True)
    cols_gaia = ["source_id","ra","dec","pmra","pmdec","ref_epoch","phot_g_mean_mag","phot_bp_mean_mag","phot_rp_mean_mag","parallax","ruwe"]
    parts = []
    for f in tiles:
        try:
            d = pd.read_csv(f, usecols=lambda c: c in cols_gaia)
        except Exception as e:
            print("tilefail", f, repr(e)[:100], flush=True); continue
        d = d[np.isfinite(d.phot_g_mean_mag) & np.isfinite(d.phot_bp_mean_mag) & np.isfinite(d.phot_rp_mean_mag) &
              np.isfinite(d.ra) & np.isfinite(d.dec) & (d.phot_g_mean_mag < 17.5)]
        if len(d): parts.append(d)
    gaia = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()
    n_before = len(gaia)
    gaia = gaia.drop_duplicates(subset=["source_id"], keep="first").reset_index(drop=True)
    gaia["bp_rp"] = gaia.phot_bp_mean_mag - gaia.phot_rp_mean_mag
    gaia.to_csv(excerpt_path, index=False)
    print(f"gaia rows tile-filtered={n_before} dedup={len(gaia)} brightG<13={int((gaia.phot_g_mean_mag<13).sum())}", flush=True)
if "bp_rp" not in gaia: gaia["bp_rp"] = gaia.phot_bp_mean_mag - gaia.phot_rp_mean_mag

# ---------- L4 sizes from cached key index ----------
sizes = {}
with open(f"{ROOT}/data/index/keys.tsv") as fh:
    for line in fh:
        if line.startswith("roman/public/1054/L4/") and "_cat.parquet" in line:
            p = line.rstrip("\n").split("\t"); sizes[p[0]] = int(p[2])
print(f"L4 cat keys in index: {len(sizes)}", flush=True)

COLS = ["ra_psf","dec_psf","x_psf","y_psf","psf_flux","psf_flux_err","kron_flux","aper01_flux","aper02_flux",
        "aper04_flux","aper08_flux","image_flags","psf_flags","sharpness","is_extended","nn_distance"]

def propagate(df, mjd):
    ref = np.where(np.isfinite(df.ref_epoch.values), df.ref_epoch.values, 2017.5)
    ref_mjd = 57754.0 + (ref - 2017.0) * 365.25
    dt = (float(mjd) - ref_mjd) / 365.25
    pmra = np.where(np.isfinite(df.pmra.values), df.pmra.values, 0.0)
    pmdec = np.where(np.isfinite(df.pmdec.values), df.pmdec.values, 0.0)
    ra = df.ra.values + pmra * dt / (3.6e6 * np.cos(np.radians(df.dec.values)))
    dec = df.dec.values + pmdec * dt / 3.6e6
    return ra, dec

def nn_sig_for(x, y, flux_target, xs, ys, fs, self_pos, frac):
    if not np.isfinite(flux_target) or flux_target <= 0:
        return 9999.0, np.nan
    thr = frac * flux_target
    sel = np.isfinite(fs) & (fs >= thr)
    sel[self_pos] = False
    if not sel.any():
        return 9999.0, 0.0
    dx = xs[sel] - x; dy = ys[sel] - y
    d2 = dx*dx + dy*dy
    j = int(np.argmin(d2))
    return float(np.sqrt(d2[j])), float(fs[sel][j] / flux_target)

bright_rows, calib_rows, log = [], [], []
pool = gaia[np.isfinite(gaia.pmra) & np.isfinite(gaia.pmdec)].copy()  # propagation needs pm; rows w/o pm excluded from matching (counted)
print(f"gaia match pool (finite pm)={len(pool)} of {len(gaia)}", flush=True)
for _, e in exps.iterrows():
    exp, filt, subfield = str(e.exp), str(e.filt), int(e.subfield)
    cats = []
    for det in range(1, 19):
        key = f"roman/public/1054/L4/{exp}_wfi{det:02d}_{filt}_cat.parquet"
        sz = sizes.get(key)
        if sz is None:
            log.append(f"{exp} {filt} wfi{det:02d} NOKEY"); continue
        try:
            c, meta, nb = read_remote_parquet_columns(key, sz, COLS)
        except Exception as ex:
            log.append(f"{exp} {filt} wfi{det:02d} CATFAIL {repr(ex)[:120]}"); continue
        df = pd.DataFrame({k: c[k] for k in COLS}); df["det"] = det
        cats.append(df)
    if not cats:
        log.append(f"{exp} {filt} subfield{subfield} NO DETECTORS"); continue
    CAT = pd.concat(cats, ignore_index=True)
    ok = np.isfinite(CAT.ra_psf.values) & np.isfinite(CAT.dec_psf.values) & np.isfinite(CAT.x_psf.values) & np.isfinite(CAT.y_psf.values)
    CAT = CAT[ok].reset_index(drop=True)
    CAT["gidx"] = np.arange(len(CAT))
    dec0 = float(np.median(CAT.dec_psf.values)); cosd = np.cos(np.radians(dec0))
    xy = np.column_stack([CAT.ra_psf.values * cosd * 3600.0, CAT.dec_psf.values * 3600.0])
    tree = cKDTree(xy)
    ra_p, dec_p = propagate(pool, float(e.mjd_mid))
    q = np.column_stack([ra_p * cosd * 3600.0, dec_p * 3600.0])
    dist, idx = tree.query(q, k=2, distance_upper_bound=1.5)
    m = np.isfinite(dist[:, 0])
    # per-detector neighbour arrays
    det_arrays = {}
    for det in range(1, 19):
        sub = CAT[CAT.det == det]
        if len(sub):
            det_arrays[det] = (sub.x_psf.values.astype(float), sub.y_psf.values.astype(float),
                               sub.psf_flux.values.astype(float), sub.gidx.values.astype(int))
    def handle(idxs, kind):
        rows = []
        for i in idxs:
            j = int(idx[i, 0]); r = CAT.iloc[j]
            multi = bool(np.isfinite(dist[i, 1]) and dist[i, 1] < 1.5)
            xs, ys, fs, gidx = det_arrays[int(r.det)]
            pos = int(np.where(gidx == j)[0][0])
            nnsig, nfratio = nn_sig_for(float(r.x_psf), float(r.y_psf), float(r.psf_flux), xs, ys, fs, pos, 0.01)
            nnsig10, _ = nn_sig_for(float(r.x_psf), float(r.y_psf), float(r.psf_flux), xs, ys, fs, pos, 0.10)
            sep2fr = float(CAT.psf_flux.values[int(idx[i,1])] / r.psf_flux) if (np.isfinite(dist[i,1]) and float(r.psf_flux)>0) else 0.0
            ambiguous = bool(np.isfinite(dist[i,1]) and dist[i,1] < 1.5 and sep2fr >= 0.25)
            if ambiguous: tier = "X"
            elif nnsig < 5: tier = "C"
            elif nnsig < 10: tier = "B"
            else: tier = "A"
            rows.append(dict(kind=kind, exp=exp, filt=filt, subfield=subfield, kind_exp=str(e.kind_exp),
                             field_dist=float(e.field_dist), exptime=np.nan, mjd_mid=float(e.mjd_mid), start=str(e.start),
                             source_id=int(pool.source_id.values[i]), ra_gaia=float(pool.ra.values[i]), dec_gaia=float(pool.dec.values[i]),
                             pmra=float(pool.pmra.values[i]), pmdec=float(pool.pmdec.values[i]),
                             G=float(pool.phot_g_mean_mag.values[i]), BP=float(pool.phot_bp_mean_mag.values[i]),
                             RP=float(pool.phot_rp_mean_mag.values[i]), bp_rp=float(pool.bp_rp.values[i]),
                             parallax=float(pool.parallax.values[i]) if "parallax" in pool else np.nan,
                             sep_arcsec=float(dist[i, 0]), sep2_arcsec=float(dist[i, 1]) if np.isfinite(dist[i, 1]) else np.nan,
                             multi_match=multi, sep2_fluxratio=sep2fr, ambiguous=ambiguous, tier=tier, nn_sig_px=nnsig, nn_sig10_px=nnsig10, nn_sig_fluxratio=nfratio,
                             x_psf=float(r.x_psf), y_psf=float(r.y_psf), det=int(r.det),
                             ra_psf=float(r.ra_psf), dec_psf=float(r.dec_psf),
                             psf_flux=float(r.psf_flux), psf_flux_err=float(r.psf_flux_err), kron_flux=float(r.kron_flux),
                             aper01_flux=float(r.aper01_flux), aper02_flux=float(r.aper02_flux), aper04_flux=float(r.aper04_flux),
                             aper08_flux=float(r.aper08_flux), image_flags=int(r.image_flags) if np.isfinite(r.image_flags) else -1,
                             psf_flags=int(r.psf_flags) if np.isfinite(r.psf_flags) else -1,
                             sharpness=float(r.sharpness), is_extended=bool(r.is_extended), nn_distance=float(r.nn_distance)))
        return rows
    midx = np.where(m)[0]
    isbright = pool.phot_g_mean_mag.values[midx] < 13.0
    brows = handle(midx[isbright], "bright")
    margin_b = [r for r in brows if 210 <= r["x_psf"] <= 3878 and 210 <= r["y_psf"] <= 3878]
    bright_rows.extend(margin_b)
    cidx_all = midx[~isbright]
    crow0 = CAT.iloc[idx[cidx_all,0]].reset_index(drop=True)
    sep2v = dist[cidx_all,1]
    sep2fr0 = np.where(np.isfinite(sep2v) & (crow0.psf_flux.values>0), 0.0, 0.0)
    fin2 = np.isfinite(sep2v) & np.isfinite(idx[cidx_all,1]) & (idx[cidx_all,1] < len(CAT))
    if fin2.any():
        sep2fr0[fin2] = CAT.psf_flux.values[idx[cidx_all,1][fin2].astype(int)] / crow0.psf_flux.values[fin2]
    amb0 = np.isfinite(sep2v) & (sep2v < 1.5) & (sep2fr0 >= 0.25)
    cmask = ((~amb0) & (crow0.x_psf.values>=210) & (crow0.x_psf.values<=3878) & (crow0.y_psf.values>=210) & (crow0.y_psf.values<=3878)
             & ((crow0.image_flags.values.astype(int) & 2)==0) & (crow0.psf_flux.values>0)
             & np.isfinite(crow0.psf_flux_err.values) & (crow0.psf_flux_err.values>0)
             & (crow0.psf_flux.values/np.where(crow0.psf_flux_err.values==0, np.nan, crow0.psf_flux_err.values) > 20)
             & (~crow0.is_extended.values.astype(bool)))
    calib = handle(cidx_all[cmask], "control")
    calib_rows.extend(calib)
    nb_tier = pd.Series([r["tier"] for r in margin_b]).value_counts().to_dict() if margin_b else {}
    msg = (f"{exp} {filt} sub{subfield} {e.kind_exp}: cat={len(CAT)} matched={int(m.sum())} "
           f"bright_margin={len(margin_b)} tiers={nb_tier} calib={len(calib)}")
    log.append(msg); print(msg, flush=True)

bright = pd.DataFrame(bright_rows); calibdf = pd.DataFrame(calib_rows)
bright.to_csv(f"{W}/targets_bright.csv", index=False)
calibdf.to_csv(f"{W}/controls_calib.csv", index=False)
parts = []
if len(calibdf):
    for filt, g in calibdf.groupby("filt"):
        parts.append(g.iloc[rng.permutation(len(g))[:60]])
    cstamp = pd.concat(parts, ignore_index=True) if parts else calibdf.iloc[0:0]
else:
    cstamp = calibdf
cstamp.to_csv(f"{W}/controls_stamp.csv", index=False)
with open(f"{W}/select_summary.txt", "w") as f:
    f.write("\n".join(log) + "\n")
    f.write(f"gaia excerpt rows={len(gaia)} pool finite-pm={len(pool)}\n")
    if len(bright):
        f.write(f"bright rows={len(bright)} unique={bright.source_id.nunique()}\n")
        f.write("bright by filt x tier:\n" + bright.groupby(["filt","tier"]).size().to_string() + "\n")
        f.write("bright by subfield x filt:\n" + bright.groupby(["subfield","filt"]).size().to_string() + "\n")
        f.write("bright G describe:\n" + bright.G.describe().to_string() + "\n")
    if len(calibdf):
        f.write(f"calib rows={len(calibdf)} unique={calibdf.source_id.nunique()}\n")
        f.write("calib by filt:\n" + calibdf.groupby("filt").size().to_string() + "\n")
    f.write(f"control stamp rows={len(cstamp)}\n")
print(open(f"{W}/select_summary.txt").read())
