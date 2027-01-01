# muse_m13skyflat - large-scale sky-flat residual measurement, M13 (program 1055) stare only - FROZEN RULES

Frozen 2026-12-14 (UTC, kurn clock at write time), BEFORE any background
residual statistic (map, RMS, correlation) for program 1055 was computed
or viewed. Done before freezing: read AGENTS_COMMON.md, progress-muse.md
tail, PLAN_BACKGROUND.md, and muse_skyflat RULES.md+HANDOFF (PR1428
method); inventory ONLY of exposure-index metadata, Skydex program index,
catalogue row/block-density counts for one F146 exposure, and WCS access
mechanics (centre-pixel location, pixel scale). No L2 pixel values of the
analysis sample were summarised before this freeze.

## Novelty gate (checked 2026-12-14) - PASS, duplicate stop NOT triggered
- muse_skyflat (PR1428, roman-commissioning-deep-field-large-scale-sky-flat-
  residuals): post-plane 2D detector-frame pattern reproducibility in the
  DEEP fields 1049/1062/1084 (one exposure per date, <=4 dates). Program
  1055 is NOT in that sample. This entry is 1055-stare-only by design:
  rich repeats within each date (F146: 720/550/178 NONE-dither exposures
  on the three dates) plus a 32.8-degree roll change between 2026-10-02
  (roll_ref ~239.00) and 2026-11-04/05 (roll_ref ~206.21), enabling
  split-half by date AND by exposure within date. Not a recount of PR1428.
- Skydex index (code/skydex/match.py --program 1055, corpus 2026-12-14):
  1055 entries are close-binary PSF limits, eclipse/BLS, flares, transit-
  like eclipses, hot-Jupiter limit, periodic variables, short
  brightenings, V55 period, occultation dips, wise excess/dimming. None
  measures a sky-flat/background residual pattern. Findings sweep
  (flat/sky-background names): only PR1428 and sky-background-levels above.
- Sibling M13 agents read for scope: muse_m13persistence (F146 latent
  decay from saturated predecessors - different observable: successor-
  exposure pixel flux at predecessor pixels), muse_m13cosmic (cosmic-ray
  rate), muse_m13hotpixels (static-defect census). No sibling measures
  post-plane block-median background patterns. PLAN_BACKGROUND refill
  list names "sky flat large-scale deep fields" (filled by PR1428 for
  deep fields; M13 stare is the remaining field/programme).
- The crowded core is the known hazard here and is handled by frozen
  design below: robust block-MEDIAN estimator with catalogue masking and
  sigma clipping, a bright-mask dilation variant, a sky-distance
  core-exclusion sensitivity (gate 4), and a catalogue-density grid
  stored per frame for reporting.

## Inventory facts recorded before freezing (metadata/counts only)
- data/index/exposures_1055.csv: 1600 exposures, all quality OK.
  Dates: 2026-10-02, 2026-11-04, 2026-11-05. Filters/exposures:
  F146 1468 (NONE dither 1448: 720/550/178 per date; BOXGAP4_1 20),
  F087 28 (16 Oct + 12 Nov-05), F158 28 (16 Oct + 12 Nov-04),
  F213 28 (16 Oct + 12 Nov-04), F062/F106/F129/F184 12 each (Nov-04 only).
  All exptime 66.41188 s. Roll epochs: 239.00 deg (Oct-02) vs 206.21 deg
  (Nov-04/05), delta ~32.8 deg. Stare target (index median) RA 250.42342,
  Dec +36.46154 (M13 centre), fixed here as THE centre for core exclusion.
- WCS mechanics (one F146 exposure, _wcs.asdf via asdf+gwcs, wcs_l2):
  M13 centre falls at wfi02 pixel (2043.5, 2042.5) - the central detector
  - and outside every other detector footprint that epoch; pixel scale
  0.1075-0.1100 arcsec/px across detectors. Block-centre sky coordinates
  from wcs_l2.pixel_to_world_values therefore give exact per-block
  angular distances to the centre for any epoch/roll.
