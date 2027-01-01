# muse_kepskyflat — Kepler tile 1087 F146 large-scale sky-flat residual — FROZEN RULES

Frozen 2026-12-14 (UTC, kurn clock), BEFORE any L2 background/pixel statistic
for this search. What had been done at freeze time: read AGENTS_COMMON.md,
PLAN_BACKGROUND.md, progress-muse.md tail (incl. PR1428 skyflat entries),
the muse_skyflat RULES/HANDOFF/entry method in full; inventory counts only
(bucket keys.tsv counts, the wcs-derived exposure inventory timings/pointings
copied read-only from work/muse_kepcosmic/inventory1087.csv); novelty greps.
No residual map, RMS, correlation, or background value has been computed.

## Novelty gate (2026-12-14) — PASS
- muse_skyflat PR1428 (roman-commissioning-deep-field-large-scale-sky-flat-
  residuals): post-plane 2D mean-pattern reproducibility per (prog,filt,det)
  for deep fields 1049/1062/1084 only (34 exposures, 612 det-exposures,
  up to 4 dates/prog/filt). 3/214 REPRODUCIBLE-PATTERN, all detector-specific.
  Kepler tile 1087 is NOT in that sample. This agent is its disjoint
  Kepler-tile counterpart (wave-27 note in progress-muse.md: bulgeskyflat /
  m13skyflat / eclipticskyflat are the other disjoint fields, not duplicates).
- muse_skybg PR921 scalar levels; muse_skyslope PR1054 plane terms;
  muse_diffusebg fluctuation power; muse_starflat PR1076 star sensitivity:
  all deep-field/other observables, none measures Kepler 1087 F146
  post-plane mean-pattern reproducibility (read via skyflat RULES summary).
- Kepler-tile agents on disk (kepcosmic, kephotpix, keppersistence, kepvar*,
  kepcolvar, kepalert4x, kepbrightflux, keplerpsfspatial, kepnss4, kepxp4,
  keporphanx, kepflare, kepgc, keppmroman, kepgaia4new, kepleragn, ...):
  grep of their RULES/HANDOFFs for skyflat/sky-flat/post-plane = no hits.
  They use catalogues or 4-exposure pixel samples for cosmic rays / hot
  pixels / persistence / variability — different observables, no 2D
  post-plane mean-pattern reproducibility per detector.
- Skydex repo findings (981): grep sky-flat/skyflat = no findings files;
  Kepler-tile 1087 entries in the index are catalogue/transit/proper-motion
  topics, none a sky-flat pattern measurement (checked 2026-12-14).
- If the coordinator judges this duplicative of PR1428, the STOP rule applies;
  this file records why the Kepler/F146 disjoint scope is not expected to be.

## Question (frozen)
After masking sources in L2 1087 F146 exposures and removing each
detector-exposure scalar level and plane, is there a reproducible large-scale
(arcminute-to-detector/focal-plane) residual background PATTERN per detector
in the DETECTOR frame across the two 1087 epochs (2026-10-09/10 epoch A and
2026-11-03 epoch B) and across chronological split halves? A scan mosaic:
each exposure points elsewhere (target ra 279.8-301.4, dec 36.7-52.3), so
sky-fixed structure averages differently per exposure, whereas a
detector-fixed flat residual repeats. No astrophysical claim under any
outcome; no source claimed; headline is the per-detector verdict table.

## Population and frozen sample
- Population (inventory only): program 1087, ALL F146, 988 exposures,
  17784 L2 _cal.asdf det-exposures (18 dets x 988), exptime 28.46223 s,
  readout LINEGAP2_1. Epoch A 2026-10-09/10: 354 exposures (r0108701...);
  epoch B 2026-11-03: 634 exposures (r0108702...).
- Measured sample (frozen algorithm, from inventory1087.csv start order
  only — no pixel values): 36 exposures = 18 per epoch, centre-of-stratum
  indices idx_i = int((i+0.5)*N_epoch/18), i=0..17, within each epoch
  sorted by start. This spans the full scan and both epochs evenly while
  keeping a 1-worker range-read measurement feasible (648 det-exposures).
  The entry states plainly that these 36 of 988 exposures were measured at
  pixel level and applies the population only as the sampling frame; no
  claim is made that all 988 were pixel-read.
