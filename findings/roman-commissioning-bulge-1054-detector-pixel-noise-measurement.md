---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-bulge-1054-detector-pixel-noise-measurement
name: "Roman commissioning: WFI detector pixel noise and lag-1 correlation in the crowded bulge field 1054"
short_description: "Crowded-field block-detrended pixel sigma, lag-1 correlation and pair-difference sigma per detector and filter in 1054"
claim: "Effective pixel-scale scatter and lag-1 covariance are measured in source-masked regions of Roman L2 cal exposures in the crowded bulge field and are dominated by crowded stellar and PSF-wing structure rather than clean detector noise (program 1054 only; frozen sample of 174 detector-exposures in 13 exposures, 114 pass frozen quality flags, 60 BADQ, 0 errors; rules frozen 2026-12-14 in RULES.md before measurement). Median 128-pixel block-detrended robust pixel sigma sigma_hp (primary pixel-halo mask) is 1.53e+04 nJy/arcsec^2 over good frames, against a median core-only-mask sigma_hp of 1.96e+04 (median core/primary ratio 1.063); median lag-1 Pearson correlation of block-detrended residuals is 0.6336 along rows and 0.6313 along columns, while the shuffled-pixel null median is 5.81e-05 and the synthetic white null median is -0.0001072. Per-detector within-exposure-normalised sigma_hp medians with mask coverage, row/column-band medians, per-filter scaling (group-median correlation of sigma_hp with sqrt(level/exptime) r=0.8795 over 8 filters), and a pipeline err/var_poisson comparison (median err / measured global sigma = 0.1703; outside the frozen 0.8-1.25 band, so the frozen units check fails and no read-noise decomposition is claimed from it; in the bulge the denominator sigma_global also contains the crowding gradient and stellar structure, so the low ratio does not by itself prove a unit mismatch (the same check in blank deep fields gave 0.973 in PR1084)) are tabulated. Detectors flagged anomalous under the frozen permutation rule: wfi04, wfi16. This is the crowded-field adaptation of the deep-field measurement in PR1084 (programs 1049/1062/1084, not re-measured here); the total pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), per-detector differences are confounded by the bulge crowding gradient, and no astrophysical population claim is made."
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
  - src: findings/assets/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/readnoise_fig1.png
    label: "A: per-detector sigma_hp normalised within exposure (median and MAD over frames; annotated points are flagged anomalous under the frozen rule). B: per-frame lag-1 rho along rows vs columns, coloured by filter. C: median pipeline err vs measured global robust sigma (dashed grey is equality)."
  - src: findings/assets/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/readnoise_fig2.png
    label: "A-C: per-filter medians: sigma_hp, pair-difference ratio sigma_diff1_row/sigma_hp, and lag-1 rho_row (one point per filter; 1054 exposure times are near-constant)."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/readnoise_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma. B: lag-1 correlation along rows vs columns per frame. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1054 bulge detector pixel-noise measurement (crowded-field adaptation)
summary_rows:
- label: Sample measured
  value: "114 detector-exposures used of 174 in the frozen sample (13 exposures, program 1054)"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Median block-detrended pixel sigma
  value: "1.53e+04 nJy/arcsec^2 primary halo mask (1.96e+04 core-only mask)"
  dim: median over good frames; 128-px block median subtracted per block; crowded adaptation in RULES.md
- label: Median lag-1 correlation
  value: "row 0.6336, col 0.6313; shuffle median 5.81e-05, synthetic-white median -0.0001072"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: Pipeline err check
  value: "median err / measured global sigma = 0.1703"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Anomalous detectors (frozen rule)
  value: "wfi04, wfi16"
  dim: deviation over 10% (within-exposure-normalised) and observed spread above the 99th percentile of the detector-label permutation null; crowding-gradient confounding stated
