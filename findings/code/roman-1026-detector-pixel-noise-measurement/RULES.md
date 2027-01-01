# muse_1026readnoise - program 1026 read-noise / correlated-noise measurement - FROZEN RULES

Frozen 2026-12-14 BEFORE any 1026 pixel-noise sigma, lag correlation, err or
var_poisson value was computed for this search. No noise statistic of the
1026 sample had been looked at when this file was written. Examined before
freezing: the 1026 exposure inventory only (bucket key counts from
data/index/keys.tsv; the sole row of data/index/exposures_1026.csv built
2026-12-14 by code/03_exposure_index.py 1026: exposure
r0102601001001001001_0001, F146, start 2026-10-23T04:04:00.853, exptime
101.19905 s, engineering quality OK; the muse_1026varnative and
muse_1026skyflat audit reports, which counted the same single exposure),
the PR1084 entry/method and its published summary numbers, and the
muse_1061readnoise RULES/code and wave-27 read-noise RULES (sample designs
only, no 1026 data).

Read at freeze time: AGENTS_COMMON.md, PLAN_BACKGROUND.md on kurn
(1 worker/agent; wait while 1-min load >=40, never start at >=48; own
folders code/muse_1026readnoise/, work/muse_1026readnoise/,
skydex/muse_1026readnoise/; house credit; staging limits; no Mac compute -
all execution on kurn), progress-muse.md tail (wave 30 launch of
muse_1026readnoise, audit-first), and in full the PR1084 work
(code/muse_readnoise/RULES.md, RULES_AMENDMENT_1_2026-12-13.md,
work/muse_readnoise/HANDOFF.md, programs 1049/1062/1084) plus the
muse_1061readnoise package (its RULES.md and scripts 00-05, l3io.py,
run_all.sh, run_gated.sh, stage script). Estimators, masking, controls and
flags below mirror PR1084 verbatim, including its Amendment 1 (even-start
stride-2 lag pairs, float32 medians, err/var_poisson medians on an
every-4th-pixel grid), unless a 1026-specific adaptation is stated here.
Such adaptations are forced by the single-exposure inventory and are
frozen here, before measurement; none is a post-hoc threshold change.

## Dedup (checked first, 2026-12-14)
- PR1084 (muse_readnoise): programs 1049/1062/1084 only (deep fields),
  per imaging filter first OK exposure on earliest and latest dates,
  earliest tier 18 detectors, latest tier a 6-detector subset, 312
  detector-exposures. No 1026 exposure is in that sample. PR1084 published
  numbers (median sigma_hp 322 nJy/arcsec^2 pooled; lag-1 rho row 0.0411,
  col 0.0365; err/sigma 0.973; no detector >10% anomalous) may be quoted
  only as labelled comparison, never reused as a measurement here.
- Wave-27/28 read-noise agents (same estimator family, disjoint programs):
  muse_bulgereadnoise (1054), muse_kepreadnoise (1087),
  muse_m13readnoise (1055), muse_1007readnoise (1007),
  muse_1043readnoise (1043), muse_1061readnoise (1061),
  muse_lmcreadnoise (1018), muse_eclipticreadnoise (ecliptic fields).
  This search is program 1026 ONLY; none of them measures a 1026 frame.
  Their RULES.md files were grepped for dedup only (2026-12-14).
- Other 1026 neighbours are distinct observables and measure no
  pixel-scale noise covariance: muse_1026psfspatial (published
  single-epoch PSF-width measurement), muse_1026varnative (scoped stop:
  one exposure, n=0 by construction for a time-series search),
  muse_1026brightflux, muse_1026cosmic, muse_1026hotpixels,
  muse_1026flare, muse_1026nss, muse_1026orphan, muse_1026widebin,
  muse_1026skyflat (large-scale flat patterns; needs repeat exposures,
  audit-first). Own folders verified absent on kurn 2026-12-14 before
  creation. STOP-if-duplicate is NOT triggered: same estimator family by
  design, disjoint program/filter/exposure time (1026: F146 only,
  101.19905 s), question = per-detector pixel-noise census of the sole
  1026 exposure itself.

