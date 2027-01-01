# muse_bulgeskyflat — large-scale sky-flat residual pattern, bulge program 1054 — FROZEN RULES

Frozen 2026-12-14 (kurn clock date), BEFORE any bulge background statistic
was computed for this search. What had been done at freeze time: read
AGENTS_COMMON.md, PLAN_BACKGROUND.md, progress.md / progress-muse.md tails,
and in full the muse_skyflat entry (PR1428), its RULES.md and HANDOFF.md;
read the HANDOFF summaries of muse_skybg, muse_skyslope, muse_diffusebg and
muse_starflat; inventory ONLY of the 1054 exposure index (counts by
filter/date, roll_ref range 269.6-271.6 deg, exposure times), of file
existence/sizes in work/bulge caches, and of skydex_repo findings file
names. No 1054 pixel value, block median, plane, residual map or pattern
statistic has been computed or viewed.

## Novelty gate (checked first, 2026-12-14) — PASS, duplicate stop NOT triggered
- muse_skyflat (PR1428, deep fields 1049/1062/1084): post-plane 2D mean-pattern
  reproducibility per (program,filter,detector) across dates, 3 of 214 maps
  pass. Explicitly deep fields only; program 1054 is not in its sample.
- muse_skybg (PR921): scalar sky LEVEL per program/filter/detector on deep
  fields + 1018; secondary gradient magnitude. No 2D pattern, no 1054.
- muse_skyslope (PR1054): PLANE component (bx,by) per detector-exposure on
  deep fields; first-order term only, no post-plane pattern, no 1054.
- muse_diffusebg: fluctuation POWER vs scale (scatter, not mean pattern),
  deep fields, plane-detrended per scale. Not 1054.
- muse_starflat (PR1076): multiplicative point-source sensitivity maps from
  catalogue photometry, deep fields. Different observable.
- All code/muse_bulge* folders present on disk (variable/cloud/persistence/
  cosmic/hotpixel/photometry searches by name and HANDOFF topics): none
  measures a post-plane sky-flat residual pattern in 1054.
- skydex_repo findings file names swept for flat/sky-background/sky-slope:
  only the sky-levels entry matches (the PR1428 skyflat entry exists on
  disk under skydex/muse_skyflat/ and was read in full). No 1054 sky-flat
  entry exists. This is a non-positional instrument measurement, so no
  cone search applies; the index was NOT rebuilt (read-only grep of the
  existing findings listing instead, recorded here).
Minimal possible overlap with PR1428 is method (same estimator family,
adapted below for crowding) applied to a disjoint program; if the
coordinator judges this duplicative, the STOP rule applies.

## Question (frozen)
After masking sources in L2 exposures of program 1054 (Galactic bulge,
crowded field) and removing each detector-exposure's scalar level and
plane (the skybg + skyslope terms), is there a reproducible large-scale
(arcminute-to-detector) residual background PATTERN per (filter,detector)
in the DETECTOR frame, repeating across exposures taken at different
pointings (subfields) and, where available, different dates? Passing maps
are flat-pattern MEASUREMENTS (candidate flat/stray residual systematics);
no astrophysical source, diffuse-background claim, or cause is claimed
under any outcome. No object is claimed; the UNKNOWN-OBJECTS table is
expected empty and the headline is the per-(filter,detector) verdict table.

Stated discrimination limit (from index metadata, pre-freeze): 1054 roll
angles span only ~2 deg (269.6-271.6) across the whole program, unlike the
deep fields (tens of degrees). Detector-frame reproducibility across
subfields therefore rests mainly on the pointing/subfield changes between
exposures (sky content on a detector changes; the detector does not), NOT
on large roll changes. A sky-fixed large-scale pattern rotated by <=2 deg
cannot be fully separated from a detector-fixed one by this test alone;
this limit is carried into the entry and no stronger claim is made.