- label: Scaling with exposure time
  value: "group-median r(sigma_hp, sqrt(level/exptime)) = 0.8795 over 8 filters"
  dim: descriptive correlation only; no read+photon decomposition claimed from scaling alone
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1054; data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1054
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Block-detrended pixel sigma per filter vs exposure time; per-detector, band and null tables in tables.txt"
  plot:
    mode: points
    x_label: "exposure time (s)"
    y_label: "median sigma_hp (nJy/arcsec^2)"
    series:
    - label: "filter F062"
      color: "#d1495b"
      points:
      - [60.0869, 2433.52, 282.526]
    - label: "filter F087"
      color: "#e08214"
      points:
      - [66.4119, 11214.9, 4517.23]
    - label: "filter F106"
      color: "#2ca25f"
      points:
      - [60.0869, 13934.8, 1816.43]
    - label: "filter F129"
      color: "#257de0"
      points:
      - [60.0869, 19837.1, 2379.37]
    - label: "filter F146"
      color: "#6a3d9a"
      points:
      - [66.4119, 41873.7, 2062.26]
    - label: "filter F158"
      color: "#1b9e77"
      points:
      - [60.0869, 29792.5, 169.989]
    - label: "filter F184"
      color: "#b2182b"
      points:
      - [60.0869, 34715.3, 1466.65]
    - label: "filter F213"
      color: "#386cb0"
      points:
      - [66.4119, 35717.5, 1670.95]
reproduce:
  command: "sh code/muse_bulgereadnoise/run_all.sh"
  files:
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers for program 1054 (no pixel values read)
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/01_manifest.py
      label: Frozen sample manifest from the 1054 exposure index
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), crowded pixel-halo and core masks plus persistence discs, residual-clipping block-detrended and pair-difference estimators in both mask tiers, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/03_planted.py
      label: Planted white, smoothed and crowded synthetic fields through the identical estimator
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/04_summary.py
      label: Per-detector, per-filter and band summaries, detector-permutation null, scaling correlations, anomalies and figures
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/RULES.md
      label: Dated frozen rules written before any noise value was computed, including the crowded-field mask adaptation and planted criteria
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/RULES_AMENDMENT_1_2026-12-14.md
      label: Dated mechanics amendment (block coverage 0.50 to 0.25) written after the first 5 frames sanity check and before any aggregate
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/run_gated.sh
      label: Load-gated launcher for the single measurement worker (wait at load 40 or above, never start at 48 or above)
    - path: findings/code/roman-commissioning-bulge-1054-detector-pixel-noise-measurement/tables.txt
      label: Sample, per-frame selected columns, per-filter, tier, per-detector, band, control, scaling, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, program 1054, including the preceding-exposure catalogue used only for the persistence mask"
---

# Roman commissioning: WFI detector pixel noise and lag-1 correlation in the crowded bulge field 1054

## What is measured

The noise covariance at pixel scales in source-masked regions of the
crowded bulge field, per detector: the 128-pixel block-detrended robust
pixel sigma, neighbouring-pixel (pair-difference) sigma, and lag-1 (and
lag-2, diagnostic) row and column correlations, tabulated per detector,
per row/column band, and per filter/exposure-time group. Two mask tiers
are reported on the same frames: a primary pixel-halo mask adapted to
crowding and a core-only sensitivity mask. This is distinct from
muse_readnoise (PR1084, programs 1049/1062/1084 deep fields, blank-sky
masks; not re-measured here), from muse_skybg (scalar sky levels), and
from muse_diffusebg (large-scale fluctuation power). No novelty duplicate
was found (novelty gate in RULES.md: Skydex index, code/muse_* searched
2026-12-14).

## Audit outcome and estimator choice (frozen in RULES.md)

On-disk L2 cal products retain data, dq, dq2, err and var_poisson at
4088x4088 per detector-exposure, plus amp33/border-reference arrays with
no documented amplifier mapping to the cal grid (schema audit in
00_audit.py, no pixel values read). The deep-field arcsec disc radii mask
99.8-100% of pixels on pilot 1054 catalogues, so blank-sky masking is
impossible in the bulge: the frozen adaptation masks catalogue cores and
pixel-scale halos (primary tier by magnitude, core-only sensitivity tier),
plus the preceding-exposure persistence discs at pixel radii, and replaces
global raw clipping with clipping on 128-pixel block residuals so the
bulge background gradient is not clipped as if it were sources. Within
each exposure, block-median detrending and 1-pixel differencing cancel
large-scale structure without cross-exposure alignment; cross-exposure
same-sky differences are not used (mosaic pointings and dithers differ).
Row and column bands are spatial bands only; no per-amplifier statement
is made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: program 1054 only; per imaging filter, first OK exposure on the
  earliest date and, where the latest date differs, on the latest date;
  earliest tier all 18 detectors, latest tier a frozen 6-detector subset
  (174 detector-exposures).
