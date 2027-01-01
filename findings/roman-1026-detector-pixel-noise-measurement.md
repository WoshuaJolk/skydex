---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1026-detector-pixel-noise-measurement
name: "Roman commissioning: WFI detector pixel noise in the sole program 1026 exposure"
short_description: "Block-detrended pixel sigma and lag-1 correlation per detector in the single 1026 F146 exposure"
claim: "Pixel-scale noise covariance is measured in masked blank regions of the single program 1026 exposure (r0102601001001001001_0001, F146, 101.199 s, 2026-10-23; frozen sample of 18 detector-exposures in 1 exposure, 18 pass frozen quality flags, 0 BADQ, 0 errors; rules frozen 2026-12-14 in RULES.md before measurement). Median 128-pixel block-detrended robust pixel sigma sigma_hp is 336 nJy/arcsec^2 over the detector-exposures, against a median whole-detector robust sigma of 339; median lag-1 Pearson correlation of block-detrended residuals is 0.04714 along rows and 0.03846 along columns, while the shuffled-pixel null median is -5.863e-05 and the synthetic white null median is -0.0001855. Per-detector within-exposure-normalised sigma_hp values, row/column-band medians, and a pipeline err/var_poisson comparison (median err / measured global sigma = 0.981; consistent with a common unit (ratio near unity)) are tabulated. Detectors listed as descriptive outliers under the frozen rule (normalised sigma deviating over 10% and robust z over 3.5 across the 18 detectors): none under the frozen descriptive rule. Program 1026 has exactly one exposure in this release, so filter/exposure-time scaling, tier or epoch stability and a preceding-exposure persistence mask are not measurable and are stated as scope limits, not filled in. This is an instrumental measurement of that single exposure only: the total blank-pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), and no astrophysical population claim is made."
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
  - src: findings/assets/roman-1026-detector-pixel-noise-measurement/readnoise_fig1.png
    label: "A: per-detector sigma_hp normalised within the exposure (annotated points are descriptive outliers under the frozen rule). B: per-detector lag-1 rho along rows vs columns. C: median pipeline err vs measured global robust sigma (dashed grey is equality)."
  - src: findings/assets/roman-1026-detector-pixel-noise-measurement/readnoise_fig2.png
    label: "A: per-detector sigma_hp and global sigma. B: row/column-band sigma_hp ratio to the frame value. C: lag-1 rho_row by spatial band."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1026-detector-pixel-noise-measurement/readnoise_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma for the sole 1026 exposure. B: lag-1 correlation along rows vs columns per detector. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1026 single-exposure detector noise measurement
summary_rows:
- label: Sample measured
  value: "18 detector-exposures used of 18 in the frozen sample (1 exposure, r0102601001001001001_0001, program 1026 F146)"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Median block-detrended pixel sigma
  value: "336 nJy/arcsec^2 (whole-detector robust sigma 339)"
  dim: median over detector-exposures; 128-px block median subtracted per block
- label: Median lag-1 correlation
  value: "row 0.04714, col 0.03846; shuffle median -5.863e-05, synthetic-white median -0.0001855"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: Pipeline err check
  value: "median err / measured global sigma = 0.981"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Descriptive outlier detectors (frozen rule)
  value: "none under the frozen descriptive rule"
  dim: normalised sigma deviation over 10% and absolute robust z over 3.5 across the 18 detectors; descriptive only
