# muse_1043readnoise - program 1043 read-noise / correlated-noise measurement - FROZEN RULES

Frozen 2026-12-14, BEFORE any 1043 pixel-noise sigma, lag correlation, err or
var_poisson value was computed for this search. No noise property of the
1043 analysis sample had been looked at when this file was written. Seen
before freezing: AGENTS_COMMON.md and PLAN_BACKGROUND.md on kurn (gates:
wait while 1-min load >=40, never start at >=48, 1 worker, own folders
code/muse_1043readnoise/, work/muse_1043readnoise/,
skydex/muse_1043readnoise/); progress-muse.md tail (waves through
2026-12-14, incl. wave-27/28 read-noise launches); the PR1084 work in
full (code/muse_readnoise/RULES.md, RULES_AMENDMENT_1_2026-12-13.md,
work/muse_readnoise/HANDOFF.md, staged entry
roman-commissioning-detector-pixel-noise-measurement for programs
1049/1062/1084); the wave-27 adaptations muse_kepreadnoise (1087) and
muse_m13readnoise (1055) RULES/summary code (template for this copy);
program-1043 exposure inventory from the CT1 visit index (counts, dates,
filters, exposure times only) and the sibling muse_1043psfspatial
epoch convention (below). No 1043 pixel value was read.

## Dedup vs PR1084 and wave27/28 (checked 2026-12-14, before freezing)
- PR1084 (muse_readnoise, published): programs 1049/1062/1084 only; per
  imaging filter first OK exposure on earliest and latest dates; earliest
  tier all 18 detectors, latest tier a 6-detector subset; 312
  detector-exposures; 13 program/filter groups at 60.09-600.87 s.
  Headline: median sigma_hp 322 nJy/arcsec^2, lag-1 rho row 0.04109/col
  0.03649, err/sigma 0.973, no detector >10% anomalous. No program-1043
  frame is in that sample and PR1084 makes no three-epoch stability
  comparison at fixed filter and exposure time.
- Wave 27 read-noise adaptations (on disk, distinct programs):
  muse_bulgereadnoise (1054 bulge, crowded-field mask adaptation),
  muse_kepreadnoise (1087 Kepler tile, F146 only, Oct/Nov epochs),
  muse_m13readnoise (1055 M13 F146 stare blocks). Wave-28 siblings
  (1061/1007/lmc/ecliptic readnoise) had no folders on kurn at check
  time and are other programs by brief.
- Same-program neighbours, distinct observables: muse_1043psfspatial
  (PSF shape spatial maps on the same three epoch dates; catalogue
  shapes, not pixel noise), muse_1043brightflux (saturated catalogue
  flux of Gaia stars), muse_1043persistence (latent decay),
  muse_1043cosmic, muse_1043hotpixels. None measures per-detector
  block-detrended pixel sigma, lag-1/2 correlation or pair-difference
  sigma in program 1043.
- Novelty searches 2026-12-14: Skydex local index
  (work/skydex_index/findings.csv) and skydex_repo/findings grep for
  1043 read-noise / pixel-noise: no hit. STOP-if-duplicate NOT triggered:
  same estimator family as PR1084 by design, disjoint program, filters,
  epochs and question (three-epoch stability in 1043).

## Audit outcome (schema only, before freezing; 00_audit.py)
Same L2 schema as the PR1084 audit (same release): per detector-exposure
data/dq/dq2/err/var_poisson/chisq/dumo at 4088x4088, amp33
([nread,4096,128]) and border-reference arrays; no var_rnoise array;
conversion_megajanskys and exposure_time in the header; no documented
per-amplifier mapping to the cal grid. => Row/column bands are spatial
bands only, never amplifiers. Primary estimators are within-exposure
(128-px block detrending + neighbouring-pair differences), needing no
cross-exposure alignment; cross-exposure same-sky differences are NOT
used (the three epoch pointings/rolls differ). err/var_poisson
comparison is secondary, under the frozen units check below.
00_audit.py re-checks the schema on the first 1043 F062 exposure.

## Question and claim discipline
Per-detector pixel-scale noise in program 1043: 128-px block-detrended
robust sigma (sigma_hp, PR1084-comparable), lag-1/lag-2 row/column
Pearson correlations, robust pair-difference sigmas, per-detector and
row/column-band tables, three-epoch stability at fixed filter and
exposure time, scaling with filter/level, and the pipeline
err/var_poisson comparison. Instrumental measurement ONLY. Total
blank-pixel sigma is not equated with electronic read noise (it contains
sky photon noise and pipeline correlation). Anomalous
detectors/frames/exposures are reported as observed values under frozen
flags, not attributed to a hardware cause. No astrophysical claim.

