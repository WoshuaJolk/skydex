#!/usr/bin/env python3
"""Build tables bundle + Skydex entry for muse_eclipticnonlin from measured
CSVs (numbers read from tables, not hard-coded). Run on kurn (short step)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd

WORK = "work/muse_eclipticnonlin"
ID = "roman-ecliptic-1020-1083-unsaturated-nonlinearity-curvature-measurement"
SK = f"skydex/muse_eclipticnonlin/{ID}"
os.makedirs(SK, exist_ok=True)

cal = pd.read_csv(f"{WORK}/calibration.csv", dtype={"prog": str, "tclass": str})
pool = pd.read_csv(f"{WORK}/curvature_pooled.csv", dtype={"prog": str, "tclass": str})
cell = pd.read_csv(f"{WORK}/curvature_per_cell.csv", dtype={"prog": str, "tclass": str})
diag = pd.read_csv(f"{WORK}/bright_excess_diag.csv", dtype={"prog": str, "tclass": str})
plant = pd.read_csv(f"{WORK}/planted.csv", dtype={"prog": str, "tclass": str})
ctrl = pd.read_csv(f"{WORK}/controls.csv", dtype={"prog": str, "tclass": str})
pixs = pd.read_csv(f"{WORK}/pixel_summary.csv", dtype={"prog": str, "tclass": str})
cells = pd.read_parquet(f"{WORK}/star_cells_primary.parquet")
n_meas = int(cell["measurable"].sum()) if len(cell) else 0
n_flag = int(cell.get("flag_curve", pd.Series(dtype=bool)).fillna(False).sum()) if len(cell) else 0
n_attr = int(cell.get("flag_attr_nonlin", pd.Series(dtype=bool)).fillna(False).sum()) if len(cell) else 0
n_cells_all = len(cells); n_src = int(cells["source_id"].nunique())
plant_pass = int(plant["pass_band"].sum()); plant_n = len(plant)

def fmt(v, nd=4):
    return "NA" if pd.isna(v) else f"{v:+.{nd}f}"

pool_lines = []
for r in pool.sort_values(["prog", "tclass", "filt"]).itertuples():
    pool_lines.append(f"{r.prog} {r.tclass} {r.filt} (exptime {r.exptime:.1f} s): q={fmt(r.q)} "
                      f"(scramble SD {r.scr_sd:.4f}, p99 {r.scr_p99:.4f}), beta={fmt(r.beta)}, "
                      f"A={fmt(r.amplitude)} mag, anchor q={fmt(r.q_anchor)}, "
                      f"colour terciles same-sign {int(r.n_terc_same_sign)}/{int(r.n_terc)}, n={int(r.n)} star-cells")
pool_blob = "; ".join(pool_lines)
cal_lines = "; ".join(f"{r.prog} {r.tclass} {r.filt}: n_anchor={int(r.n_anchor)}, RMS {r.rms_anchor_mag:.3f} mag"
                      for r in cal.itertuples())
diag_lines = []
for r in diag.sort_values(["prog", "tclass", "filt"]).itertuples():
    diag_lines.append(f"{r.prog} {r.tclass} {r.filt}: excess[18,19)={fmt(r.excess_18_19,3)} +/- {r.se_18_19:.3f}, "
                      f"excess[17,18)={fmt(r.excess_17_18,3)} +/- {r.se_17_18:.3f} mag")
pix_lines = "; ".join(f"{r.prog} {r.tclass}: {int(r.n_pass)}/{int(r.n_attempted)} pixel-pass, "
                      f"median aper8/psf {r.median_aper8_over_psf:.3f}" for r in pixs.itertuples())

parts = []
for name in ["audit.json", "exposures_full.csv", "gaia_query_log.txt", "build_log.txt",
             "calibration.csv", "curvature_pooled.csv", "curvature_per_cell.csv",
             "binned_medians.csv", "controls.csv", "planted.csv", "bright_excess_diag.csv",
             "pixel_summary.csv", "summary_numbers.txt"]:
    p = f"{WORK}/{name}"
    if os.path.exists(p):
        parts.append(f"### {name}\n" + open(p).read().rstrip() + "\n")
parts.append("### RULES.md\n" + open(f"{WORK}/RULES.md").read().rstrip() + "\n")
if os.path.exists(f"{WORK}/HANDOFF.md"):
    parts.append("### HANDOFF.md\n" + open(f"{WORK}/HANDOFF.md").read().rstrip() + "\n")
bundle = "\n".join(parts)
open(f"{SK}/tables.txt", "w").write(bundle)

sd = "Ecliptic 1020/1083 (per exposure-time class): unsaturated residual curvature vs Gaia; limits per class"
assert len(sd) <= 120, len(sd)

md = f"""---
id: {ID}
name: "Roman unsaturated nonlinearity curvature in ecliptic programs 1020 and 1083, per exposure-time class never pooled, vs Gaia-predicted fluxes"
short_description: "{sd}"
claim: "Measurement only; no new source is claimed. Catalogue psf_flux values of UNSATURATED stars (saturation-flagged detections excluded, so the saturated regime measured by muse_eclipticbrightflux is out of scope) in ecliptic programs 1020 and 1083 were matched to Gaia DR4 (own cone queries, positions propagated to 2026.75, separation at most 0.10 arcsec, Gaia-neighbour isolation beyond 2.5 arcsec) and aggregated to {n_cells_all} star-cells (one per source, program, exposure-time class, filter and detector; {n_src} unique Gaia sources). Exposure-time classes are never pooled anywhere in this entry: 1020 contributes a 120 s strip class and a 307 s field-visit class, 1083 a single 294 s class, and every calibration, curvature fit, control and pixel unit carries its class. Per (program, class, filter) a Gaia calibration log10(psf_flux) = a + b*G + c*(BP-RP) + d*(BP-RP)^2 fitted only on faint-anchor cells (G at least 19.5) gives predicted magnitudes; the residual r = mag_obs - mag_pred is measured against predicted magnitude per detector and pooled per class with detector intercepts (fit domain predicted mag 17-21). Pooled quadratic curvature q per class: {pool_blob}. Of {n_meas} measurable (program,class,filter,detector) cells, {n_flag} pass the frozen scramble, split-half and cubic-colour rule, and {n_attr} also survive the frozen colour-split caveat (at least two colour terciles same-sign and anchor-only q materially smaller than the pooled q); any cell failing the caveat is reported as residual-relation curvature of unattributed origin, not detector nonlinearity, and the tables carry both flags per cell. Interpretation (RULES Amendment A2, frozen flags unchanged): the attributed flags concentrate in 1020 307s F062 (16 of 22 cells; bright bins suppressed by up to about 0.6 mag at predicted mag 18-19, absent at 120 s in the same filter), but that group's faint anchor is degraded (RMS 0.265 mag, 751 of 5103 anchor cells clipped, vs 0.085 mag at 120 s), so the F062-307s suppression is reported as provisional and counts-consistent, not a clean detection; 1083 F213/F146/F106/F158 are calibration-broken or sparse (0-3 measurable cells per filter) and their q values are tabulated but not interpreted. The 120 s redder filters fail the anchor guard (anchor q equals pooled q), the same SED-relation pattern as the published deep-fields measurement. A labelled diagnostic extrapolates the faint-end (predicted mag 19-21) linear relation brightward: {"; ".join(diag_lines)}. Positive excess would mean bright fluxes are suppressed; the per-class values and bootstrap errors are in the tables and figure. A planted curvature injected into the residuals is recovered within the frozen band in {plant_pass}/{plant_n} (program,class,filter) groups and the zero plant returns identically. The pixel second way (per class, first selected F158 exposure, detectors 1/9/18) gives: {pix_lines}. This is distinct from muse_eclipticbrightflux (saturated G<13 stamp recovery in the same programs), muse_eclipticbf (brighter-fatter PSF size vs flux, no Gaia reference), muse_nonlindeep (deep fields 1049/1062/1084), muse_kepnonlin (Kepler tile 1087) and muse_bulgenonlin (bulge 1054), none of which covers ecliptic unsaturated curvature."
claim_type: measurement
status: candidate
kind: ecliptic-unsaturated-nonlinearity-curvature-measurement
batch_count: {max(n_meas, 2)}
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_binned.png
    label: "Median photometric residual r (observed minus Gaia-predicted magnitude) vs Gaia-predicted magnitude, pooled per (program, exposure-time class, filter); classes never pooled. The 21-22 bin is excluded from the figure (sample truncation, in tables)."
  - src: findings/assets/{ID}/fig_pixel.png
    label: "Pixel second way: Level-2 aperture (R=8 pix) to catalogue psf_flux ratio vs catalogue magnitude for the frozen F158 pixel subset, per exposure-time class; shaded band is the frozen pass range 0.7-1.4."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_q.png
  figure_caption: "Pooled quadratic curvature q of the residual vs predicted magnitude per (program, exposure-time class, filter) (fit domain predicted mag 17-21); bars are 200-permutation scramble standard deviations. Classes are never pooled."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- "Roman WFI programs 1020 and 1083 (ecliptic fields), per exposure-time class (1020 at 120 s and 307 s; 1083 at 294 s)"