- label: Scope limits from the single exposure
  value: "1 filter (F146), 1 exposure time (101.199 s), 1 date (2026-10-23); no scaling, tier or persistence-predecessor test"
  dim: program 1026 has exactly one exposure in this release; see Limitations
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1026; data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1026
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-detector block-detrended pixel sigma for the sole 1026 F146 exposure; band and null tables in tables.txt"
  plot:
    mode: points
    x_label: "detector number (wfiNN)"
    y_label: "sigma_hp (nJy/arcsec^2)"
    series:
    - label: "program 1026 F146 single exposure, per detector"
      color: "#257de0"
      points:
      - [1, 360.174, 1.07325]
      - [2, 334.292, 0.996128]
      - [3, 347.067, 1.0342]
      - [4, 347.597, 1.03578]
      - [5, 333.084, 0.992529]
      - [6, 342.042, 1.01922]
      - [7, 331.555, 0.987975]
      - [8, 329.404, 0.981564]
      - [9, 329.25, 0.981105]
      - [10, 342.04, 1.01922]
      - [11, 336.89, 1.00387]
      - [12, 338.927, 1.00994]
      - [13, 349.447, 1.04129]
      - [14, 333.351, 0.993326]
      - [15, 345.02, 1.0281]
      - [16, 331.904, 0.989014]
      - [17, 321.774, 0.958829]
      - [18, 330.948, 0.986166]
reproduce:
  command: "sh code/muse_1026readnoise/run_all.sh"
  files:
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers (no pixel values read)
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/01_manifest.py
      label: Frozen sample manifest from the exposure index
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), frozen masking, block-detrended and pair-difference estimators, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/03_planted.py
      label: Planted white and correlated synthetic fields through the identical estimator
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/04_summary.py
      label: Per-detector, band and control summaries, descriptive outlier flags, anomalies and figures
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/RULES.md
      label: Dated frozen rules written before any noise value was computed, including the single-exposure audit, feasibility scope and estimator justification
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/run_gated.sh
      label: Load-gated launcher for the single measurement worker (launch only below load 40, never at 48 or above)
    - path: findings/code/roman-1026-detector-pixel-noise-measurement/tables.txt
      label: Sample, per-frame selected columns, per-program/filter, tier, per-detector, band, control, scaling, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, program 1026 sole exposure r0102601001001001001_0001"
---

# Roman commissioning: WFI detector pixel noise in the sole program 1026 exposure

## What is measured

The noise covariance at pixel scales in blank sky regions, per detector,
in the one program 1026 exposure in this release
(r0102601001001001001_0001, F146, 101.199 s, 2026-10-23): the 128-pixel
block-detrended robust pixel sigma, neighbouring-pixel
(pair-difference) sigma, and lag-1 (and lag-2, diagnostic) row and column
correlations, tabulated per detector and per row/column band, with a
pipeline err/var_poisson comparison. This is the small-scale covariance
that sets per-pixel photometric error floors. It is distinct from
muse_skybg (PR 921, scalar sky levels and one global pixel scatter per
detector-exposure) and from muse_diffusebg (large-scale fluctuation
power vs block width, where detrending removes large scales rather than
measuring them). No novelty duplicate was found (novelty gate in RULES.md:
PR1084 deep fields 1049/1062/1084 and the wave-27/28 per-program
read-noise agents on 1007/1043/1054/1055/1061/1087/1018 and ecliptic
fields are disjoint programs; other 1026 agents measure PSF widths,
variability, bright flux, cosmics, hot pixels or flat patterns, not this).

## Audit outcome and estimator choice (frozen in RULES.md)

Program 1026 contains exactly one L2 exposure (18 detector cal files,
18 per-detector L4 catalogues, 180 L3 sky cells made from that same
exposure). On-disk L2 cal products retain data, dq, dq2, err and
var_poisson at 4088x4088 per detector-exposure, plus amp33/border-reference
arrays with no documented amplifier mapping to the cal grid (schema audit
in 00_audit.py, no pixel values read). Single-exposure estimators are
therefore primary and sufficient for the per-detector census:
block-median detrending and 1-pixel differencing cancel large-scale sky
structure without any cross-exposure alignment. Cross-exposure
differences are not used (there is no second exposure to difference
against). Row and column bands are spatial bands only; no per-amplifier
statement is made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: program 1026 only; the frozen PR1084 algorithm (first OK
  imaging exposure per filter/date tier) selects the sole F146 exposure
  r0102601001001001001_0001, all 18 detectors (18 detector-exposures). One date, so
  no latest tier, no duplicate exposure.
