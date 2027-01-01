"""01 catalogue matching v2 (Amendment A1.2): every Gaia source in
gaia_all.csv (G<19) within 0.50 deg of a subfield centre is matched, for
every exposure of that subfield and all 18 detectors, to the nearest L4
row within 1.5 arcsec after proper-motion propagation. Bright (G<13)
positions shifted +60 arcsec in Dec are matched simultaneously (C5).
Slim extracts saved for cells with >=1 match. No flag vetoes."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "code"))
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from common import read_remote_parquet_columns, propagate
import s3util

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticbrightflux")
SLIM = os.path.join(W, "slim"); os.makedirs(SLIM, exist_ok=True)
audit = json.load(open(os.path.join(W, "audit.json")))
want_cols = [c for c in ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
                         "aper02_flux", "sharpness", "image_flags", "psf_flags", "nn_distance", "is_extended"]
             if c in audit.get("schema_columns_present", []) or c == "aper02_flux"]
print("columns requested:", want_cols, flush=True)

exp = pd.read_csv(os.path.join(W, "exposures.csv"), dtype={"prog": str})
sf = pd.read_csv(os.path.join(W, "subfields.csv"), dtype={"prog": str})
gaia = pd.read_csv(os.path.join(W, "gaia_all.csv"))
gaia["bp_rp"] = gaia.get("bp_rp", np.nan)
if gaia.bp_rp.isna().all():
    gaia["bp_rp"] = gaia.phot_bp_mean_mag - gaia.phot_rp_mean_mag
print("gaia_all", len(gaia), "G<13:", int((gaia.phot_g_mean_mag < 13).sum()), flush=True)

sizes = {}
for prog in ("1020", "1083"):
    cache = os.path.join(W, f"keys_L4_{prog}.txt")
    if os.path.exists(cache):
        for line in open(cache):
            k, m, s = line.rstrip("\n").split("\t"); sizes[k] = int(s)
    else:
        _, keys = s3util.ls(f"roman/public/{prog}/L4/")
        with open(cache, "w") as f:
            for k, m, s in keys:
                f.write(f"{k}\t{m}\t{s}\n"); sizes[k] = int(s)
    print(prog, "L4 keys", sum(1 for k in sizes if f"/{prog}/" in k), flush=True)

def cone_sources(ra_c, dec_c, rad=0.50):
    sep = np.hypot((gaia.ra.values - ra_c) * np.cos(np.radians(dec_c)), gaia.dec.values - dec_c)
    return gaia[sep <= rad].reset_index(drop=True)

PARTS = os.path.join(W, "match_parts"); os.makedirs(PARTS, exist_ok=True)
rows = []; disp_rows = []
fetch_fail = []; cats_read = 0
for s in sf.itertuples():
    prog = str(s.prog); sub = int(s.subfield)
    part_path = os.path.join(PARTS, f"sub_{prog}_{sub}.csv")
    part_disp = os.path.join(PARTS, f"sub_{prog}_{sub}_disp.csv")
    if os.path.exists(part_path) and os.path.exists(part_disp):
        print(f"{prog} sub{sub}: cached part", flush=True); continue
    rows = []; disp_rows = []
    gsub = cone_sources(float(s.ra_c), float(s.dec_c))
    exps = exp[(exp.prog == prog) & (exp.subfield == sub)]
    if len(gsub) == 0 or len(exps) == 0:
        print(f"{prog} sub{sub}: gaia={len(gsub)} exps={len(exps)} SKIP", flush=True); continue
    ref = float(gsub.ref_epoch.iloc[0]) if gsub.ref_epoch.notna().any() else 2017.5
    bright_mask = (gsub.phot_g_mean_mag.values < 13.0)
    print(f"{prog} sub{sub}: gaia={len(gsub)} bright={int(bright_mask.sum())} exps={len(exps)}", flush=True)
    for e in exps.itertuples():
        gra, gdec = propagate(gsub.ra.values, gsub.dec.values, gsub.pmra.values, gsub.pmdec.values,
                              ref, float(e.mjd_mid))
        gxy = np.column_stack([gra * np.cos(np.radians(gdec)), gdec]) * 3600.0
        ddec = gdec + 60.0 / 3600.0
        dxy = np.column_stack([gra * np.cos(np.radians(ddec)), ddec]) * 3600.0
        best = {}; dbest = {}
        cell_data = {}
        for di in range(1, 19):
            det = f"wfi{di:02d}"
            key = f"roman/public/{prog}/L4/{e.exp}_{det}_{e.filt}_cat.parquet"
            slim_path = os.path.join(SLIM, f"{e.exp}_{det}_{e.filt}.parquet")
            if os.path.exists(slim_path):
                sdf = pd.read_parquet(slim_path)
                cols = {c: sdf[c].values for c in sdf.columns}
                cats_read += 1
            else:
                if key not in sizes:
                    fetch_fail.append((key, "not in L4 listing")); continue
                try:
                    cols, meta, nb = read_remote_parquet_columns(key, sizes[key], want_cols)
                except Exception as ex:  # noqa
                    fetch_fail.append((key, str(ex))); continue
                cats_read += 1
            ra = cols["ra_psf"]; dec = cols["dec_psf"]
            ok = np.isfinite(ra) & np.isfinite(dec)
            if ok.sum() < 5: continue
            xy = np.column_stack([ra[ok] * np.cos(np.radians(dec[ok])), dec[ok]]) * 3600.0
            tree = cKDTree(xy)
            d, idx = tree.query(gxy, k=1)
            idx_ok = np.where(ok)[0]
            dd_, _ = tree.query(dxy, k=1)
            cell_data[det] = (cols, ok, idx_ok)
            for gi in range(len(gsub)):
                if d[gi] <= 1.5 and (gi not in best or d[gi] < best[gi][0]):
                    best[gi] = (float(d[gi]), det, int(idx_ok[idx[gi]]))
                if bright_mask[gi] and dd_[gi] <= 1.5 and (gi not in dbest or dd_[gi] < dbest[gi][0]):
                    dbest[gi] = (float(dd_[gi]), det)
        dets_hit = sorted({v[1] for v in best.values()})
        for det in dets_hit:
            cols, ok, idx_ok = cell_data[det]
            slim = pd.DataFrame({c: np.asarray(cols[c]) for c in want_cols if c in cols})
            slim.to_parquet(os.path.join(SLIM, f"{e.exp}_{det}_{e.filt}.parquet"), index=False)
        for gi, g in enumerate(gsub.itertuples()):
            base = dict(prog=prog, subfield=sub, source_id=int(g.source_id),
                        phot_g_mean_mag=float(g.phot_g_mean_mag), bp_rp=float(g.bp_rp),
                        exp=e.exp, filt=e.filt, mjd_mid=float(e.mjd_mid), exptime=float(e.exptime))
            if gi in best:
                sep, det, ri = best[gi]; cols = cell_data[det][0]
                rows.append({**base, "det": det, "sep_arcsec": sep, "status": "matched",
                             "x_psf": float(cols["x_psf"][ri]), "y_psf": float(cols["y_psf"][ri]),
                             "ra_psf": float(cols["ra_psf"][ri]), "dec_psf": float(cols["dec_psf"][ri]),
                             "psf_flux": float(cols["psf_flux"][ri]), "psf_flux_err": float(cols["psf_flux_err"][ri]),
                             "aper02_flux": float(cols["aper02_flux"][ri]) if "aper02_flux" in cols else np.nan,
                             "sharpness": float(cols["sharpness"][ri]) if "sharpness" in cols else np.nan,
                             "image_flags": int(cols["image_flags"][ri]) if "image_flags" in cols else -1,
                             "psf_flags": int(cols["psf_flags"][ri]) if "psf_flags" in cols else -1,
                             "nn_distance": float(cols["nn_distance"][ri]) if "nn_distance" in cols else np.nan,
                             "is_extended": bool(cols["is_extended"][ri]) if "is_extended" in cols else np.nan})
            else:
                rows.append({**base, "det": "", "sep_arcsec": np.nan, "status": "missing",
                             "x_psf": np.nan, "y_psf": np.nan, "ra_psf": np.nan, "dec_psf": np.nan,
                             "psf_flux": np.nan, "psf_flux_err": np.nan, "aper02_flux": np.nan,
                             "sharpness": np.nan, "image_flags": -1, "psf_flags": -1,
                             "nn_distance": np.nan, "is_extended": np.nan})
            if bright_mask[gi]:
                disp_rows.append({**base, "disp_status": "matched" if gi in dbest else "missing",
                                  "disp_det": dbest.get(gi, (np.nan, ""))[1]})
    pd.DataFrame(rows).to_csv(part_path, index=False)
    pd.DataFrame(disp_rows).to_csv(part_disp, index=False)
    print(f"{prog} sub{sub}: part written rows={len(rows)} cats_read={cats_read}", flush=True)
    rows = []; disp_rows = []

part_files = sorted(p for p in os.listdir(PARTS) if p.startswith("sub_") and p.endswith(".csv") and not p.endswith("_disp.csv"))
disp_files = sorted(p for p in os.listdir(PARTS) if p.endswith("_disp.csv"))
out = pd.concat([pd.read_csv(os.path.join(PARTS, p), dtype={"prog": str}) for p in part_files], ignore_index=True) if part_files else pd.DataFrame()
out.to_csv(os.path.join(W, "catalogue_matches.csv"), index=False)
pd.concat([pd.read_csv(os.path.join(PARTS, p), dtype={"prog": str}) for p in disp_files], ignore_index=True).to_csv(
    os.path.join(W, "catalogue_matches_displaced.csv"), index=False) if disp_files else pd.DataFrame().to_csv(
    os.path.join(W, "catalogue_matches_displaced.csv"), index=False)
json.dump(dict(cats_read=cats_read, n_fetch_fail=len(fetch_fail), fetch_fail_sample=fetch_fail[:30],
               n_rows=len(out), n_matched=int((out.status == "matched").sum()) if len(out) else 0),
          open(os.path.join(W, "match_summary.json"), "w"), indent=1)
print("matched", int((out.status == "matched").sum()) if len(out) else 0, "missing", int((out.status == "missing").sum()) if len(out) else 0)
print("DONE 01_match")
