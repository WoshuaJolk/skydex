# muse_bulgereadnoise - bulge 1054 read-noise / correlated-noise adaptation - FROZEN RULES

Frozen 2026-12-14 BEFORE any bulge pixel-noise sigma, lag correlation, err or
var_poisson value was computed for this search. No noise statistic of the
1054 sample had been looked at when this file was written. A coverage-only
pilot (catalogue counts and mask fractions on 4 detector catalogues, no data
pixel values, no noise statistic) was run before freezing to size the
crowded-field mask; its outcomes are recorded under Audit outcome below.

Read at freeze time: AGENTS_COMMON.md on kurn, progress.md tail,
PLAN_BACKGROUND.md (2026-12-13: 1 worker/agent, load gate wait at >=40,
never start at >=48, own folders code/muse_bulgereadnoise/,
work/muse_bulgereadnoise/, skydex/muse_bulgereadnoise/), and the completed
muse_readnoise entry and code (PR1084: programs 1049, 1062, 1084 deep
fields, skydex/muse_readnoise/roman-commissioning-detector-pixel-noise-measurement/).

## Novelty / dedup gate (checked first, 2026-12-14)
- Skydex index and skydex_repo/findings: no read-noise/correlated-noise
  measurement for program 1054. The only "noise" hit is
  roman-astrometric-noise-first-measurements (guide-window telemetry,
  unrelated estimator and data).
- code/muse_* (md/py): read-noise/correlated-noise files only under
  code/muse_readnoise (deep fields 1049/1062/1084). No muse_bulgereadnoise
  folder existed; no bulge-1054 read-noise entry exists.
- gh PR title searches for the deep-field read-noise work are documented in
  the muse_readnoise RULES/HANDOFF (published as PR1084).
DEDUP VERDICT: this search is the bulge-1054 crowded-field adaptation only.
It does not re-measure 1049/1062/1084 and makes no claim on those fields.
Nearest neighbours, not duplicates: muse_readnoise (deep fields, blank-sky
masks), muse_skybg (scalar sky levels), muse_diffusebg (large-scale
fluctuation power), muse_bulgepsfspatial (PSF spatial model), the
astrometric-noise entry (telemetry). STOP-if-duplicate NOT triggered.

## Audit outcome (coverage/schema only, before freezing)
- PR1084 masking verbatim (arcsec disc radii 20/12/8/5/3/2/1.2/0.8 by mag,
  plus bbox+2) masks 99.8-100.0% of pixels on pilot 1054 catalogues
  (F146 wfi01/wfi09, F213 wfi09/wfi01; 16k-20k catalogue sources per
  detector, median psf mag about 19), leaving 0% of 128-px blocks at >=50%
  coverage. Blank-sky masking at deep-field radii is therefore impossible
  in the bulge; the estimator must be adapted (below), and the adaptation
  and its limits are part of the measurement.
- Pilot F062 wfi09 catalogue has 179,612 rows (dense central tile), so
  mask loops must stay per-source cheap (discs via slice assignment).
- Pixel-radius halo table below (coverage pilot only): mask fraction
  0.12-0.20 (F146/F213 pilot detectors) and 0.54 for F062 wfi09, with
  96-100% of blocks at >=50% coverage for F146/F213 pilots and 22% for the
  F062 wfi09 pilot. Block-coverage selection in the densest tiles is a
  stated bias (see Limitations).
- L2 schema inherited from the muse_readnoise audit (same release):
  data/dq/dq2/err/var_poisson at 4088x4088, no var_rnoise, no documented
  amplifier mapping to the cal grid. Row/column bands are spatial bands
  only, never amplifiers. (00_audit.py re-checks the schema on 1054.)

## Question and claim discipline
Per-detector pixel-scale noise in program 1054 (bulge, crowded): 128-px
block-detrended robust sigma (sigma_hp, PR1084-comparable rung), lag-1/lag-2
row/column Pearson correlations, robust pair-difference sigmas, per-detector
and row/column-band tables, scaling with filter/exposure time, and the
pipeline err/var_poisson comparison, under masks adapted to crowding.
Instrumental measurement ONLY. The total pixel sigma in crowded pixels
contains sky photon noise, unresolved/undetected faint-star flux and PSF
wings beyond the masks, and any pipeline correlation; it is NOT equated
with electronic read noise. No amplifier claim. No astrophysical claim.
Per-detector differences are confounded by the bulge crowding gradient
across the mosaic (each detector tile sits at a different galactocentric
radius) and are reported descriptively with their mask coverage, never
attributed to hardware alone.

