# muse_kepreadnoise - Kepler tile (1087) read-noise / correlated-noise measurement - FROZEN RULES

Frozen 2026-12-14, BEFORE any pixel-noise sigma, lag correlation, err or
var_poisson value was computed for program 1087 in this search. No noise
property of the 1087 analysis sample had been looked at when this file was
written.

Read at freeze time: AGENTS_COMMON.md; PLAN_BACKGROUND.md (gates: start a
worker only while 1-min load below 40, never at >=48, 1 worker; house
credit below); progress-muse.md tail (waves through 2026-12-14, incl. the
muse_readnoise replacement-agent launch and PR1084 publish); and in full
the predecessor PR1084 work: code/muse_readnoise/RULES.md,
RULES_AMENDMENT_1_2026-12-13.md, work/muse_readnoise/HANDOFF.md, its
staged entry roman-commissioning-detector-pixel-noise-measurement
(programs 1049/1062/1084), and its code 00_audit/01_manifest/02_measure/
03_planted/04_summary/05_make_entry/run_gated/stage script. Estimators,
masking, controls and flags below mirror that work verbatim unless a
1087-specific adaptation is stated here.

## Dedup vs PR1084 (deep, frozen before measurement)
- PR1084 (muse_readnoise): programs 1049/1062/1084 only; 13 program/filter
  groups, exposure times 60.09-600.87 s; per imaging filter the first OK
  exposure on the earliest and latest dates; earliest tier all 18
  detectors, latest tier a 6-detector subset; 312 detector-exposures.
  Headline: median sigma_hp 322 nJy/arcsec^2, lag-1 rho row 0.04109/col
  0.03649, err/sigma 0.973, no detector >10% anomalous.
- This entry: program 1087 ONLY (Kepler mega tile); F146 only; one
  exposure time 28.46223 s (measured by PR1084 for no filter/program:
  its times are 60.09, 294.11, 306.76, 407.96, 600.87 s); two epochs
  2026-10-09/10 and 2026-11-03 whose Oct-vs-Nov stability comparison is
  the new question (PR1084 has no Oct/Nov epoch pair at fixed filter and
  exposure time; its earliest/latest tiers mix dates, pointings and, for
  1084 F158, exposure times). No 1049/1062/1084 frame, number or pooled
  median from PR1084 is reused as a measurement here; PR1084 published
  numbers may be quoted only as labelled literature comparison.
- Other Kepler-tile neighbours checked on disk and distinct:
  muse_keppersistence (latent decay, forced photometry, not noise sigma),
  muse_kepcosmic (sharp-pixel cosmic rate, not lag covariance),
  muse_kephotpix (static defects), muse_kepbrightflux (catalogue flux
  recovery), kepcosmic/keppersistence inventory reused for the exposure
  list only (counts/dates, no pixel values). Skydex index grep for
  read-noise on 1087: no hit (index rows mentioning 1087 are proper
  motion, WD, planet, flare etc., none a pixel-noise census).
- STOP-if-duplicate is NOT triggered: same estimator family by design,
  disjoint program/filter/exposure-time/epoch question.

## Audit outcome (schema only, before freezing; 00_audit.py, no pixel values)
Run 2026-12-14 on the first 1087 F146 exposure (r0108701001001001001_0001,
wfi01): L2 _cal.asdf arrays per detector-exposure are data/dq/dq2/err/
var_poisson/chisq/dumo (4088x4088), amp33 ([5,4096,128] here), border
reference arrays; no var_rnoise; conversion_megajanskys and
exposure_time present in the header; no documented amplifier mapping to
the cal grid. Identical schema conclusion to PR1084 Audit: primary =
within-exposure 128-px block detrending + neighbouring-pair differences;
pipeline err/var_poisson comparison secondary under the frozen units
check; row/column bands are spatial bands only, never amplifiers;
cross-exposure same-sky differences NOT used (mosaic pointings and
dithers differ between the sampled exposures; the sampled Oct and Nov
exposures are different mosaic pointings).