- Catalogue density (L4 of r0105501001001003001_0001, counts only):
  wfi02 has 110,106 rows (median 128-px block 109 sources, max 171);
  other detectors 5,900-25,900 rows (block medians 6-18, maxima <=104).
  A fixed source-count threshold would gut wfi02, so core exclusion is
  defined by SKY DISTANCE (below), not counts. Ncat grids are still
  stored per frame and reported for finalists.

## Question (frozen)
After masking sources in L2 1055 exposures and removing each detector-
exposure scalar level and plane, is there a reproducible large-scale
(arcminute) residual background pattern per detector/filter that repeats
(a) across the two roll epochs/dates and (b) across independent exposures
within a date, in the DETECTOR frame? A pattern repeating across a
32.8-degree roll change in detector frame cannot be sky-fixed (except
structure centred on the roll axis, addressed by the core-exclusion gate
on the central detector wfi02). No astrophysical source, diffuse-light
claim, or cause attribution (flat error, stray light, PSF wings) is made
under any outcome; patterns are reported as candidate instrument/product
residuals with amplitudes and controls. No object is claimed; the
UNKNOWN-OBJECTS table is expected empty.

## Sample (frozen algorithm, from data/index/exposures_1055.csv only)
- Program 1055 only. Quality OK only.
- F146: pool restricted to dither NONE (the true stare). Other filters:
  all quality-OK exposures (all BOXGAP4_1).
- Per (filt, date): sort by start; select k exposures at indices
  round(i*(n-1)/(k-1)) for i=0..k-1 (k=4 for F146, k=3 for other filters),
  deduplicated preserving order; if n<k take all. Expected: F146 12
  (4x3 dates), F087 6, F158 6, F213 6 (3x2 dates each), F062/F106/F129/
  F184 3 each (single date) = 42 exposures = 756 detector-exposures.
  Deviations reported by 01_manifest, never patched silently.
- Detectors: all 18 (wfi01..wfi18).
- Frame quality (mechanical): BADQ if usable fraction after masking
  (pre-clip) < 0.20, or kept blocks < 100, or conversion metadata missing.
  BADQ frames listed and excluded per detector/date; nothing excluded for
  its residual values. No frame or catalogue retained on disk (range
  reads / in-memory only; only 32x32 grids + Ncat/Core grids retained).

## Per-frame estimator (frozen; skyflat estimator semantics)
- L2 _cal.asdf range read (data, dq, dq2) via the muse_skyflat l3io
  reader copied into this folder; L4 _cat.parquet fetched in memory;
  _wcs.asdf fetched in memory for block-centre sky coordinates.
- Usable pixel: finite data, dq==0 and dq2==0, outside the catalogue mask
  (magnitude discs: m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2,
  else 0.8 arcsec, UNION catalogue bbox expanded by 2 px; 1 arcsec =
  1/0.1092 px); then two symmetric 5-sigma robust clipping passes
  (median +/- 5*1.4826*MAD, recomputed per pass).
  Implementation note (mechanics, frozen here): disc mask is built by
  binary dilation per magnitude-radius group on the rounded source-centre
  image and bbox union by slice assignment (scipy.ndimage); radii and
  thresholds identical to the list above, centre rounding <0.5 px,
  immaterial at 128-px block scale. The pilot (below) verifies timing and
  determinism on the crowded wfi02 F146 frame before the full run.
- Blocks: 128 px edges (0,128,...,4088; last 120 px = 32 blocks), block
  value = MEDIAN of clipped usable pixels (robust to the crowded core),
  kept if >=1000 usable px AND >=50% of the block. Grid G (32x32) in
  data*SB units (SB = 1e15/206264.806^2; conversion_megajanskys recorded
  per frame, applied only if absolute SB is quoted - all analysis
  quantities are per-frame fractional, so the scalar cancels).