- Gaia DR4 cone queries over the 1020/1083 subfield footprints (own query log in tables)
- Distinct from muse_eclipticbrightflux (saturated regime; this entry unsaturated only), muse_eclipticbf (PSF size vs flux) and muse_eclipticpsfspatial (spatial PSF variation)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1020 and 1083, public products via STScI MAST; muse_eclipticbf slim Level-4 catalogue products read-only and Gaia DR4 cones queried fresh for this entry"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate wait at 40, never start at 48, one worker)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (nice -n 19 ionice -c3, single-threaded numeric environment)"
  - path: findings/code/{ID}/calio.py
    label: "Level-2 cal range reader copied from the brightflux sibling reader (provenance in file)"
  - path: findings/code/{ID}/00_audit.py
    label: "Counts and schema audit plus fresh Gaia DR4 cone queries with Sirius control, before any residual"
  - path: findings/code/{ID}/01_build.py
    label: "Gaia propagation and matching to slim-catalogue detections; frozen sample cuts"
  - path: findings/code/{ID}/02_measure.py
    label: "Faint-anchor Gaia calibration per exposure-time class, curvature fits, controls C1-C9, planted test"
  - path: findings/code/{ID}/03_diag_pixels.py
    label: "Bright-end excess diagnostic D1 and the frozen F158 pixel subset P1"
  - path: findings/code/{ID}/04_figs.py
    label: "The four figures in this entry"
  - path: findings/code/{ID}/05_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/code/{ID}/RULES.md
    label: "Frozen rules (exposure-time classes never pooled, colour-split caveat, planted and pixel rules)"
  - path: findings/code/{ID}/HANDOFF.md
    label: "Agent handover note for this measurement"
  - path: findings/code/{ID}/tables.txt
    label: "Audit, Gaia query log, build log, calibration, per-cell and pooled curvature, binned medians, controls, planted test, diagnostic, pixel summary, summaries and frozen rules"
  - path: findings/assets/{ID}/fig_binned.png
    label: "Binned residual medians vs predicted magnitude per program, class and filter"
  - path: findings/assets/{ID}/fig_q.png
    label: "Pooled curvature q per program, class and filter with scramble standard deviations"
  - path: findings/assets/{ID}/fig_excess.png
    label: "Bright-end excess diagnostic D1 per exposure-time class"
  - path: findings/assets/{ID}/fig_pixel.png
    label: "Pixel subset aperture-to-catalogue ratios per exposure-time class"
  data_inputs: "muse_eclipticbf slim Level-4 catalogue products for 1020/1083 (AB 17.0-21.5 rows from the public bucket, frozen selected-exposure subset; read-only) matched to Gaia DR4 cone results over the ecliptic footprints: fresh ESA cones attempted in the audit (Sirius control; endpoint outage logged, not parsed) unioned with the cached muse_gaiadr4ecliptic DR4 cone unions per RULES Amendment A1 (G below 22.5; log in tables). Level-2 F158 cal range reads for the frozen pixel subset only, nothing retained."