## Sample (frozen algorithm; 1087 adaptation stated)
Source list: work/transients/followup/CT1_third_roman_visits.csv rows
prog==1087 (988 rows, all filt f146, all exptime 28.46223 s per the
inventory/audit; dates 2026-10-09: 227, 2026-10-10: 127, 2026-11-03: 634),
sorted by start. No engineering-quality column exists in that list;
data/index/exposures_1087.csv was deliberately NOT built (that builder
downloads 988 headers with a 32-thread pool, incompatible with this
briefs 1-worker rule), so no quality screen is applied and the absence
is a stated limitation. Epochs (frozen): oct = start date <= 2026-10-31
(354 exposures), nov = start date >= 2026-11-01 (634 exposures). Per
epoch, exactly 5 exposures at sorted-order indices
round(k*(N-1)/4), k=0..4 (0-based; N = epoch row count). This selection
uses start order only - no pixel value, catalogue brightness, pointing
or noise property enters it. All 18 detectors (wfi01..wfi18) per selected
exposure. Planned sample: 10 exposures x 18 = 180 detector-exposures
(tier column = epoch: oct/nov). 01_manifest.py implements exactly this
and lists any deviation; none may be patched silently after seeing
noise values. Exptime is taken per exposure from the manifest/index
(never assumed), though all are 28.46223 s in the source list.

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
   of the immediately preceding exposure of program 1087 on the same
   detector (largest CT1 start before this exposure, any filter - here
   always F146; if unfetchable, flag persist_unknown, no discs, frame
   stays). Added-pixel count recorded.
5. Two symmetric robust clipping passes (median +/-5*1.4826*MAD, recomputed).
Satellite trails not explicitly masked (stated limitation).
BADQ (frozen): frac_base<0.20 or kept 128-px blocks<100 or non-finite
sigma_hp => listed, excluded from group medians. No frame excluded for
its noise value. Errors during a frame are recorded status=ERROR.

## Estimators (frozen; identical to PR1084 incl. its Amendment 1)
Trim to 3968x3968 (=31x128 blocks/side). Block = 128x128 px tiles from
origin. Block kept if usable coverage>=0.50 and n>=1000 usable px.
Residual r = pixel - its block median. Per frame PRIMARY:
- sigma_global: 1.4826*MAD of clipped usable pixels (whole detector, SB).
- sigma_hp: 1.4826*MAD of r over usable pixels in kept blocks.
- sigma_blockmed: median over kept blocks of block robust sigma.
- Lag-1 row (col): neighbouring pairs at offset +1 in x (y), both usable,
  same block, even-start strided pairs (PR1084 Amendment 1: start
  coordinate even in both axes). Pearson rho_row/rho_col on r pairs;
  pair-difference robust sigma sigma_diff = 1.4826*MAD(r2-r1)/sqrt(2);
  rho_fromdiff = clip(1 - sigma_diff^2/sigma_hp^2, -1, 1) (robust based).
- Lag-2 row/col: same at offset +2 (diagnostic).
- Bands: 8 row bands and 8 column bands over the trimmed grid (496 px
  each): per band sigma_hp, rho_row, rho_col, sigma_diff_row/col.
- Pipeline: err_med_SB, sqrt(median var_poisson)_SB, paired median
  (err_cal^2 - var_poisson_cal)*factor^2 on the every-4th-pixel usable
  grid, implied_excess_sigma = sqrt(max(excess,0)) (signed variance kept).
Units check frozen: pooled median of per-frame
median_err_SB/sigma_global_SB; verdict "consistent with a common unit"
iff within [0.8, 1.25] (the band PR1084 generated its verdict with),
otherwise unit-inconsistent and no read-noise decomposition claimed.
Aggregation: medians/MADs over frames per epoch, per detector (normalised
within exposure: sigma_hp / exposure median over its 18 detectors),
per detector x epoch, never pooled pixels.

## Epoch stability (new frozen analysis; the 1087 question)
Oct tier vs Nov tier, side by side, for every primary quantity
(sigma_hp, sigma_global, sigma_diff1 row/col, rho1 row/col, rho2,
err_med, implied excess, median level). Frozen epoch readouts:
- E1 pooled: per-epoch medians/MADs (good frames) and the Nov/Oct ratio
  of medians for sigma_hp and sigma_global.