- Plane: OLS equal weights on kept blocks, G = a + bx*u + by*v,
  u=(x_c-2043.5)/2043.5, v likewise; residual R = G - plane;
  fractional f = R/a.
- Bright variant: disc radii x2 for AB<19 sources (grid Gb, own plane).
- Core grid: per frame, Core[i,j]=True iff the haversine separation of
  block (i,j) centre sky coords (wcs_l2) from (250.42342, +36.46154) is
  < 1.5 arcmin. Also store Ncat grid (catalogue rows per block).
- Stored per frame: G, Gb, C, Cb, Ncat, Core (npz), plus frames CSV row
  (prog, filt, date, exp, det, start, mjd_mid, exptime, roll_ref, dither,
  conversion, ncat, frac_usable0, nblocks, plane a/bx/by, n_core_blocks,
  badq, status).

## Pilot (frozen gate before full measurement)
Recompute ONE crowded frame (first selected F146 exposure, wfi02) twice
with this pipeline. PASS iff the two G grids are identical (determinism)
AND kept-block count >= 900 AND median |f| < 0.05 (sanity scale). Timing
is recorded; if the crowded frame exceeds 120 s, the mask implementation
may be optimised as a dated mechanics amendment (no threshold/sample/
estimator-semantics change) before the full run. Measurement does not
start before pilot PASS is recorded in the log.

## Per-(filt,det) statistics (frozen)
- Arcminute map: 8x8 bins per detector; bin = median of its (up to 16)
  valid 128-px sub-blocks f values, valid if >=8 sub-blocks valid.
  Per-date map = mean over that date non-BADQ exposures of per-exposure
  arcmin maps; grand map = mean over all exposures. Cross-date-valid bins
  for primary = valid in every date-mean map.
- A8 = RMS of grand arcmin map over valid bins (1e-3 units); A32 = RMS of
  grand 32x32 f map over blocks valid in all exposures (secondary).
- r_xdate (primary reproducibility): dates sorted; early half first
  ceil(n/2) dates vs late half; Pearson corr of half-mean arcmin maps
  over cross-date-valid bins. Requires >=2 dates.
- r_wdate (within-date reproducibility): per date with >=2 exposures,
  split exposures odd/even in start order, Pearson corr of half-mean
  arcmin maps over bins valid in both halves; combined across dates by
  Fisher-z mean (reported with the number of dates used).
- Bright variant: A8b, r_xdate_b / r_wdate_b from Gb pipeline.
- Core-excluded variant: f set NaN where Core, then identical arcmin/date
  aggregation: A8c, r_xdate_c / r_wdate_c, n_core_blocks per frame.
- Cross-detector: r_xdet = median Pearson(grand map_i, grand map_j) over
  other detectors j same filter, common valid bins.
- Cross-filter: r_xfilt = median Pearson vs other filters same detector.
- Rotation: r_rot = Pearson(grand, 180-deg-rotated grand) common bins.
- Roll set per (filt,det) reported (epoch diagnostic).
- Focal-plane delta (multi-date filters only): per frame delta = mean f
  over valid blocks; per (filt,date) 18-vector over detectors (date mean);
  C_fp = mean pairwise Pearson across date pairs; null = 1000 detector-
  label permutations within each date (seed 20261214), p99.

## Controls (frozen, all computed and reported)
- C1 block-shuffle: per frame permute kept G values among kept positions
  (seed 20261214 + 1000*frame_index + realisation), refit plane, rerun
  identical aggregation; 20 realisations give A8_sh and r_sh (xdate and
  wdate) distributions.
- C2 date-label shuffle (stare-specific): within (filt,det), permute date
  labels among exposures keeping per-date counts (seed 20261214+frame
  index family, 200 realisations), recompute r_xdate from per-exposure
  arcmin maps; distribution reported vs real.
