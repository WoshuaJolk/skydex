---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1061-detector-pixel-noise-measurement
name: "Roman commissioning: WFI detector pixel noise and lag-1 correlation in program 1061"
short_description: "Block-detrended pixel sigma, lag-1 row/col correlation and pair-difference sigma per detector and filter"
claim: "Pixel-scale noise covariance is measured in masked blank regions of Roman L2 cal exposures (program 1061 only; frozen sample of 96 detector-exposures in 6 exposures, 96 pass frozen quality flags, 0 BADQ, 0 errors; rules frozen 2026-12-14 in RULES.md before measurement). Median 128-pixel block-detrended robust pixel sigma sigma_hp is 434 nJy/arcsec^2 over good frames, against a median whole-detector robust sigma of 437; median lag-1 Pearson correlation of block-detrended residuals is 0.04836 along rows and 0.043 along columns, while the shuffled-pixel null median is 4.459e-05 and the synthetic white null median is -6.192e-05. Per-detector within-exposure-normalised sigma_hp medians, row/column-band medians, per-program/filter scaling with exposure time (group-median correlation of sigma_hp with sqrt(level/exptime) r=0.9652), and a pipeline err/var_poisson comparison (median err / measured global sigma = 0.9667; consistent with a common unit (ratio near unity)) are tabulated. Detectors flagged anomalous under the frozen permutation rule: none under the frozen rule. This is an instrumental measurement only: the total blank-pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), and no astrophysical population claim is made."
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
  - src: findings/assets/roman-1061-detector-pixel-noise-measurement/readnoise_fig1.png
    label: "A: per-detector sigma_hp normalised within exposure (median and MAD over frames; annotated points are flagged anomalous under the frozen rule). B: per-frame lag-1 rho along rows vs columns, coloured by program. C: median pipeline err vs measured global robust sigma (dashed grey is equality)."
  - src: findings/assets/roman-1061-detector-pixel-noise-measurement/readnoise_fig2.png
    label: "A-C: per-program/filter medians vs exposure time (one point per program/filter median): sigma_hp, pair-difference ratio sigma_diff1_row/sigma_hp, and lag-1 rho_row."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1061-detector-pixel-noise-measurement/readnoise_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma. B: lag-1 correlation along rows vs columns per frame. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1061 detector pixel-noise measurement
summary_rows:
- label: Sample measured
  value: "96 detector-exposures used of 96 in the frozen sample (6 exposures, program 1061)"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Median block-detrended pixel sigma
  value: "434 nJy/arcsec^2 (whole-detector robust sigma 437)"
  dim: median over good frames; 128-px block median subtracted per block
- label: Median lag-1 correlation
  value: "row 0.04836, col 0.043; shuffle median 4.459e-05, synthetic-white median -6.192e-05"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: Pipeline err check
  value: "median err / measured global sigma = 0.9667"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Anomalous detectors (frozen rule)
  value: "none under the frozen rule"
  dim: deviation over 10% (within-exposure-normalised) and observed spread above the 99th percentile of the detector-label permutation null
- label: Scaling with exposure time
  value: "group-median r(sigma_hp, sqrt(level/exptime)) = 0.9652 over 5 program/filter groups"
  dim: descriptive correlation only; no read+photon decomposition claimed from scaling alone
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1061; data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1061
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Block-detrended pixel sigma per program/filter vs exposure time; per-detector, band and null tables in tables.txt"
  plot:
    mode: points
    x_label: "exposure time (s)"
    y_label: "median sigma_hp (nJy/arcsec^2)"
    series:
    - label: "program 1061"
      color: "#257de0"
      points:
      - [224.535, 314.197, 11.4968]
      - [192.911, 448.852, 10.6027]
      - [151.799, 272.934, 6.85888]
      - [192.911, 443.743, 14.0802]
      - [192.911, 1328.99, 17.3314]