## Sample (frozen algorithm)
Program 1054 only. Imaging filters in data/index/exposures_1054.csv
(excluding PRISM if present). Per filter: first quality-OK exposure on the
earliest date; plus first quality-OK exposure on the latest date only if
that date differs from the earliest date (single-date filters contribute
one tier only, no duplicate exposure). Detectors: earliest tier all 18
(wfi01..wfi18); latest tier wfi01,wfi04,wfi07,wfi10,wfi13,wfi16.
Expected 174 detector-exposures (5 filters x 24 + 3 single-date filters
x 18); the manifest lists the realised count and any deviation, none
patched silently. Exptime always from the index/header per exposure.
First exposures of visits are retained even where trailing was reported
for 2026-09-15/16 (stated limitation, mirroring PR1084 sample design).

## Units (frozen; muse_readnoise Amendment/SBUNIT convention)
SB [nJy/arcsec^2] = data_cal * conversion_megajanskys * 1e15/206264.806^2
per frame; err by the same factor, var_poisson by its square. Pixel scale
0.1092 arcsec/px used only where a radius is stated in arcsec.

## Masking (frozen; crowded-field adaptation)
Base (both tiers): data finite; dq==0 and dq2==0.
Catalogue mag from psf_flux: m = 31.4 - 2.5*log10(psf_flux) where positive.
- PRIMARY (halo) mask: union over catalogue sources of (a) bbox expanded
  by 1 px, and (b) disc of pixel radius by mag: m<15:40, 15<=m<16:25,
  16<=m<17:15, 17<=m<18:9, 18<=m<19:5, m>=19 or non-finite mag:3.
- CORE (sensitivity) mask: union of bbox+1 and a 3-px disc for every
  catalogue source. The core tier is a sensitivity rung on the same frame,
  not a second sample.
- Persistence: preceding same-program exposure on the same detector
  (largest index start before this exposure, any filter): discs radius
  9 px around m<17 sources and 5 px around 17<=m<19 sources in that
  catalogue, applied in both tiers. If unfetchable: persist_unknown flag,
  no discs, frame stays. (PR1084 used 2-arcsec discs around m<19; the radii
  here are pixel-scaled for crowding, stated as an adaptation.)
- Residual clipping (adaptation replacing PR1084 global raw clipping):
  after a first 128-px block-median subtraction on the trimmed grid, two
  symmetric passes remove kept-block pixels with |residual - median| >
  5*1.4826*MAD (recomputed each pass); block medians and the kept-block
  set are then recomputed once on the clipped usable set. Global raw-value
  clipping is not used, because the bulge background gradient would clip
  whole sky regions rather than source cores.
Satellite trails not explicitly masked (clipping/coverage mitigation only).
BADQ (frozen, PR1084 thresholds): frac_base<0.20 (primary base usable
fraction before clipping) or kept primary blocks<100 or non-finite
sigma_hp => listed BADQ, excluded from group medians. No frame excluded
for its noise value. Per-frame mask fractions and kept-block counts are
reported so coverage selection can be audited.

## Estimators (frozen; PR1084 definitions unless stated)
Trim to 3968x3968 (31x128 blocks/side). Block kept if usable coverage
>=0.50 and n>=1000. Residual = pixel - block median (128-px blocks).
Per frame and per tier (primary fields carry the PR1084 names; core fields
suffixed _core):
- sigma_global_sb: whole-detector robust sigma of clipped usable pixels
  (diagnostic in the bulge; not comparable to deep fields because of the
  crowding gradient).
- sigma_hp_sb: 1.4826*MAD of residuals over usable pixels in kept blocks.
- sigma_blockmed_sb: median over kept blocks of block robust sigma.
- Lag-1 and lag-2 row/col: same-block neighbouring pairs (even-start
  stride-2 pair sample as in muse_readnoise Amendment 1), Pearson rho on
  residual pairs and robust pair-difference sigma
  sigma_diff = 1.4826*MAD(diff)/sqrt(2); rho_fromdiff1 derived, clipped.
- Bands (primary tier only): 8 row and 8 column bands (496 px each):
  sigma_hp, rho1, sigma_diff1 per band.