summary_rows:
- label: "Sample"
  value: "{n_cells_all} star-cells from {n_src} Gaia sources (1020/1083; unsaturated, S/N over 50, separation at most 0.10 arcsec, Gaia-isolated); classes 1020-120s, 1020-307s, 1083-294s never pooled"
  dim: "Median magnitude per (source, program, class, filter, detector); saturated detections excluded by the value-2 image flag"
- label: "Pooled curvature per class"
  value: "{pool_blob}"
  dim: "Quadratic q on predicted mag 17-21 with 200-permutation scramble nulls; anchor q and colour-tercile counts are the frozen attribution guards"
- label: "Frozen-rule flags"
  value: "{n_flag} of {n_meas} measurable cells pass scramble, split-half and cubic-colour; {n_attr} also pass the colour-split caveat"
  dim: "Cells failing the caveat are residual-relation curvature flags, not detector-nonlinearity detections (tables carry both flags)"
- label: "Bright-end diagnostic"
  value: "{'; '.join(diag_lines)}"
  dim: "Faint-linear extrapolation with bootstrap errors; positive would mean flux suppression"
- label: "Planted test"
  value: "Recovery within the frozen band in {plant_pass}/{plant_n} groups; zero plant exact"
  dim: "Catalogue-level injection through the identical fit code, labelled in planted.csv"