## Sample (frozen algorithm, from data/index/exposures_1054.csv only)
- Program 1054 only; all 8 imaging filters (F062, F087, F106, F129, F146,
  F158, F184, F213); quality-OK exposures only (942 in the index).
- Per filter: 6 exposures. Dates for that filter sorted; slots allocated
  round-robin by date in chronological order (slot k -> date k mod
  n_dates). Within a (filter,date), drop the chronologically FIRST OK
  exposure (AGENTS_COMMON notes first exposures of some 1054 visits on
  2026-09-15/16 are trailed; dropping the first per date+filter is the
  mechanical guard), then pick the allocated number equally spaced in
  start order (linspace endpoints inclusive, de-duplicated; all if fewer).
- Expected (from index counts, pre-freeze): 48 exposures
  (6 per filter x 8), 864 detector-exposures, all 18 detectors.
  Deviations are reported by the manifest script, not patched.
- Frame quality (mechanical): BADQ if usable fraction after masking
  (pre-clip) < 0.10, or kept blocks < 100, or conversion metadata missing.
  (Threshold 0.10, not the deep-field 0.20: crowding adaptation frozen
  here, before any fraction was measured.) BADQ frames are listed and
  excluded from aggregates for that exposure/detector. No frame is
  excluded because of its residual values.

## Per-frame estimator (frozen; skyflat estimator with crowded adaptations)
- L2 _cal.asdf range reads (data, dq, dq2) in memory only; L4 bucket
  catalogue per detector-exposure in memory only. Nothing retained.
- Usable pixel: finite data, dq==0 and dq2==0, outside the catalogue mask
  (magnitude discs: m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2,
  else 0.8 arcsec, UNION bbox expanded by 2 px; 1 arcsec = 1/0.1092 px);
  then two symmetric 5-sigma robust clipping passes
  (median +/- 5*1.4826*MAD, recomputed per pass).
- Block grid: 32x32 blocks of 128 px. Block value = median of usable
  pixels, valid iff usable count >= 1000 px (ABSOLUTE count; crowded
  adaptation frozen here — the deep-field >=50%-of-block rule would
  discard most bulge blocks a priori given source density; a median over
  >=1000 px remains a robust estimator). Coverage counts C retained per
  block and reported in aggregate (usable-fraction distribution is a
  stated limit of this measurement).
- Bright variant (dilation control): same, with disc radii x2 for
  mag<19 sources; own plane and grid (Gb, Cb).
- Plane: least-squares plane a + bx*u + by*v over valid blocks
  (u,v in [-1,1] block-centre coordinates, as skyflat). Fractional
  residual f = (G - plane)/a per block. Grid units G = data*SB
  (skyslope convention); all analysis quantities are per-frame fractional,
  so the per-frame scalar cancels; conversion_megajanskys recorded.
- Crowding caveat (frozen statement): catalogue discs+bbox may not cover
  PSF wings of the dense faint-star population; wing leakage is bounded
  by the bright-dilation control and the 5-sigma clip, and any map whose
  pattern is driven by unmasked wings should shrink under dilation.
  Saturation/bleed pixels carry DQ flags and are excluded by dq==0.

## Per-(filter, detector) statistics (frozen)
- Exposure set for a group: its selected exposures with non-BADQ frames,
  ordered chronologically. n_exp coordinate replaces n_dates.
- Arcminute map per exposure: 8x8 bins per detector; bin = median of its
  (up to 16) valid 128-px sub-blocks' f values, valid if >=8 sub-blocks
  valid.
- Group-valid bin: arcmin bin valid in >= ceil(2*n_exp/3) exposures of
  the group (for n_exp=6: >=4). Mean map = mean over valid exposures per
  bin (group-valid bins only). Primary amplitude A8 = RMS of the mean
  arcmin map over group-valid bins (1e-3 units). Secondary A32 = RMS of
  the exposure-mean 32x32 f map over blocks valid in >= ceil(2*n/3)
  exposures.