- Masking (primary): finite, dq=dq2=0, catalogue bbox+1 and pixel-halo discs
  (40/25/15/9/5/3 px by magnitude), persistence discs (9 px for preceding
  m<17, 5 px for 17<=m<19), then two 5-sigma robust clipping passes on
  128-px block residuals with block medians recomputed. Core tier: bbox+1
  and 3-px discs for every catalogue source, same clipping path. Trails are
  not explicitly masked.
- Units: per-frame conversion_megajanskys to nJy/arcsec^2. err converted by
  the same factor, var_poisson by its square.
- Estimators: on the 3968x3968 trimmed grid, 128-px block medians are
  subtracted; sigma_hp is the robust sigma of the residuals; lag-1/2
  Pearson correlations and robust pair-difference sigmas use same-block
  neighbouring pairs; 8 row bands and 8 column bands repeat the lag-1
  estimators (primary tier). Pipeline comparison: median err, median
  var_poisson and the paired median (err^2 - var_poisson) over usable pixels.
- Controls in the same pass: shuffled-pixel null, synthetic white Gaussian
  field at the measured sigma_hp through the identical estimator,
  detector-label permutation null for per-detector spread (999 shuffles,
  summary stage), earliest/latest tier split, core-vs-primary mask rung,
  and the planted test (03_planted.py) run before the measurement worker.

## Results

Per-filter medians (full tables in tables.txt):

- 1054 F062: exptime 60.09 s, median level 1.66e+04, sigma_hp 2.43e+03, sigma_hp_core 2.53e+03, rho_row 0.3433 (nJy/arcsec^2 unless stated)
- 1054 F087: exptime 66.41 s, median level 4.19e+04, sigma_hp 1.12e+04, sigma_hp_core 1.15e+04, rho_row 0.7674 (nJy/arcsec^2 unless stated)
- 1054 F106: exptime 60.09 s, median level 5.05e+04, sigma_hp 1.39e+04, sigma_hp_core 1.96e+04, rho_row 0.617 (nJy/arcsec^2 unless stated)
- 1054 F129: exptime 60.09 s, median level 6.6e+04, sigma_hp 1.98e+04, sigma_hp_core 3.11e+04, rho_row 0.5953 (nJy/arcsec^2 unless stated)
- 1054 F146: exptime 66.41 s, median level 1.01e+05, sigma_hp 4.19e+04, sigma_hp_core 4.87e+04, rho_row 0.7176 (nJy/arcsec^2 unless stated)
- 1054 F158: exptime 60.09 s, median level 8.74e+04, sigma_hp 2.98e+04, sigma_hp_core 4.6e+04, rho_row 0.6555 (nJy/arcsec^2 unless stated)
- 1054 F184: exptime 60.09 s, median level 9.68e+04, sigma_hp 3.47e+04, sigma_hp_core 5.36e+04, rho_row 0.6919 (nJy/arcsec^2 unless stated)
- 1054 F213: exptime 66.41 s, median level 1.9e+05, sigma_hp 3.57e+04, sigma_hp_core 3.71e+04, rho_row 0.8678 (nJy/arcsec^2 unless stated)

Pooled over good frames, the median lag-1 correlation is
0.6336 (rows) and
0.6313 (columns), against a
shuffled-pixel median of 5.81e-05 and a synthetic-white median of
-0.0001072; the synthetic-white pair-difference ratio recovers the input
sigma (see controls in tables.txt). The median core-only sigma_hp is
1.96e+04 nJy/arcsec^2 against 1.53e+04 for the
primary halo mask (median ratio 1.063), so the mask rung is
tabulated per frame and per filter rather than assumed negligible.
The planted test passes all four frozen criteria (white: rho near zero and pair ratio near 1; smoothed: rho above 0.25; crowded-white with 1500 injected stars: sigma recovered within the frozen 0.8-1.25 band and rho within 0.15; crowded-smoothed: rho above 0.25; planted section in tables.txt). That pass validates the estimator arithmetic on masked isolated stars only: the planted crowded field (1500 catalogued isolated stars per megapixel) is far sparser than the 1054 detector catalogues (up to about 190000 sources per detector) and contains no unresolved stellar wing sea, so it does not show the bulge values to be crowding-clean. The large lag-1 correlations and the sigma_hp fractions of the median level (about 0.14-0.41 by filter) are therefore reported as crowding and PSF-wing dominated effective scatter, an upper envelope on any detector-noise covariance, not as read-noise covariance.