reproduce:
  command: "sh code/muse_1061readnoise/run_all.sh"
  files:
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers (no pixel values read)
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/01_manifest.py
      label: Frozen sample manifest from the exposure indexes
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), frozen masking incl persistence discs, block-detrended and pair-difference estimators, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/03_planted.py
      label: Planted white and correlated synthetic fields through the identical estimator
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/04_summary.py
      label: Per-detector, per-program/filter and band summaries, detector-permutation null, scaling correlations, anomalies and figures
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/RULES.md
      label: Dated frozen rules written before any noise value was computed, including the audit outcome and estimator justification
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/run_gated.sh
      label: Load-gated launcher for the single measurement worker (launch only below load 40, never at 48 or above)
    - path: findings/code/roman-1061-detector-pixel-noise-measurement/tables.txt
      label: Sample, per-frame selected columns, per-program/filter, tier, per-detector, band, control, scaling, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, program 1061, including the preceding-exposure catalogue used only for the persistence mask"
---

# Roman commissioning: WFI detector pixel noise and lag-1 correlation

## What is measured

The noise covariance at pixel scales in blank sky regions, per detector:
the 128-pixel block-detrended robust pixel sigma, neighbouring-pixel
(pair-difference) sigma, and lag-1 (and lag-2, diagnostic) row and column
correlations, tabulated per detector, per row/column band, and per
program/filter/exposure-time group. This is the small-scale covariance
that sets per-pixel photometric error floors. It is distinct from
muse_skybg (PR 921, scalar sky levels and one global pixel scatter per
detector-exposure) and from muse_diffusebg (large-scale fluctuation
power vs block width, where detrending removes large scales rather than
measuring them). No novelty duplicate was found (novelty gate in RULES.md:
Skydex index and code/muse_* searched 2026-12-14; PR1084 deep fields and wave-27 bulge/kep/m13 read-noise agents are disjoint programs, not duplicates).

## Audit outcome and estimator choice (frozen in RULES.md)

On-disk L2 cal products retain data, dq, dq2, err and var_poisson at
4088x4088 per detector-exposure, plus amp33/border-reference arrays with
no documented amplifier mapping to the cal grid (schema audit in
00_audit.py, no pixel values read). Single-exposure estimators are
therefore primary: block-median detrending and 1-pixel differencing
cancel large-scale sky structure without any cross-exposure alignment.
Cross-exposure same-sky differences are not used: the frozen earliest/
latest sample has different pointings, and within-visit triplets are
dithered, so detector-pixel differences across exposures would mix
displaced sky structure. Row and column bands are reported as spatial
bands only; no per-amplifier statement is made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: program 1061 only; per imaging filter (F062, F106, F146, F158,
  F213; GRISM excluded as non-imaging), first OK exposure on the earliest
  date and, only if the latest date differs, on the latest date; earliest
  tier all 18 detectors, latest tier a frozen 6-detector subset
  (96 detector-exposures in 6 exposures; the even-start
  stride-2 pair sampling, float32 medians and err subsampling of the
  PR1084 Amendment 1 are included in the frozen rules from the start).
- Masking: finite, dq=dq2=0, catalogue discs+bboxes, 2 arcsec persistence
  discs around m<19 sources in the preceding same-detector catalogue, two
  5-sigma robust clipping passes. Trails are not explicitly masked.
- Units: per-frame conversion_megajanskys to nJy/arcsec^2 (skybg
  Amendment 3). err converted by the same factor, var_poisson by its square.
- Estimators: on the 3968x3968 trimmed grid, 128-px block medians are
  subtracted; sigma_hp is the robust sigma of the residuals; lag-1/2
  Pearson correlations and robust pair-difference sigmas use same-block
  neighbouring pairs; 8 row bands and 8 column bands repeat the lag-1
  estimators. Pipeline comparison: median err, median var_poisson and the
  paired median (err^2 - var_poisson) over usable pixels.
- Controls in the same pass: shuffled-pixel null (correlation must vanish),
  synthetic white Gaussian field at the measured sigma_hp through the
  identical estimator, detector-label permutation null for per-detector
  spread (999 shuffles, summary stage), earliest/latest tier split, and a
  planted white+correlated field test (03_planted.py) run before the
  measurement worker.

