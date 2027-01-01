---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-m13-1055-stare-detector-read-noise-measurement
name: "Roman commissioning: M13 1055 F146 stare WFI detector pixel noise and date stability"
short_description: "Block-detrended pixel sigma, lag-1 correlation and oct-nov stability per detector in the M13 F146 stare"
claim: "Pixel-scale noise covariance is measured in source-masked blank regions of the crowded M13 field in Roman L2 cal exposures (program 1055, F146 stare, dither NONE; frozen sample of 252 detector-exposures in 14 exposures, 238 pass frozen quality flags, 14 BADQ, 0 errors; rules frozen 2026-12-14 in RULES.md before any 1055 noise value was computed). Median 128-pixel block-detrended robust pixel sigma sigma_hp is 642 nJy/arcsec^2 over good frames (oct block median 526, nov block median 725), against a median whole-detector robust sigma of 647; median lag-1 Pearson correlation of block-detrended residuals is 0.04106 along rows and 0.03185 along columns, while the shuffled-pixel null median is 1.768e-05 and the synthetic white null median is -3.478e-05. Per-detector within-exposure-normalised sigma_hp medians, row/column-band medians, per-detector coverage (lowest per-detector median base coverage is 0.282 (wfi11)), a pipeline err/var_poisson comparison (median err / measured global sigma = 0.9893; consistent with a common unit (ratio inside the frozen [0.8, 1.25] band)), and date stability between the two stare blocks (per-detector normalised nov/oct median ratios span 0.968 to 1.04; date-unstable under the frozen permutation rule: none under the frozen rule) are tabulated. Detectors flagged anomalous under the frozen permutation rule: none under the frozen rule. This is an instrumental measurement only: the total blank-pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), and no astrophysical population claim is made."
claim_type: measurement
status: candidate
kind: detector-noise-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-m13-1055-stare-detector-read-noise-measurement/m13readnoise_fig1.png
    label: "A: per-detector sigma_hp normalised within exposure (median and MAD over frames; annotated points are flagged anomalous under the frozen rule). B: per-frame lag-1 rho along rows vs columns, coloured by stare block. C: median pipeline err vs measured global robust sigma (dashed grey is equality)."
  - src: findings/assets/roman-m13-1055-stare-detector-read-noise-measurement/m13readnoise_fig2.png
    label: "A: per-detector oct vs nov median sigma_hp (grey diagonal is equality; annotated points are date-unstable under the frozen rule). B: per-exposure median sigma_hp vs stare index within block. C: per-detector normalised nov/oct median ratio (dashed grey lines are 0.9 and 1.1)."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-m13-1055-stare-detector-read-noise-measurement/m13readnoise_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma. B: lag-1 correlation along rows vs columns per frame. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1055 M13 stare detector read-noise measurement
- M13 (NGC 6205) F146 stare
summary_rows:
- label: Sample measured
  value: "238 detector-exposures used of 252 in the frozen sample (14 exposures, program 1055 F146 stare)"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Median block-detrended pixel sigma
  value: "642 nJy/arcsec^2 (whole-detector robust sigma 647)"
  dim: median over good frames; 128-px block median subtracted per block
- label: Median lag-1 correlation
  value: "row 0.04106, col 0.03185; shuffle median 1.768e-05, synthetic-white median -3.478e-05"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: Date stability (nov/oct)
  value: "per-detector normalised ratios 0.968 to 1.04; unstable: none under the frozen rule"
  dim: frozen block-label permutation rule D1 in RULES.md; block medians oct 526 and nov 725 nJy/arcsec^2
- label: Pipeline err check
  value: "median err / measured global sigma = 0.9893"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Anomalous detectors (frozen rule)
  value: "none under the frozen rule"
  dim: deviation over 10% (within-exposure-normalised) and observed spread above the 99th percentile of the detector-label permutation null
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1055 (M13 F146 stare); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1055
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-exposure median block-detrended pixel sigma vs hours from block start; per-detector, band, coverage and stability tables in tables.txt"
  plot:
    mode: points
    x_label: "hours from block start"
    y_label: "per-exposure median sigma_hp (nJy/arcsec^2)"
    series:
    - label: "oct block"
      color: "#257de0"
      points:
      - [0, 525.347, 21.378]
      - [2.9293, 524.932, 20.202]
      - [5.8577, 526.471, 21.756]
      - [8.7827, 525.998, 21.452]
      - [11.71, 525.959, 20.506]
      - [14.639, 526.934, 20.705]
      - [17.534, 527.455, 20.044]
    - label: "nov block"
      color: "#d1495b"
      points:
      - [0, 724.673, 14.045]
      - [2.7494, 724.809, 14.571]
      - [5.4989, 725.213, 13.996]
      - [8.2492, 724.8, 14.217]
      - [11.014, 725.159, 14.135]
      - [13.765, 725.494, 14.874]
      - [16.675, 725.66, 14.644]