- Masking: finite, dq=dq2=0, catalogue discs+bboxes, two 5-sigma robust
  clipping passes. The preceding-exposure persistence discs of PR1084 are
  persist_unknown for every frame here (no preceding 1026 exposure
  exists; added-pixel count 0). Trails are not explicitly masked.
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
  through the identical estimator, per-detector band tables, and a
  planted white+correlated field test (03_planted.py) run before the
  measurement worker. The PR1084 detector-label permutation null is not
  applicable with one frame per detector (permuting labels cannot change
  the spread of the 18 values) and is replaced by the frozen descriptive
  outlier rule below; no permutation p-value is quoted.

## Results

Per-program/filter medians (full tables in tables.txt):

- 1026 F146: exptime 101.2 s, median level 3.42e+03, sigma_hp 336, rho_row 0.04714 (nJy/arcsec^2 unless stated)

Pooled over the 18 good detector-exposures, the median lag-1
correlation is 0.04714 (rows) and
0.03846 (columns), against a shuffled-pixel median of
-5.863e-05 and a synthetic-white median of -0.0001855; the
synthetic-white pair-difference ratio recovers the input sigma (see
controls in tables.txt). The planted test passes both frozen criteria
(white: rho near zero and ratio near 1; smoothed: rho > 0.25, ratio < 0.9,
shuffled rho near zero; planted section in tables.txt).

Detectors listed as descriptive outliers under the frozen rule
(within-exposure normalised sigma_hp deviating >10% and absolute robust
z >3.5 across the 18 detectors): none under the frozen descriptive rule. Frame-level robust-z>5
anomalies across the detectors of the single exposure are listed as
observed values in tables.txt. Descriptive flags only; no hardware cause
is attributed.

The pipeline comparison (median err / measured global sigma =
0.981) is consistent with a common unit (ratio near unity). Implied excess sigmas from
err^2 - var_poisson are tabulated per frame regardless; they are a
pipeline-model comparison, not a direct electronic read-noise measurement
from pixels, and are reported only under the units verdict above.

## Limitations and not checked

- Scope is the single 1026 exposure only. Program 1026 has one exposure,
  one filter (F146) and one exposure time (101.199 s) in this
  release, so filter/exposure-time scaling, earliest/latest tier
  contrast, epoch stability and any cross-exposure difference estimator
  are not measurable here and are not claimed; the scaling table records
  ngroups=1 (not applicable, value nan) rather than a fabricated trend.
- The total blank-pixel sigma contains sky photon noise (and dark) as
  well as any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured:
  their mapping to the cal grid is not documented in the products used.
- No preceding 1026 exposure exists, so the PR1084 persistence-mask
  discs could not be applied (persist_unknown for all frames). Residual
  persistence from an unlisted earlier exposure on the same detector
  cannot be excluded by this test; such signal would sit in the clipped
  bright tail and in catalogue-masked regions in the first instance.
- The detector-label permutation null is degenerate with one frame per
  detector; per-detector flags are descriptive (frozen rule in RULES.md),
  and no permutation significance is quoted.
- Satellite trails are mitigated only by clipping and coverage cuts.
- err and var_poisson are float16; quantization at the median level is
  small compared with the detector-to-detector spread but is not modelled.
- L3 coadd pixels were not re-measured; implications for coadd noise
  floors are limited to the L2 single-exposure covariance measured here.
- No candidate source, and no astrophysical population, is claimed.

## Reproduction

`sh code/muse_1026readnoise/run_all.sh` rebuilds the manifest, planted test,
gated measurement, summaries, figures and this entry from the public
bucket; raw frames are read by range request and not retained. The
staged tables bundle contains the sample, per-frame selected columns,
and all summary tables; the full frames/bands tables are rebuilt by
02_measure.py.
