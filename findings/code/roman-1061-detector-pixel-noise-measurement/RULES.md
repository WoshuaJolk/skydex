# muse_1061readnoise - program 1061 read-noise / correlated-noise measurement - FROZEN RULES

Frozen 2026-12-14 BEFORE any 1061 pixel-noise sigma, lag correlation, err or
var_poisson value was computed for this search. No noise statistic of the
1061 sample had been looked at when this file was written. Examined before
freezing: the 1061 exposure index only (counts, filters, dates, exposure
times from data/index/exposures_1061.csv), the PR1084 entry/method and its
published summary numbers, and the wave-27 bulge/kep/m13 read-noise RULES
(sample designs only, no 1061 data).

Read at freeze time: AGENTS_COMMON.md on kurn, PLAN_BACKGROUND.md
(1 worker/agent; wait while 1-min load >=40, never start at >=48; own
folders code/muse_1061readnoise/, work/muse_1061readnoise/,
skydex/muse_1061readnoise/; house credit; staging limits), progress-muse.md
tail (wave 28 launch), and in full the PR1084 work
(code/muse_readnoise/RULES.md, RULES_AMENDMENT_1_2026-12-13.md,
work/muse_readnoise/HANDOFF.md, staged entry
roman-commissioning-detector-pixel-noise-measurement, programs
1049/1062/1084). Estimators, masking, controls and flags below mirror
PR1084 verbatim, including its Amendment 1 (even-start stride-2 lag pairs,
float32 medians, err/var_poisson medians on an every-4th-pixel grid),
unless a 1061-specific adaptation is stated here.

## Dedup (checked first, 2026-12-14)
- PR1084 (muse_readnoise): programs 1049/1062/1084 only (deep fields),
  per imaging filter first OK exposure on earliest and latest dates,
  earliest tier 18 detectors, latest tier a 6-detector subset, 312
  detector-exposures. No 1061 exposure is in that sample. PR1084 published
  numbers (median sigma_hp 322 nJy/arcsec^2 pooled; lag-1 rho row 0.0411,
  col 0.0365; err/sigma 0.973; no detector >10% anomalous) may be quoted
  only as labelled comparison, never reused as a measurement here.
- Wave-27 read-noise agents (same estimator family, disjoint programs):
  muse_bulgereadnoise (program 1054 crowded bulge, adapted pixel-halo
  masks), muse_kepreadnoise (program 1087 Kepler tile, F146 only,
  Oct/Nov epoch stability), muse_m13readnoise (program 1055 M13 F146
  stare stability). This search is program 1061 ONLY; the wave-27 agents
  measure no 1061 frame. Folders code/muse_bulgereadnoise,
  code/muse_kepreadnoise, code/muse_m13readnoise read for dedup only.
- Skydex index / code/muse_* grep for read-noise: existing read-noise
  work is PR1084 (1049/1062/1084) and the wave-27 per-program agents
  above; no 1061 read-noise entry or folder existed before this one
  (own folders verified absent 2026-12-14). Other 1061 neighbours are
  distinct observables (muse_1061psfspatial, muse_1061persistence,
  muse_1061cosmic, muse_1061hotpixels, muse_1061brightflux,
  muse_1061varnative, muse_1061orphan, muse_1061colvar, muse_1061ebls,
  muse_1061widebin, muse_1061pmroman, muse_1061flare, muse_1061nss,
  muse_1061alert4): none measures per-detector pixel-scale noise
  covariance. STOP-if-duplicate is NOT triggered: same estimator family
  by design, disjoint program, filters and exposure times (1061 imaging
  exptimes 151.80-224.54 s), question = per-detector/filter pixel-noise
  census of 1061 itself.

## Audit outcome (schema only, before freezing)
Inherited from the PR1084 schema audit (same release, re-checked here by
00_audit.py on 1061 frames before measurement, headers/array inventories
only, no pixel values read): L2 _cal.asdf per detector-exposure retains
data/dq/dq2/err/var_poisson/chisq/dumo (4088x4088), amp33 and
border_ref_pix_* arrays; no var_rnoise array; header carries
exposure_time, conversion_megajanskys, pixel_area; no per-amplifier
mapping of the 4088x4088 cal grid is documented, so per-amplifier claims
are NOT supported. Row/column bands are spatial bands only, never
amplifiers. Primary estimators are therefore within-exposure (128-px
block-median detrending, neighbouring-pair differences), needing no
cross-exposure alignment; cross-exposure same-sky pixel differences are
NOT used (sample pointings/dithers differ). err/var_poisson comparison
is secondary only, under the frozen units check below.

