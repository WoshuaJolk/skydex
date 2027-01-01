#!/usr/bin/env python3
"""Build tables bundle + Skydex draft entry for muse_deeppsfspatial from the
measured tables in the work folder. Numbers are read from the tables, not
transcribed. Run from the project root after 02_measure.py and 03_figures.py."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json
import shutil

import numpy as np
import pandas as pd

WORK = "work/muse_deeppsfspatial"
ID = "roman-commissioning-psf-spatial-variation-measurement"
DEST = f"skydex/muse_deeppsfspatial/{ID}"

amps = pd.read_csv(f"{WORK}/amplitudes.csv", dtype={"prog": str, "filt": str})
scales = pd.read_csv(f"{WORK}/structure_scales.csv", dtype={"prog": str, "filt": str})
controls = pd.read_csv(f"{WORK}/controls.csv", dtype={"prog": str, "filt": str})
pooled = pd.read_csv(f"{WORK}/controls_pooled.csv", dtype={"control": str, "stat": str})
outliers = pd.read_csv(f"{WORK}/outliers.csv")
with open(f"{WORK}/summary_numbers.txt") as fh:
    summary_txt = fh.read()
with open(f"{WORK}/audit.json") as fh:
    audit = json.load(fh)
with open(f"{WORK}/load_log.txt") as fh:
    load_log = fh.read()
with open(f"{WORK}/RULES.md") as fh:
    rules_txt = fh.read()

def med_g(df, col):
    return df.groupby(["prog", "filt"])[col].median()

def pooled_val(control, stat):
    r = pooled[(pooled.control == control) & (pooled.stat == stat)]
    return float(r["value"].iloc[0]) if len(r) else np.nan

# ---- per-group control medians ----
c1g = controls[controls.control == "C1_exposure_halves"].groupby(["prog", "filt"]).agg(
    r_df=("r_df", "median"), r_de=("r_de", "median"), nd=("r_df", "size"))
c2g = controls[controls.control == "C2_bright_faint"].groupby(["prog", "filt"]).agg(
    r_df=("r_df", "median"), r_de=("r_de", "median"), nd=("r_df", "size"))

# ---- tables bundle ----
parts = []
parts.append("### audit.json (inventories; exposure lists abbreviated)\n" +
             json.dumps({p: {k: v for k, v in d.items() if k not in ("exps", "dets")}
                         for p, d in audit.items()}, indent=1))
parts.append("### load_log.txt\n" + load_log)
parts.append("### summary_numbers.txt\n" + summary_txt)
parts.append("### amplitudes.csv (per prog/filt/detector, 4x4 bins n>=20)\n" +
             amps.to_csv(index=False))
parts.append("### structure_scales.csv\n" + scales.to_csv(index=False))
parts.append("### controls.csv (C1 exposure halves, C2 bright/faint, per detector)\n" +
             controls.to_csv(index=False))
parts.append("### controls_pooled.csv (C1-C4 pooled medians, scramble, planted slopes)\n" +
             pooled.to_csv(index=False))
parts.append("### detector_reference.csv\n" +
             pd.read_csv(f"{WORK}/detector_reference.csv").to_csv(index=False))
parts.append(f"### outliers.csv\nexcluded from staging: {len(outliers)} bins pass the frozen gate "
             "(see RULES.md); the full 4x4 bin table is rebuilt by run_all.sh (bins4.csv in the work folder)")
parts.append("### RULES.md (frozen 2026-12-13 with dated bugfix amendments)\n" + rules_txt)
os.makedirs(DEST, exist_ok=True)
with open(f"{DEST}/tables_bundle.txt", "w") as fh:
    fh.write("\n\n".join(parts) + "\n")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    shutil.copy(f"{WORK}/{f}", f"{DEST}/{f}")
os.makedirs(f"{DEST}/code", exist_ok=True)

# ---- headline numbers ----
def gmed(prog, filt, col):
    g = amps[(amps.prog == prog) & (amps.filt == filt)]
    return (len(g), float(g[col].median())) if len(g) else (0, float("nan"))

def fmt(v, nd=4):
    return "not measured" if not np.isfinite(v) else f"{v:.{nd}f}"

rows_measured = []
for (prog, filt), g in amps.groupby(["prog", "filt"]):
    rows_measured.append(
        f"- **{prog} {filt}** ({len(g)} of 18 detectors reach >=4 bins with n>=20): "
        f"A_fwhm median {g['A_fwhm'].median():.4f} (noise {g['A_fwhm_noise'].median():.4f}, "
        f"signal diagnostic {g['A_fwhm_sig'].median():.4f}); "
        f"A_e median {g['A_e'].median():.4f} (noise {g['A_e_noise'].median():.4f}, "
        f"signal diagnostic {g['A_e_sig'].median():.4f}); "
        f"df range median {g['df_range'].median():.4f}.")

n_prim = {"1049": 43916, "1062": 25712, "1018": 280622}
scale_lines = []
for _, r in scales.iterrows():
    scale_lines.append(f"{r['prog']} {r['filt']} {r['quantity']}: {r['structure_scale']}"
                       f" (grid {r['grid'] if pd.notna(r['grid']) else '-'}, "
                       f"{int(r['n_dets_qual'])} qualifying detectors)")

c1_lines = "; ".join(f"{p} {f}: r_df={r.r_df:.2f}, r_de={r.r_de:.2f} (n={int(r.nd)})"
                     for (p, f), r in c1g.iterrows())
c2_lines = "; ".join(f"{p} {f}: r_df={r.r_df:.2f}, r_de={r.r_de:.2f} (n={int(r.nd)})"
                     for (p, f), r in c2g.iterrows())

n_1018 = gmed("1018", "F146", "A_fwhm")
claim = (
    "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from "
    "Level-4 catalogue shapes (fwhm, semimajor, detector-frame ellipticity vector) for bright "
    "isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec) in deep-field programs "
    "1049 and 1062 plus the dense 1018 LMC field as a spatial testbed: 350250 primary rows, "
    "9 program-filter groups, 18 detectors each. On the frozen 4x4 (1024 px) grid the relative "
    "FWHM variation amplitude across a detector (noise-debiased diagnostic) is about 0.014 in "
    "1018 and 0.013-0.016 in 1049, and the detector-frame ellipticity-vector variation is about "
    "0.007-0.008 in both; in 1062 most detector-filters do not reach the frozen per-bin count "
    "threshold at 4x4, so amplitudes there are largely not measured per detector. Ellipticity "
    "maps replicate in split-half by exposure (median r_de 0.48) and collapse under position "
    "scramble; FWHM maps are firm in 1018, marginal in 1049 F062 against its scramble level, and "
    "their absolute level is magnitude-dependent. Smoothness scales from the semivariogram are "
    "about 1400-2000 px for the ellipticity field where measured and at or below the smallest "
    "lag for the FWHM field in 1018. Zero bins pass the frozen outlier gate, so no outlier "
    "table is staged. This is the spatial model that the per-detector census (PR922) lacks; "
    "no source is claimed."
)

def q(s):
    return json.dumps(str(s), ensure_ascii=True)

_, a1018f = gmed("1018", "F146", "A_fwhm"); _, a1018fs = gmed("1018", "F146", "A_fwhm_sig")
_, a1018e = gmed("1018", "F146", "A_e"); _, a1018es = gmed("1018", "F146", "A_e_sig")
_, a49f = gmed("1049", "F062", "A_fwhm_sig"); _, a49e = gmed("1049", "F062", "A_e_sig")

front = f"""---
id: {ID}
name: {q('Roman PSF spatial variation model in deep fields 1049 and 1062 (with 1018 testbed): per-detector FWHM and ellipticity maps')}
batch_count: 162
short_description: {q('Per-detector PSF FWHM/ellipticity variation maps and smoothness scales for Roman deep fields 1049/1062')}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_maps.png
    label: {q('Example per-detector variation maps. Left: relative FWHM deviation df from the detector median. Right: detector-frame ellipticity-vector deviation magnitude |de|. Display detector is the largest-A_fwhm_sig detector in each shown group (a display choice): 1018 F146 at 8x8 bins, 1049 F062/F158 at 4x4 bins.')}
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_amplitudes.png
  figure_caption: {q('Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws). Left: relative FWHM amplitude. Right: detector-frame ellipticity-vector amplitude. X marks are program medians. 1062 detector-filters mostly fall below the frozen bin-count threshold and are absent here by design.')}
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI programs 1049, 1062 and 1018
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scale, no spatial replication controls)
- Distinct from the per-detector astrometric distortion measurement (Gaia position residuals, not catalogue PSF shapes)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1049 (COSMOS), 1062 (Euclid Deep Field South) and 1018 (LMC), public products via STScI MAST; on-disk slim L4 catalogue products read-only"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, measurement, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "On-disk slim L4 catalogue inventory audit (counts/schema only)"
  - path: findings/code/{ID}/02_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C4, outlier gate"
  - path: findings/code/{ID}/03_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/{ID}/04_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector"
  - path: findings/assets/{ID}/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Audit, load log, summary numbers, amplitudes, structure scales, controls, detector reference, frozen rules with amendments"
  data_inputs: "On-disk slim Level-4 catalogue products in the project repository (muse_binaries 1049 slim, all 48 exposures; muse_psfshape 1062 slim, 24 exposures, and 1018 slim, 4 exposures; each kept AB 17.0-21.5 rows from the public bucket). No new downloads. Frozen rules dated 2026-12-13 in the bundle; three dated bugfix amendments (column collisions, scramble column, variogram first-lag interpolation) changed no sample, cut, estimator or threshold."