- Split-half reproducibility: early half = first ceil(n/2) exposures,
  late half = rest (chronological; for single-date filters this splits
  subfields in time order within the date). Half-mean bin valid if valid
  in >=2 exposures of that half. r_split = Pearson correlation of the
  two half-mean arcmin maps over bins valid in both halves and
  group-valid.
- Cross-detector control C2: for each other detector j of same filter,
  Pearson(mean_i, mean_j) over intersected group-valid bins (>=20 bins);
  r_xdet = median over j.
- Cross-filter C3: for each other filter, Pearson over intersected valid
  bins; r_xfilt = median over other filters.
- Rotation control C4: r_rot = Pearson(mean_map, 180-deg-rotated map).
- Roll/pointing spreads per filter from the exposure index (reported;
  interpretation key, see limit above).
- Focal-plane observable: per frame, delta = mean of f over valid blocks
  (fractional post-plane level offset per detector). Per filter: C_fp =
  mean pairwise Pearson correlation of the 18-detector delta vectors
  across exposure pairs (exposures with all 18 finite); null = 1000
  permutations of detector labels within each exposure (seed 20261213),
  FP-PATTERN iff C_fp > null p99. Slot geometry: per-detector median
  ra/dec from the L4 catalogues fetched during measurement (first
  selected exposure overall), gnomonic-projected; plane fit of the
  exposure-mean delta pattern on slot coordinates reported descriptively
  against the same permutation null (gradient magnitude).

## Controls and planted tests (frozen, all computed and reported)
- C1 block-shuffle: per frame permute kept G values among kept block
  positions (seed 20261213 + 1000*frame_index + realisation), refit
  plane, rerun IDENTICAL per-(filter,detector) pipeline including the
  >=ceil(2n/3) validity rules. 20 realisations per group -> A8_sh
  distribution and r_sh distribution. Also the false-positive
  calibration (realisations passing gates 1+2).
- C2 cross-detector, C3 cross-filter, C4 rotation (above).
- C5 bright-mask dilation: full pipeline on Gb (A8_bright, r_split_bright).
- C6 leave-one-detector-out: per-filter ensemble median A8 over
  REPRODUCIBLE maps recomputed dropping each detector; range reported.
- Planted recovery: P(u,v) = 1e-3*(u^2-v^2)/2 added to f grids of ALL
  exposures of ONE group = (F146, wfi07) if measurable, else first
  measurable in sorted (filter,detector) order; identical aggregation.
  PASS iff corr(differential mean map, binned P) >= 0.9 AND
  RMS(differential)/RMS(P) in [0.5, 2.0]. Null plant P=0 reported
  (differential RMS 0 by construction; operative null is C1).
  Planted failure voids any reproducible-pattern claim.
- Pixel-level verification (threshold frozen HERE, before results):
  for each REPRODUCIBLE-PATTERN group, fresh L2 range reads with an
  independent estimator (256-px blocks, per-block 3-pass 4-sigma-clipped
  MEAN, usable >=1000 px per block, same catalogue mask and pixel clip,
  own plane, 2x2 binning to arcmin, >=ceil(2n/3) exposure validity).
  PASS iff corr vs frozen mean arcmin map >= 0.5 over common valid bins.
  Maps failing pixel verification are reported as FAIL and are not
  carried as verified patterns in the headline count.
- Latent/persistence: no single-date/single-exposure feature is claimed;
  the claimed quantity is a multi-exposure aggregate. Sparse latents are
  bounded by block medians (>=1000 px) + 5-sigma clip + dilation variant;
  a direct preceding-exposure pairing is NOT run (NOT CHECKED, reason:
  aggregate measurement; crowded bulge predecessors are themselves
  crowded). Satellite trails not explicitly masked (stated limitation);
  trail-driven structure is expected to fail split-half.
- Known-object/archive checks: not applicable (no objects/positions
  claimed); stated in the entry.

