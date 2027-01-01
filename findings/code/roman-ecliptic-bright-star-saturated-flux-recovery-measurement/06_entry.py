"""06 entry builder (Amendment A1): Skydex measurement draft + tables bundle.
Numbers read from audit/predict/summary/pixel tables. House credit exactly
as briefed (Muse Ember 1.1)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, json, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticbrightflux")
ID = "roman-ecliptic-bright-star-saturated-flux-recovery-measurement"
SKY = os.path.join(ROOT, "skydex/muse_eclipticbrightflux", ID)
os.makedirs(SKY, exist_ok=True)
audit = json.load(open(os.path.join(W, "audit.json")))
summ = json.load(open(os.path.join(W, "summary.json")))
pred = json.load(open(os.path.join(W, "predict_summary.json")))
def rd(name):
    p = os.path.join(W, name)
    return pd.read_csv(p, dtype={"prog": str}) if os.path.exists(p) else pd.DataFrame()
bright_sf = rd("star_filter.csv"); fits = rd("fit_results.csv"); onset = rd("onset.csv")
controls = rd("controls_summary.csv"); planted = rd("planted_gate.csv")
cells = rd("cells.csv"); pooled = rd("cells_pooled.csv")
pix = rd("pixel_rows.csv"); pixc = rd("pixel_control_rows.csv"); pixp = rd("pixel_planted_rows.csv")
matches = rd("catalogue_matches.csv")
gaia_all = rd("gaia_all.csv")
n_out = int(summ.get("n_outliers", 0))
cats = bright_sf.category.value_counts().to_dict() if len(bright_sf) else {}
def poolrow(level, key):
    d = pooled[(pooled.level == level) & (pooled.key == key)]
    if not len(d): return "not measured"
    r = d.iloc[0]
    return (f"n_det={int(r.n_det)} sources={int(r.n_sources)} median resid {r.med_resid:+.3f} mag "
            f"(MAD sigma {r.mad_sig:.3f}), saturated-bit fraction {r.frac_satbit:.2f}")
def med1(df, col):
    return float(np.median(df[col])) if len(df) and np.isfinite(df[col]).any() else float("nan")
pix_ok = pix[pix.fit_status == "OK"] if len(pix) else pix
pixc_ok = pixc[pixc.fit_status == "OK"] if len(pixc) else pixc
pixp_ok = pixp[pixp.fit_status == "OK"] if len(pixp) else pixp
n_bright_src = int(bright_sf.source_id.nunique()) if len(bright_sf) else 0
n_gaia13 = int((gaia_all.phot_g_mean_mag < 13).sum()) if len(gaia_all) else audit.get("gaia_unique_sources", 0)
_outpass = "" if n_out else "; no outlier table staged"
fit_txt = "; ".join(f"{r.filt}: sigma {r.sigma:.3f} mag, n={int(r.n_fit)}, valid={bool(r.valid)}" for r in fits.itertuples()) if len(fits) else "no filter fit"
plant_txt = ""
if len(planted):
    sub = planted[planted.delta == 0.30]
    plant_txt = "; ".join(f"{r.filt} {r.frac_loss:.2f}" for r in sub.itertuples())
ctrl_txt = "; ".join(f"{r.sample} n={int(r.n)} loss={int(r.n_loss)} excess={int(r.n_excess)}" for r in controls.itertuples()) if len(controls) else "not computed"
_clean = rd("controls_clean.csv")
clean_txt = ""
if len(_clean):
    clean_txt = (" Clean-detection fit-sample control (Amendment A3, same gates on fit-quality detections only): "
                 + "; ".join(f"{r.filt} loss {int(r.n_loss)}/{int(r.n)} ({r.frac_loss:.3f})" for r in _clean.itertuples()))
onset_txt = ""
if len(onset):
    parts = []
    for filt, d in onset.groupby("filt"):
        seg = {r.gbin: (r.med_resid, r.frac_out) for r in d.itertuples()}
        parts.append(f"{filt}: " + ", ".join(f"G{k} {v[0]:+.3f} mag (out {v[1]:.2f})" for k, v in sorted(seg.items())))
    onset_txt = "; ".join(parts)

claim = (
 f"Measurement, not a candidate list. For Gaia DR4 stars brighter than G=13 in Roman commissioning programs 1020 and 1083 "
 f"(the ecliptic fields; {audit.get('n_exposures')} exposures), the Level-4 catalogue flux is compared with the flux predicted "
 f"from Gaia (G plus a per-filter quadratic colour term in BP-RP fitted on unsaturated controls in the same data). Pooled bright "
 f"residual (measured minus predicted AB, positive = flux missing): 1020 [{poolrow('prog','1020')}]; "
 f"1083 [{poolrow('prog','1083')}]. Of {len(bright_sf)} bright star-filter combinations ({n_bright_src} sources), categories are "
 + ", ".join(f"{k} {int(v)}" for k, v in sorted(cats.items())) +
 f". Capped Level-2 pixel vetting (wing fits on {len(pix_ok)} of {len(pix)} subjects) gives median log10(wing/catalogue) "
 f"{med1(pix_ok,'log10_wing_cat'):+.3f} dex for the subjects and {med1(pixc_ok,'log10_wing_cat'):+.3f} dex for unsaturated pixel controls "
 f"(n={len(pixc_ok)}); planted-saturation pixel controls give {med1(pixp_ok,'log10_wing_cat'):+.3f} dex (n={len(pixp_ok)}). "
 f"{n_out} bright star-filter rows pass the frozen outlier gate" + ("" if n_out else ", so no outlier table is staged") + ". "
 f"No source is claimed: every subject is a catalogued Gaia star."
)
short = "Catalogue vs Gaia-predicted flux and wing recovery for saturated G<13 stars in Roman fields 1020/1083"
assert len(short) <= 120, len(short)

code_files = [
 ("run_all.sh", "Gated pipeline in order (load gate, audit, Gaia pull, matching, prediction, summary, pixel vet, figures, entry build)"),
 ("gated_run.py", "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"),
 ("common.py", "Remote parquet column reads, Gaia TAP, proper-motion propagation"),
 ("calcut.py", "L2 cal pixel cutouts by HTTP range requests (adapted from the project's remote-cutout helper)"),
 ("00_audit.py", "Exposure/subfield inventory, Gaia DR4 canary, dedup check, schema audit"),
 ("00b_gaia_extra.py", "Clustered Gaia DR4 cones (G<19) covering all subfields including the 503-failed cones of step 00"),
 ("01_match.py", "Gaia-to-L4 matching per exposure/detector (1.5 arcsec, PM-propagated) plus displaced-position control matches"),
 ("02_predict.py", "Per-filter colour-term fits on unsaturated controls, star-filter residuals, frozen categories, onset, controls, planted gate test, pixel subjects"),
 ("02b_control_clean.py", "Clean-detection control evaluation (Amendment A3): identical gates on fit-quality detections only"),
 ("03_summary.py", "Per-subfield/filter residual cells, pooled cells, subfield-parity split, summary numbers"),
 ("04_pixel.py", "Capped Level-2 pixel vet: radial-profile wing fits for gated outliers and a subsample, with pixel controls/planted/scrambles in those cells"),
 ("05_figures.py", "Residual onset vs Gaia G and per-cell residual figures"),
 ("06_entry.py", "This entry and the tables bundle, numbers read from the measured tables"),
 ("RULES.md", "Frozen rules dated 2026-12-13 with Amendment A1 (same date, before any flux ratio)"),
]
assets = [("fig_resid_onset.png", "Star-filter residual vs Gaia G by filter, fit controls (left) and bright G<13 sample (right); dashed lines at +/-0.10 mag, dotted at +/-0.20 mag"),
          ("fig_cells.png", "Per-(program, subfield, filter) median bright residual with MAD bars"),
          ("tables_bundle.txt", "Frozen rules with amendment, audit, Gaia query logs, fit results, onset, controls, planted test, per-cell tables, summary numbers")]
if n_out:
    outl = bright_sf[bright_sf.category.isin(["FLUX-LOSS-OUTLIER", "FLUX-EXCESS-OUTLIER"])].sort_values(["category", "filt", "source_id"])
    outl.to_csv(os.path.join(SKY, "outliers.csv"), index=False)
    assets.append(("outliers.csv", "Bright star-filter rows passing the frozen outlier gate (Amendment A1.5)"))
repro_block = "\n".join(
  [f"  - path: findings/code/{ID}/{n}\n    label: \"{lab}\"" for n, lab in code_files] +
  [f"  - path: findings/assets/{ID}/{n}\n    label: \"{lab}\"" for n, lab in assets])

cell_lines = []
if len(cells):
    for r in cells[cells.n_det > 0].itertuples():
        cell_lines.append(f"{r.prog} sub{int(r.subfield)} {r.filt}: n_det={int(r.n_det)} sources={int(r.n_sources)} "
                          f"med_resid={r.med_resid:+.4f} MADsig={r.mad_sig:.4f} satbit={r.frac_satbit:.2f} missing_pairs={int(r.n_missing) if np.isfinite(r.n_missing) else 0}")
out_txt = ""
if n_out:
    ol = []
    for r in bright_sf[bright_sf.category.isin(["FLUX-LOSS-OUTLIER", "FLUX-EXCESS-OUTLIER"])].itertuples():
        ol.append(f"source {int(r.source_id)} G={r.phot_g_mean_mag:.2f} BP-RP={r.bp_rp:.2f} {r.filt}: resid={r.resid:+.3f} mag "
                  f"(aper02 {r.resid02:+.3f}), n_det={int(r.n_det)}, subfields={int(r.n_sub)}, saturated-bit fraction {r.sat_frac:.2f} — {r.category}")
    out_txt = "\n\n## Rows passing the frozen outlier gate\n\n" + "\n\n".join(ol) + "\n"
else:
    out_txt = ("\n\n## Outlier gate\n\nNo bright star-filter row passes the frozen outlier gate "
               f"(categories: {cats}), so no outlier table is staged. The full star-filter table stays in the "
               "project work folder and is rebuilt by the reproduce command.\n")

entry = f"""---
id: {ID}
name: "Saturated-flux recovery for bright G<13 Gaia stars in Roman ecliptic programs 1020 and 1083"
batch_count: {int(summ.get('n_cells_with_ok', 0))}
short_description: "{short}"
claim: "{claim}"
claim_type: measurement
status: candidate
kind: ecliptic-bright-star-saturated-flux-recovery-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_resid_onset.png
    label: "Star-filter residual (measured minus Gaia-predicted AB) vs Gaia G, by filter. Left: unsaturated fit controls. Right: bright G<13 sample. Dashed: +/-0.10 mag; dotted: +/-0.20 mag."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_cells.png
  figure_caption: "Pooled (program, filter) median bright residuals with MAD bars (+ = catalogue flux missing relative to the Gaia prediction); faint points are the per-(program, subfield, filter) cell medians, tabulated in full in the bundle."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI programs 1020 and 1083 (ecliptic fields), all {audit.get('n_exposures')} exposures in the release visit index
