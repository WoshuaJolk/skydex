---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1043-detector-pixel-noise-measurement
name: "Roman commissioning: WFI detector pixel noise and lag-1 correlation in program 1043 (F062/F158/F213, three epochs)"
short_description: "1043 pixel sigma, lag-1 correlation and three-epoch stability per detector (F062/F158/F213)"
claim: "Pixel-scale noise covariance is measured in masked blank regions of Roman L2 cal exposures in program 1043 (filters F062, F158 and F213, all 66.41188 s; frozen sample of 162 detector-exposures on 9 exposures, one per filter on each of three epoch dates 2026-09-20, 2026-10-23 and 2026-11-15, 126 pass frozen quality flags, 36 BADQ, 0 errors; rules frozen 2026-12-14 in RULES.md before measurement). Median 128-pixel block-detrended robust pixel sigma sigma_hp is 1.12e+03 nJy/arcsec^2 over good frames, against a median whole-detector robust sigma of 1.14e+03; median lag-1 Pearson correlation of block-detrended residuals is 0.04023 along rows and 0.0238 along columns, while the shuffled-pixel null median is 0.0001187 and the synthetic white null median is -0.000103. Three-epoch stability at fixed filters and exposure time: ratios of pooled median sigma_hp are e1/e0 0.9536, e2/e1 1.007 and e2/e0 0.9601; per-detector within-exposure-normalised sigma_hp paired differences have medians e1-e0 -0.001165 (9/18 positive), e2-e1 0.002481 (12/18 positive) and e2-e0 -0.001454 (9/18 positive), and detectors flagged epoch-unstable under the frozen 10 percent rule are none. A pipeline err/var_poisson comparison (median err / measured global sigma = 0.9682; consistent with a common unit (ratio near unity)) and the exposure-median correlation of sigma_hp with sqrt(level/exptime) over the 9 exposure medians (r=0.9984; single exposure time, so no exposure-time scaling is measurable here) are tabulated. Detectors flagged anomalous overall under the frozen permutation rule: wfi01. The planted white-plus-correlated test through the identical estimator passes both frozen criteria. This is an instrumental measurement only: the total blank-pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), and no astrophysical population claim is made. Estimators mirror PR1084 (programs 1049/1062/1084); this entry uses program 1043 only and no PR1084 frame or pooled number."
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
  - src: findings/assets/roman-1043-detector-pixel-noise-measurement/readnoise1043_fig1.png
    label: "A: per-detector sigma_hp normalised within exposure by epoch (median and MAD over frames; annotated detectors are epoch-unstable under the frozen 10 percent rule). B: per-frame lag-1 rho along rows vs columns, coloured by filter. C: median pipeline err vs measured global robust sigma by filter (dashed grey is equality)."
  - src: findings/assets/roman-1043-detector-pixel-noise-measurement/readnoise1043_fig2.png
    label: "A-C: per-exposure medians vs median level (one point per exposure, nine exposures): sigma_hp, pair-difference ratio sigma_diff1_row/sigma_hp, and lag-1 rho_row, coloured by filter."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1043-detector-pixel-noise-measurement/readnoise1043_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma by epoch. B: lag-1 correlation along rows vs columns per frame. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1043 detector pixel-noise measurement (3 epochs)
summary_rows:
- label: Sample measured
  value: "126 detector-exposures used of 162 in the frozen sample (9 exposures, program 1043 F062/F158/F213, three epochs)"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Median block-detrended pixel sigma
  value: "1.12e+03 nJy/arcsec^2 (whole-detector robust sigma 1.14e+03)"
  dim: median over good frames; 128-px block median subtracted per block
- label: Median lag-1 correlation
  value: "row 0.04023, col 0.0238; shuffle median 0.0001187, synthetic-white median -0.000103"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: Three-epoch stability
  value: "pooled sigma_hp e1/e0 0.9536, e2/e1 1.007; paired normalised e2-e0 median -0.001454 (9/18 positive); epoch-unstable: none"
  dim: fixed filters/exposure time; normalised per exposure, paired by detector; epochs 2026-09-20, 2026-10-23, 2026-11-15
- label: Pipeline err check
  value: "median err / measured global sigma = 0.9682"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Anomalous detectors (frozen rule)
  value: "wfi01"
  dim: deviation over 10 percent (within-exposure-normalised) and observed spread above the 99th percentile of the detector-label permutation null
- label: Scaling with level
  value: "exposure-median r(sigma_hp, sqrt(level/exptime)) = 0.9984 over 9 exposures at one exposure time"
  dim: descriptive correlation only; no read+photon decomposition claimed from scaling alone
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1043 (CAR-201 ice characterization imaging, F062/F158/F213); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1043
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Block-detrended pixel sigma per exposure vs median level by filter; per-detector, band and null tables in tables.txt"
  plot:
    mode: points
    x_label: "median level (nJy/arcsec^2)"
    y_label: "median sigma_hp (nJy/arcsec^2)"
    series:
    - label: "F062"
      color: "#d1495b"
      points:
      - [2459.12, 916.363, 52.2927]
      - [2664.15, 963.748, 63.074]
      - [2612.3, 911.675, 53.5608]
    - label: "F158"
      color: "#257de0"
      points:
      - [3062.67, 1137.47, 89.3904]
      - [3267.39, 1114.81, 44.6559]
      - [3509.33, 1136.44, 20.9133]
    - label: "F213"
      color: "#2ca25f"
      points:
      - [25758.5, 2687.83, 70.32]
      - [26845.4, 2802.18, 66.2007]
      - [26707, 2793.29, 82.607]
