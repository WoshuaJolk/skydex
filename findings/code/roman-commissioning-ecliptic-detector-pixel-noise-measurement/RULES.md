# muse_eclipticreadnoise - ecliptic (1020/1083) read-noise / correlated-noise measurement - FROZEN RULES

Frozen 2026-12-14, BEFORE any pixel-noise sigma, lag correlation, err or
var_poisson value was computed for programs 1020/1083 in this search. Only
metadata were examined before freezing: exposure indexes (counts, filters,
dates, exposure times in data/index/exposures_1020.csv and
work/transients/followup/CT1_third_roman_visits.csv), directory listings and
the predecessor documents below. No data pixel value of the analysis sample
had been looked at when this file was written. The schema audit
(00_audit.py, headers and array inventories only, no pixel values) is run
after this freeze and before the measurement worker, as in muse_kepreadnoise.

Read at freeze time: AGENTS_COMMON.md on kurn; progress.md (pause state) and
progress-muse.md tail (2026-12-14 wave 27/28 launches: this agent is the
wave-28 eclipticreadnoise refill, folders verified absent, gates wait at
load>=40, never start at >=48, 1 worker); PLAN_BACKGROUND.md (own folders
code/muse_eclipticreadnoise/, work/muse_eclipticreadnoise/,
skydex/muse_eclipticreadnoise/; house credit; staging limits; claim:/
reproduce:/images requirements); and the completed PR1084 work in full:
code/muse_readnoise/RULES.md, RULES_AMENDMENT_1_2026-12-13.md,
work/muse_readnoise/HANDOFF.md, its staged entry
roman-commissioning-detector-pixel-noise-measurement (programs
1049/1062/1084), and its code. Wave-27 siblings checked for dedup:
muse_bulgereadnoise (1054 only), muse_kepreadnoise (1087 F146 only),
muse_m13readnoise (1055 F146 stare only). Estimators, masking, controls and
flags below mirror PR1084 (as amended) unless an ecliptic-specific
adaptation is stated here.

## Dedup vs PR1084 and wave-27/28 read-noise searches (checked first, 2026-12-14)
- PR1084 (muse_readnoise): programs 1049/1062/1084 only (deep fields),
  312 detector-exposures, exposure times 60.09/294.11/306.76/407.96/600.87 s.
  No 1020 or 1083 frame is in that sample. Headline for the record only
  (not reused as a measurement here): median sigma_hp 322 nJy/arcsec^2,
  lag-1 rho row 0.04109/col 0.03649, err/sigma 0.973, no detector >10%
  anomalous.
- Wave-27 read-noise siblings: muse_bulgereadnoise = program 1054 only;
  muse_kepreadnoise = program 1087, F146, 28.46 s only; muse_m13readnoise =
  program 1055, F146 stare, 66.41 s only. All disjoint from 1020/1083.
  Wave-28 siblings (1061/1007/1043/lmc readnoise) likewise per-program.
- Skydex index (work/skydex_index/findings.csv) grep -i
  "read-noise|correlated-noise|pixel-noise": no ecliptic (1020/1083)
  read-noise entry. code/muse_* grep for ecliptic read-noise: no files.
  No muse_eclipticreadnoise folder existed on kurn before this freeze.
- This search is restricted by design to programs 1020 and 1083 ONLY. Its
  new questions, none answerable from PR1084 or the wave-27 siblings:
  (a) per-detector pixel noise in the two ecliptic fields themselves;
  (b) the 1020 paired exposure-time contrast at each filter (120.17387 s
  on 2026-11-29 vs 306.75962 s on 2026-09-15..2026-11-01), reported per
  filter, never as a pooled-across-exposure-time median; (c) the 1083
  294.10974 s values in the same estimator, comparable to the 1020
  306.75962 s rung at similar exposure time but a different field/epoch.
  No number, frame or pooled median from PR1084 is reused here; PR1084
  numbers may be quoted only as labelled literature comparison.
STOP-if-duplicate is NOT triggered: same estimator family by design,
disjoint programs/filters/exposure-times/epochs.

## Audit outcome (schema; inherited from PR1084, re-verified by 00_audit.py)
L2 _cal.asdf per detector-exposure (4088x4088): data (float32), dq, dq2
(uint32), err (float16), var_poisson (float16), chisq, dumo (float16); plus
amp33 and border_ref_pix_* arrays. No var_rnoise array in L2. Header carries
exposure_time, conversion_megajanskys, pixel_area. No per-amplifier mapping
of the cal grid is documented on disk => row/column bands are spatial bands
only, never amplifiers; no per-amplifier claim. Primary estimators are
within-exposure (128-px block-median detrending + neighbouring-pair
differences); they need no cross-exposure alignment. Sampled exposures have
different pointings/dithers, so same-sky cross-exposure pixel differences
do NOT exist for this sample without resampling and are not used. err/
var_poisson are retained: secondary pipeline comparison only, under the
frozen units check below (per-frame median_err_SB/sigma_global_SB tabulated
in aggregate; if not near unity the err comparison is reported as
unit-inconsistent and no read-noise decomposition is claimed from it).