- Gaia DR4 (gaiadr4.gaia_source), bright sample phot_g_mean_mag < 13.0 ({n_gaia13} unique sources in the clustered cones)
- Distinct from the sibling brightflux measurements in programs 1007 and 1026 (different fields; this entry covers 1020/1083 only)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1020 and 1083, public products via STScI MAST (Level-4 catalogues by column range reads; Level-2 cal pixels for the capped pixel vet)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
{repro_block}
  data_inputs: "Public STScI bucket roman/public/1020 and 1083 Level-4 _cat.parquet (remote column reads) and Level-2 _cal.asdf (range-read cutouts for the pixel vet only), the release visit index in the project repository, and Gaia DR4 via the ESA TAP archive (queries logged in the bundle). Frozen rules and Amendment A1 dated 2026-12-13 in the bundle; A1 was written after bookkeeping counts only (Gaia source counts and seven HTTP-503 cone failures) and before any flux ratio existed."
summary_rows:
- label: "Bright sample"
  value: "{n_gaia13} Gaia G<13 sources in the clustered cones; {len(bright_sf)} star-filter combinations with residuals or labelled exclusions"
  dim: "Matched within 1.5 arcsec after proper-motion propagation; no catalogue flag vetoes on bright rows; colour-extrapolated and insufficient-epoch rows labelled, not dropped from counts"