- C3 bright-mask dilation (gate 3). C4 core-exclusion (gate 4).
- C5 cross-detector / cross-filter / rotation correlations (above).
- C6 focal-plane label permutation (above).
- Planted recovery: add P(u,v)=1e-3*(u^2-v^2)/2 to f grids of ALL
  exposures of the first measurable primary (filt,det) in sorted order;
  rerun aggregation; PASS iff corr(differential grand map, P arcmin-
  binned) >= 0.9 AND RMS ratio in [0.5,2.0]. Null plant P=0 on the next
  primary group: differential RMS ~0 by construction (reported).
  Planted failure voids any REPRODUCIBLE claim (reported as failure).
- Pixel verification: for each primary REPRODUCIBLE group (cap 6 by
  A8/median(A8_sh) if more), re-read its L2 frames; independent estimator
  256-px blocks, 3-pass 4-sigma clipped MEAN, same catalogue mask,
  plane-subtracted fractional, arcmin-binned; PASS iff corr vs frozen
  grand arcmin map >= 0.5 over common bins. Applied only to finalists.
- Latent/persistence: no single-date source is claimed. The aggregate is
  bounded by block medians (>=1000 px), 5-sigma clips, bright-dilation
  and core-exclusion variants. A direct preceding-exposure pixel pairing
  is NOT run (NOT CHECKED with reason stated in entry), distinct from
  muse_m13persistence which measures that observable on F146.

## Decision rules (frozen thresholds)
MEASURABLE (primary) iff >=2 dates with non-BADQ frames and >=40/64 bins
valid in all date-mean maps. PRIMARY REPRODUCIBLE-PATTERN iff ALL:
  1. A8 > 2 x median(A8_sh)                      [C1 noise floor]
  2. r_xdate >= 0.5 AND r_xdate > p95(r_xdate_sh) [cross-date split-half]
  3. A8_bright/A8 >= 0.5 AND r_xdate_bright >= 0.5
  4. A8_core/A8 >= 0.5 AND r_xdate_core >= 0.5    [core-exclusion sensitivity]
Classification: DETECTOR-SPECIFIC if r_xdate-r_xdet>=0.2; FIELD-COMMON if
r_xdet>=r_xdate-0.05; else ORIGIN-UNRESOLVED. SYMMETRIC flag if
r_rot>=r_xdate. FILTER-COMMON flag if r_xfilt>=0.5.
SECONDARY (single-date filters F062/F106/F129/F184, and reported for all):
MEASURABLE-W iff grand map >=40 valid bins and >=1 date with >=2 exposures.
WITHIN-DATE-REPRODUCIBLE iff A8>2*median(A8_sh) AND r_wdate>=0.5 AND
r_wdate>p95(r_wdate_sh) AND A8_bright/A8>=0.5 AND r_wdate_bright>=0.5.
Core-exclusion ratios are reported for secondary groups (not gated) and
the secondary label never upgrades to a cross-date claim.
Everything else: measured amplitude/limit with shuffle floor and split
correlations (quantified null per group). FP-PATTERN per multi-date
filter iff C_fp > permutation p99.
Sensitivity statement: per-group detection floor = median A8_sh (C1) and
the planted amplitude ratio; core-exclusion sensitivity = A8_core/A8 and
r_xdate_core vs the gates above, stated per group in the entry tables.

## Claim discipline (frozen)
Measured vs inferred separate; "candidate" instrument residual only; no
cause beyond named controls; no diffuse/EBL claim; wfi02 core-adjacent
results always carry their core-exclusion numbers. Stare drift/dither
(pointing jitter of order 100 px over a date block) is << 128-px blocks
and is part of the measured reproducibility, not corrected.

## Machine discipline (frozen)
Host kurn ONLY (no Mac compute; figures are viewed as images only).
1 computing worker. Start a compute step only while 1-min load < 40;
never start at load >= 48. nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/
NUMEXPR=1 in shell AND at top of every script before numpy import; no
own process >~100% CPU (check after launch); retained footprint in
work/muse_m13skyflat/ <= 2 GB; grids only, no retained frames/catalogues.