## Decision rules (frozen thresholds, identical numbers to muse_skyflat)
A (filter,detector) group is MEASURABLE iff n_exp >= 4 (with both split
halves having >=2 exposures) and >=40 of 64 arcmin bins are group-valid.
A measurable map is REPRODUCIBLE-PATTERN iff ALL:
  1. A8 > 2 x median(A8_sh)
  2. r_split >= 0.5 AND r_split > p95(r_sh)
  3. A8_bright/A8 >= 0.5 AND r_split_bright >= 0.5 (bright variant itself
     measurable by the same >=40-bin rule on its own valid bins)
Classification: DETECTOR-SPECIFIC if r_split - r_xdet >= 0.2; FIELD-COMMON
if r_xdet >= r_split - 0.05; else ORIGIN-UNRESOLVED. SYMMETRIC flag if
r_rot >= r_split. FILTER-COMMON flag if r_xfilt >= 0.5.
Filter-level ensemble: a filter has a reproducible large-scale pattern
(majority claim) iff >=5 of 18 detectors are REPRODUCIBLE-PATTERN in that
filter (adaptation of the skyflat program rule to the single-program
case). Everything else is reported as a measured amplitude/limit with
its shuffle floor (quantified nulls per map). Sensitivity floors quoted:
per-group shuffle median A8 and planted recovery ratio.

## Machine discipline (frozen)
kurn only, NO Mac compute. 1 computing worker. Gates: start a worker
only while 1-min load < 40; NEVER start at load >= 48 (wait and retry
later; the launcher refuses >= 40). nice -n 19 ionice -c3;
OMP/OPENBLAS/MKL/NUMEXPR = 1 in shell AND at top of every script before
numpy import. No frame/catalogue retained on disk; retained footprint
in work/muse_bulgeskyflat/ <= 2 GB. Own folders only:
code/muse_bulgeskyflat/, work/muse_bulgeskyflat/,
skydex/muse_bulgeskyflat/. No git/PR/publishing.

## Amendment C1 (dated 2026-12-14, BEFORE any residual-pattern statistic)
Trigger (mechanics/coverage only, no residual values inspected): profiling
the first sample frame (F062 wfi05) showed ncat=186090 catalogue rows on
one detector and primary (discs+bbox) usable fraction 0.0 with 0 kept
blocks — the frozen deep-field mask saturates completely in this crowded
field, exactly the failure mode of muse_skybg Amendment 2 on program
1018. A coverage-only test on that same frame (counts only) gave, for
bbox-only masking of all sources: usable fraction 0.3207 and 1024/1024
blocks with >=1000 usable px.
Amendment (estimator mechanics only; sample, statistics and ALL decision
thresholds unchanged):
- PRIMARY mask: catalogue bbox expanded by 2 px for ALL sources, NO
  magnitude discs. (Discs are dropped because their summed area covers
  every pixel at 1054 source densities.)
- BRIGHT variant: primary bbox mask UNION magnitude discs (frozen radii
  radius_arcsec(mag)) for mag<19 sources only. The dilation gate
  thresholds are unchanged (A8_bright/A8 >= 0.5, r_split_bright >= 0.5);
  the variant now tests specifically whether the pattern survives
  fully masking bright-source discs, which is stricter than the
  deep-field doubled-disc variant for the bright population.
- BADQ usable-fraction threshold (0.10) and block rule (>=1000 px)
  unchanged, now applied to the bbox-only primary.
- Pixel verification uses the same amended primary mask.
The 5 detector-exposures measured with the old estimator before this
amendment (all with zero kept blocks) are discarded and re-measured;
no residual pattern from them was ever computed. What had been seen at
amendment time: catalogue row count, usable fractions and kept-block
counts on one profiled frame only.