## Question and claim discipline
Per-detector pixel-to-pixel robust sigma in source-masked blank regions
of program 1061, lag-1 (primary) and lag-2 (diagnostic) row/column
correlation, robust pair-difference sigmas, per-detector and per
row/column-band tables, scaling with filter/exposure time, and the
pipeline err/var_poisson comparison. Instrumental measurement ONLY; no
astrophysical population claim and no source claimed (so no
latent-image source gate applies; the persistence mask below is still
applied). The total blank-pixel sigma contains sky photon noise (+dark),
any read noise and any pipeline-introduced correlation; it is NOT
equated with electronic read noise. The err/var_poisson comparison is
"consistent with a common unit" iff the aggregate median
err/global-sigma ratio lies in [0.8, 1.25]; otherwise it is reported as
unit-inconsistent and no read-noise decomposition is claimed from it.
Anomalous detectors/frames are reported as observed values under frozen
flags, not attributed to a hardware cause.

## Sample (frozen algorithm; 1061 adaptation stated)
Program 1061 only, from data/index/exposures_1061.csv (126 exposures).
Imaging filters only: F062, F106, F146, F158, F213. GRISM excluded (not
an imaging filter; stated scope limit) and PRISM excluded as in PR1084.
Per imaging filter: first quality-OK exposure on the earliest date;
plus first quality-OK exposure on the latest date ONLY if that date
differs from the earliest date (single-date filters contribute one tier
only, no duplicate exposure; adaptation as in muse_bulgereadnoise).
Detectors: earliest tier all 18 (wfi01..wfi18); latest tier
wfi01,wfi04,wfi07,wfi10,wfi13,wfi16. Expected from the index (counts
only, checked before freezing): F062 two dates 2026-10-26/27 (24
det-exp), F106/F146/F158 single date 2026-10-27 (18 each), F213 single
date 2026-10-26 (18) = 96 detector-exposures, 6 exposures. Manifest
script (01_manifest.py) lists deviations; none patched silently.
Exposure times per filter from index: F062 224.54 s, F106/F158/F213
192.91 s, F146 151.80 s; exptime always taken per exposure from
index/header, never assumed.

## Units (frozen; PR1084)
SB [nJy/arcsec^2] = data_cal * conversion_megajanskys * 1e15/206264.806^2
per frame. err converted by the same factor; var_poisson by factor^2.
Pixel scale 0.1092 arcsec/px (mask radii only).

## Masking (frozen; identical to PR1084)
1. data finite; 2. dq==0 and dq2==0;
3. outside L4 catalogue mask: disc per source by AB mag from psf_flux
   (m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2, else 0.8 arcsec)
   UNION bbox expanded by 2 px;
4. persistence: 2.0 arcsec discs around m<19 sources in the L4 catalogue
   of the immediately preceding exposure of program 1061 on the same
   detector (largest start before this exposure, any filter; if
   unfetchable, flag persist_unknown, no discs, frame stays). Added-pixel
   count recorded.
5. Two symmetric robust clipping passes (median +/-5*1.4826*MAD,
   recomputed).
Satellite trails not explicitly masked (stated limitation; clipping +
coverage cuts are the mitigation).
BADQ (frozen): frac_base<0.20 or kept 128-px blocks<100 => listed,
excluded from group medians. No frame excluded for its noise value.

## Estimators (frozen; PR1084 incl. Amendment 1)
Trim to 3968x3968 (31x128 blocks/side). Block kept if usable
coverage>=0.50 and n>=1000 usable px. Residual r = pixel - its block
median.
- sigma_global: 1.4826*MAD of clipped usable pixels (whole detector, SB).
- sigma_hp: 1.4826*MAD of r over usable pixels in kept blocks.
- sigma_blockmed: median over kept blocks of block robust sigma.
- Lag-1 row/col: neighbouring pairs at offset +1, even-start stride-2
  pairs (Amendment 1), both usable, same block. Pearson rho_row/rho_col
  on r pairs; pair-difference robust sigma
  sigma_diff = 1.4826*MAD(r2-r1)/sqrt(2);
  rho_fromdiff = clip(1 - sigma_diff^2/sigma_hp^2, -1, 1).