reproduce:
  command: "sh code/muse_m13readnoise/run_all.sh"
  files:
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers (no pixel values read)
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/01_manifest.py
      label: Frozen sample manifest from the exposure index (F146 NONE stare indices per block, all 18 detectors)
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), frozen masking incl persistence discs, block-detrended and pair-difference estimators, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/03_planted.py
      label: Planted white and correlated synthetic fields through the identical estimator
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/04_summary.py
      label: Per-block, per-detector, coverage and band summaries, detector and block-label permutation nulls, date-stability and trend tables, anomalies and figures
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/RULES.md
      label: Dated frozen rules written before any 1055 noise value was computed, including the audit outcome, estimator justification and stability rules
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/run_gated.sh
      label: Load-gated launcher for the single measurement worker (launch only while 1-min load is below 40)
    - path: findings/code/roman-m13-1055-stare-detector-read-noise-measurement/tables.txt
      label: Sample, per-frame selected columns, per-block, per-detector, coverage, date-stability, trend, band, control, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, program 1055 F146 stare, including the preceding-exposure catalogue used only for the persistence mask"
---

# Roman commissioning: M13 1055 F146 stare detector pixel noise and date stability

## What is measured

The noise covariance at pixel scales in blank sky regions, per detector,
in the crowded M13 field: the 128-pixel block-detrended robust pixel
sigma, neighbouring-pixel (pair-difference) sigma, and lag-1 (and lag-2,
diagnostic) row and column correlations, tabulated per detector, per
row/column band, and per stare block. The new content relative to the
PR1084 read-noise entry (programs 1049, 1062, 1084; earliest/latest
exposures per filter) is the program 1055 F146 stare at fixed filter,
fixed 66.41 s exposure time and essentially fixed pointing: estimator
stability between the 2026-10-02 and 2026-11-04/05 stare blocks about
33 days apart, and the within-block trend over the stare index, with
the crowded-field source masking of that entry applied unchanged. No
novelty duplicate was found (novelty gate in RULES.md: Skydex index,
gh PR titles and folder checks searched 2026-12-14).

## Audit outcome and estimator choice (frozen in RULES.md)

On-disk L2 cal products retain data, dq, dq2, err and var_poisson at
4088x4088 per detector-exposure, plus amp33/border-reference arrays with
no documented amplifier mapping to the cal grid (schema audit in
00_audit.py, no pixel values read). Single-exposure estimators are
therefore primary: block-median detrending and 1-pixel differencing
cancel large-scale sky structure without any cross-exposure alignment.
Detector-pixel differences across exposures are not used: the stare
drifts by of order a pixel per exposure, so such differences would mix
displaced sky structure. Row and column bands are reported as spatial
bands only; no per-amplifier statement is made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: program 1055, F146, dither NONE (stare) only, quality OK;
  oct block (2026-10-02) and nov block (2026-11-04/05); frozen stare
  indices 0, 120, 240, 360, 480, 600 and the last index in each block;
  all 18 detectors at every sampled exposure (252 detector-exposures).
- Masking: finite, dq=dq2=0, catalogue discs+bboxes, 2 arcsec persistence
  discs around m<19 sources in the preceding same-detector catalogue, two
  5-sigma robust clipping passes. Trails are not explicitly masked.
  In this crowded field coverage is the limiting factor; per-detector
  base coverage is tabulated and the frozen BADQ rule (coverage below
  0.20 or fewer than 100 kept blocks) is applied unchanged.
- Units: per-frame conversion_megajanskys to nJy/arcsec^2. err converted
  by the same factor, var_poisson by its square.
- Estimators: on the 3968x3968 trimmed grid, 128-px block medians are
  subtracted; sigma_hp is the robust sigma of the residuals; lag-1/2
  Pearson correlations and robust pair-difference sigmas use same-block
  neighbouring pairs; 8 row bands and 8 column bands repeat the lag-1
  estimators. Pipeline comparison: median err, median var_poisson and the
  paired median (err^2 - var_poisson) over usable pixels.