## Amendment C1b (dated 2026-12-14, BEFORE any residual-pattern statistic)
Trigger (mechanics/coverage only, stage timings on the profiled F062
wfi15 frame): (i) the single-stream L4 catalogue download took 48 s for
79.8 MB while all L2 range reads together took ~8 s — a pure network
mechanics bottleneck, fixed by fetching the catalogue with the same
parallel ranged-download helper (l3io._par, network threads only) as
the L2 arrays; values/estimator unchanged. (ii) The C1 bright variant
(bbox + mag<19 discs) left 0 of 1024 blocks with >=1000 usable px on
that frame — the discs saturate exactly as in the primary, so the
dilation gate would be unmeasurable everywhere by construction.
Amendment: the BRIGHT variant is bbox masking with the bbox of every
mag<19 source dilated by 6 px on each side relative to the primary
(primary pad 2 px; bright-mag<19 pad 8 px), no discs in either variant.
All decision thresholds unchanged. Frames measured under C1/C1b-prelim
(14 detector-exposures, bright grids only affected) are discarded and
re-measured. What had been seen: stage timings, catalogue size/row
count, usable fractions and kept-block counts on profiled frames only;
no residual pattern value.

## Amendment T1 (dated 2026-12-14, timing mechanics only, BEFORE any residual-pattern statistic)
Stage timings on profiled frames (no pattern values inspected): L2
range reads ~8 s, parallel catalogue fetch ~10-12 s, masking/clipping/
blocks ~5 s; sustained measure_one wall time ~20 s per
detector-exposure across repeated profiled frames. At that rate the
frozen 864 detector-exposures project to ~4.8 h of single-worker time.
Amendment: per-filter exposures 6 -> 4 (48 -> 32 exposures;
576 detector-exposures), allocation algorithm otherwise identical
(round-robin by date, first OK per filter-date dropped, equally spaced
in start order). Sample size is the only change: estimator, validity
rules, controls and ALL decision/planted/pixel thresholds unchanged;
the measurable rule n_exp >= 4 is now met exactly by plan. Recorded
here with its reason before any pattern statistic was computed.

## Amendment F1 (dated 2026-12-14, focal-plane mechanics fix, BEFORE entry staging; maps/planted/pixel results unchanged)
The frozen focal-plane delta (mean of f over valid blocks) is
identically ~1e-13: least-squares plane residuals with an intercept sum
to zero over the fitted blocks by construction, so C_fp as first coded
correlated rounding noise. This is a demonstrable mechanics degeneracy,
not a result. Fix: delta per detector-exposure = plane intercept level
(a x conversion, already recorded per frame) divided by the median
level over the 18 detectors of that exposure, minus 1 — the fractional
detector level offset the focal-plane observable was always meant to
be. C_fp definition and the 1000-permutation p99 threshold are
unchanged; only delta lines in 03_analyze change. The first analyze
run (FP 0 of 8 on the degenerate delta) is superseded and recorded
here; no map verdict, planted or pixel result is affected.

## Deliverables (frozen)
Scripts in code/muse_bulgeskyflat/ (01_manifest, 02_measure, 03_analyze,
04_planted, 05_figs, 06_make_entry, 07_pixelcheck, l3io copy, run_all.sh,
run_gated.sh); outputs in work/muse_bulgeskyflat/; PNG figures <=150 KB
each (agent notes sizes; coordinator views figures — this agent does not
read images); HANDOFF.md in work/muse_bulgeskyflat/ updated at each
stage; draft entry in skydex/muse_bulgeskyflat/<slug>/ with claim:,
reproduce: naming EVERY staged file, images.figure (viewer figure);
staging <=95 files, <4 MB total, <=500 KB/file, <=150 KB/image enforced
by the stage script with if-grep-then-exit leftover-path test, proved
with a planted bad file in a scratch dry run; offline validator
(scripts/check_finding.py --offline) in a scratch copy, exit 0; tables
concatenated with ### headers if needed. Credit exactly:
discoverer "@pmcao"; found_by "@pmcao, with Muse Ember 1.1 (AI agent)"; measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent)
on the public products". Progress line appended to progress-muse.md at
major stages (own line only). No git/PR/publishing by this agent.