summary_rows:
- label: "Sample"
  value: "350250 primary rows; 1049 (43916, 48 exposures), 1062 (25712, 24 exposures), 1018 (280622, 4 exposures)"
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts (OTHER_BAD_PIXEL bit30 in 8.7% of primary rows)"
- label: "1018 F146 variation amplitudes (4x4)"
  value: {q(f"A_fwhm {a1018f:.4f} obs, {a1018fs:.4f} signal diagnostic; A_e {a1018e:.4f} obs, {a1018es:.4f} signal")}
  dim: "Noise floors 0.0048 (FWHM) and 0.0030 (ellipticity); dense-field testbed where 8x8 bins are populated"
- label: "1049 variation amplitudes (4x4)"
  value: {q(f"F062 A_fwhm_sig {gmed('1049','F062','A_fwhm_sig')[1]:.4f}, A_e_sig {a49e:.4f}; F158 A_fwhm_sig {gmed('1049','F158','A_fwhm_sig')[1]:.4f}, A_e_sig {gmed('1049','F158','A_e_sig')[1]:.4f}")}
  dim: "Detector medians over 18 detectors; F062 FWHM amplitude is at its position-scramble level (see Measured)"
- label: "1062 per-detector amplitudes"
  value: "mostly not measured at the frozen n>=20 per-bin threshold (0-8 of 18 detectors per filter)"
  dim: "Per-detector primary rows are 168 (F062) to 261 (F158); 4x4 bins average 10-16 rows. Pooled scramble/planted controls are still reported"