## Exposure inventory audit and feasibility (schema/counts only, before freezing)
Bucket census for program 1026 (data/index/keys.tsv, grep 2026-12-14):
exactly ONE L2 exposure, r0102601001001001001_0001, F146, 18 detector
_cal.asdf files (wfi01..wfi18), 18 _wcs.asdf, 18 preview/thumb pairs;
L4: 18 per-detector-exposure _cat.parquet for that exposure plus 180
sky-cell catalogues; L3: 180 sky cells built from that same single cal
file set. No other exposure, filter, date or visit exists in the release
index for program 1026. The exposure index row (sole row) reads:
start 2026-10-23T04:04:00.853, mjd_mid 61336.17005826389, exptime
101.19905 s, quality OK, target (282.25, +38.33334).

Feasibility, frozen:
- FEASIBLE (primary): every PR1084 primary estimator is within-exposure
  (128-px block-median detrending, neighbouring-pair differences,
  per-detector and per-band tables, err/var_poisson comparison). The
  sample is therefore the 18 detector-exposures of the sole F146
  exposure. This is a measurement of that exposure only; no claim about
  other filters, exposure times, epochs or the program in general.
- NOT FEASIBLE, excluded by scope (stated, not patched, no statistic
  invented): filter/exptime scaling (one filter, one exptime; the
  scaling table is reported as not-applicable with ngroups=1);
  earliest/latest tier split (one date; single tier only);
  persistence-predecessor mask discs (no preceding 1026 exposure exists;
  persist_unknown for all frames, mask empty, added-pixel count 0);
  detector-label permutation null C3 of PR1084/1061 (with exactly one
  frame per detector label, permuting labels permutes the 18 values
  among labels and leaves the spread statistic unchanged for every
  permutation, so the null is degenerate; replaced by the frozen
  descriptive cross-detector rule under Anomaly flags below);
  epoch stability.
- If the manifest deviates from 18 detector-exposures (it must not,
  given the index), the deviation is listed, never patched silently.

Schema audit inherited from PR1084 (same release, re-checked here by
00_audit.py on 1026 frames before measurement, headers/array inventories
only, no pixel values read): L2 _cal.asdf per detector-exposure retains
data/dq/dq2/err/var_poisson/chisq/dumo (4088x4088), amp33 and
border_ref_pix_* arrays; no var_rnoise array; header carries
exposure_time, conversion_megajanskys, pixel_area; no per-amplifier
mapping of the 4088x4088 cal grid is documented, so per-amplifier claims
are NOT supported. Row/column bands are spatial bands only, never
amplifiers. Cross-exposure same-sky pixel differences are NOT used
(single exposure; no alignment exists to difference against).

## Question and claim discipline
Per-detector pixel-to-pixel robust sigma in source-masked blank regions
of the sole program 1026 exposure (F146, 101.19905 s), lag-1 (primary)
and lag-2 (diagnostic) row/column correlation, robust pair-difference
sigmas, per-detector and per row/column-band tables, and the pipeline
err/var_poisson comparison. Instrumental measurement ONLY; no
astrophysical population claim and no source claimed (so no
latent-image source gate applies; the persistence mask step below is
still applied and records persist_unknown). The total blank-pixel sigma
contains sky photon noise (+dark), any read noise and any
pipeline-introduced correlation; it is NOT equated with electronic read
noise. The err/var_poisson comparison is "consistent with a common unit"
iff the aggregate median err/global-sigma ratio lies in [0.8, 1.25];
otherwise it is reported as unit-inconsistent and no read-noise
decomposition is claimed from it. Anomalous detectors/frames are
reported as observed values under frozen descriptive flags, not
attributed to a hardware cause.