Detectors flagged anomalous under the frozen rule (within-exposure
normalised median deviating >10% and spread above the permutation-null
99th percentile): wfi04, wfi16. These flags are descriptive only: in the
bulge each detector tile sits at a different crowding level, so a flagged
detector is not attributed to hardware. Frame-level robust-z>5 anomalies
within filter/tier groups are listed as observed values in tables.txt,
with per-detector mask coverage in the per-detector table.

The pipeline comparison (median err / measured global sigma =
0.1703) is outside the frozen 0.8-1.25 band, so the frozen units check fails and no read-noise decomposition is claimed from it; in the bulge the denominator sigma_global also contains the crowding gradient and stellar structure, so the low ratio does not by itself prove a unit mismatch (the same check in blank deep fields gave 0.973 in PR1084). Implied excess sigmas from
err^2 - var_poisson are tabulated per frame regardless; they are a
pipeline-model comparison, not a direct electronic read-noise measurement
from pixels, and are reported only under the units verdict above.

Scaling is reported descriptively: the group-median correlation of
sigma_hp with sqrt(level/exptime) is r = 0.8795 over the
8 filter groups. Photon noise from a higher sky level in a shorter
exposure raises the blank-pixel sigma in surface-brightness units with
the same estimator, and in the bulge the resolved-star crowding level
also varies by filter and tile, so this correlation alone does not
separate photon noise from read noise; no decomposition is claimed from
scaling alone.

## Limitations and not checked

- The frozen dq==0 requirement rejects 60 of 174 detector-exposures as
  BADQ, unevenly by filter (per-filter good counts in tables.txt); the
  whole F146 earliest tier is BADQ. A post-freeze diagnostic on one such
  frame (F146 earliest wfi01) found dq value 4 (JUMP_DET) on about 92% of
  pixels and only 2.1% dq==0, against a primary mask fraction of 0.15 for
  the same catalogue; the mask was not relaxed after this diagnostic, so
  F146 medians rest on the 6 latest-tier frames only and every filter
  median rests on 5-24 good frames.
- The total pixel sigma contains sky photon noise (and dark), flux from
  unresolved or uncatalogued faint stars and PSF wings beyond the frozen
  masks, and any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry.
- Blank sky does not exist in this field at deep-field mask radii (pilot
  coverage in RULES.md): the primary mask leaves the least-crowded pixels
  and blocks at >=25% coverage (Amendment 1), which selects against the densest tiles.
  Per-frame mask fractions, kept-block counts and per-detector coverage
  are tabulated so the selection can be audited, and the core-only tier
  bounds the mask choice on the same frames.
- Per-detector differences are confounded by the crowding gradient across
  the mosaic; no hardware attribution is made from them.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured.
- Cross-exposure difference imaging of the same sky at the same detector
  pixels was not used (mosaic pointings and dithers differ). First
  exposures of visits are retained, including dates with reported trailing.
- Satellite trails are mitigated only by clipping and coverage cuts.
  The persistence mask covers preceding bright sources at pixel radii.
- err and var_poisson are float16; quantization at the median level is
  small compared with the frame-to-frame spread but is not modelled.
- L3 coadd pixels were not re-measured; implications for coadd noise
  floors are limited to the L2 per-exposure covariance measured here.
- No candidate source, and no astrophysical population, is claimed.

## Reproduction

`sh code/muse_bulgereadnoise/run_all.sh` rebuilds the manifest, planted test,
gated measurement, summaries, figures and this entry from the public
bucket; raw frames are read by range request and not retained. The
staged tables bundle contains the sample, per-frame selected columns,
and all summary tables; the full frames/bands tables are rebuilt by
02_measure.py.