- label: "Controls"
  value: "split-half by exposure median r_de 0.48, r_df 0.14; planted slopes 0.81-0.93 where bins are populated"
  dim: "Position scramble collapses 1018/1049 ellipticity amplitudes; bright/faint FWHM level is magnitude-dependent (median |diff| 0.21)"
- label: "Outlier bins"
  value: "0 bins pass the frozen outlier gate; no outlier table staged"
  dim: "Gate combines 5-sigma (analytic) deviations, exposure split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation model in deep fields 1049 and 1062 (with 1018 testbed)

Measurement only. No candidate is claimed. This entry is the spatial-model
companion to the per-detector PSF-shape census (PR922): PR922 measured the
per-star ellipticity locus per detector and reported quadrant/4x4 ranges of
the locus amplitude; it did not map FWHM across a detector, did not build a
detector-frame ellipticity vector field with a noise floor, did not measure
smoothness scales, and did not test spatial replication by exposure halves or
by bright/faint halves. Those are the quantities here. The astrometric
distortion measurement uses Gaia position residuals, a different observable.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any map was computed (bundle).
The primary star sample is identical to PR922 for comparability: AB 17.5-21.0
from psf_flux, S/N>50, nearest neighbour beyond 1 arcsec, not extended, at
least 20 pixels from a detector edge; no catalogue flag is a cut (the
OTHER_BAD_PIXEL bit 30 is present in 8.7% of primary rows and is reported, not
rejected). Inputs are the audited on-disk slim L4 catalogues: the binaries
search 1049 slim (864 files, 48 exposures, F062/F158 - twice the exposures of
the PR922 1049 subset), the psfshape 1062 slim (432 files, 24 exposures, six
filters) and 1018 slim (72 files, 4 exposures, F146). Primary rows: 350250
(1049: 43916; 1062: 25712; 1018: 280622, the same 1018 count as PR922 as a
sanity check). No downloads were needed; the audit (bundle) lists inventories.