## Deliverables (frozen)
Scripts code/muse_m13skyflat/ (00_pilot, 01_manifest, 02_measure,
03_analyze, 04_planted, 05_figs, 06_make_entry, 07_pixelcheck, l3io copy,
run_all.sh, run_gated.sh); outputs work/muse_m13skyflat/; PNG figures
viewed by me (image read) before finishing, <=150 KB each; HANDOFF.md in
work/muse_m13skyflat/ updated at each stage with real-vs-control numbers;
draft entry skydex/muse_m13skyflat/roman-commissioning-m13-1055-stare-
sky-flat-residual-measurement/ with claim:, reproduce: naming EVERY
staged file, images.figure (viewer figure); staging <=95 files, <4 MB
total, <=500 KB/file, <=150 KB/image enforced by stage script with
if-grep-then-exit leftover-path test (never "! grep" under set -e),
proved with planted bad file in scratch dry run; offline validator
(scripts/check_finding.py --offline) in scratch copy exit 0; tables
concatenated with ### headers. Credit EXACTLY:
discoverer "@pmcao"; found_by "@pmcao, with Muse Ember 1.1 (AI agent)"; measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent)
on the public products". No git/PR/publishing by this agent. Progress
line appended to progress-muse.md at each major stage.

## Amendment A1 (2026-12-14, estimator adaptation to the crowded field, written BEFORE any residual statistic)
Reason and evidence (mechanics/coverage diagnostics only; no block median,
fractional residual, RMS or correlation value for program 1055 had been
computed at this point - the first pilot attempt on wfi02 produced zero
kept blocks, so no residual values existed):
- Frozen-pilot run on wfi02 F146 (first selected exposure): the skyflat
  magnitude-disc mask (20 arcsec for AB<17 down to 0.8 arcsec) UNION bbox
  masked 99.97% of pixels on wfi02 (frac_usable0 = 0.0003, kept blocks 0).
  Component diagnostics: on wfi02 the disc groups alone cover 0.44-0.96 of
  the frame per magnitude group (108,409 catalogue rows; 2,197 sources at
  AB<17, 16,097 at AB<19); on wfi01 the full mask covers 69%. The deep-field
  disc ladder is not viable in a globular-cluster core: essentially every
  pixel lies within a faint source disc radius.
- Bbox-only diagnostic (bbox expanded 2 px): wfi02 masked 53.6% (349/1024
  blocks pass the >=50% kept rule); wfi01 19.9% masked; wfi09 44.8% masked
  (a few bboxes reach ~850x1224 px); wfi18 17.6%.
Amendment (supersedes the mask, bright-variant and block-kept paragraphs
of the frozen estimator; sample, statistics, controls and all decision
gates are unchanged):
- Primary mask: catalogue bbox union expanded by 1 px for ALL sources,
  PLUS discs of radius 1.0 arcsec for AB<19 sources only (finite x/y).
  No discs for AB>=19 (their footprints are the bbox; the robust block
  median plus 5-sigma clipping carries the faint-source load).
- Bright variant (dilation control): bbox expanded by 1 px for AB>=19 and
  by 6 px for AB<19, PLUS discs of radius 2.0 arcsec for AB<19 only.
- Block kept rule: >=1000 usable px AND >=25% of the block (was >=50%).
  The >=1000 px floor still guarantees a robust median; the fraction rule
  now only guards gap/edge-heavy blocks.
- Pilot PASS threshold for kept blocks on wfi02: >=700 (was >=900); the
  determinism and median-|f| criteria are unchanged.
- Discs remain EDT dilation on rounded centres; bbox union remains a
  difference-array union (exact rectangles, stated here to supersede the
  "slice assignment" wording above).
Everything else in this file stands. The mask change sacrifices direct
estimator comparability with PR1428 (sparse deep fields); the method
lineage (post-plane fractional block medians, shuffle/split/dilation
gates) is retained, and the entry will state this amendment verbatim in
summary. If wfi02 (or any group) is unmeasurable under the bright variant,
that is reported as its sensitivity outcome, not patched after the fact.