## Question and claim discipline
Per-detector (and per-row/column-band) pixel-to-pixel robust sigma in
source-masked blank regions, lag-1 (lag-2 diagnostic) row/column
correlation, pair-difference sigma, and scaling with filter and exposure
time, in programs 1020 and 1083. Instrumental measurement/limits ONLY. NO
astrophysical population claim. The total blank-pixel sigma is NOT equated
with electronic read noise: it contains photon noise from sky (+dark) and
any pipeline-introduced correlation. The err/var_poisson comparison is the
only read-noise decomposition attempted, and only under the units check.
Anomalous detectors/filters/exposures are reported as observed values under
frozen flags, not attributed to a hardware cause.
POOLING RULE (brief-specific): primary groups are
(program, filter, exposure_time, tier). No median, spread, anomaly flag or
scaling correlation pools frames across different exposure times. Within an
exposure-time group the two tiers are tabulated side by side; a
within-group tier-pooled median may be quoted only alongside both tier
medians. Detector anomaly normalisation (within-exposure ratio) is computed
per exposure, then aggregated only within (program, filter, exposure_time).
Cross-exposure-time comparisons are paired by (program, filter) (1020:
120 s vs 307 s) or descriptive correlations over group medians, labelled.

## Sample (frozen algorithm; PR1084 design adapted to eclipse groups)
Sources: program 1020 from data/index/exposures_1020.csv (420 exposures,
quality column present); program 1083 from
work/transients/followup/CT1_third_roman_visits.csv rows with prog==1083
(the 1087-style index used by muse_kepreadnoise; no exposures_1083.csv
exists; limitation stated in the entry). Groups are
(program, filter, exptime) with exptime taken per exposure from the index,
PRISM excluded (none present in these programs). Per group: first OK
exposure on the earliest date and first OK exposure on the latest date for
that group (1083/CT1 rows have no quality column: first row that date in
start order). If earliest and latest select the same exposure, it is
measured once as tier "earliest" and no duplicate latest tier is made.
Detectors: earliest tier all 18 (wfi01..wfi18); latest tier the frozen
6-detector subset wfi01,wfi04,wfi07,wfi10,wfi13,wfi16 (PR1084 design).
Expected groups (from index metadata only): 1020: 7 filters
(F062,F087,F106,F129,F158,F184,F213) x 306.75962 s (2026-09-15..2026-11-01,
two tiers) and 7 x 120.17387 s (all 2026-11-29, single tier); 1083: 5
filters (F062,F106,F146,F158,F213) x 294.10974 s, of which F062/F213 fall
on the single CT1 date 2026-10-08 (single tier) and F106/F146/F158 span
2026-09-30..2026-10-08 (two tiers). Expected 402 detector-exposures,
29 exposures. The manifest script prints every group/tier/ndet and lists
deviations; none are patched silently - a different count is reported with
its reason in HANDOFF/entry.

## Units (frozen; PR1084 / skybg Amendment 3)
SB [nJy/arcsec^2] = data_cal * conversion_megajanskys * 1e15/206264.806^2,
per frame. err converted by the same factor; var_poisson by factor^2.
Raw-frame exptime and conversion tabulated per frame (header_exptime also
tabulated; sample exptime from the index). Pixel scale 0.1092 arcsec/px
(mask radii only).

## Masking (frozen; identical to PR1084/muse_kepreadnoise)
1. data finite; 2. dq==0 and dq2==0;
3. outside L4 catalogue mask: disc per source by AB mag from psf_flux
   (m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2, else 0.8 arcsec)
   UNION bbox expanded by 2 px;
4. persistence: 2.0 arcsec discs around m<19 sources in the L4 catalogue of
   the immediately preceding exposure of the same program on the same
   detector (largest start before this exposure in that program index, any
   filter; if unfetchable, flag persist_unknown, no discs, frame stays).
   Added-pixel count recorded. NOTE: for 1083 the preceding exposure is the
   preceding CT1-index row (visit-index subset), stated limitation.
5. Two symmetric robust clipping passes (median +/-5*1.4826*MAD, recomputed).
Satellite trails not explicitly masked (stated limitation; clipping +
coverage cuts are the mitigation).
BADQ (frozen): frac_base<0.20 or kept 128-px blocks<100 => listed, excluded
from group medians. No frame excluded for its noise value.

## Estimators (frozen; PR1084 including its Amendment 1)
Trim to 3968x3968 (=31x128 blocks/side). Block = 128x128 px tiles from
origin. Block kept if usable coverage>=0.50 and n>=1000 usable px. Block
median and block robust sigma per kept block. Residual r = pixel - its block
median. Per frame PRIMARY quantities:
- sigma_global: 1.4826*MAD of clipped usable pixels (whole detector, SB).
- sigma_hp: 1.4826*MAD of r over usable pixels in kept blocks.
- sigma_blockmed: median over kept blocks of block robust sigma.
- Lag-1 row (col): neighbouring pairs at offset +1 in x (y), both usable,
  same block (Amendment-1 even-start stride-2 pairs). Pearson rho_row/
  rho_col on r pairs; robust pair-difference sigma
  sigma_diff = 1.4826*MAD(r2-r1)/sqrt(2);
  rho_fromdiff = clip(1 - sigma_diff^2/sigma_hp^2, -1, 1) (robust-sigma
  based, labelled as such).