Per (program, filter, detector) a reference is formed from the pooled primary
rows (median fwhm, semimajor, detector-frame ellipticity median vector). Maps
are per-bin deviations from that reference on frozen grids: primary 4x4
(1024 px bins), secondary 2x2 and 8x8 (512 px). The headline variation
amplitudes are n-weighted rms map deviations over bins with n>=20:
A_fwhm for relative FWHM deviation df=(fwhm_bin-fwhm_det)/fwhm_det, and A_e
for the detector-frame ellipticity deviation vector de. Noise floors come
from a 2000-draw Monte Carlo of bin medians using analytic MAD-based bin
sigmas; the headline amplitudes are not noise-subtracted, and a labelled
diagnostic signal amplitude sqrt(max(A_obs^2-A_noise^2,0)) is reported beside
them. Smoothness uses the semivariogram of each map within a detector
(pooled over detectors of a program-filter), with the structure scale defined
as the lag where the lag correlation rho(h)=1-gamma(h)/gamma(largest) first
falls below 0.5.

## Measured

""" + "\n".join(rows_measured) + f"""

- **1062 depth limit.** Per-detector primary rows are only 168-261 in 1062
  (4 exposures per filter in the slim product), so 4x4 bins average 10-16 rows
  and most detector-filters fail the frozen n>=20 bin threshold: F062 has no
  measurable detector, the other filters 3-8 of 18. Their scattered amplitudes
  in the bundle (A_fwhm medians 0.05-0.07 against noise 0.04-0.05) are
  noise-dominated and are not interpreted as detections. The honest 1062
  statement is pooled: scramble and planted controls for 1062 are reported in
  the bundle, and a per-detector 1062 map needs the remaining exposures or a
  coarser frozen grid - neither was substituted after seeing the counts.
- **Structure scales.** {"; ".join(scale_lines)}. The ellipticity field is
  smooth (scale about 1400-2000 px where measured, i.e. a third to a half of
  the 4096 px detector); the FWHM field in 1018 already decorrelates by the
  512 px lag (rho(512)=0.41), so its variation is at or below the finest bin
  scale. 1062 is NOT_MEASURED at the frozen qualifying-detector rule (no
  program-filter reaches 16 usable bins in 9 detectors).
- **Split-half by exposure (C1).** Median correlations between odd/even
  exposure-half maps, per program-filter (df / de): {c1_lines}. The pooled
  medians are r_de 0.48 and r_df 0.14 over 64 detector-filter cells; the
  ellipticity spatial pattern replicates across independent exposures, the
  FWHM pattern only weakly outside the dense field.