- Lag-2 row/col: same at offset +2 (diagnostic).
- Bands: 8 row bands and 8 column bands over the trimmed grid (496 px
  each): per band sigma_hp, rho_row, rho_col, sigma_diff row/col.
- Pipeline comparison: err_med_SB, sqrt(median var_poisson)_SB,
  excess_var_paired = median(err_cal^2 - var_poisson_cal)*factor^2 over
  usable pixels on an every-4th-pixel grid (Amendment 1), implied excess
  sigma = sqrt(max(excess_var_paired,0)) with signed variance kept as a
  column. Secondary only (units check above).
Aggregation: medians/MADs over frames per filter (and tier split), per
detector (normalised within exposure), never pooled pixels. Scaling
reported descriptively: group-median correlations of sigma_hp etc. with
exptime, level and sqrt(level/exptime); no physical read+photon
decomposition claimed from scaling alone.

## Controls (frozen; computed in the same pass)
C1 Shuffled-pixel null: r permuted among usable kept-block positions
   (seed 20261214+17*frame_index+1), identical lag-1/diff estimators.
   Expectation |rho| ~ 0.
C2 Synthetic white Gaussian field: Normal(0, sigma_hp) on the same
   usable positions (seed +2), identical estimators. Expectation rho~0
   and sigma_diff ~= sigma_hp.
C3 Detector-label permutation null (summary stage): within each
   filter/tier group, detector labels shuffled among frames 999x
   (seed 20261214); null of per-detector spread (std of per-detector
   medians / group median) for sigma_hp and rho_row. A detector is
   flagged anomalous only if its within-exposure-normalised median
   ratio deviates >10% from 1 AND observed spread exceeds the 99th
   percentile of the permutation null. Flags descriptive.
C4 Planted synthetic through the identical estimator (03_planted.py,
   before the real run in run_all): (i) white-only field sigma=300 must
   give |rho_row|,|rho_col| <=0.05 and sigma_diff/sigma_hp in [0.9,1.1];
   (ii) separable-smoothed field (white 300 convolved [1,2,1]/4 in both
   axes, twice) must give rho_row>0.25, rho_col>0.25,
   sigma_diff/sigma_hp <0.9, shuffled version |rho|<=0.05. Failure
   voids any correlation claim and is reported.
C5 Earliest/latest tier split per filter tabulated side by side (only
   F062 has two tiers in 1061; stated, not patched).

## Anomaly flags (frozen, descriptive only)
Frame: robust |z|>5 within its filter group (median/MAD over frames)
for sigma_hp or rho_row. Detector: C3 rule. Filter/exposure outliers
read from the per-filter table, not flagged ad hoc.

## Machine discipline
On kurn only, 1 computing worker. Gates: wait while 1-min load >=40
before compute steps, never start at >=48. nice -n 19 ionice -c3;
OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1 in shell and at top of every
script before numpy import. No process >20 GB. Range reads only; no
frames/catalogues retained. Gated launcher re-reads load at launch and
refuses at >=40.

## Deliverables
00_audit.py, 01_manifest.py, 02_measure.py, 03_planted.py,
04_summary.py (per-detector, per-filter, permutation, scaling tables +
2 figures <=150KB each), 05_make_entry.py (draft entry with claim:,
reproduce: naming EVERY staged file, images.figure), run_all.sh,
run_gated.sh, l3io.py, this RULES.md. Draft staged <=95 files, <4 MB,
<=500KB/file, <=150KB/image; stage script enforces limits and the
leftover-path test (if-grep form), planted-bad-file dry run must trip
it; offline validator (skydex_repo/scripts/check_finding.py --offline)
exit 0 on the scratch staging. Figures viewed by the agent. HANDOFF.md
in work/muse_1061readnoise/ kept current.
Credit exactly: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
