# muse_skyflat — large-scale sky-flat / background residual pattern — FROZEN RULES

Frozen 2026-12-13 (UTC, kurn clock at write time), BEFORE any background
statistic beyond file-inventory counts was computed for this search.
What had been done at freeze time: read AGENTS_COMMON.md (incl. 2026-12-12
03:45/04:30/04:45 notes), PLAN_BACKGROUND.md, progress-muse.md tail;
read RULES/HANDOFF of muse_skybg, muse_skyslope, muse_diffusebg,
muse_starflat (all four in full) and muse_cirrus RULES (novelty section);
Skydex findings listing + the wfi-detector-systematics compendium;
inventory ONLY of data caches (file counts, key names, schemas, exposure
indexes, roll_ref metadata ranges, keys.tsv existence checks). No residual
map, RMS, correlation, or any statistic of the analysis sample's background
values has been computed or viewed (skyslope npz values were not opened;
only array keys/shapes/dtypes were listed).

## Novelty gate (checked first, 2026-12-13) — PASS, duplicate stop NOT triggered
Neighbours, each read in full on disk:
- muse_skybg (PR921, roman-commissioning-sky-background-levels): scalar
  sky LEVEL per program/filter/detector + a secondary 128-px block-median
  plane-gradient magnitude. No 2D pattern, no reproducibility test.
- muse_skyslope (PR1054, roman-commissioning-detector-sky-slope-measurement):
  the PLANE component (bx, by) per detector-exposure, direction/coherence,
  repeatability of the plane. Explicitly the first-order term only; the
  post-plane 2D residual pattern and its cross-visit/cross-filter
  reproducibility are NOT measured there.
- muse_diffusebg (roman-commissioning-sky-fluctuation-power-limits, local
  draft): fluctuation POWER (variance of block means vs scale), each scale
  plane-detrended. It measures the scatter, not the mean pattern, and its
  own HANDOFF lists "plane detrending removes detector-scale power" as a
  limit. Complementary, not duplicate.
- muse_starflat (PR1076, roman-commissioning-star-flat-residual-measurement):
  MULTIPLICATIVE point-source sensitivity maps from repeat-star catalogue
  photometry. Different observable (star fluxes vs masked sky pixels).
- muse_cirrus (bounded null, local draft): individual elongated filaments
  in smoothed L3 coadds of two 16-cell blocks (1062/1084 F158, one visit).
  No per-detector pattern, no reproducibility, different question.
- muse_depthmaps (roman-deep-field-spatial-depth-maps): L4-error depth per
  sky cell. Not background pattern.
- muse_icl + muse_490: cluster diffuse profiles; "tile pedestals" named as
  a systematic, never measured as an instrument observable.
- WFI compendium (roman-commissioning-wfi-detector-systematics-compendium,
  11 PRs): none of the 11 measures a large-scale background/flat residual
  PATTERN (streaks, repeatability, zp drift, crowding, injections, sky
  slope, defects, PSF wings, star-flat, pixel noise, bleed trails).
- Skydex repo findings (870 entries listed; roman* entries swept; grep for
  flat/sky/pedestal/baseline/pattern): no entry measures this observable.
  Index refreshed per AGENTS_COMMON (build_index) and one field-centre
  query run; no position-relevant match (this is a non-positional
  instrument measurement).
- gh PR search (flat / sky background / sky slope / sky pattern in title):
  no additional PR beyond the known ones (search returned no rows; result
  recorded as checked 2026-12-13).
- All code/muse_* and work/muse_* HANDOFFs (waves 9-21 sweep of HANDOFF
  first lines + targeted greps): no agent measures large-scale flat /
  background-pattern structure in these fields.
- PLAN_BACKGROUND refill list itself lists "sky flat large-scale deep
  fields" as an UNFILLED pixel-level measurement topic.
If the coordinator judges this duplicative of any entry above, the STOP
rule applies; this file records why that is not expected.