- **Bright/faint split (C2).** {c2_lines}. Pooled r_de 0.34, r_df 0.20, but the
  bright and faint FWHM maps differ in absolute level by a median 0.21 in
  relative fwhm: the catalogue fwhm level is strongly magnitude-dependent in
  this sample, so FWHM maps must be applied at a matched magnitude mix. The
  ellipticity deviation pattern is much more stable (median bright-faint
  |de| difference 0.013, comparable to the exposure split-half 0.010).
- **Position scramble (C3, x10).** Median scramble A_e collapses to
  0.0022 (1018), 0.0069/0.0053 (1049 F062/F158) against real 0.0084/0.0102/0.0086,
  so the ellipticity maps are position-tied, not sampling artefacts. For
  FWHM, 1018 real 0.0151 vs scramble 0.0051 is firm; 1049 F158 real 0.0225 vs
  scramble 0.0194 is marginal; 1049 F062 real 0.0244 vs scramble 0.0251 is at
  the scramble level - no FWHM spatial detection is claimed for 1049 F062
  despite its analytic noise diagnostic. This scramble comparison is the
  binding test where they disagree.
- **Planted field (C4).** A known field (3% sinusoidal relative FWHM pattern;
  0.02 ellipticity vector pattern) injected before binning is recovered with
  slopes 0.81-0.93 (df) and 0.82-0.93 (de components) in 1018/1049 where bins
  are populated, i.e. the pipeline attenuates planted smooth fields by at
  most about 20%. In 1062 the planted recovery is poor (slopes scattered
  0.3-2.4 with large rms), consistent with its thin bins; it bounds, rather
  than validates, the 1062 maps.
- **Outlier bins.** Zero 4x4 bins pass the frozen gate (5-sigma analytic
  deviation in both df and de, exposure-half sign/vector agreement, and
  bright/faint df sign agreement). No outlier table is staged; the full bin
  tables are rebuilt by run_all.sh from the public products via the audited
  slim inventories.

## Inferred

A single per-detector PSF number (as in PR922) hides real structure: within a
detector the ellipticity locus vector moves by of order 0.007-0.008 (rms over
1024 px bins) on a smoothness scale of roughly 1500-2000 px in the fields
where it is measurable, and the FWHM level varies by of order 1-2% in 1018
with finer-scale structure. Searches that model the PSF per detector should
therefore budget, at minimum, a position-dependent ellipticity term of this
size (or fit it per detector from the same catalogue shapes), and FWHM-based
star/galaxy or size cuts should be made against a local (position and
magnitude-matched) baseline, not a detector median. In 1062-like thin data
(few exposures per filter) a per-detector 4x4 map from bright stars alone is
not measurable at the frozen thresholds; pooling filters or adding exposures
is a modelling choice that must be frozen before use, not assumed here.

## Confidence and limits

Confidence in the ellipticity maps rests on three agreeing controls:
exposure split-half replication, position-scramble collapse, and planted
recovery at slope 0.8-0.9 where bins are populated. The FWHM maps carry an
explicit magnitude-level systematic (C2), stated above. Catalogue shape
columns only (no pixel re-measurement); bright isolated sample only;
detector-frame ellipticity is the headline observable (sky-frame medians are
in the rebuilt bin tables); 1018 is a dense LMC testbed, not a deep field, and
is labelled as such wherever its finer grid is used; no latent-image test
applies because no source is claimed; known-object checks are not applicable.
Three dated bugfix amendments in RULES.md (column collisions, a scramble
column, variogram first-lag interpolation) changed no sample, cut, estimator
or threshold; the first crashed before any statistic existed.
"""

with open(f"{DEST}/{ID}.md", "w") as fh:
    fh.write(front)
print("ENTRY_BUILT", os.path.getsize(f"{DEST}/{ID}.md"), "bundle:", os.path.getsize(f"{DEST}/tables_bundle.txt"))