- Detectors: all 18 (wfi01..wfi18). Filter: F146 only.
- Frame quality (mechanical, as muse_skyflat/muse_skyslope): BADQ if usable
  fraction after masking (pre-clip) < 0.20, or kept blocks < 100, or
  conversion metadata missing. BADQ listed, excluded from aggregates for
  that detector/exposure. No frame excluded for its residual values.
- Epoch mapping by start date: A if date in {2026-10-09, 2026-10-10},
  B if 2026-11-03 (from inventory; manifest asserts these are the only dates).

## Per-frame estimator (frozen; identical to muse_skyflat for comparability)
- L2 _cal.asdf range read (data, dq, dq2) via copied l3io.py; L4 bucket
  catalogue fetched in memory. Nothing retained except 32x32 grids.
- Usable pixel: finite data, dq==0 and dq2==0, outside catalogue mask
  (magnitude discs m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2,
  else 0.8 arcsec, UNION bbox expanded by 2 px; 1 arcsec = 1/0.1092 px);
  then two symmetric 5-sigma robust clipping passes (median +/- 5*1.4826*MAD).
- Blocks: 128 px edges (0,128,...,4088; last 120 px), block value = median of
  clipped usable pixels, kept if >=1000 usable px AND >=50% of block.
  Grid G (32x32), convention G = data * SB (SB = 1e15/206264.806^2) exactly
  as muse_skyflat Amendment M1; conversion_megajanskys recorded, not applied
  (all analysis quantities per-frame fractional, scalar cancels).
- Plane: OLS equal weights on kept blocks, G = a + bx*u + by*v,
  u=(x_c-2043.5)/2043.5, v likewise; residual R = G - plane; f = R/a.
- Bright-mask variant: same with disc radii x2 for AB<19 sources (grid Gb).
- Stored per frame: G, Gb, C, Cb (npz in work/muse_kepskyflat/grids/), plus
  frames csv row (prog, filt, date, epoch, exp, det, start, exptime,
  roll_ref from the _cal header regex if present else NaN, conversion,
  frac_usable0, nblocks, a, bx, by, bright-plane values, badq, status,
  det median ra/dec from the L4 catalogue (focal-plane slots), source=new).
  Roll is not fetched per frame beyond what the _cal header carries; epoch
  and split-half tests do not depend on roll values (reported if available).

## Per-detector statistics (frozen; 18 groups = (F146, detector))
Adaptation from muse_skyflat, frozen BEFORE measurement, justified by the
36-exposure sample (cross-valid on ALL exposures would discard bins lost to
any single frame): a bin is cross-valid iff valid (>=8 of 16 sub-blocks) on
>=90% of the group usable exposures.
- Arcminute map: 8x8 bins per detector-exposure; bin = median of its valid
  128-px sub-blocks f values. Mean map = per-bin mean over exposures where
  valid (cross-valid bins only).
- A8 = RMS of the mean arcmin map over cross-valid bins (1e-3 units).
  A32 = RMS of the mean 32x32 f map over blocks valid on >=90% exposures.
- Chronological split-half: exposures sorted by start; early = first
  ceil(n/2), late = rest; r_split = Pearson(early mean map, late mean map)
  over cross-valid bins.
- Epoch split: r_epoch = Pearson(epoch-A mean map, epoch-B mean map) over
  cross-valid bins (requires >=3 usable exposures per epoch, else NaN -> gate fails).
- Cross-detector control C2: r_xdet = median over other 17 detectors of
  Pearson(mean_map_i, mean_map_j) over intersected cross-valid bins (>=20 bins).
- Rotation control C4: r_rot = Pearson(mean_map, 180deg-rotated mean_map).
- Bright variant: A8_bright, r_split_bright, r_epoch_bright on Gb grids
  with the identical >=90% cross-valid rule (own valid set).
- Focal-plane observable: per exposure delta = mean of f over valid 32x32
  blocks (18-vector per exposure). Slots: per-detector median ra/dec from
  the L4 catalogue of the first sample exposure (gnomonic about median
  pointing, fixed geometry). C_fp = mean pairwise Pearson correlation of
  the 18-vectors over all exposure pairs; also C_fp_A, C_fp_B within epoch.
  Null: 1000 permutations of detector labels within each exposure
  (seed 20261214), vectorised Pearson; FP-PATTERN iff C_fp > null p99.
  Plane fit of date-mean delta pattern on slot plane reported descriptively
  with permutation p95 for its gradient (same null draws).