- label: "Colour-term calibration (unsaturated controls)"
  value: "{fit_txt}"
  dim: "Per-filter quadratic in BP-RP fitted on G 16.5-19 controls (S/N>50, isolated, saturated-bit clear); a filter needs >=100 fit stars and sigma <=0.06 mag to be calibrated"
- label: "Pooled bright residual"
  value: "1020 [{poolrow('prog','1020')}]; 1083 [{poolrow('prog','1083')}]"
  dim: "Positive residual = catalogue flux missing relative to prediction. Per-filter and per-cell values are in the bundle and figures"
- label: "Controls and planted test"
  value: "Identical gate on non-bright samples: {ctrl_txt}.{clean_txt} Planted +0.30 mag recovery (residual gates): {plant_txt}"
  dim: "Onset by G bin (bundle): {onset_txt}"
- label: "Pixel vet (capped, Level-2 wings)"
  value: "{len(pix_ok)}/{len(pix)} subject wing fits OK; subjects median log10(wing/catalogue) {med1(pix_ok,'log10_wing_cat'):+.3f} dex; unsaturated pixel controls {med1(pixc_ok,'log10_wing_cat'):+.3f} dex (n={len(pixc_ok)}); planted-core pixel controls {med1(pixp_ok,'log10_wing_cat'):+.3f} dex (n={len(pixp_ok)})"
  dim: "Radial-profile wing fit (annuli 3-15 px) in the subject cells only; pixel verdicts confirm or question the saturation reading and never move rows in or out of the outlier table"