reproduce:
  command: "sh code/muse_1043readnoise/run_all.sh"
  files:
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers (no pixel values read)
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/01_manifest.py
      label: Frozen sample manifest from the CT1 program-1043 exposure list (first exposure per filter on each epoch date)
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), frozen masking incl persistence discs, block-detrended and pair-difference estimators, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/03_planted.py
      label: Planted white and correlated synthetic fields through the identical estimator
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/04_summary.py
      label: Per-detector, per-epoch, per-filter, per-exposure and band summaries, detector-permutation null, epoch stability, scaling correlations, anomalies and figures
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/RULES.md
      label: Dated frozen rules written before any 1043 noise value was computed, including the audit outcome, dedup vs PR1084 and wave-27/28 read-noise agents and estimator justification
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/run_gated.sh
      label: Load-gated launcher for the single measurement worker (launch only below load 40, never at 48 or above)
    - path: findings/code/roman-1043-detector-pixel-noise-measurement/tables.txt
      label: Sample, per-frame selected columns, per-epoch, per-filter, per-exposure, per-detector, band, control, scaling, epoch-ratio, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, program 1043 F062/F158/F213, including the preceding-exposure catalogue used only for the persistence mask; exposure list from the project CT1 visit index for program 1043"
---

# Roman commissioning: WFI detector pixel noise and lag-1 correlation in program 1043 (1043)

## What is measured

The noise covariance at pixel scales in blank sky regions, per detector,
in program 1043 (CAR-201 ice characterization imaging; F062, F158 and
F213, all 66.41188 s): the 128-pixel block-detrended robust pixel sigma,
neighbouring-pixel (pair-difference) sigma, and lag-1 (and lag-2,
diagnostic) row and column correlations, tabulated per detector, per
row/column band, per exposure and per filter, and split by the three
epochs 2026-09-20 (e0), 2026-10-23 (e1) and 2026-11-15 (e2) at fixed
filters and exposure time. This is the small-scale covariance that sets
per-pixel photometric error floors. The estimator family mirrors PR1084
(roman-commissioning-detector-pixel-noise-measurement, programs
1049/1062/1084), which is distinct in program, filters, epochs and
question: PR1084 has no three-epoch stability comparison at fixed
filter and exposure time, and no frame or pooled number from it is
reused here (dedup in RULES.md). Sibling program-1043 work measures
other observables on the same pointing (PSF spatial shapes, saturated
catalogue flux, persistence, cosmics, hot pixels; RULES.md).

## Audit outcome and estimator choice (frozen in RULES.md)

On-disk L2 cal products retain data, dq, dq2, err and var_poisson at
4088x4088 per detector-exposure, plus amp33/border-reference arrays with
no documented amplifier mapping to the cal grid (schema audit in
00_audit.py, no pixel values read; same conclusion as PR1084). Single-
exposure estimators are therefore primary: block-median detrending and
1-pixel differencing cancel large-scale sky structure without any
cross-exposure alignment. Cross-exposure same-sky differences are not
used: the three epochs have different pointings/rolls. Row and column
bands are reported as spatial bands only; no per-amplifier statement is
made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: program 1043 only; per epoch date (2026-09-20, 2026-10-23,
  2026-11-15) and filter (F062/F158/F213) the first CT1-listed exposure
  by start, all 18 detectors each (162 detector-exposures on 9
  exposures, 66.41188 s each). Selection uses start order only. The CT1
  list has no engineering-quality column and no quality screen is
  applied (stated limitation). The other five 1043 imaging filters and
  the other fourteen dates are not measured here.
- Masking: finite, dq=dq2=0, catalogue discs+bboxes, 2 arcsec persistence
  discs around m<19 sources in the preceding same-detector catalogue, two
  5-sigma robust clipping passes. Trails are not explicitly masked.
- Units: per-frame conversion_megajanskys to nJy/arcsec^2 (as PR1084).
  err converted by the same factor, var_poisson by its square.
- Estimators: on the 3968x3968 trimmed grid, 128-px block medians are
  subtracted; sigma_hp is the robust sigma of the residuals; lag-1/2
  Pearson correlations and robust pair-difference sigmas use same-block
  even-start neighbouring pairs; 8 row bands and 8 column bands repeat
  the lag-1 estimators. Pipeline comparison: median err, median
  var_poisson and the paired median (err^2 - var_poisson) over usable
  pixels.