- Pipeline (primary usable, every-4th-pixel grid): err_med_sb,
  sqrt(median var_poisson)_SB, excess_var_paired =
  median(err_cal^2 - var_poisson_cal)*factor^2, implied excess sigma.
  Units verdict frozen: consistent only if the pooled median
  err_med_sb/sigma_global_sb lies in [0.8, 1.25]; otherwise the err
  comparison is reported as unit-inconsistent and no decomposition claimed.
Aggregation: medians/MADs over frames per filter/tier, per detector
(within-exposure normalised, exposure = one exp id across its detectors),
core-vs-primary rung comparison per frame (median ratio), band medians;
never pooled pixels. Scaling descriptive per filter: median sigma_hp /
sigma_diff / rho vs exptime and vs median level, plus group-median
correlation with sqrt(level/exptime); no read+photon decomposition claimed
from scaling alone.

## Controls (frozen; computed in the same pass where stated)
C1 Shuffled-pixel null (primary residuals, seed 20261214+17*frame+1):
   identical lag-1/diff estimators on permuted residuals. Expect |rho|~0.
C2 Synthetic white Gaussian field at measured sigma_hp on the same usable
   kept positions (seed +2): expect rho~0 and sigma_diff ~= sigma_hp.
C3 Detector-label permutation null (summary stage): within each
   filter/tier group, detector labels shuffled among frames 999x
   (seed 20261214); spread of per-detector within-exposure-normalised
   medians vs null. Detector flagged anomalous only if normalised-median
   deviation >10% AND observed spread > 99th percentile of the null.
   Flags descriptive; crowding-gradient confounding stated wherever used.
C4 Planted synthetic fields through the identical estimator
   (03_planted.py, BEFORE the real measurement in run_all.sh):
   (i) white300: |rho1_row|,|rho1_col| <= 0.05 and sigma_diff ratios in
       [0.9, 1.1];
   (ii) smoothed (white300 convolved [1,2,1]/4 in both axes, twice):
       rho > 0.25 both axes, sigma_diff/sigma_hp < 0.9, shuffled |rho|<=0.05;
   (iii) crowded-white: white300 plus 1500 Gaussian stars (sigma 0.9 px,
       peak fluxes log-uniform 300..30000) on a 1024x1024 field, masked
       with the primary pixel-halo radii keyed to injected peak tiers
       (peak>=30000:15px, >=10000:9px, >=3000:5px, else 3px) plus the
       frozen residual-clipping path: PASS requires sigma_hp/300 in
       [0.8, 1.25], |rho1| <= 0.15 both axes, sigma_diff1/sigma_hp <= 1.1;
   (iv) crowded-smoothed: same stars on the smoothed field: PASS requires
       rho1 > 0.25 both axes.
   Failure of (i) or (ii) voids any correlation claim. Failure of (iii)
   voids any claim that bulge rho/sigma are crowding-clean; the measured
   values are then reported as crowding-contaminated upper envelopes with
   the planted bias numbers stated. All outcomes are reported either way.
C5 Earliest/latest tier split per filter tabulated side by side.

## Anomaly flags (frozen, descriptive only)
Frame: robust |z|>5 within its filter/tier group (median/MAD over frames)
for sigma_hp or rho1_row. Detector: C3 rule. No ad-hoc outlier removal.

## Machine discipline
1 computing worker. Gates (PLAN_BACKGROUND.md, this brief): wait while
1-min load >=40 before a compute step, never start at >=48; the gated
launcher re-reads load at launch and exits 75 if closed. nice -n 19
ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1 in shell and at the top
of every script before numpy import. Range reads only; no frames or
catalogues retained on disk. No process >20 GB.

## Deliverables
code/muse_bulgereadnoise/: 00_audit.py, 01_manifest.py, 02_measure.py,
03_planted.py, 04_summary.py, 05_make_entry.py, l3io.py (copied from
muse_readnoise), RULES.md, run_all.sh, run_gated.sh, stage script under
skydex/muse_bulgereadnoise/. Draft entry: claim:, reproduce: naming EVERY
staged file, images.figure (viewer figure), coords null. Limits: <=95
files, <4 MB total, <=500 KB/file, <=150 KB/image; stage script enforces
them and the leftover-path test in if-grep form, proven with a planted
bad file in a scratch dry run; offline validator exit 0 required.
HANDOFF.md in work/muse_bulgereadnoise/ kept current.
Credit exactly: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
