---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-kepler-tile-1087-detector-pixel-noise-measurement
name: "Roman commissioning: WFI detector pixel noise and lag-1 correlation in the Kepler tile (program 1087, F146)"
short_description: "Kepler 1087 F146 pixel sigma, lag-1 correlation and Oct-Nov stability per detector"
claim: "Pixel-scale noise covariance is measured in masked blank regions of Roman L2 cal exposures in the Kepler tile (program 1087, F146 only, all 28.46223 s; frozen sample of 180 detector-exposures on 10 exposures, 5 per epoch in October and November 2026, 135 pass frozen quality flags, 45 BADQ, 0 errors; rules frozen 2026-12-14 in RULES.md before measurement). Median 128-pixel block-detrended robust pixel sigma sigma_hp is 1.33e+03 nJy/arcsec^2 over good frames, against a median whole-detector robust sigma of 1.33e+03; median lag-1 Pearson correlation of block-detrended residuals is 0.04347 along rows and 0.01665 along columns, while the shuffled-pixel null median is -8.326e-05 and the synthetic white null median is 0.0001113. Epoch stability at fixed filter and exposure time: the November/October ratio of median sigma_hp is 1.029; per-detector within-exposure-normalised sigma_hp November-minus-October differences have median -0.009054 with 2 of 18 detectors positive, and detectors flagged epoch-unstable under the frozen 10 percent rule are none. A pipeline err/var_poisson comparison (median err / measured global sigma = 0.9866; consistent with a common unit (ratio near unity)) and the group-median correlation of sigma_hp with sqrt(level/exptime) over the 9 exposure medians with good frames, of 10 sampled (r=0.9291; single exposure time, so no exposure-time scaling is measurable here) are tabulated. Detectors flagged anomalous overall under the frozen permutation rule: wfi01, wfi04, wfi13. The planted white-plus-correlated test through the identical estimator passes both frozen criteria. This is an instrumental measurement only: the total blank-pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), and no astrophysical population claim is made. Estimators mirror PR1084 (programs 1049/1062/1084, many filters and exposure times); this entry uses program 1087 only and no PR1084 frame or pooled number."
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
  - src: findings/assets/roman-kepler-tile-1087-detector-pixel-noise-measurement/kepreadnoise_fig1.png
    label: "A: per-detector sigma_hp normalised within exposure by epoch (median and MAD over frames; annotated detectors are epoch-unstable under the frozen 10 percent rule). B: per-frame lag-1 rho along rows vs columns, coloured by epoch (oct blue, nov red). C: median pipeline err vs measured global robust sigma by epoch (dashed grey is equality)."
  - src: findings/assets/roman-kepler-tile-1087-detector-pixel-noise-measurement/kepreadnoise_fig2.png
    label: "A-C: per-exposure medians vs median level (one point per exposure): sigma_hp, pair-difference ratio sigma_diff1_row/sigma_hp, and lag-1 rho_row, coloured by epoch."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-kepler-tile-1087-detector-pixel-noise-measurement/kepreadnoise_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma by epoch. B: lag-1 correlation along rows vs columns per frame. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1087 Kepler tile detector pixel-noise measurement
summary_rows:
- label: Sample measured
  value: "135 detector-exposures used of 180 in the frozen sample (10 exposures, program 1087 F146, Oct and Nov epochs)"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Median block-detrended pixel sigma
  value: "1.33e+03 nJy/arcsec^2 (whole-detector robust sigma 1.33e+03)"
  dim: median over good frames; 128-px block median subtracted per block
- label: Median lag-1 correlation
  value: "row 0.04347, col 0.01665; shuffle median -8.326e-05, synthetic-white median 0.0001113"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: Epoch stability Oct vs Nov
  value: "Nov/Oct median sigma_hp ratio 1.029; paired normalised Nov-Oct median -0.009054 (2/18 positive); epoch-unstable: none"
  dim: fixed F146 and 28.46223 s in both epochs; normalised per exposure, paired by detector
- label: Pipeline err check
  value: "median err / measured global sigma = 0.9866"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Anomalous detectors (frozen rule)
  value: "wfi01, wfi04, wfi13"
  dim: deviation over 10 percent (within-exposure-normalised) and observed spread above the 99th percentile of the detector-label permutation null