## Sample (frozen algorithm; 1043 adaptation stated)
Epochs (frozen): the three program-1043 sel dates used by the sibling
diff1007/psfspatial work - E0 2026-09-20, E1 2026-10-23, E2 2026-11-15.
Filters (frozen): F062, F158, F213 - the three filters of the sibling
program-1043 native L4 censuses (muse_1043brightflux bucket census:
F062 103, F158 88, F213 88 exposure-filters on disk), spanning blue to
red at a single exposure time (66.41188 s in the CT1 index for all
three; taken per exposure from the index/header, never assumed).
Per (epoch, filter): the first exposure by start in
work/transients/followup/CT1_third_roman_visits.csv with prog==1043,
that date and filter (CT1 exposure list; no engineering-quality column
exists, so no quality screen is applied - stated limitation). All 18
detectors (wfi01..wfi18) per selected exposure. Planned sample:
3 epochs x 3 filters x 1 exposure x 18 detectors = 9 exposures,
162 detector-exposures (tier column = epoch: e0/e1/e2). The other five
1043 imaging filters (F087/F106/F129/F146/F184) and the other 14 dates
are NOT measured here (stated limitation, not a claim about them).
01_manifest.py implements exactly this and lists deviations; none may
be patched silently after seeing noise values.

## Units (frozen; PR1084/skybg Amendment 3)
SB [nJy/arcsec^2] = data_cal * conversion_megajanskys * 1e15/206264.806^2,
per frame (conversion from that frame header). err by the same factor;
var_poisson by factor^2. Pixel scale 0.1092 arcsec/px (mask radii only).

## Masking (frozen; identical to PR1084)
1. data finite; 2. dq==0 and dq2==0;
3. outside L4 catalogue mask: disc per source by AB mag from psf_flux
   (m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2, else 0.8 arcsec)
   UNION bbox expanded by 2 px;
4. persistence: 2.0 arcsec discs around m<19 sources in the L4 catalogue
   of the immediately preceding exposure of program 1043 on the same
   detector (largest CT1 start before this exposure, any filter; if
   unfetchable, persist_ok=False, no discs, frame stays). Added-pixel
   count recorded.
5. Two symmetric robust clipping passes (median +/-5*1.4826*MAD, recomputed).
Satellite trails not explicitly masked (stated limitation).
BADQ (frozen): frac_base<0.20 or kept 128-px blocks<100 or non-finite
sigma_hp => listed, excluded from group medians. No frame excluded for
its noise value. Errors recorded status=ERROR.

## Estimators (frozen; identical to PR1084 incl. its Amendment 1)
Trim to 3968x3968 (=31x128 blocks/side). Block = 128x128 px tiles from
origin. Block kept if usable coverage>=0.50 and n>=1000 usable px.
Residual r = pixel - its block median. Per frame PRIMARY:
- sigma_global: 1.4826*MAD of clipped usable pixels (whole detector, SB).
- sigma_hp: 1.4826*MAD of r over usable pixels in kept blocks.
- sigma_blockmed: median over kept blocks of block robust sigma.
- Lag-1 row (col): neighbouring pairs at offset +1 in x (y), both usable,
  same block, even-start strided pairs (PR1084 Amendment 1). Pearson
  rho_row/rho_col on r pairs; pair-difference robust sigma
  sigma_diff = 1.4826*MAD(r2-r1)/sqrt(2);
  rho_fromdiff = clip(1 - sigma_diff^2/sigma_hp^2, -1, 1).
- Lag-2 row/col: same at offset +2 (diagnostic).
- Bands: 8 row bands and 8 column bands over the trimmed grid (496 px
  each): per band sigma_hp, rho_row, rho_col, sigma_diff_row/col.
- Pipeline: err_med_SB, sqrt(median var_poisson)_SB, paired median
  (err_cal^2 - var_poisson_cal)*factor^2 on the every-4th-pixel usable
  grid, implied_excess_sigma = sqrt(max(excess,0)) (signed variance kept).
Units check frozen: pooled median of per-frame
median_err_SB/sigma_global_SB; verdict "consistent with a common unit"
iff within [0.8, 1.25], otherwise unit-inconsistent and no read-noise
decomposition claimed from it.
Aggregation: medians/MADs over frames per epoch, per filter, per
epoch x filter, per exposure, per detector (normalised within exposure:
sigma_hp / exposure median over its 18 detectors), per detector x epoch,
never pooled pixels.

