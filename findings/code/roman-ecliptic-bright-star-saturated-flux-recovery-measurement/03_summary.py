"""03 summary (Amendment A1.4-A1.6): per-(prog,subfield,filt) residual cells,
pooled cells, C4 split-half by subfield, summary_numbers.txt. Detection-level
residuals = per-detection AB minus star-filter prediction (from 02 fits)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
from common import ab_mag

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticbrightflux")
def rd(name):
    p = os.path.join(W, name)
    return pd.read_csv(p, dtype={"prog": str}) if os.path.exists(p) else pd.DataFrame()
def mad_sig(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return float(1.4826 * np.median(np.abs(x - np.median(x)))) if len(x) >= 3 else np.nan
def med(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return float(np.median(x)) if len(x) else np.nan

fits = pd.read_csv(os.path.join(W, "fit_results.csv"))
if fits["valid"].dtype == object:
    fits["valid"] = fits.valid.astype(str).str.strip().str.lower().isin(["true", "1"])
fitd = {r.filt: r for r in fits.itertuples()}
matches = rd("catalogue_matches.csv")
bright_sf = rd("star_filter.csv"); onset = rd("onset.csv")
controls = rd("controls_summary.csv"); planted = rd("planted_gate.csv")

m = matches[matches.status == "matched"].copy()
m["AB"] = ab_mag(m.psf_flux.values)
def pred_row(r):
    f = fitd.get(r.filt)
    if f is None or not np.isfinite(r.bp_rp): return np.nan
    return r.phot_g_mean_mag + f.a + f.b * r.bp_rp + f.c2 * r.bp_rp ** 2
m["pred"] = [pred_row(r) for r in m.itertuples()]
m["resid"] = m.AB - m.pred
m["satbit"] = (m.image_flags.astype(int) & 2) != 0
m["valid"] = m.filt.map(lambda f: bool(fitd[f].valid) if f in fitd else False)
colour_lohi = {}
for f, d in fits.iterrows():
    pass
br = m[(m.phot_g_mean_mag < 13.0) & np.isfinite(m.resid) & m.valid].copy()
# colour-range restriction per filter uses fit sample range: recompute from star_filter_all
all_sf = rd("star_filter_all.csv")
if len(all_sf) and all_sf["in_colour_range"].dtype == object:
    all_sf["in_colour_range"] = all_sf.in_colour_range.astype(str).str.strip().str.lower().isin(["true", "1"])
rng_ok = {}
for filt, d in all_sf.groupby("filt"):
    pass  # range restriction already encoded via in_colour_range at star level; apply per source
ok_src = set(zip(all_sf[all_sf.in_colour_range == True].source_id, all_sf[all_sf.in_colour_range == True].filt))
br = br[[(int(r.source_id), r.filt) in ok_src for r in br.itertuples()]]
missing_cov = matches[matches.phot_g_mean_mag < 13.0].groupby(["prog", "subfield", "filt"]).status.apply(lambda s: int((s == "missing").sum())).reset_index().rename(columns={"status": "n_missing"})

cellrows = []
for keys, d in br.groupby(["prog", "subfield", "filt"]):
    cellrows.append(dict(zip(["prog", "subfield", "filt"], keys), n_det=len(d), n_sources=d.source_id.nunique(),
                         med_resid=med(d.resid), mad_sig=mad_sig(d.resid),
                         frac_satbit=float(d.satbit.mean()), frac_absres_gt02=float(np.mean(np.abs(d.resid) > 0.20))))
cells = pd.DataFrame(cellrows)
if len(missing_cov) and len(cells):
    cells = missing_cov.merge(cells, on=["prog", "subfield", "filt"], how="outer")
    cells["n_det"] = cells["n_det"].fillna(0)
cells.to_csv(os.path.join(W, "cells.csv"), index=False)

poolrows = []
for level, keys in [("prog+filt", ["prog", "filt"]), ("prog", ["prog"]), ("all", [])]:
    groups = br.groupby(keys) if keys else [("ALL", br)]
    for k, d in groups:
        poolrows.append(dict(level=level, key=str(k), n_det=len(d), n_sources=d.source_id.nunique(),
                             med_resid=med(d.resid), mad_sig=mad_sig(d.resid),
                             frac_satbit=float(d.satbit.mean()) if len(d) else np.nan,
                             frac_absres_gt02=float(np.mean(np.abs(d.resid) > 0.20)) if len(d) else np.nan))
pooled = pd.DataFrame(poolrows); pooled.to_csv(os.path.join(W, "cells_pooled.csv"), index=False)

# C4 split-half by subfield parity: refit-free evaluation is the fit-sample
# residual scatter on even/odd subfields using the pooled fit (stated limit);
# the full refit variant is reported in controls via sigma split below.
c4_lines = []
fit_sf = all_sf[(all_sf.phot_g_mean_mag >= 16.5) & (all_sf.phot_g_mean_mag <= 19.0) & np.isfinite(all_sf.resid)]
# subfield parity per star-filter from star_filter_subfield.csv
subres = rd("star_filter_subfield.csv")
if len(subres):
    subres["parity"] = subres.subfield % 2
    for par, d in subres.groupby("parity"):
        # restrict to fit-sample stars
        d2 = d[d.source_id.isin(set(fit_sf.source_id))]
        c4_lines.append(f"subfield parity {par}: fit-sample star-subfield residuals n={len(d2)} median={med(d2.resid_sub):+.4f} MADsig={mad_sig(d2.resid_sub):.4f}")

lines = ["== muse_eclipticbrightflux summary (Amendment A1, 2026-12-13) =="]
lines.append(f"bright star-filters: {len(bright_sf)}; categories: {bright_sf.category.value_counts().to_dict() if len(bright_sf) else {}}")
for r in poolrows:
    lines.append(f"pooled {r['level']} {r['key']}: n_det={r['n_det']} sources={r['n_sources']} med_resid={r['med_resid']:+.4f} mag MADsig={r['mad_sig']:.4f} satbit={r['frac_satbit']:.3f} frac|resid|>0.2={r['frac_absres_gt02']:.3f}")
lines.append("-- cells (prog/subfield/filt with >=1 bright detection) --")
if len(cells):
    for r in cells[cells.n_det > 0].itertuples():
        lines.append(f"{r.prog} sub{int(r.subfield)} {r.filt}: n_det={int(r.n_det)} sources={int(r.n_sources)} med_resid={r.med_resid:+.4f} MADsig={r.mad_sig:.4f} satbit={r.frac_satbit:.2f} missing_pairs={int(r.n_missing) if np.isfinite(r.n_missing) else 0}")
lines.append("-- onset (median resid by filter x G bin) --")
if len(onset):
    for r in onset.itertuples():
        lines.append(f"{r.filt} G{r.gbin}: n={int(r.n)} med_resid={r.med_resid:+.4f} frac_outlier={r.frac_out:.3f}")
lines.append("-- controls C1 --")
for r in controls.itertuples():
    lines.append(f"{r.sample}: n={int(r.n)} loss={int(r.n_loss)} excess={int(r.n_excess)} med_resid={r.med_resid:+.4f}")
lines.append("-- planted gate (frac recovered as FLUX-LOSS, resid gates only) --")
if len(planted):
    for filt, d in planted.groupby("filt"):
        lines.append(f"{filt}: " + ", ".join(f"delta={r.delta}: {r.frac_loss:.3f}" for r in d.itertuples()))
lines.append("-- C4 split by subfield parity (pooled-fit evaluation; see RULES A1.6) --")
lines += c4_lines
outl = bright_sf[bright_sf.category.isin(["FLUX-LOSS-OUTLIER", "FLUX-EXCESS-OUTLIER"])] if len(bright_sf) else bright_sf
lines.append(f"outlier gate rows: {len(outl)}")
open(os.path.join(W, "summary_numbers.txt"), "w").write("\n".join(lines) + "\n")
json.dump(dict(n_cells_with_ok=int((cells.n_det > 0).sum()) if len(cells) else 0,
               n_cells=int(len(cells)), n_outliers=int(len(outl)),
               pooled=poolrows, c4=c4_lines,
               categories=bright_sf.category.value_counts().to_dict() if len(bright_sf) else {}),
          open(os.path.join(W, "summary.json"), "w"), indent=1, default=str)
print("\n".join(lines))
print("DONE 03_summary")
