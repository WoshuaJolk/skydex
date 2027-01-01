# muse_1007readnoise - program 1007 read-noise / correlated-noise measurement - FROZEN RULES

Frozen 2026-12-14, BEFORE any 1007 pixel-noise sigma, lag correlation, err or
var_poisson value was computed for this search. No noise statistic of the
1007 sample had been looked at when this file was written. Metadata only
examined before freezing: the project visit index
(work/transients/followup/CT1_third_roman_visits.csv, prog=1007 rows:
272 rows, 8 filters, exptimes, start times) and the schema audit inherited
from PR1084 (00_audit.py re-checks the schema on 1007).

Read at freeze time: AGENTS_COMMON.md on kurn, progress-muse.md tail,
PLAN_BACKGROUND.md (1 worker/agent, load gate wait at >=40, never start at
>=48, own folders code/muse_1007readnoise/, work/muse_1007readnoise/,
skydex/muse_1007readnoise/), and the completed PR1084 measurement
(code/muse_readnoise/, programs 1049/1062/1084 deep fields, published as
the detector pixel-noise measurement), whose estimators, masking and
controls this search copies unchanged except for the 1007 sample below.

## Novelty / dedup gate (checked first, 2026-12-14)
- PR1084 (muse_readnoise) covers programs 1049, 1062, 1084 only (312
  detector-exposures). It does not include program 1007.
- Wave-27 read-noise folders on disk: muse_bulgereadnoise (1054),
  muse_kepreadnoise (1087), muse_m13readnoise (1055). No 1007 read-noise
  folder existed in code/, work/ or skydex/ before this agent.
- Skydex index/folders: no read-noise/correlated-noise measurement for
  program 1007.
DEDUP VERDICT: this is the program-1007-only adaptation of the PR1084
estimators. It re-measures no 1049/1062/1084/1054/1087/1055 frame and pools
no number with those fields. STOP-if-duplicate NOT triggered.
Nearest neighbours, not duplicates: muse_readnoise PR1084 (deep fields),
muse_skybg PR921 (scalar sky levels), muse_diffusebg (large-scale
fluctuation power), muse_1007persistence (latent decay; its inventory
established the 1007 pointing/filter structure used below, no noise
statistic reused).

## Audit outcome (schema only, inherited + re-checked by 00_audit.py)
L2 _cal.asdf per detector-exposure retains data/dq/dq2/err/var_poisson
(4088x4088), amp33 and border-ref arrays; no var_rnoise; no documented
amplifier mapping to the cal grid. Row/col bands are spatial bands only,
never amplifiers. Estimator (PR1084 justification, unchanged): within-
exposure 128-px block-median detrending + neighbouring-pair differences
(primary, needs no cross-exposure alignment); cross-exposure same-sky
differences NOT used (pointings differ; within-visit repeats are
same-pointing but the frozen sample is repeat-1 exposures at distinct
pointings, so detector-pixel differences would mix sky structure).
err/var_poisson comparison is secondary under the frozen units check.

## Question and claim discipline
Per-detector (and per-row/column-band) pixel-to-pixel robust sigma in
source-masked blank regions, lag-1 (lag-2 diagnostic) row/column
correlation, robust pair-difference sigma, scaling with filter/exposure
time, in program 1007 only. Instrumental measurement ONLY. Total pixel
sigma is NOT equated with electronic read noise (it contains sky photon
noise and pipeline correlation). Anomalous detectors/filters flagged only
under frozen rules below, descriptive only.

## Sample (frozen algorithm; pointings/filters subsample frozen before counting)
Program 1007 only. Source list: work/transients/followup/CT1_third_roman_visits.csv
rows prog==1007 (272 rows; inventory metadata: 17 mosaic pointings x
8 filters x 2 repeat rows in this index, dates 2026-11-14/15,
exptimes 66.41188 s except F146 60.08694 s). data/index/exposures_1007.csv
was deliberately NOT built (that builder uses a multi-thread pool,
incompatible with the 1-worker brief); the CT1 list is the exposure index,
and no engineering-quality column exists in it, so no quality screen is
applied (stated limitation, as in muse_kepreadnoise).
Per imaging filter (F062, F087, F106, F129, F146, F158, F184, F213;
PRISM none in 1007): visits sorted by start; frozen exposures are the
repeat-1 exposure (exp suffix _0001) of the FIRST visit of the filter
block (tier=first) and of the LAST visit (tier=last). Detectors:
tier=first all 18 (wfi01..wfi18); tier=last the PR1084 latest-tier subset
wfi01,wfi04,wfi07,wfi10,wfi13,wfi16. Expected: 8 filters x (18+6) = 192
detector-exposures, 16 exposures. Selection uses filter, visit order and
start only - no pixel value, catalogue brightness or noise property.
01_manifest.py implements exactly this and lists deviations; none patched
silently. Exptime taken per exposure from index/header, never assumed.

## Units (frozen; PR1084/skybg Amendment 3)
SB [nJy/arcsec^2] = data_cal * conversion_megajanskys * 1e15/206264.806^2,
per frame. err by the same factor; var_poisson by factor^2. Pixel scale
0.1092 arcsec/px (mask radii only).