- E2 per-detector paired: per-detector within-exposure-normalised
  sigma_hp median per epoch (n frames per detector per epoch stated);
  paired Nov-minus-Oct differences across the 18 detectors (median
  difference, count of positive differences). A detector is flagged
  epoch-unstable (descriptive only) iff |norm_nov - norm_oct| > 0.10
  (same 10% scale as the PR1084 anomaly rule).
- E3 detector spread per epoch against the C3 permutation null computed
  within that epoch (see C3).
Level scaling is descriptive: Pearson r over the 10 exposure-level
medians of sigma_hp vs sqrt(median_level/exptime) (exptime constant, so
equivalently vs sqrt(level)); and r vs exptime is NOT computable as a
variable (single exptime) and is stated as such. No photon/read
decomposition is claimed from scaling alone.

## Controls (frozen; computed in the same pass where stated)
C1 Shuffled-pixel null per frame: r permuted among usable kept-block
   positions (seed 20261214 + 17*frame_index + 1; PR1084 used seed base
   20261213 - the only change is the date base), identical lag-1/diff
   estimators. Expectation: |rho| ~ 0.
C2 Synthetic white Gaussian field per frame: Normal(0, sigma_hp) on the
   same usable positions (seed base +2), identical estimators.
   Expectation: rho ~ 0 and sigma_diff ~= sigma_hp.
C3 Detector-label permutation null (summary stage): detector labels
   shuffled within epoch groups 999x (seed 20261213, as PR1084); null
   distribution of the spread (std of per-detector medians / group
   median) for sigma_hp_norm and rho1_row, computed overall and per
   epoch. A detector is flagged anomalous (overall) only if its
   within-exposure-normalised median ratio deviates >10% from 1 AND the
   observed overall spread exceeds the 99th percentile of its null.
   Flags are descriptive.
C4 Planted synthetic through the identical estimator (03_planted.py,
   run before the measurement worker): (i) white-only sigma=300 must
   give |rho_row|,|rho_col| <= 0.05 and sigma_diff/sigma_hp in
   [0.9, 1.1] both axes; (ii) separable-smoothed field (white 300
   convolved [1,2,1]/4 both axes, twice) must give rho_row>0.25 and
   rho_col>0.25 and sigma_diff/sigma_hp <0.9 both axes, with its
   shuffled version |rho|<=0.05. Failure voids correlation claims.
C5 Oct/Nov tier split per detector and pooled (E1-E3 above).

## Anomaly flags (frozen, descriptive only)
Frame: robust |z|>5 within its epoch group (median/MAD over frames) for
sigma_hp or rho_row. Detector: C3 rule above; epoch-unstable: E2 rule.

## Machine discipline (this brief)
1 computing worker. Gates: start a worker only while the 1-min load is
below 40; never start at >=48 (this briefs gates replace the older
<27 gate in PR1084 files; the gated launcher exits 75 at load>=40).
nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1 in shell
and at the top of every script before numpy import. No process above
~20 GB. Range reads only; no frames/catalogues retained on disk. All
compute on kurn only; no Mac compute.

## Deliverables
00_audit.py (schema audit), 01_manifest.py, 02_measure.py (frames.csv,
bands.csv), 03_planted.py (planted.csv/log), 04_summary.py (per-detector,
per-epoch, detector-permutation, scaling tables + 2 figures <=150KB
each), 05_make_entry.py (draft entry with claim:, reproduce: naming
EVERY staged file, images.figure), l3io.py copy, run_all.sh, run_gated.sh,
stage script in skydex/muse_kepreadnoise/ enforcing <=95 files, <4MB,
<=500KB/file, <=150KB/image and the leftover-path test in if-grep form,
proven with a planted bad file in a scratch dry run; offline validator
(skydex_repo/scripts/check_finding.py --offline) exit 0 on the scratch
staging. Figures viewed before finalising. HANDOFF.md in
work/muse_kepreadnoise/ kept current. No git/PR/publish by this agent.
House credit EXACTLY: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