## Controls and planted tests (frozen, all computed and reported)
- C1 block-shuffle: per frame permute kept G values among kept positions
  (seed 20261214 + 1000*frame_index + realisation), refit plane, rerun the
  IDENTICAL per-detector pipeline incl. >=90% validity, chronological and
  epoch splits. 20 realisations: A8_sh, r_split_sh, r_epoch_sh distributions.
- C2 cross-detector (above): detector-specific vs field/focal-plane-common.
- C4 rotation (above).
- C5 bright-mask dilation (above).
- Planted recovery (frozen): add P(u,v)=1e-3*(u^2-v^2)/2 to the f grids of
  ALL sample exposures of (F146, wfi07) if measurable, else first measurable
  detector in sorted order; rerun identical aggregation on the planted
  detector; PASS iff corr(recovered differential mean map, P) >= 0.9 AND
  RMS(differential)/RMS(P) in [0.5, 2.0]. Null plant P=0 on wfi08 (same
  fallback): differential RMS ~0 by construction (reported). Planted failure
  voids any reproducible-pattern claim (reported as estimator failure).
- Pilot (mechanics, before measurement): recompute ONE sample det-exposure
  twice through the identical measure_one path (fresh range reads) and
  require corr(G1,G2)=1.0 and max|G1-G2|=0 over kept blocks (determinism),
  plus kept blocks >=100. On FAIL fix mechanics; no threshold changes.
- Latent/persistence: no single-date/single-exposure source claimed; the
  quantity is a 36-exposure aggregate. Sparse latents bounded by block
  medians (>=1000 px) + 5-sigma clip + dilation variant; direct
  preceding-exposure pixel pairing NOT RUN (NOT CHECKED, stated in entry).

## Decision rules (frozen thresholds)
MEASURABLE iff n_usable_exposures >= 20 AND >=40 of 64 arcmin bins cross-valid
(>=90% rule) AND >=3 usable exposures in each epoch.
REPRODUCIBLE-PATTERN iff ALL:
  1. A8 > 2 x median(A8_sh)
  2. r_split >= 0.5 AND r_split > p95(r_split_sh)
  3. r_epoch >= 0.5 AND r_epoch > p95(r_epoch_sh)
  4. A8_bright/A8 >= 0.5 AND r_split_bright >= 0.5 AND r_epoch_bright >= 0.5
Classification for REPRODUCIBLE-PATTERN maps:
  - DETECTOR-SPECIFIC if r_split - r_xdet >= 0.2
  - FIELD-COMMON if r_xdet >= r_split - 0.05
  - ORIGIN-UNRESOLVED otherwise
  - SYMMETRIC flag if r_rot >= r_split (reported, not excluded)
Cross-filter flag: NOT APPLICABLE (single filter F146 by design; stated).
Everything else: measured amplitude/limit with shuffle floor and splits.
Focal-plane FP-PATTERN per above. Sensitivity: planted ratio and median
shuffle floor A8_sh (and per-detector floors) are the stated detection floors.

## Finalist pixel-level verification (frozen here, before any finalist exists)
For each REPRODUCIBLE-PATTERN detector only: re-range-read its sample L2
frames, independent estimator: 256-px blocks (16x16), per-block sigma-clipped
MEAN (three-pass 4-sigma on clipped-usable pixels), same frozen catalogue
mask, own plane, fractional R/a, binned 2x2 -> 8x8 (median of the 4
256-px sub-block f values; valid if >=2 finite), averaged over exposures
with the >=90% rule. PASS per finalist iff corr(verification mean map,
frozen mean map) >= 0.5 over common bins. Verification only strengthens;
it changes no gate above. If no finalist exists, script reports none.

## Machine discipline (frozen; task gates override PLAN_BACKGROUND numbers)
1 computing worker. Start a compute step only while 1-min load < 40;
never start at load >= 48. nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR=1
in shell AND at top of every script before numpy import. Verify no own
process exceeds ~100% CPU. Range reads only, no frame/catalogue retained
on disk. Retained footprint in work/muse_kepskyflat/ <= 2 GB.
Downloads count as workers when decoding. Short single steps (draft writing,
validator, one plot) follow the same launcher where practical.

