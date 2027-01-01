# muse_m13readnoise - M13 (program 1055) stare read-noise / correlated-noise measurement - FROZEN RULES

Frozen 2026-12-14, BEFORE any pixel-noise sigma, lag correlation, err or
var_poisson value was computed for program 1055 in this search. The only
1055 data examined before freezing are (a) the exposure index table
(data/index/exposures_1055.csv: times, filters, dither modes, exposure
times, pointings) and (b) a schema-only audit (00_audit.py, headers and
array inventories only, no pixel values read) of the first NONE-dither
F146 stare exposure of each block on wfi01.

Read at freeze time: AGENTS_COMMON.md on kurn (newest dated sections),
progress-muse.md tail (2026-12-14: this agent launched wave 27;
"your M13 1055 stare only" brief), PLAN_BACKGROUND.md (house credit,
staging limits, claim:/reproduce:/images.figure requirements), and the
PR1084 read-noise entry skydex/muse_readnoise/roman-commissioning-detector-pixel-noise-measurement/
with code/muse_readnoise/RULES.md and its Amendment 1 (2026-12-13).
That entry is the frozen method mirrored here.

## Dedup vs PR1084 read-noise (checked 2026-12-14)
- PR1084 entry (code/muse_readnoise): programs 1049, 1062, 1084 only;
  per filter first OK exposure on earliest and latest dates; 312
  detector-exposures; earliest tier all 18 detectors, latest tier a
  6-detector subset. No program 1055 exposure is in that sample, and no
  date-stability comparison at fixed filter/exposure time/pointing is
  made there (its tier split crosses filters, exposure times and
  pointings).
- This search is restricted by design to program 1055 (M13), F146,
  dither NONE (the stare), both stare blocks. Its new question is
  per-detector estimator stability between the two stare blocks about
  33 days apart at identical filter (F146), exposure time (66.41 s) and
  essentially identical pointing, plus the within-block trend over the
  stare index. Same estimators, crowded-field masking, fresh sample.
- Novelty checks 2026-12-14: local Skydex index (work/skydex_index/findings.csv)
  grep for read-noise/correlated-noise/pixel-noise and for 1055 noise
  entries: no read-noise entry and no 1055 noise entry (the 1055 index
  rows are variable/transit/flare/BLS searches, not noise measurements);
  gh PR title searches "read-noise" and "1055 noise" on macrogrants/skydex:
  no hits returned. No other muse_m13readnoise folder existed on kurn
  (wave-27 launch note in progress-muse.md says folders verified absent).
STOP condition (duplicate) is NOT triggered.

## Audit outcome (schema only, already run; identical to PR1084 audit)
On one oct and one nov first-stare wfi01 _cal.asdf (00_audit.log):
arrays at 4088x4088: data (float32), dq, dq2 (uint32), err (float16),
var_poisson (float16), chisq, dumo (float16); plus amp33 ([5,4096,128]
uint16; 5 reads in the 66.41 s frame) and border_ref_pix_* arrays.
No var_rnoise array in L2. Header meta exposure_time 66.41188 s both
blocks. CRDS log lines name gain/readnoise reference files, but no
per-amplifier mapping of the 4088x4088 cal grid is documented in the
header. => Per-amplifier claims are NOT supported on-disk. Row/column
bands are spatial bands only, never amplifiers (as in PR1084).
Estimator choice frozen: within-exposure estimators primary (128-px
block-median detrended robust sigma, neighbouring pair differences,
lag-1/2 correlations), exactly as PR1084 including its Amendment 1
(even-start stride-2 pairs, float32 medians, err/var_poisson medians on
an every-4th-pixel grid). These need no cross-exposure alignment; the
stare blocks drift by of order a pixel per exposure (muse_m13persistence
probe, read at freeze time), so detector-pixel differences across
exposures would mix displaced sky structure and are NOT used as primary.
err/var_poisson ARE retained: secondary pipeline comparison only, under
the frozen units check below.