## Results

Per-program/filter medians (full tables in tables.txt):

- 1061 F062: exptime 224.5 s, median level 2.43e+03, sigma_hp 314, rho_row 0.04976 (nJy/arcsec^2 unless stated)
- 1061 F106: exptime 192.9 s, median level 3.47e+03, sigma_hp 449, rho_row 0.04748 (nJy/arcsec^2 unless stated)
- 1061 F146: exptime 151.8 s, median level 3.8e+03, sigma_hp 273, rho_row 0.05668 (nJy/arcsec^2 unless stated)
- 1061 F158: exptime 192.9 s, median level 3.58e+03, sigma_hp 444, rho_row 0.0483 (nJy/arcsec^2 unless stated)
- 1061 F213: exptime 192.9 s, median level 2.64e+04, sigma_hp 1.33e+03, rho_row 0.03948 (nJy/arcsec^2 unless stated)

Pooled over good frames, the median lag-1 correlation is
0.04836 (rows) and
0.043 (columns), against a
shuffled-pixel median of 4.459e-05 and a synthetic-white median of
-6.192e-05; the synthetic-white pair-difference ratio recovers the input
sigma (see controls in tables.txt). The planted test passes both frozen
criteria (white: rho near zero and ratio near 1; smoothed: rho > 0.25,
ratio < 0.9, shuffled rho near zero; planted section in tables.txt).

Detectors flagged anomalous under the frozen rule (within-exposure
normalised median deviating >10% and spread above the permutation-null
99th percentile): none under the frozen rule. Frame-level robust-z>5 anomalies within
program/filter groups are listed as observed values in tables.txt.

The pipeline comparison (median err / measured global sigma =
0.9667) is consistent with a common unit (ratio near unity). Implied excess sigmas from
err^2 - var_poisson are tabulated per frame regardless; they are a
pipeline-model comparison, not a direct electronic read-noise measurement
from pixels, and are reported only under the units verdict above.

The tier split is tabulated in tables.txt (only F062 has distinct earliest and latest dates in program 1061; the other four imaging filters are single-date, so no tier contrast exists for them and none is invented).

Scaling is reported descriptively: the group-median correlation of
sigma_hp with sqrt(level/exptime) is r = 0.9652 over the
program/filter groups. Photon noise from a higher sky level in a shorter
exposure raises the blank-pixel sigma in surface-brightness units with
the same estimator, so this correlation alone does not separate photon
noise from read noise; no decomposition is claimed from scaling alone.

## Limitations and not checked

- The total blank-pixel sigma contains sky photon noise (and dark) as
  well as any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured:
  their mapping to the cal grid is not documented in the products used.
- Cross-exposure difference imaging of the same sky at the same detector
  pixels was not used (different pointings/dithers; see audit section).
  A resampled within-visit triplet difference is a possible future
  estimator and was not checked here.
- Satellite trails are mitigated only by clipping and coverage cuts.
  The persistence mask covers bright preceding sources only. Its
  preceding-exposure catalogue fetch succeeded for
  78 of 96 good frames;
  the remaining frames are persist_unknown under the frozen rule (no
  persistence discs applied, frame retained; the F213 frames follow a
  GRISM exposure whose L4 catalogue key returns no file).
- err and var_poisson are float16; quantization at the median level is
  small compared with the frame-to-frame spread but is not modelled.
- L3 coadd pixels were not re-measured; implications for coadd noise
  floors are limited to the L2 per-exposure covariance measured here.
- No candidate source, and no astrophysical population, is claimed.

## Reproduction

`sh code/muse_1061readnoise/run_all.sh` rebuilds the manifest, planted test,
gated measurement, summaries, figures and this entry from the public
bucket; raw frames are read by range request and not retained. The
staged tables bundle contains the sample, per-frame selected columns,
and all summary tables; the full frames/bands tables are rebuilt by
02_measure.py.