- label: Scaling with level
  value: "exposure-median r(sigma_hp, sqrt(level/exptime)) = 0.9291 over 9 exposures with good frames, of 10 sampled, at one exposure time"
  dim: descriptive correlation only; no read+photon decomposition claimed from scaling alone
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087 (Kepler tile, F146); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (Kepler tile)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Block-detrended pixel sigma per exposure vs median level by epoch; per-detector, band and null tables in tables.txt"
  plot:
    mode: points
    x_label: "median level (nJy/arcsec^2)"
    y_label: "median sigma_hp (nJy/arcsec^2)"
    series:
    - label: "oct epoch"
      color: "#257de0"
      points:
      - [3318.88, 1316.18, 84.3292]
      - [3320.12, 1316.59, 82.6772]
      - [3382.74, 1324.43, 90.5988]
      - [3376.52, 1313.65, 89.607]
      - [3203.98, 1309.38, 72.548]
    - label: "nov epoch"
      color: "#d1495b"
      points:
      - [3860.08, 1352.13, 117.707]
      - [3476.81, 1331.18, 99.1662]
      - [3702.71, 1363.57, 98.0528]
      - [3726.6, 1365.21, 77.1835]
reproduce:
  command: "sh code/muse_kepreadnoise/run_all.sh"
  files:
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers (no pixel values read)
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/01_manifest.py
      label: Frozen sample manifest from the CT1 program-1087 exposure list (evenly spaced exposures per epoch)
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), frozen masking incl persistence discs, block-detrended and pair-difference estimators, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/03_planted.py
      label: Planted white and correlated synthetic fields through the identical estimator
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/04_summary.py
      label: Per-detector, per-epoch, per-exposure and band summaries, detector-permutation null, epoch stability, scaling correlations, anomalies and figures
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/RULES.md
      label: Dated frozen rules written before any 1087 noise value was computed, including the audit outcome, dedup vs PR1084 and estimator justification
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/run_gated.sh
      label: Load-gated launcher for the single measurement worker (launch only below load 40, never at 48 or above)
    - path: findings/code/roman-kepler-tile-1087-detector-pixel-noise-measurement/tables.txt
      label: Sample, per-frame selected columns, per-epoch, per-exposure, per-detector, band, control, scaling, epoch-ratio, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, program 1087 F146, including the preceding-exposure catalogue used only for the persistence mask; exposure list from the project CT1 visit index for program 1087"
---

# Roman commissioning: WFI detector pixel noise and lag-1 correlation in the Kepler tile (1087)

## What is measured

The noise covariance at pixel scales in blank sky regions, per detector,
in program 1087 (Kepler mega tile, F146 only, 28.46223 s): the 128-pixel
block-detrended robust pixel sigma, neighbouring-pixel (pair-difference)
sigma, and lag-1 (and lag-2, diagnostic) row and column correlations,
tabulated per detector, per row/column band, per exposure, and split by
the October (2026-10-09/10) and November (2026-11-03) epochs at fixed
filter and exposure time. This is the small-scale covariance that sets
per-pixel photometric error floors. The estimator family mirrors PR1084
(roman-commissioning-detector-pixel-noise-measurement, programs
1049/1062/1084, 13 program/filter groups at 60-601 s), which is distinct
in program, filter set, exposure time and question: PR1084 has no
October/November pair at fixed filter and exposure time, and no frame or
pooled number from it is reused here (dedup in RULES.md). No novelty
duplicate was found for a 1087 pixel-noise census (Skydex index and
code/muse_kep* neighbours checked 2026-12-14; RULES.md).

## Audit outcome and estimator choice (frozen in RULES.md)

On-disk L2 cal products retain data, dq, dq2, err and var_poisson at
4088x4088 per detector-exposure, plus amp33/border-reference arrays with
no documented amplifier mapping to the cal grid (schema audit in
00_audit.py, no pixel values read; same conclusion as PR1084). Single-
exposure estimators are therefore primary: block-median detrending and
1-pixel differencing cancel large-scale sky structure without any
cross-exposure alignment. Cross-exposure same-sky differences are not
used: the sampled exposures are different mosaic pointings (and the
October and November exposures are different epochs of the tile). Row
and column bands are reported as spatial bands only; no per-amplifier
statement is made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: program 1087 only; from the CT1 program-1087 exposure list
  (988 F146 exposures at 28.46223 s), per epoch (oct: 354 exposures,
  nov: 634) the 5 exposures at evenly spaced sorted-order indices, all
  18 detectors each (180 detector-exposures). Selection uses start
  order only. The CT1 list has no engineering-quality column and no
  quality screen is applied (stated limitation).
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
  October/November epoch split (pooled, per-detector paired, and
  per-epoch spread), and a planted white+correlated field test
  (03_planted.py) run before the measurement worker. Planted test
  passes both frozen criteria.