- label: "Outlier gate"
  value: "{n_out} bright star-filter rows pass{_outpass}"
  dim: "Gate (Amendment A1.5): |resid| beyond max(0.20 mag, 5 sigma_filter), aper02 agreeing, replicated across subfields or detection halves"
---

# Saturated-flux recovery for bright Gaia stars in Roman ecliptic fields 1020/1083

Measurement only. No candidate is claimed. The question is whether the
Level-4 catalogue flux of stars bright enough to saturate Roman WFI cores
(Gaia G<13) still recovers their total flux, per subfield and filter, judged
against the flux predicted from Gaia itself, with unsaturated controls
setting the prediction's zero point and scatter, and with an independent
Level-2 pixel check (PSF-wing fits) on a capped subset.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any flux ratio existed for
this task; Amendment A1 (same date, bundle) replaced the original
full-sample pixel estimator with the catalogue-level primary measurement
plus the capped pixel vet, after bookkeeping showed 2,182 unique G<13
sources in the cones — too many for per-star pixel fits at one worker —
and before any residual was computed. Subfields are the distinct pointings
of programs 1020 and 1083 ({audit.get('n_subfields')} dither-level
clusters). Gaia DR4 positions are propagated by proper motion to each
exposure epoch and matched to Level-4 rows within 1.5 arcsec, with no
catalogue-flag vetoes on bright rows. The prediction per filter is
G + a + b*(BP-RP) + c2*(BP-RP)^2 fitted on unsaturated controls
(G 16.5-19, S/N>50, neighbour beyond 3 arcsec, saturated bit clear) in the
same data; filters failing the frozen validity gate (at least 100 fit
stars, scatter at most 0.06 mag) are NOT_CALIBRATED and table no outliers.
Residuals are per star x filter medians over detections, with a secondary
aper02 residual and a replication requirement across subfields or
detection halves.

## Measured

Calibration by filter: {fit_txt}. Pooled bright residuals: 1020
[{poolrow('prog','1020')}]; 1083 [{poolrow('prog','1083')}]. The onset
curve (median residual and outlier fraction by Gaia G bin, per filter) is:
{onset_txt}. The identical frozen gate applied to non-bright samples
gives the false-outlier rates: {ctrl_txt}.{clean_txt} The planted test (adding known
magnitude offsets to fit-sample stars and re-running the gate) recovers a
+0.30 mag planted loss at fractions: {plant_txt} (residual gates only;
replication is a property of the real detections). The capped pixel vet
re-fits the subjects' wings in Level-2 pixels: {len(pix_ok)} of {len(pix)}
subject fits converge, median log10(wing/catalogue)
{med1(pix_ok,'log10_wing_cat'):+.3f} dex, against {med1(pixc_ok,'log10_wing_cat'):+.3f} dex for unsaturated pixel
controls in the same cells (n={len(pixc_ok)}) and {med1(pixp_ok,'log10_wing_cat'):+.3f} dex when the inner 6 px of those
controls are masked as planted saturation (n={len(pixp_ok)}). Displaced
catalogue-position matches (shifted +60 arcsec) and the BP-RP scramble
refit are in the bundle; both are background-level controls; see the bundle
tables for their counts.