- Controls in the same pass: shuffled-pixel null (correlation must
  vanish), synthetic white Gaussian field at the measured sigma_hp
  through the identical estimator, detector-label permutation null for
  per-detector spread (999 shuffles within epoch, summary stage),
  three-epoch split (pooled, per-detector paired, and per-epoch spread),
  and a planted white+correlated field test (03_planted.py) run before
  the measurement worker. Planted test passes both frozen criteria.

## Results

Per-epoch medians (full tables in tables.txt):

- e0 epoch: exptime 66.41 s, nframes 54 on 3 exposures, median level 3.06e+03, sigma_hp 1.14e+03, sigma_global 1.15e+03, rho_row 0.04284, rho_col 0.02513, err_med 1.1e+03 (nJy/arcsec^2 unless stated)
- e1 epoch: exptime 66.41 s, nframes 35 on 3 exposures, median level 2.81e+03, sigma_hp 1.08e+03, sigma_global 1.11e+03, rho_row 0.03946, rho_col 0.02204, err_med 1.05e+03 (nJy/arcsec^2 unless stated)
- e2 epoch: exptime 66.41 s, nframes 37 on 3 exposures, median level 3.45e+03, sigma_hp 1.09e+03, sigma_global 1.09e+03, rho_row 0.03932, rho_col 0.0235, err_med 1.05e+03 (nJy/arcsec^2 unless stated)

Pooled over good frames, the median lag-1 correlation is
0.04023 (rows) and
0.0238 (columns), against a
shuffled-pixel median of 0.0001187 and a synthetic-white median of
-0.000103; the synthetic-white pair-difference ratio recovers the input
sigma (see controls in tables.txt).

Epoch stability (the 1043 question, fixed filters and 66.41188 s): pooled
median sigma_hp ratios e1/e0, e2/e1 and e2/e0 are
0.9536,
1.007 and
0.9601. Per-detector
within-exposure-normalised sigma_hp paired differences across the 18
detectors have medians e1-e0 -0.001165 (9 of 18 positive), e2-e1
0.002481 (12 of 18 positive) and e2-e0 -0.001454 (9 of
18 positive); detectors flagged epoch-unstable under the frozen rule
(any paired absolute difference over 0.10): none. The per-epoch
detector spreads are tested against their within-epoch permutation
nulls in tables.txt (per-detector-by-epoch section). No epoch claim is
made beyond these frozen readouts: the three sampled epoch dates have
different pointings/rolls, so pooled absolute medians also carry
pointing-to-pointing level differences, which the within-exposure
normalisation and the level column are there to expose.

Detectors flagged anomalous overall under the frozen rule
(within-exposure normalised median deviating over 10 percent and spread
above the permutation-null 99th percentile): wfi01. Frame-level
robust-z>5 anomalies within epoch-by-filter groups are listed as
observed values in tables.txt.

The pipeline comparison (median err / measured global sigma =
0.9682) is consistent with a common unit (ratio near unity). Implied excess sigmas from
err^2 - var_poisson are tabulated per frame regardless; they are a
pipeline-model comparison, not a direct electronic read-noise
measurement from pixels, and are reported only under the units verdict
above.

Scaling is reported descriptively over the 9 exposure medians: the
correlation of sigma_hp with sqrt(level/exptime) is r = 0.9984
(exposure time is constant here, so this is a level correlation and no
exposure-time scaling is measurable in this sample). Photon noise from
a higher sky level in a fixed exposure raises the blank-pixel sigma in
surface-brightness units with the same estimator, so this correlation
alone does not separate photon noise from read noise; no decomposition
is claimed from scaling alone.

## Limitations and not checked

- The total blank-pixel sigma contains sky photon noise (and dark) as
  well as any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry. With three
  filters at one exposure time, three-epoch stability of the estimator
  is measured, but a photon/read decomposition is not.
- Only F062/F158/F213 on three dates are measured. The other five
  program-1043 imaging filters and its other dates are not covered; no
  statement is made about their noise.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured:
  their mapping to the cal grid is not documented in the products used.
- Cross-exposure difference imaging of the same sky at the same detector
  pixels was not used (different pointings/rolls per epoch; see audit
  section).
- No engineering-quality screen is applied: the CT1 program-1043 list
  used for the manifest has no quality column. Frames are excluded only
  by the frozen BADQ/ERROR flags.
- Satellite trails are mitigated only by clipping and coverage cuts.
  The persistence mask covers bright preceding sources only.
- err and var_poisson are float16; quantization at the median level is
  small compared with the frame-to-frame spread but is not modelled.
- L3 coadd pixels were not re-measured; implications for coadd noise
  floors are limited to the L2 per-exposure covariance measured here.
- No candidate source, and no astrophysical population, is claimed.

## Reproduction

`sh code/muse_1043readnoise/run_all.sh` rebuilds the audit, manifest,
planted test, gated measurement, summaries, figures and this entry from
the public bucket; raw frames are read by range request and not retained.
The staged tables bundle contains the sample, per-frame selected columns,
and all summary tables; the full frames/bands tables are rebuilt by
02_measure.py.