- Controls in the same pass: shuffled-pixel null (correlation must
  vanish), synthetic white Gaussian field at the measured sigma_hp
  through the identical estimator, detector-label permutation null for
  per-detector spread (999 shuffles within block), planted white and
  correlated fields through the identical estimator (white pass,
  correlated pass under the frozen criteria), the oct/nov block
  split, a block-label permutation null for per-detector date stability
  (999 shuffles within detector), and a descriptive within-block trend
  correlation.

## Results

Per-block medians (full tables in tables.txt):

- nov block: 119 good detector-exposures in 7 exposures, exptime 66.41 s, median level 1.13e+04, sigma_hp 725, rho1_row 0.03901, rho1_col 0.03213, median base coverage 0.693 (nJy/arcsec^2 unless stated)
- oct block: 119 good detector-exposures in 7 exposures, exptime 66.41 s, median level 4.46e+03, sigma_hp 526, rho1_row 0.04241, rho1_col 0.03128, median base coverage 0.542 (nJy/arcsec^2 unless stated)

Pooled over good frames, the median lag-1 correlation is
0.04106 (rows) and
0.03185 (columns), against a
shuffled-pixel median of 1.768e-05 and a synthetic-white median of
-3.478e-05; the synthetic-white pair-difference ratio recovers the input
sigma (see controls in tables.txt). The planted test outcomes are white
pass and correlated pass under the frozen criteria (planted
section in tables.txt).

Date stability: per-detector within-exposure-normalised nov/oct median
sigma_hp ratios span 0.968 to 1.04 across the
16 detectors measurable in both blocks. Detectors flagged
date-unstable under the frozen rule (ratio outside [0.9, 1.1] and beyond
the 99th percentile of its own block-label permutation null):
none under the frozen rule. The pooled block medians are 526 (oct) and
725 (nov) nJy/arcsec^2 at the same filter and exposure time.
Within-block descriptive trends of the per-exposure median sigma_hp
against stare index are r = 0.864 (oct) and
r = 0.883 (nov); no trend gate is applied.

Detectors flagged anomalous under the frozen rule (within-exposure
normalised median deviating >10% and spread above the permutation-null
99th percentile): none under the frozen rule. Frame-level robust-z>5 anomalies within
block are listed as observed values in tables.txt.

The pipeline comparison (median err / measured global sigma =
0.9893) is consistent with a common unit (ratio inside the frozen [0.8, 1.25] band). Implied excess sigmas from
err^2 - var_poisson are tabulated per frame regardless; they are a
pipeline-model comparison, not a direct electronic read-noise measurement
from pixels, and are reported only under the units verdict above.

## Limitations and not checked

- The total blank-pixel sigma contains sky photon noise (and dark) as
  well as any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry.
- Crowding: the catalogue disc+bbox mask in the M13 core leaves reduced
  coverage (lowest per-detector median base coverage is 0.282 (wfi11)); kept blocks already require at least 50% usable
  coverage, and BADQ frames are excluded from medians by the frozen rule.
  Residual faint-source wings below the catalogue limit are mitigated
  only by the robust clipping passes.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured:
  their mapping to the cal grid is not documented in the products used.
- Cross-exposure detector-pixel differences were not used (stare drift
  of order a pixel per exposure; see audit section). The two blocks are
  compared through per-exposure estimators, not pixel differences.
- Satellite trails are mitigated only by clipping and coverage cuts.
  The persistence mask covers bright preceding sources only.
- err and var_poisson are float16; quantization at the median level is
  small compared with the frame-to-frame spread but is not modelled.
- Only the frozen stare subsample (7 exposures per block) is measured;
  the remaining F146 stare exposures are not. L3 coadd pixels were not
  re-measured; implications for coadd noise floors are limited to the
  L2 per-exposure covariance measured here.
- No candidate source, and no astrophysical population, is claimed.

## Reproduction

`sh code/muse_m13readnoise/run_all.sh` rebuilds the manifest, planted test,
gated measurement, summaries, figures and this entry from the public
bucket; raw frames are read by range request and not retained. The
staged tables bundle contains the sample, per-frame selected columns,
and all summary tables; the full frames/bands tables are rebuilt by
02_measure.py.