## Masking (frozen; identical to PR1084)
1. data finite; 2. dq==0 and dq2==0;
3. outside L4 catalogue mask: disc per source by AB mag from psf_flux
   (m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2, else 0.8 arcsec)
   UNION bbox expanded by 2 px;
4. persistence: 2.0 arcsec discs around m<19 sources in the L4 catalogue of
   the immediately preceding exposure of program 1007 on the same detector
   (largest start before this exposure in the CT1 index, any filter; if
   unfetchable, flag persist_unknown, no discs, frame stays).
5. Two symmetric robust clipping passes (median +/-5*1.4826*MAD, recomputed).
Satellite trails not explicitly masked (stated limitation).
BADQ (frozen): frac_base<0.20 or kept 128-px blocks<100 => listed, excluded
from group medians. No frame excluded for its noise value.
Note: the CT1 index carries repeat rows 1-2 of each visit, so the
preceding-exposure catalogue for a repeat-1 frame is the previous visit's
repeat-2 catalogue in this index (the true intervening repeat-3/4
catalogues are not in this index); the mask is therefore a superset-scale
bright-source guard, stated as a limitation.

## Estimators (frozen; identical to PR1084 incl. Amendment 1)
Trim to 3968x3968 (31x128 blocks/side). Block kept if usable coverage>=0.50
and n>=1000. Residual r = pixel - its 128-px block median.
Per frame PRIMARY: sigma_global (robust sigma, whole detector, SB);
sigma_hp (robust sigma of r in kept blocks); sigma_blockmed (median block
robust sigma); lag-1 row/col Pearson rho on r pairs (even-start strided
pairs per PR1084 Amendment 1) and pair-difference robust sigma
sigma_diff=1.4826*MAD(r2-r1)/sqrt(2); rho_fromdiff=clip(1-sigma_diff^2/
sigma_hp^2,-1,1); lag-2 diagnostic same at offset 2; 8 row + 8 col bands
(496 px each): sigma_hp, rho_row, rho_col, sigma_diff row/col.
Pipeline: err_med_SB, sqrt(median var_poisson)_SB, paired median
(err_cal^2-var_poisson_cal)*factor^2 on every-4th-pixel usable grid,
implied_excess_sigma=sqrt(max(excess,0)). Units check frozen: per-frame
median_err_SB/sigma_global_SB tabulated in aggregate; if not near unity the
err comparison is reported unit-inconsistent, no read-noise decomposition.
Aggregation: medians/MADs over frames per filter (and tier split), per
detector (normalised within exposure), never pooled pixels. Scaling
descriptive: group-median correlations with exptime, level,
sqrt(level/exptime); no photon/read decomposition from scaling alone
(exptimes span only 60.09 vs 66.41 s in 1007, stated).

## Controls (frozen; same pass)
C1 shuffled-pixel null (seed 20261214+17*frame_index+1): |rho| must vanish.
C2 synthetic white Gaussian Normal(0,sigma_hp) (seed +2): rho~0,
   sigma_diff/sigma_hp within 5% in median.
C3 detector-label permutation null (999x, seed 20261214) within
   prog/filter/tier groups: observed per-detector spread vs null; detector
   anomalous only if within-exposure-normalised median ratio deviates
   >10% from 1 AND observed spread exceeds permutation p99.
C4 planted synthetic through identical estimator (03_planted.py, before
   real run): (i) white-only sigma=300: |rho_row|,|rho_col|<=0.05 and
   sigma_diff/sigma_hp in [0.9,1.1] both axes; (ii) separable-smoothed
   (white 300 convolved [1,2,1]/4 both axes, twice): rho_row>0.25,
   rho_col>0.25, sigma_diff/sigma_hp<0.9, shuffled |rho|<=0.05.
   Failure voids correlation claims, reported plainly.
C5 first/last tier split per filter tabulated side by side.
Frame anomalies (frozen): robust |z|>5 within filter group for sigma_hp
or rho_row. Descriptive only.

## Machine discipline
1 computing worker. Gates (this brief): wait while 1-min load >=40 before
compute steps, never start at >=48. nice -n 19 ionice -c3; thread env vars
=1 in shell and at top of every script before numpy import. Range reads
only; no frames/catalogues retained; delete nothing of others'.

## Deliverables
00_audit.py, 01_manifest.py, 02_measure.py (frames.csv, bands.csv),
03_planted.py, 04_summary.py (per-detector, per-filter, tier, permutation,
scaling tables + 2 figures <=150KB each, viewed), 05_make_entry.py (draft
entry with claim:, reproduce: naming EVERY staged file, images.figure),
run_all.sh, run_gated.sh, l3io.py copy, RULES.md. Staging <=95 files,
<4MB total, <=500KB/file, <=150KB/image; stage script enforces limits and
leftover-path test (if-grep form), planted-bad-file dry run must trip it;
offline validator exit 0. HANDOFF.md in work/muse_1007readnoise/.
Credit exactly: discoverer "@pmcao"; found_by
"@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