## Results

Per-epoch medians (full tables in tables.txt):

- nov epoch: exptime 28.46 s, nframes 46 on 4 exposures, median level 3.71e+03, sigma_hp 1.35e+03, sigma_global 1.35e+03, rho_row 0.0425, rho_col 0.01639, err_med 1.33e+03 (nJy/arcsec^2 unless stated)
- oct epoch: exptime 28.46 s, nframes 89 on 5 exposures, median level 3.33e+03, sigma_hp 1.31e+03, sigma_global 1.32e+03, rho_row 0.04378, rho_col 0.01702, err_med 1.31e+03 (nJy/arcsec^2 unless stated)

Pooled over good frames, the median lag-1 correlation is
0.04347 (rows) and
0.01665 (columns), against a
shuffled-pixel median of -8.326e-05 and a synthetic-white median of
0.0001113; the synthetic-white pair-difference ratio recovers the input
sigma (see controls in tables.txt).

Epoch stability (the 1087 question, fixed F146 and 28.46223 s): the
November/October ratio of median sigma_hp is 1.029 (median
level ratio in tables.txt epoch ratios). Per-detector
within-exposure-normalised sigma_hp, paired November minus October
across the 18 detectors, has median -0.009054 with 2 of
18 positive; detectors flagged epoch-unstable under the frozen
absolute-difference-over-0.10 rule: none. The per-epoch
detector spreads are tested against their within-epoch permutation
nulls in tables.txt (per-detector-by-epoch section). No epoch claim is
made beyond these frozen readouts: the five sampled exposures per epoch
are different mosaic pointings, so pooled absolute medians also carry
pointing-to-pointing level differences, which the within-exposure
normalisation and the level column are there to expose.

Detectors flagged anomalous overall under the frozen rule
(within-exposure normalised median deviating over 10 percent and spread
above the permutation-null 99th percentile): wfi01, wfi04, wfi13. Frame-level
robust-z>5 anomalies within epoch groups are listed as observed values
in tables.txt.

The pipeline comparison (median err / measured global sigma =
0.9866) is consistent with a common unit (ratio near unity). Implied excess sigmas from
err^2 - var_poisson are tabulated per frame regardless; they are a
pipeline-model comparison, not a direct electronic read-noise
measurement from pixels, and are reported only under the units verdict
above.

Scaling is reported descriptively over the 9 exposure medians with good frames, of 10 sampled: the
correlation of sigma_hp with sqrt(level/exptime) is r = 0.9291
(exposure time is constant here, so this is a level correlation and no
exposure-time scaling is measurable in this sample). Photon noise from
a higher sky level in a fixed exposure raises the blank-pixel sigma in
surface-brightness units with the same estimator, so this correlation
alone does not separate photon noise from read noise; no decomposition
is claimed from scaling alone.

## Limitations and not checked

- The total blank-pixel sigma contains sky photon noise (and dark) as
  well as any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry. With a
  single filter, single exposure time and two epochs, October-vs-November
  stability of the estimator is measured, but a photon/read decomposition
  is not.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured:
  their mapping to the cal grid is not documented in the products used.
- Cross-exposure difference imaging of the same sky at the same detector
  pixels was not used (different mosaic pointings/epochs; see audit
  section).
- Coverage: 45 of 180 frames are BADQ under the frozen coverage flag (frac_base<0.20, in some cases also fewer than 100 kept blocks), 44 of them in November: one sampled November exposure is BADQ on all 18 detectors and two more lose 12-13 detectors, so November medians rest on 46 good frames from 4 exposures against October 89 from 5. The BADQ pointings are those whose catalogue masks leave the least usable area (per-frame frac_base and ncat in tables.txt).
- No engineering-quality screen is applied: the CT1 program-1087 list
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

`sh code/muse_kepreadnoise/run_all.sh` rebuilds the audit, manifest,
planted test, gated measurement, summaries, figures and this entry from
the public bucket; raw frames are read by range request and not retained.
The staged tables bundle contains the sample, per-frame selected columns,
and all summary tables; the full frames/bands tables are rebuilt by
02_measure.py.