## Deliverables (frozen)
Scripts in code/muse_kepskyflat/ (00_pilot, 01_manifest, 02_measure,
03_analyze, 04_planted, 05_figs, 06_make_entry, 07_pixelcheck, l3io copy,
run_all.sh, run_gated.sh, stage script in skydex/muse_kepskyflat/);
outputs in work/muse_kepskyflat/; PNG figures viewed by the agent before
finishing (<=150 KB each); HANDOFF.md updated at each stage; draft entry
in skydex/muse_kepskyflat/<slug>/ with claim:, reproduce: naming EVERY
staged file, images.figure (viewer figure), short_description <=120 chars;
staging <=95 files, <4 MB total, <=500 KB/file, <=150 KB/image enforced by
the stage script with an if-grep-then-exit leftover-path test (never
! grep under set -e), proved with a planted bad file in a scratch dry run;
offline validator (scripts/check_finding.py --offline) in a scratch copy,
exit 0; UNKNOWN-OBJECTS-none table; minor tables concatenated with ###
headers if needed. Credit EXACTLY:
discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
Progress line appended to progress-muse.md at each major stage. No git/PR.

## Amendment K1 (2026-12-14, estimator adaptation for the dense Kepler field — frozen BEFORE the main measurement)
Reason (mechanics/pilot counts only; no residual pattern, RMS, correlation or
any background-pattern statistic of the sample had been computed or viewed):
the deep-field (muse_skyflat) disc table masks 53-81% of Kepler detector
pixels (74-130 stars with AB<17 per detector; discs r=20 arcsec for AB<17)
and its x2 bright variant masks 91-99.5%, leaving 124-522 of 1024 blocks per
frame and making the dilation variant unmeasurable. Pilot/diag frames
(2 exposures x 4 detectors) showed frac_usable0 0.17-0.48 and the bright
variant at 0-113 blocks. The estimator is therefore adapted as follows,
before the 02_measure main run; every other frozen element (128-px block
medians, 5-sigma clip, plane removal, fractional maps, gates, seeds) is
unchanged. Variant counts after adaptation (same 8 diag frames):
frac_usable0 0.66-0.85, kept blocks 940-1014, bright-variant blocks 803-958.
- Disc radii (arcsec): AB<17: 8, <18: 5, <19: 3, <20: 2, <21: 1.2, <22: 0.8,
  <24: 0.5, else 0.4 (non-finite mag 0.4). Bbox union (expanded 2 px) only
  for AB<22 sources. Bright-dilation variant: disc radii x1.5 for AB<19
  (was x2 with the deep-field table).
- Block kept if >=1000 usable px AND >=20% of the block (was >=50%).
- Arcminute bin valid if >=4 of 16 sub-blocks finite (was >=8).
- Cross-valid bins: valid on >=80% of usable exposures (was >=90%);
  A32 validity likewise >=80%.
- BADQ if frac_usable0 < 0.10 (was 0.20), or kept blocks < 100, or missing
  conversion metadata.
- Pixel-verification estimator (256-px blocks) block-keep fraction >=20%
  likewise (was >=50% in the muse_skyflat script).
Amendment M1 (2026-12-14, pilot pass mechanics): the frozen pilot rule
"corr == 1.0" is applied as corr > 0.999999 AND max|dG| == 0 AND
max|dGb| == 0, because the Pearson coefficient of identical arrays returned
0.9999999999999999 in floating point while every grid value matched exactly.
This amendment is dated before the main measurement run and changes no
pattern gate; the pilot frame itself is re-measured in the main run.

## Amendment K2 (2026-12-14, focal-plane observable correction — dated after the first 03_analyze run; primary gates unchanged)
Discovery (mechanics, from the first 03 run outputs): the frozen focal-plane
delta = mean of f over valid blocks is identically zero (to ~1e-16) for every
frame, because the equal-weight OLS plane fit with intercept forces the valid-
block residuals to sum to zero. The PR1428 delta has the same property (its
stored dbars are ~1e-16); that observable therefore has no sensitivity, and
repeating it here as a focal-plane test would be misleading. Correction,
applied before any entry writing and changing NO primary per-detector gate,
verdict, threshold or seed: the focal-plane observable is the per-exposure
fractional level offset level_offset = a_corr / median_dets(a_corr) - 1,
where a_corr = plane_a * conversion_megajanskys for that detector-exposure.
C_fp, epoch scopes, the 1000 within-exposure label permutations and the
slot-plane fit are computed on level_offset exactly as frozen for delta.
The degenerate delta is still computed and its maxabs reported in
controls_summary.txt as the diagnostic that motivated this amendment.