## Epoch stability (the 1043 question; frozen)
Three epochs E0/E1/E2 at fixed filters and exposure time:
- E1pooled: per-epoch medians/MADs (good frames) and ratios of medians
  E1/E0, E2/E1, E2/E0 for sigma_hp, sigma_global, median level,
  rho1_row/col (tabulated; descriptive, flagged as carrying pointing/
  roll differences between epochs).
- E2 per-detector paired: per-detector within-exposure-normalised
  sigma_hp median per epoch (n frames per detector per epoch stated);
  paired differences (E1-E0, E2-E1, E2-E0) across the 18 detectors
  (median difference and count positive per pair). A detector is flagged
  epoch-unstable (descriptive only) iff any of the three paired
  differences has absolute value > 0.10 (same 10% scale as PR1084).
  Normalisation is within exposure, so this tests detector-relative
  stability, not absolute level drift (which E1pooled carries).
- E3 detector spread per epoch against the C3 permutation null computed
  within that epoch.
Level/filter scaling is descriptive: Pearson r over the 9 exposure-level
medians of sigma_hp vs sqrt(median_level/exptime) and vs median level
(exptime constant, so equivalently vs sqrt(level)); r vs exptime is NOT
computable as a variable and is stated as such. No photon/read
decomposition is claimed from scaling alone.

## Controls (frozen; computed in the same pass where stated)
C1 Shuffled-pixel null per frame: r permuted among usable kept-block
   positions (seed 20261214 + 17*frame_index + 1), identical lag-1/diff
   estimators. Expectation: |rho| ~ 0.
C2 Synthetic white Gaussian field per frame: Normal(0, sigma_hp) on the
   same usable positions (seed base +2), identical estimators.
   Expectation: rho ~ 0 and sigma_diff ~= sigma_hp.
C3 Detector-label permutation null (summary stage): detector labels
   shuffled within epoch groups 999x (seed 20261213, as PR1084); null
   distribution of the spread (std of per-detector medians / group
   median) for sigma_hp_norm and rho1_row, overall and per epoch. A
   detector is flagged anomalous (overall) only if its
   within-exposure-normalised median ratio deviates >10% from 1 AND the
   observed overall spread exceeds the 99th percentile of its null.
C4 Planted synthetic through the identical estimator (03_planted.py,
   run before the measurement worker): (i) white-only sigma=300 must
   give |rho_row|,|rho_col| <= 0.05 and sigma_diff/sigma_hp in
   [0.9,1.1] both axes; (ii) separable-smoothed field (white 300
   convolved [1,2,1]/4 both axes, twice) must give rho_row>0.25 and
   rho_col>0.25 and sigma_diff/sigma_hp <0.9 both axes, with its
   shuffled version |rho|<=0.05. Failure voids correlation claims.
C5 Epoch split E0/E1/E2 per detector and pooled (E1pooled-E3 above),
   plus per-filter splits.

## Anomaly flags (frozen, descriptive only)
Frame: robust |z|>5 within its epoch x filter group (median/MAD over
frames) for sigma_hp or rho_row. Detector: C3 rule; epoch-unstable: E2.

## Machine discipline (this brief)
On kurn only; no Mac compute. 1 computing worker. Gates: wait while
1-min load >=40 before compute steps, never start at >=48 (gated
launcher exits 75 at load>=40). nice -n 19 ionice -c3;
OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1 in shell and at top of every
script before numpy import. No process above ~20 GB. Range reads only;
no frames/catalogues retained on disk.

## Deliverables
00_audit.py (schema audit), 01_manifest.py, 02_measure.py (frames.csv,
bands.csv), 03_planted.py (planted.csv/log), 04_summary.py (per-detector,
per-epoch, per-filter, detector-permutation, scaling tables + 2 figures
<=150KB each, every figure viewed), 05_make_entry.py (draft entry with
claim:, reproduce: naming EVERY staged file, images.figure), l3io.py
copy, run_all.sh, run_gated.sh, stage script in
skydex/muse_1043readnoise/ enforcing <=95 files, <4MB, <=500KB/file,
<=150KB/image and the leftover-path test in if-grep form, proven with a
planted bad file in a scratch dry run; offline validator
(skydex_repo/scripts/check_finding.py --offline) exit 0 on the scratch
staging. HANDOFF.md in work/muse_1043readnoise/ kept current. No
git/PR/publish by this agent.
House credit EXACTLY: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