## Data inventory finding (recorded before freeze)
The brief pointed at L3 coadd / L2 cal images "already cached on disk"
(work/highz, work/transients/cat). Inventory result: ZERO L2 _cal.asdf and
ZERO L3 coadd image files are cached anywhere under work/ (find over all
of work/). What IS on disk and reusable read-only:
- work/muse_skyslope/blocks/*.npz: 234 stored 128-px block-median grids
  (G primary, Gb bright-mask variant, both in nJy/arcsec^2, plus coverage
  C, Cb) for 13 exposures x 18 detectors (second-OK exposure on the
  earliest date per program/filter; 1049/1062/1084, PRISM excluded),
  plus work/muse_skyslope/frames.csv with per-frame plane fits, levels
  (plane intercept), conversion factors, roll_ref.
- work/transients/cat/{1049,1062,1084}/*.parquet: local L4-derived
  catalogues for essentially all imaging exposures (columns verified:
  x_psf, y_psf, psf_flux, det, ra/dec, but NO bbox columns) - used only
  for the focal-plane slot geometry, not for masking.
- data/index/exposures_{1049,1062,1084}.csv: exposure indexes.
Mechanics consequence (frozen here, before measurement): new frames are
obtained by HTTP range reads of public L2 _cal.asdf (data/dq/dq2 blocks
only, nothing retained on disk) exactly as muse_skybg/muse_skyslope/
muse_diffusebg did; L4 catalogues for masking are fetched per
detector-exposure from the public bucket (bbox columns needed for the
identical mask); the 13 earliest-date exposures REUSE the skyslope grids
(copied read-only into work/muse_skyflat/reuse_grids/) so no new pixels
are read for them. L3 coadd pixels are NOT measured in this search:
detector attribution is lost in resampled coadds, the tile-scale term is
addressed by the focal-plane level-offset observable below, and cirrus/
smoothdwarfs already work at L3. This is a scope statement, not a result.

## Question (frozen)
After masking sources in L2 deep-field exposures and removing each
detector-exposure's scalar level and plane (the skybg + skyslope terms),
is there a reproducible large-scale (arcminute-to-detector/focal-plane)
residual background PATTERN per detector/filter in programs 1049, 1062,
1084 — i.e. a map that repeats across independent dates (visits) in the
DETECTOR frame — and is it consistent across filters? Roll angles change
by degrees to tens of degrees between dates (1049: 105.0->108.5->112.7
deg; 1062: ~115-120 -> ~125-130 deg; 1084 F158: 265 -> 236 -> 210 ->
177.5 deg), so a detector-frame cross-date reproducible pattern cannot be
sky-fixed structure and is a flat/instrument residual candidate; anything
not reproducing across dates is reported as an observed per-visit
structure with amplitude and no further claim. No astrophysical
diffuse-background claim is made under any outcome; any pattern found is
reported as an instrument/product measurement ("candidate flat residual"),
with measured amplitudes and controls. No source or object is claimed;
the UNKNOWN-OBJECTS table is expected empty and the headline is the
per-(program,filter,detector) verdict table with amplitudes, or a
quantified null with sensitivity.

## Sample (frozen algorithm, from data/index/exposures_<prog>.csv only)
- Programs 1049, 1062, 1084; imaging filters only (1084 PRISM excluded).
- Dates per (program, filter): all distinct dates with >=1 quality-OK
  exposure; if more than 4, keep 4: first, last, and the two closest to
  the 1/3 and 2/3 positions in the sorted date list (ties -> earliest);
  this selects 1084 F158 {10-01, 10-10, 11-06, 12-07}, F129 {10-03,
  10-07, 11-06, 12-01}, F184 {10-01, 10-07, 10-29, 12-01}.
- Exposure per (program, filter, date): the SECOND quality-OK exposure in
  start order on that date (if only one, that one; recorded). On the
  earliest date this is exactly the muse_skyslope selection (reuse).
- Detectors: all 18 (wfi01..wfi18).
- Expected: 34 exposures (1049: 6, 1062: 12, 1084: 16) = 612
  detector-exposures; 13 exposures / 234 det-exposures reused from
  skyslope grids; 21 exposures / 378 det-exposures newly range-read.
  The manifest script lists exactly what the algorithm selects;
  deviations are reported, not patched.
- Frame quality (mechanical, as skyslope): BADQ if usable fraction after
  masking (pre-clip) < 0.20, or kept blocks < 100, or conversion metadata
  missing. BADQ frames are listed and excluded from aggregates for that
  detector/date. No frame is excluded because of its residual values.

## Per-frame estimator (frozen; identical to muse_skyslope for comparability)
- L2 _cal.asdf range read (data, dq, dq2), L4 bucket catalogue in memory.
- Usable pixel: finite data, dq==0 and dq2==0, outside the catalogue mask
  (magnitude discs: m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2,
  else 0.8 arcsec, UNION bbox expanded by 2 px; 1 arcsec = 1/0.1092 px);
  then two symmetric 5-sigma robust clipping passes (median +/- 5*1.4826*MAD,
  recomputed per pass).
- Blocks: 128 px edges (0,128,...,4088; last 120 px), block value =
  median of clipped usable pixels, kept if >=1000 usable px AND >=50% of
  the block. Grid G (32x32) in nJy/arcsec^2 (per-frame
  conversion_megajanskys; SB = data * conversion * 1e15 / 206264.806^2).
- Plane: OLS equal weights on kept blocks, G = a + bx*u + by*v,
  u=(x_c-2043.5)/2043.5, v likewise; residual R = G - plane; fractional
  residual f = R / a (dimensionless; a = fitted level at detector centre).
- Bright-mask variant (mask dilation control): same with disc radii x2
  for AB<19 sources (grid Gb, own plane, own intercept).
- Stored per frame: G, Gb, C, Cb (npz in work/muse_skyflat/grids/), plus
  frames_skyflat.csv row (prog, filt, date, exp, det, start, mjd_mid,
  exptime, roll_ref, conversion, frac_usable0, nblocks, a, bx, by, a_b,
  bx_b, by_b, badq, status, source=reuse|new).

## Amendment F1 (2026-12-14, presentation mechanics only)
Figure choice rule for fig_maps.png (presentation only; no gate or
threshold involved): each program panel shows the filter with the MOST
REPRODUCIBLE-PATTERN maps, ties broken by most measurable maps, then by
filter name; if a program has none, the previous rule applies (most
measurable maps). Reason: the figure should show the headline maps.
No analysis quantity changes.

## Amendment V1 (2026-12-14, finalist pixel-level verification, threshold set BEFORE running it)
The task brief requires pixel-level verification of capped finalists. The
frozen pipeline above works from stored 128-px block-median grids; this
amendment adds a second, INDEPENDENT verification pass applied ONLY to
maps that passed all three frozen gates (expected <= a few):
for each REPRODUCIBLE-PATTERN (prog, filt, det), re-range-read its L2
frames from the public bucket and compute an independent map with a
DIFFERENT estimator: 256-px blocks (16x16 grid), per-block sigma-clipped
MEAN (three-pass 4-sigma on the block's clipped-usable pixels), the same
frozen catalogue mask, plane-subtracted, fractional (R/a with a from the
same 256-px grid's own plane fit), arcmin-binned (2x2 of the 256-px
blocks -> 8x8). PASS per finalist iff corr(verification arcmin map,
frozen mean arcmin map) >= 0.5 over commonly valid bins. This is a
strengthening verification control only; it changes no frozen threshold
above and applies to no other map. Rationale: the finalists were already
selected, so the criterion is set here in writing before the check runs.

## Amendment M1 (2026-12-13, mechanics only, written before the pilot ran)
Grid convention: G = data * SB with the per-frame conversion_megajanskys
RECORDED but NOT multiplied in — the exact convention of the reused
muse_skyslope grids (their 02_measure.py line `G=Gcal*SB`; conv values
span 0.37-1.00 across frames, verified from their frames.csv metadata).
Reason: bit-consistent reuse of the 234 stored grids requires the same
convention; every analysis quantity in this search is per-frame
fractional (f = R/a, delta = mean f), in which a per-frame scalar cancels
exactly. conversion_megajanskys is applied only where absolute surface
brightness is quoted (levels), and is tabulated per frame. No threshold,
sample or estimator semantic changes.
- Pilot validation (step 00, before the new measurement): recompute ONE
  reused frame (1049 r0104901001001001001_0002 wfi01 f062) with this
  pipeline and compare to the stored skyslope grid. PASS iff
  corr(G_new, G_stored) over kept blocks > 0.995 AND median |G_new -
  G_stored| / a < 2e-4. On FAIL: fix mechanics, repeat pilot; no rule or
  threshold changes; measurement does not start before PASS.

## Per-(program, filter, detector) statistics (frozen)
- Date set for a detector: its selected dates with a non-BADQ frame.
- Arcminute map: 8x8 bins per detector; bin = median of its (up to 16)
  valid 128-px sub-blocks' f values, valid if >=8 sub-blocks valid;
  cross-date-valid iff valid on ALL used dates. Date-mean map = mean over
  used dates of per-date bin values (cross-date-valid bins only).
- Primary amplitude A8 = RMS of the date-mean arcmin map over
  cross-date-valid bins (reported in 1e-3 units). Secondary A32 = RMS of
  the date-mean 32x32 f map over cross-date-valid blocks.
- Split-half reproducibility: dates sorted; early half = first ceil(n/2)
  dates, late half = the rest; r_split = Pearson correlation of the two
  half-mean arcmin maps over the cross-date-valid bins (requires n_dates
  >= 2, both halves non-empty — always true for n>=2).
- Cross-detector control C2: for each other detector j of the same
  (prog, filt): Pearson(mean_map_i, mean_map_j) over the intersection of
  their valid bin sets; r_xdet = median over j.
- Cross-filter C3: for each other filter g of the same program with both
  (i, filt) and (i, g) measurable: Pearson over intersected valid bins;
  r_xfilt = median over g.
- Rotation control C4: r_rot = Pearson(mean_map, 180-degree-rotated
  mean_map) over bins whose rotated counterpart is also valid
  (rotation maps bin (I,J)->(7-I,7-J)).
- Roll spread per (prog, filt): max-min of roll_ref over used dates
  (reported; the interpretation key for r_split).
- Focal-plane (tile-scale) observable: per frame, delta = mean of f over
  valid 32x32 blocks (fractional post-plane level offset). Focal-plane
  slot coordinates: per program, medians of ra/dec per detector from the
  FIRST selected exposure's local work/transients/cat catalogue,
  gnomonic-projected about the exposure median pointing (astropy; fixed
  geometry reused for all dates). Per (prog, filt): cross-date coherence
  C_fp = mean pairwise Pearson correlation of the 18-element delta
  vectors across all date pairs; null = 1000 permutations of detector
  labels within each date (seed 20261213), real vs null p99; plus plane
  fit of the date-mean delta pattern on the slot plane (gradient
  magnitude and RMS about it, each vs the same permutation null).

## Controls and planted tests (frozen, all computed and reported)
- C1 block-shuffle (the noise/reproducibility null): per frame, permute
  the kept G values among kept block positions (seed 20261213 + global
  frame index), recompute plane/residual/f on the shuffled grid, rerun
  the IDENTICAL per-(prog,filt,det) pipeline. 20 realisations give the
  shuffled mean-map RMS distribution (A8_sh) and the shuffled split-half
  r distribution (r_sh). Real A8 and r_split are compared to these.
- C2 cross-detector correlations (above): a detector-specific flat
  residual gives r_split >> r_xdet; a field-common pattern gives
  r_xdet ~ r_split (reported as measured, different classification).
- C3 cross-filter correlations (above).
- C4 rotation correlation (above).
- C5 bright-mask dilation: full pipeline on Gb; A8_bright, r_split_bright.
- C6 leave-one-detector-out: program-level ensemble statistics
  (median A8 over REPRODUCIBLE maps) recomputed dropping each detector;
  range reported.
- Planted recovery (frozen): add a fixed fractional pattern
  P(u,v) = 1e-3 * (u^2 - v^2)/2 (quadrupole, zero-mean over the grid,
  RMS stated by the script) to the f grids of ALL dates of ONE
  (prog, filt, det) = (1084, F158, wfi07) if measurable, else the first
  measurable in sorted (prog, filt, det) order; rerun the identical
  aggregation; PASS iff corr(recovered differential mean map, P) >= 0.9
  AND RMS(differential map)/RMS(P) in [0.5, 2.0]. Null plant P=0 on
  (1049, F062, wfi07) (same fallback rule): differential RMS must be
  ~0 by construction (reported). Planted failure voids any
  reproducible-pattern claim and is reported as an estimator failure.
- Latent/persistence (AGENTS_COMMON 2026-12-12 04:45 note): no single-date
  source is claimed; the claimed quantity is a multi-date aggregate.
  Sparse latents are bounded by block medians (>=1000 px) + the 5-sigma
  clip + the bright-mask dilation variant; a direct preceding-exposure
  pixel pairing is NOT run (NOT CHECKED, reason: aggregate measurement,
  no single-date feature rests on it — stated in the entry).
- Known-object/archive checks: not applicable (no objects or positions
  claimed); stated as such in the entry.

## Decision rules (frozen thresholds)
A (prog, filt, det) is MEASURABLE iff n_dates >= 2 and >= 40 of 64
arcmin bins are cross-date-valid. A measurable map is REPRODUCIBLE-PATTERN
iff ALL:
  1. A8 > 2 x median(A8_sh)   [above the shuffle noise floor]
  2. r_split >= 0.5 AND r_split > p95(r_sh)   [visit-split consistency]
  3. A8_bright / A8 >= 0.5 AND r_split_bright >= 0.5   [not source-wing
     leakage; dilation control]
Classification (reported for every REPRODUCIBLE-PATTERN map):
  - DETECTOR-SPECIFIC if r_split - r_xdet >= 0.2
  - FIELD-COMMON if r_xdet >= r_split - 0.05
  - ORIGIN-UNRESOLVED otherwise
  - SYMMETRIC flag if r_rot >= r_split (centro-symmetric component
    dominates; reported, not excluded)
FILTER-COMMON flag for a detector if r_xfilt >= 0.5 (median over its
other filters). Everything not REPRODUCIBLE-PATTERN is reported as a
measured amplitude/limit with its shuffle floor and r_split (a quantified
null per map). Program-level statement: a program has a reproducible
large-scale background residual pattern if >= 5 of 18 detectors are
REPRODUCIBLE-PATTERN in >= 2 filters of that program. Focal-plane
FP-PATTERN per (prog, filt) iff C_fp > null p99 with >= 2 dates.
Sensitivity: the planted recovery amplitude ratio and the median shuffle
floor A8_sh per (prog, filt) are the stated detection floors; per-map
upper-style limits are quoted as A8 with its shuffle floor and the
r_split against the r_sh p95.

## Claim discipline (frozen)
- Measured vs inferred kept separate; any pattern is a "candidate"
  instrument residual; no cause (stray light, flat error, PSF wings,
  zodiacal, earthshine) is attributed beyond what a named control shows.
- 1049's known level bimodality (skybg) is handled by fractional
  normalisation; noted, not re-measured.
- No EBL/diffuse-astrophysical claim (diffusebg discipline adopted).
- This search measures L2 detector-frame and focal-plane terms only; no
  statement is made about L3 coadd pedestals beyond what the focal-plane
  term implies as an input.

## Machine discipline (frozen)
1 computing worker; start only while 1-min load < 27, start nothing at
load >= 32; nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR = 1 in shell
AND at the top of every script before numpy import; verify after launch
that no own process exceeds ~100% CPU; no frame or catalogue retained on
disk (range reads, in-memory only); retained footprint in
work/muse_skyflat/ <= 2 GB (expected ~100 MB: grids npz ~30-60 MB +
tables/figures); downloads counted as workers when decoding.

## Deliverables (frozen)
Scripts in code/muse_skyflat/ (00_pilot, 01_manifest, 02_measure,
03_analyze, 04_planted, 05_figs, 06_make_entry, l3io copy, run_all.sh,
run_gated.sh); outputs in work/muse_skyflat/; small PNG figures VIEWED by
me before finishing (<=150 KB each); HANDOFF.md in work/muse_skyflat/
updated at each stage with real-vs-control numbers at every stage; draft
Skydex entry in skydex/muse_skyflat/roman-commissioning-deep-field-large-
scale-sky-flat-residuals/ with claim:, reproduce: naming EVERY staged
file, images.figure (viewer figure); staging <=95 files, <4 MB total,
<=500 KB per file, <=150 KB per image, enforced by the stage script with
an if-grep-then-exit leftover-path test (never `! grep` under set -e),
proved with a planted bad file in a scratch dry run; offline validator
(scripts/check_finding.py --offline) run in a scratch copy, exit 0; minor
tables concatenated with ### headers if needed. Credit exactly:
discoverer "@pmcao"; found_by "@pmcao, with Muse Ember 1.1 (AI agent)"; measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent)
on the public products". Progress line appended to progress-muse.md at
each major stage. No git/PR/publishing by this agent.