## Sample (frozen algorithm; 1026 adaptation stated)
Program 1026 only, from data/index/exposures_1026.csv (1 exposure).
Imaging filters only (GRISM/PRISM excluded as in PR1084; in fact F146 is
the only filter present). Algorithm mirrors PR1084/1061: per imaging
filter, first quality-OK exposure on the earliest date; plus first
quality-OK exposure on the latest date ONLY if that date differs (here
it does not, so one tier only, no duplicate exposure). Detectors:
earliest tier all 18 (wfi01..wfi18); latest tier wfi01,wfi04,wfi07,
wfi10,wfi13,wfi16 (not reached here). Expected from the index (checked
before freezing): F146 single date 2026-10-23, 18 detector-exposures,
1 exposure, exptime 101.19905 s taken per exposure from index/header,
never assumed. Manifest script (01_manifest.py) lists deviations; none
patched silently.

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
   of the immediately preceding exposure of program 1026 on the same
   detector (largest start before this exposure, any filter; if none
   exists or it is unfetchable, flag persist_unknown, no discs, frame
   stays). For 1026 no preceding exposure exists, so persist_unknown is
   expected for all 18 frames and added-pixel count 0. Recorded.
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
Aggregation: medians/MADs over the 18 detector-exposures (single
filter/tier group), per-detector values normalised within the exposure
(the exposure median), never pooled pixels. Scaling/fallbacks as frozen
under Feasibility above: no physical read+photon decomposition claimed.

## Controls (frozen; computed in the same pass)
C1 Shuffled-pixel null: r permuted among usable kept-block positions
   (seed 20261214+17*frame_index+1), identical lag-1/diff estimators.
   Expectation |rho| ~ 0.
C2 Synthetic white Gaussian field: Normal(0, sigma_hp) on the same
   usable positions (seed +2), identical estimators. Expectation rho~0
   and sigma_diff ~= sigma_hp.
C3 Detector-label permutation null of PR1084/1061: NOT APPLICABLE here
   (degenerate with one frame per detector; see Feasibility). Replaced
   by the frozen descriptive cross-detector flag below and by the
   per-band tables (each detector's 16 spatial bands are reported so a
   whole-detector offset can be distinguished from a localised band
   feature by eye in the tables/figure). No permutation p-value quoted.
C4 Planted synthetic through the identical estimator (03_planted.py,
   before the real run in run_all): (i) white-only field sigma=300 must
   give |rho_row|,|rho_col| <=0.05 and sigma_diff/sigma_hp in [0.9,1.1];
   (ii) separable-smoothed field (white 300 convolved [1,2,1]/4 in both
   axes, twice) must give rho_row>0.25, rho_col>0.25,
   sigma_diff/sigma_hp <0.9, shuffled version |rho|<=0.05. Failure
   voids any correlation claim and is reported.
C5 Tier split: not applicable (single date/tier; stated, not patched).

## Anomaly flags (frozen, descriptive only)
Detector (replaces PR1084 C3 rule): a detector is listed as a
"descriptive outlier" iff its within-exposure-normalised sigma_hp
(value / exposure median over the 18 detectors) deviates by more than
10% from 1 AND its robust z across the 18 detectors
((value - median) / (1.4826*MAD over detectors)) exceeds 3.5 in absolute
value. Both conditions frozen here. Descriptive only; no hardware cause.
Frame: robust |z|>5 across the 18 detectors of the single exposure
(median/MAD) for sigma_hp or rho_row, listed as observed values.
Filter/exposure outliers: not applicable (one filter, one exposure).

## Machine discipline
On kurn only (NO Mac compute), 1 computing worker. Gates: wait while
1-min load >=40 before compute steps, never start at >=48. nice -n 19
ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1 in shell and at top
of every script before numpy import. No process >20 GB. Range reads
only; no frames/catalogues retained. Gated launcher re-reads load at
launch and refuses at >=40 (exit 75, no launch).

## Deliverables
00_audit.py, 01_manifest.py, 02_measure.py, 03_planted.py,
04_summary.py (per-detector, single-group, band tables + 2 figures
<=150KB each), 05_make_entry.py (draft entry with claim:, reproduce:
naming EVERY staged file, images.figure), run_all.sh, run_gated.sh,
l3io.py, this RULES.md. Draft staged <=95 files, <4 MB, <=500KB/file,
<=150KB/image; stage script enforces limits and the leftover-path test
(if-grep form), planted-bad-file dry run must trip it; offline validator
(skydex_repo/scripts/check_finding.py --offline) exit 0 on the scratch
staging. Figures viewed by the agent. HANDOFF.md in
work/muse_1026readnoise/ kept current.
Credit exactly: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