## Per subfield/filter cells

""" + "\n".join("- " + s for s in cell_lines) + f"""

Cells whose bright stars have no catalogue row, no colour prediction, or no
calibrated filter contribute their missing-pair counts above and no residual;
they are not refit by borrowing templates across detectors.
{out_txt}
## Limits and not checked

The prediction is only as good as the quadratic colour term: very red or
very blue bright stars outside the fit colour range are labelled
COLOUR-EXTRAPOLATED and excluded from residuals, not extrapolated. A flux
deficit at the Roman epoch cannot be separated from intrinsic variability
of a bright star by this measurement alone; the saturation signature
(saturated-bit fraction per cell, aper02 agreement, replication across
subfields/epochs, and the pixel vet) is what is reported, and no
variability claim is made. Positions use linear proper-motion propagation
(parallax term omitted, at most about 0.1 arcsec here, inside the match
radius). The pixel vet is radial and capped by Amendment A1.8; cells without
three usable pixel controls are NOT_MEASURED there. Seven G<13 cones failed
with HTTP 503 in the first Gaia pull; the clustered second pull (bundle log)
covers those subfields, and any residual gap is stated in the bundle rather
than silently dropped. No latent-image test applies: no source is claimed,
and every subject is a known Gaia star measured in many exposures.
"""
open(os.path.join(SKY, f"{ID}.md"), "w").write(entry)

bundle = ["### RULES.md (frozen 2026-12-13 + Amendment A1)", open(os.path.join(W, "RULES.md")).read(),
          "\n### audit.json", json.dumps(audit, indent=1, default=str)[:20000],
          "\n### gaia_query_log.txt (step 00)", open(os.path.join(W, "gaia_query_log.txt")).read() if os.path.exists(os.path.join(W, "gaia_query_log.txt")) else "(missing)",
          "\n### gaia_query_log2.txt (step 00b, clustered G<19 cones)", open(os.path.join(W, "gaia_query_log2.txt")).read() if os.path.exists(os.path.join(W, "gaia_query_log2.txt")) else "(missing)",
          "\n### match_summary.json", json.dumps(json.load(open(os.path.join(W, "match_summary.json"))) if os.path.exists(os.path.join(W, "match_summary.json")) else {}, indent=1, default=str),
          "\n### fit_results.csv", fits.to_csv(index=False) if len(fits) else "(empty)",
          "\n### onset.csv", onset.to_csv(index=False) if len(onset) else "(empty)",
          "\n### controls_summary.csv", controls.to_csv(index=False) if len(controls) else "(empty)",
          "\n### controls_clean.csv (Amendment A3)", _clean.to_csv(index=False) if len(_clean) else "(empty)",
          "\n### planted_gate.csv", planted.to_csv(index=False) if len(planted) else "(empty)",
          "\n### cells.csv", cells.to_csv(index=False) if len(cells) else "(empty)",
          "\n### cells_pooled.csv", pooled.to_csv(index=False) if len(pooled) else "(empty)",
          "\n### summary_numbers.txt", open(os.path.join(W, "summary_numbers.txt")).read() if os.path.exists(os.path.join(W, "summary_numbers.txt")) else "(missing)",
          "\n### pixel_rows.csv", pix.to_csv(index=False) if len(pix) else "(empty)",
          "\n### load_log.txt", open(os.path.join(W, "load_log.txt")).read() if os.path.exists(os.path.join(W, "load_log.txt")) else "(missing)"]
open(os.path.join(SKY, "tables_bundle.txt"), "w").write("\n".join(bundle))
shutil.copy(os.path.join(W, "RULES.md"), os.path.join(ROOT, "code/muse_eclipticbrightflux/RULES.md"))
print("entry written; cells_ok", summ.get("n_cells_with_ok"), "outliers", n_out, "short chars", len(short))
print("DONE 06_entry")