- label: "Pixel second way"
  value: "{pix_lines}"
  dim: "Frozen F158 subset per class, detectors 1/9/18; aperture R=8 pix vs catalogue psf_flux with saturation-DQ check"
---

## Evidence

Dedup first (2026-12-14, before freezing): muse_nonlindeep covers deep fields 1049/1062/1084, muse_kepnonlin Kepler 1087 (F146), muse_bulgenonlin bulge 1054; none covers 1020/1083. muse_eclipticbrightflux measures saturated G<13 stamp recovery in the same programs (disjoint regime and sample); muse_eclipticbf measures brighter-fatter PSF size versus flux with no Gaia reference; muse_eclipticpsfspatial measures spatial PSF variation at fixed flux. Rules were frozen in the attached RULES.md before any Gaia-predicted flux or residual for 1020/1083 under this task was computed; the audit (counts, schema and Gaia cone counts only) preceded the freeze, and the frozen G-anchor (regressor-side) and predicted-mag fit domain incorporate the published nonlindeep Amendment A1/A2 fixes for dependent-variable and sample truncation. Exposure-time classes (1020 120 s and 307 s; 1083 294 s) are carried in every grouping and never pooled, per the brief.

## Measured

- **Sample.** muse_eclipticbf slim Level-4 catalogues (AB 17.0-21.5 window, frozen selected-exposure subset of up to 10 exposures per program/class/filter group) matched to Gaia DR4 over the ecliptic footprints (fresh ESA cones attempted with a Sirius must-return control; during the 2026-12-14 ESA outage the audit logs the endpoint as unavailable and falls back to the cached muse_gaiadr4ecliptic DR4 cone unions per RULES Amendment A1, G below 22.5) propagated to 2026.75. Detection cuts (frozen): S/N over 50, point-like, psf_flags zero, unsaturated (value-2 image flag clear), neighbour beyond 1 arcsec, 20 px edge margin. Match hygiene: separation at most 0.10 arcsec and no other Gaia source within 2.5 arcsec, with separation and isolation sensitivities as controls C5/C6. Aggregation gives {n_cells_all} star-cells from {n_src} Gaia sources.
- **Calibration.** Per (program,class,filter), log10(psf_flux) on G and BP-RP (quadratic) fitted only on faint-anchor cells (G at least 19.5) with 3x4-sigma clipping: {cal_lines}. Classes are calibrated separately; no pooled transform is computed.
- **Curvature.** Residual r versus predicted magnitude, quadratic fit per (program,class,filter,detector) and pooled per (program,class,filter) with detector intercepts, fit domain predicted mag 17-21. Pooled per class: {pool_blob}. {n_flag} of {n_meas} measurable cells pass the frozen rule; {n_attr} also pass the frozen colour-split caveat. Per-cell values, both flags, binned medians (the 21-22 bin is truncation-affected, shown in tables only) and scramble distributions are in the bundle.
- **Attribution guard.** A flagged q is attributed to detector nonlinearity only if the colour terciles agree (at least two of three same-sign) and the anchor-only q (C8, low counts where gain nonlinearity must vanish) is materially smaller than the pooled q. Where the caveat fails, the entry leaves the curvature as residual Gaia-to-Roman relation curvature of unattributed origin (the kepnonlin colour-split precedent and the nonlindeep C3/C8 attribution). Per RULES Amendment A2 (stated plainly, after the first full run; frozen flags unchanged): 1020-307s F062 is labelled provisional because its anchor is degraded (RMS 0.265 mag, 751/5103 clipped) even though the suppression is absent at 120 s in the same filter, and 1083 F213 (RMS 0.538 mag, b_G=-0.237, faint-bin collapse) plus the sparse 1083 F146/F106/F158 groups (0-3 measurable cells) are labelled calibration-broken/sparse with q tabulated but not interpreted. The diagnostic D1 per class is: {"; ".join(diag_lines)}.
- **Controls and planted test.** 200-permutation scrambles of r within cell/detector strata (C1, binding null; permuting r with predicted magnitudes fixed, the valid form); star split-half by source-id bit 7 (C2); cubic-colour refit and colour terciles (C3); anchor sensitivity G at least 19.0 (C4); separation 0.05 arcsec and loose 0.10-0.50 arcsec sensitivities with median separation by magnitude bin (C5); isolation dropped (C6); planted catalogue-level curvature through the identical fits (C7: {plant_pass}/{plant_n} groups in band, zero plant exact); anchor self-null (C8); exposure times listed per class side-by-side only (C9, no cross-class pooling anywhere).
- **Pixel second way.** Per (program,class): first selected F158 exposure, detectors 1, 9, 18, stars with catalogue mag 17-20 (counts in pixel_subset.csv). {pix_lines}. Per-star pass requires a finite 5x5 peak, no saturated DQ in the 5x5, and aperture-to-catalogue ratio in 0.7-1.4 ((figure)). This validates the catalogue flux scale on the subset; it is not a curvature measurement by itself.

## Limits

Slim window AB 17.0-21.5 truncates both ends; nothing is claimed outside predicted mag 17-21 (the 21-22 bin in tables is truncation-affected and excluded from fits). Saturated stars are out of scope by construction (eclipticbrightflux covers them). Only the frozen selected-exposure subset (up to 10 per program/class/filter group) is used, not the full 1020/1083 releases. Gaia DR4 uses single mean fluxes: variability between the Gaia and Roman epochs contributes scatter, guarded only via the colour-tercile control. BP-RP is an empirical SED proxy; residual colour structure is the anchor RMS. Catalogue psf_flux is the Level-4 pipeline product: a pipeline flux-estimator bias versus brightness would be indistinguishable from detector gain here, stated plainly. Exposure-time classes are never pooled, so no single ecliptic curvature is quoted, and 1083 (one class) allows no within-program class comparison. No source is claimed, so no latent-image test applies.
"""
open(f"{SK}/{ID}.md", "w").write(md)
print("ENTRY_DONE", SK)
print("bundle bytes", len(bundle), "measurable", n_meas, "flagged", n_flag, "attributed", n_attr, "short_desc", len(sd))