- Lag-2 row/col: same at offset +2 (diagnostic).
- Bands: 8 row bands and 8 column bands (496 px each): per band sigma_hp,
  rho_row, rho_col, sigma_diff_row/col.
- Pipeline comparison: err_med_SB, sqrt(median var_poisson)_SB,
  excess_var_paired = median(err_cal^2 - var_poisson_cal)*factor^2 over
  usable pixels (every-4th-pixel grid, Amendment 1), implied_excess_sigma =
  sqrt(max(excess_var_paired,0)) with signed variance kept as a column.
Aggregation: medians/MADs over frames within (program, filter, exptime,
tier) and within (program, filter, exptime) with tiers shown; per-detector
within-exposure-normalised ratios aggregated only within
(program, filter, exptime); never pooled pixels; never pooled across
exposure times. Scaling reported descriptively: 1020 paired 120 s vs 307 s
contrast per filter; group-median correlations of sigma_hp with
sqrt(level/exptime) and with exptime computed in summary and labelled
descriptive; no physical read+photon decomposition claimed from scaling.

## Controls (frozen; computed in the same pass)
C1 Shuffled-pixel null: r permuted among usable kept-block positions
   (seed 20261214+17*frame_index+1), identical lag-1/diff estimators.
   Frozen expectation: |rho| must vanish (~0); real rho credited only where
   it exceeds shuffle by the reported amounts.
C2 Synthetic white Gaussian field: Normal(0, sigma_hp) on the same usable
   positions (seed +2), identical estimators. Expectation: rho~0 and
   sigma_diff ~= sigma_hp (input sigma recovered within 5% in median).
C3 Detector-label permutation null (summary stage): within each
   (program,filter,exptime) group, detector labels shuffled among frames
   999x (seed 20261214); null distribution of the spread (std of
   per-detector medians / group median) for sigma_hp and rho_row. Observed
   per-detector spread reported against this null; a detector flagged
   anomalous only if its within-exposure-normalised median ratio deviates
   >10% from 1 AND the observed spread exceeds the 99th percentile of the
   permutation null. Flags are descriptive.
C4 Planted synthetic through the identical estimator (03_planted.py, run
   before the real measurement in run_all): (i) white-only field sigma=300
   must give |rho_row|,|rho_col| <=0.05 and sigma_diff/sigma_hp in
   [0.9,1.1]; (ii) separable-smoothed field (white 300 convolved [1,2,1]/4
   in both axes, applied twice) must give rho_row>0.25 and rho_col>0.25 and
   sigma_diff/sigma_hp <0.9, with its shuffled version |rho|<=0.05.
   Failure of (i) or (ii) voids any correlation claim and is reported.
C5 Earliest/latest tier split per (program,filter,exptime) tabulated side
   by side.

## Anomaly flags (frozen, descriptive only)
Frame: robust |z|>5 within its (program,filter,exptime,tier) group
(median/MAD over frames) for sigma_hp or rho_row. Detector: C3 rule above,
evaluated within (program,filter,exptime). No ad-hoc flags.

## Machine discipline (brief-specific gates override older text)
1 computing worker. Run ONLY on kurn (NO Mac compute). Check 1-min load
before launch: wait while load>=40, never start at >=48 (gated launcher
re-reads the load at launch and exits 75 when closed). nice -n 19 ionice -c3;
OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1 in shell and at top of every script
before numpy import. No process >20 GB. Range reads only; no frames or
catalogues retained. Delete nothing else owned by other agents.

## Deliverables
00_audit.py (schema-only audit), 01_manifest.py, 02_measure.py (frames.csv,
bands.csv), 03_planted.py (planted.csv/log), 04_summary.py
((program,filter,exptime,tier) tables, per-detector, band, control,
detector-permutation, paired-exposure-time and scaling tables + 2 figures,
<=150KB each, every panel viewed), 05_make_entry.py (draft entry with
claim:, reproduce: naming EVERY staged file, images.figure), run_all.sh,
run_gated.sh, l3io.py copy. Draft staged <=95 files, <4 MB, <=500KB/file,
<=150KB/image; staging script enforces the limits and the leftover-path
test (if-grep form), with a planted-bad-file dry run that must trip it;
offline validator (skydex_repo/scripts/check_finding.py --offline) exit 0
on the scratch staging. HANDOFF.md in work/muse_eclipticreadnoise/ kept
current.
Credit exactly: discoverer "@pmcao"; found_by
"@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by
Muse Ember 1.1 (AI agent) on the public products".
