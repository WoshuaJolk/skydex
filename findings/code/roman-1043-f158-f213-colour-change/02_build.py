import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Cluster F158/F213 detections (frozen cuts, RULES.md), build parent sample,
epoch table and population repeat floors. Exposures from 01_download.py
metas (own cache or read-only sibling caches).
Outputs in work/muse_1043colvar213/: exposures.csv, clusters.parquet,
parent.csv, epoch_table.parquet, floors.json, counts_build.json"""
import sys, json, warnings, glob
sys.path.insert(0, "code"); sys.path.insert(0, "code/muse_1043colvar213")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
from colvarlib import compute_epochs, mag_of, robust_sigma

W = "work/muse_1043colvar213"
SIBS = ["work/muse_1043deepvar/cache/catcompact", "work/muse_1043brightflux/cache/catcompact", f"{W}/cache/catcompact"]
BAD_PFLAG = (1 << 1) | (1 << 12)

def find_file(exp, filt):
    for s in SIBS:
        p = f"{s}/{exp}_{filt}.parquet"
        if os.path.exists(p): return p
    return None

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])

# exposures (from 01 output; rebuild metas if absent)
ex = pd.read_csv(f"{W}/exposures.csv")
ex["col"] = np.arange(len(ex))
print("exposures (exp,filt):", len(ex), ex.filt.value_counts().to_dict(), "dates", ex.date.nunique(), flush=True)
print("load", load1(), flush=True)

# clustering: greedy 1-arcsec matching to running-mean centres
DEC0 = 46.32; RA0 = 294.37; cosd = np.cos(np.radians(DEC0))
center_xy = np.empty((0, 2))
sumx = np.empty(0); sumy = np.empty(0); cntn = np.empty(0)
rows_all = []
counts = dict(rows_in=0, after_cuts=0)
KEEP = ["sid", "col", "exp", "filt", "det", "mjd_mid", "date", "ra_psf", "dec_psf", "x_psf", "y_psf",
        "psf_flux", "psf_flux_err", "aper02_flux", "aper02_flux_err", "sharpness", "nn_distance", "image_flags"]

for r in ex.itertuples():
    f = find_file(str(r.exp), str(r.filt))
    assert f, (r.exp, r.filt)
    d = pd.read_parquet(f, columns=["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
                                    "aper02_flux", "aper02_flux_err", "sharpness", "is_extended",
                                    "image_flags", "psf_flags", "label", "nn_distance", "det"])
    counts["rows_in"] += len(d)
    snr = d.psf_flux / d.psf_flux_err
    ok = (d.psf_flux > 0) & (snr >= 5) & d.sharpness.between(0.3, 1.3) & (~d.is_extended.fillna(False)) \
        & ((d.image_flags.fillna(0) & 1) == 0) & ((d.psf_flags.fillna(0) & BAD_PFLAG) == 0)
    d = d[ok.values].copy(); counts["after_cuts"] += len(d)
    if len(d) == 0: continue
    x = (d.ra_psf.values - RA0) * cosd * 3600.0; y = (d.dec_psf.values - DEC0) * 3600.0
    pts = np.column_stack([x, y])
    if len(center_xy):
        tree = cKDTree(center_xy)
        dist, idx = tree.query(pts, k=1)
    else:
        dist = np.full(len(d), np.inf); idx = np.full(len(d), -1)
    sid = np.where(dist <= 1.0, idx, -1)
    newmask = sid < 0
    if newmask.any():
        base = len(center_xy)
        center_xy = np.vstack([center_xy, pts[newmask]]) if len(center_xy) else pts[newmask].copy()
        sid[newmask] = base + np.arange(int(newmask.sum()))
        tree2 = cKDTree(center_xy)
        dd, ii = tree2.query(pts[newmask], k=1)
        pos = np.where(newmask)[0]
        for j_local, j in enumerate(pos):
            c = ii[j_local]
            if c != sid[j] and dd[j_local] <= 1.0:
                sid[j] = c
    need = int(sid.max()) + 1 if len(sid) else 0
    if need > sumx.size:
        add = need - sumx.size + 1000
        sumx = np.concatenate([sumx, np.zeros(add)]); sumy = np.concatenate([sumy, np.zeros(add)])
        cntn = np.concatenate([cntn, np.zeros(add)])
    np.add.at(sumx, sid, x); np.add.at(sumy, sid, y); np.add.at(cntn, sid, 1)
    cnt = cntn[:len(center_xy)]
    center_xy = np.column_stack([sumx[:len(center_xy)] / np.maximum(cnt, 1),
                                 sumy[:len(center_xy)] / np.maximum(cnt, 1)])
    d["sid"] = sid.astype(np.int64); d["col"] = int(r.col); d["exp"] = str(r.exp); d["filt"] = str(r.filt)
    d["mjd_mid"] = float(r.mjd_mid); d["date"] = str(r.date)
    rows_all.append(d[KEEP])
    if r.col % 40 == 0: print("col", int(r.col), "centres", len(center_xy), "load", round(load1(), 1), flush=True)

det = pd.concat(rows_all, ignore_index=True)
print("detections kept", len(det), "clusters", det.sid.nunique(), counts, flush=True)
n_before_dedupe = len(det)
det["snr"] = det.psf_flux / det.psf_flux_err
det = det.sort_values("snr", ascending=False).drop_duplicates(["sid", "col"], keep="first").sort_values(["sid", "col"]).reset_index(drop=True)
print("after sid+col dedupe", len(det), "dropped", n_before_dedupe - len(det), flush=True)
det.to_parquet(f"{W}/clusters.parquet", index=False)

# parent selection P1-P3 (both-filter epochs with >=2 repeats counted in epoch table below)
ep_all = compute_epochs(det)
ep_all.to_parquet(f"{W}/epoch_table_all.parquet", index=False)
both = ep_all[ep_all.n >= 2].groupby(["sid", "filt"]).size().unstack(fill_value=0)
# dates with both filters >=2:
bd = ep_all[ep_all.n >= 2].copy()
bd["has"] = 1
pivn = bd.pivot_table(index="sid", columns=["date", "filt"], values="n", aggfunc="sum")
dates_both = {}
for sidv, row in pivn.iterrows():
    cnt = 0
    dts = set([c[0] for c in pivn.columns])
    for dt in dts:
        a = row.get((dt, "f158"), 0); b = row.get((dt, "f213"), 0)
        if np.isfinite(a) and np.isfinite(b) and a >= 2 and b >= 2: cnt += 1
    dates_both[sidv] = cnt

g = det.groupby("sid")
summ = pd.DataFrame({
    "ra": g.ra_psf.median(), "dec": g.dec_psf.median(),
    "n": g.size(), "nn_med": g.nn_distance.median(),
})
nf = det.groupby(["sid", "filt"]).size().unstack(fill_value=0)
summ["n_f158"] = nf.get("f158", 0); summ["n_f213"] = nf.get("f213", 0)
medf = det.groupby(["sid", "filt"]).psf_flux.median().unstack()
summ["med_f158"] = medf.get("f158", np.nan); summ["med_f213"] = medf.get("f213", np.nan)
meda = det.groupby(["sid", "filt"]).aper02_flux.median().unstack()
summ["meda_f158"] = meda.get("f158", np.nan); summ["meda_f213"] = meda.get("f213", np.nan)
summ["mag_f158"] = mag_of(summ.med_f158.values); summ["mag_f213"] = mag_of(summ.med_f213.values)
summ["dates_both2"] = pd.Series(dates_both)
summ["sat_frac_f158"] = det[det.filt == "f158"].assign(sat=((det[det.filt == "f158"].image_flags.fillna(0) & 2) != 0)).groupby("sid").sat.mean()
summ["sat_frac_f213"] = det[det.filt == "f213"].assign(sat=((det[det.filt == "f213"].image_flags.fillna(0) & 2) != 0)).groupby("sid").sat.mean()
parent = summ[(summ.n_f158 >= 8) & (summ.n_f213 >= 8) & (summ.dates_both2 >= 5)
              & (summ.med_f158 > 0) & (summ.med_f213 > 0)].copy()
print("parent", len(parent), flush=True)
parent.to_csv(f"{W}/parent.csv")
ep_parent = ep_all[ep_all.sid.isin(parent.index)]
ep_parent.to_parquet(f"{W}/epoch_table.parquet", index=False)

# population repeat floors: pooled within-(sid,date,filt) repeat deviations, parent only,
# 1-mag bins of source median mag per filter, psf and aper kinds.
floors = {}
pdet = det[det.sid.isin(parent.index)].copy()
for kind, col in (("psf", "psf_flux"), ("aper", "aper02_flux")):
    pdet[f"_mag_{kind}"] = mag_of(pdet[col].values)
    # epoch median mag per (sid,date,filt)
    med = pdet.groupby(["sid", "date", "filt"])[f"_mag_{kind}"].transform("median")
    pdet[f"_dev_{kind}"] = pdet[f"_mag_{kind}"] - med
for filt in ("f158", "f213"):
    medmag_col = "mag_f158" if filt == "f158" else "mag_f213"
    mm = parent[medmag_col]
    floors[filt] = {}
    for kind in ("psf", "aper"):
        sub = pdet[pdet.filt == filt].copy()
        sub["srcmag"] = sub.sid.map(mm)
        sub = sub[np.isfinite(sub[f"_dev_{kind}"]) & np.isfinite(sub.srcmag)]
        lo = int(np.floor(sub.srcmag.min())); hi = int(np.ceil(sub.srcmag.max()))
        bins = []
        for b in range(lo, hi):
            s = sub[(sub.srcmag >= b) & (sub.srcmag < b + 1)][f"_dev_{kind}"]
            if len(s) >= 50:
                bins.append([float(b), float(b + 1), robust_sigma(s.values), int(len(s))])
        floors[filt][kind] = dict(bins=bins, note="1-mag bins of source median mag; <50-dev bins omitted, nearest-bin fallback in colvarlib.floor_lookup")
        print("floor", filt, kind, [(b[0], round(b[2], 4), b[3]) for b in bins], flush=True)
json.dump(floors, open(f"{W}/floors.json", "w"), indent=1)

json.dump(dict(counts={k: int(v) for k, v in counts.items()}, n_det=int(len(det)),
               n_before_dedupe=int(n_before_dedupe), n_clusters=int(det.sid.nunique()),
               n_parent=int(len(parent)), ncols=int(len(ex)),
               n_epoch_rows_parent=int(len(ep_parent))),
          open(f"{W}/counts_build.json", "w"), indent=1)
print("saved. parent", len(parent), "clusters", det.sid.nunique())