## Question and claim discipline
Per-detector pixel-to-pixel robust sigma in source-masked blank regions
of the crowded M13 field, lag-1 row/column correlation, and their
stability (a) between the two stare blocks (oct 2026-10-02 vs
nov 2026-11-04/05) and (b) within a block versus stare index, in the
1055 F146 stare only. Instrumental measurement ONLY. NO astrophysical
population claim. The total blank-pixel sigma is NOT equated with
electronic read noise: in blank pixels it contains photon noise from sky
(+dark) and any pipeline-introduced correlation. The err/var_poisson
comparison is the only read-noise decomposition attempted, and only
under the frozen units verdict: aggregate median err/global-sigma ratio
is "consistent with a common unit" iff it lies in [0.8, 1.25]; otherwise
the comparison is reported as unit-inconsistent and no decomposition is
claimed from it. Anomalous detectors/frames are reported as observed
values under frozen flags, not attributed to a hardware cause. No
source is claimed, so the latent-image source test does not apply as a
source gate; the PR1084 persistence mask (below) is still applied.

## Sample (frozen algorithm)
Program 1055 only. Filter F146 only. Dither NONE only (the stare;
BOXGAP4_1 opening mosaics and all other filters excluded). Quality OK
only. Two blocks by start date: oct = 2026-10-02; nov = start >=
2026-11-04 (spans 2026-11-04/05, as in muse_m13persistence).
Within each block, stare exposures sorted by start; frozen stare
indices [0, 120, 240, 360, 480, 600, last]. All 18 detectors
(wfi01..wfi18) at every sampled exposure, both blocks (identical
detector set per block, unlike PR1084's latest-tier subset).
Index-table expectation (metadata only): oct NONE count 720, nov NONE
count 728, giving 7+7 exposures and 252 detector-exposures; the
manifest script lists any deviation and nothing is patched silently.
date = start date of the exposure; block = oct/nov; exptime taken from
the index/header per exposure, never assumed. Stare index = position
within the block NONE sequence.

## Units (frozen; skybg Amendment 3 / PR1084)
SB [nJy/arcsec^2] = data_cal * conversion_megajanskys * 1e15/206264.806^2,
per frame. err converted by the same factor; var_poisson by factor^2.
Raw-frame exptime and conversion tabulated per frame. Pixel scale
0.1092 arcsec/px (mask radii only).

## Masking (frozen; identical to PR1084/muse_diffusebg)
1. data finite; 2. dq==0 and dq2==0;
3. outside L4 catalogue mask: disc per source by AB mag from psf_flux
   (m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2, else 0.8 arcsec)
   UNION bbox expanded by 2 px;
4. persistence: 2.0 arcsec discs around m<19 sources in the L4 catalogue of
   the immediately preceding exposure of program 1055 on the same
   detector (largest start before this exposure, any filter/dither; if
   unfetchable, flag persist_unknown, no discs, frame stays). Added-pixel
   count recorded.
5. Two symmetric robust clipping passes (median +/-5*1.4826*MAD, recomputed).
Satellite trails not explicitly masked (stated limitation; clipping +
coverage cuts are the mitigation).
Crowded-field note (frozen, no extra cut): M13 is dense, so base
coverage frac_base and kept-block counts are expected to be lower,
especially near the core. BADQ (frozen): frac_base<0.20 or kept 128-px
blocks<100 => listed, excluded from group medians. No frame excluded for
its noise value. Per-detector median frac_base is tabulated (coverage
diagnostic over ALL sampled frames including BADQ, labelled as such).

## Estimators (frozen; identical to PR1084 incl. its Amendment 1)
Trim to 3968x3968 (=31x128 blocks/side). Block = 128x128 px tiles from
origin. Block kept if usable coverage>=0.50 and n>=1000 usable px.
Block median and block robust sigma per kept block.
Residual r = pixel - its block median.
Per frame PRIMARY quantities: sigma_global (1.4826*MAD of clipped usable
pixels, whole detector, SB); sigma_hp (1.4826*MAD of r over usable
pixels in kept blocks); sigma_blockmed (median over kept blocks of block
robust sigma); lag-1 and lag-2 row/col Pearson rho on r neighbouring
pairs (even-start stride-2 pairs, same block) and robust pair-difference
sigma sigma_diff = 1.4826*MAD(r2-r1)/sqrt(2); rho_fromdiff =
clip(1 - sigma_diff^2/sigma_hp^2, -1, 1) at lag 1.
Bands: 8 row bands and 8 column bands over the trimmed grid (496 px
each): per band sigma_hp, rho_row, rho_col, sigma_diff_row/col.
Pipeline comparison: err_med_SB, sqrt(median var_poisson)_SB,
excess_var_paired = median(err_cal^2 - var_poisson_cal)*factor^2 over
usable pixels on an every-4th-pixel grid, implied_excess_sigma =
sqrt(max(excess,0)) (signed excess variance kept as a column).
Aggregation: medians/MADs over frames, never pooled pixels.
Per-detector quantities use within-exposure normalisation (frame value /
median over detectors of the same exposure).

## Controls (frozen; computed in the same pass / summary stage)
C1 Shuffled-pixel null: r values permuted among usable kept-block
   positions (seed 20261214+17*frame_index+1), identical lag-1/diff
   estimators. Expectation: |rho| must vanish (~0).
C2 Synthetic white Gaussian field: Normal(0, sigma_hp) on the same usable
   positions (seed +2). Expectation: rho~0 and sigma_diff ~= sigma_hp.
C3 Detector-label permutation null (summary): within each block,
   detector labels shuffled among frames 999x (seed 20261214); null of
   the spread (std of per-detector medians / group median) for
   sigma_hp_norm and rho_row. A detector is flagged anomalous only if
   its within-exposure-normalised median ratio deviates >10% from 1 AND
   the observed spread exceeds the 99th percentile of the permutation
   null. Descriptive flag only.
C4 Planted synthetic through the identical estimator (03_planted.py, run
   before the real measurement): (i) white-only field sigma=300 must give
   |rho_row|,|rho_col| <=0.05 and sigma_diff/sigma_hp in [0.9,1.1];
   (ii) separable-smoothed field (white 300 convolved [1,2,1]/4 in both
   axes, applied twice) must give rho_row>0.25 and rho_col>0.25 and
   sigma_diff/sigma_hp <0.9, with its shuffled version |rho|<=0.05.
   Failure voids any correlation claim and is reported.
C5 Block split: oct vs nov tabulated side by side (the date-stability
   comparison; replaces PR1084's earliest/latest tier split).
D1 Date-stability permutation (summary, new here): per detector, block
   labels permuted among that detector's good frames 999x (seed
   20261214); null distribution of |log10(median sigma_hp_norm nov /
   median sigma_hp_norm oct)|. A detector is flagged date-unstable iff
   its normalised block-median ratio is outside [0.9, 1.1] AND its
   observed |log10 ratio| exceeds the 99th percentile of its own
   permutation null. Descriptive flag only; all ratios tabulated
   regardless.
D2 Within-block trend (summary, descriptive only, no gate): Pearson r
   between stare index and the per-exposure median sigma_hp_sb over
   good detectors, per block, and between stare index and median level.

## Anomaly flags (frozen, descriptive only)
Frame: robust |z|>5 within its block (median/MAD over good frames of the
block) for sigma_hp or rho_row. Detector: C3 rule. Date-unstable: D1
rule. No other flags.

## Machine discipline (brief overrides; kurn only)
This brief: on kurn only, NO Mac compute. 1 computing worker. Gates:
wait while 1-min load >=40 before a compute step; never start at >=48.
nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1 in shell
and at top of every script before numpy import. No process >20 GB.
Range reads only; no frames/catalogues retained on disk.

## Deliverables
00_audit.py (schema-only, already run), 01_manifest.py, 02_measure.py
(frames.csv, bands.csv), 03_planted.py (planted.csv), 04_summary.py
(per-block, per-detector, coverage, date-stability, trend, permutation
and control tables + 2 figures <=150KB each), 05_make_entry.py (draft
entry with claim:, reproduce: naming EVERY staged file, images.figure),
run_all.sh, run_gated.sh (gate: launch only while load1 <40, nothing at
>=48), l3io.py copy. Draft staged <=95 files, <4 MB, <=500KB/file,
<=150KB/image; staging script enforces limits and the leftover-path
test (if-grep form), planted-bad-file dry run must trip it; offline
validator (skydex_repo/scripts/check_finding.py) exit 0 on a scratch
staging. HANDOFF.md in work/muse_m13readnoise/ kept current.
Credit exactly: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
