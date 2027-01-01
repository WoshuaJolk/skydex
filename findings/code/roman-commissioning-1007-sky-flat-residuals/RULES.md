# muse_1007skyflat — large-scale sky-flat residual pattern, program 1007 — FROZEN RULES

Frozen 2026-12-14 (kurn clock date), BEFORE any 1007 background statistic
was computed for this search. What had been done at freeze time: read
AGENTS_COMMON.md, PLAN_BACKGROUND.md, progress-muse.md tail, and in full
the muse_skyflat entry (PR1428), its RULES.md and HANDOFF.md, and the
muse_bulgeskyflat RULES.md (wave-27 sibling template) with its scripts;
inventory ONLY of 1007 exposure metadata (the persistence agent's
work/muse_1007persistence/exposures_1007_full.csv and inventory_summary.txt:
544 exposures, 136 visits = 17 pointings x 8 filters, 4 co-pointed repeats
per visit, single night 2026-11-14/15, roll_ref span 239.46-240.38 deg,
all quality OK, exptimes 66.4 s except F146 60.1 s), of other 1007 agents'
timing logs, and of skydex_repo finding names / the program-1007 index
match. No 1007 pixel value, block median, plane, residual map or pattern
statistic has been computed or viewed by this agent.

## Novelty gate (checked first, 2026-12-14) — PASS, duplicate stop NOT triggered
- muse_skyflat (PR1428, deep fields 1049/1062/1084): post-plane 2D mean-pattern
  reproducibility per (program,filter,detector) across dates, 3 of 214 maps
  pass. Program 1007 is not in its sample.
- Wave-27 siblings launched disjointly (progress-muse.md): muse_bulgeskyflat
  (1054), muse_kepskyflat (Kepler tile 1087 F146), muse_m13skyflat (1055),
  muse_eclipticskyflat (1020/1083). This search is program 1007 ONLY; no
  other program is pooled or measured here.
- muse_skybg (PR921): scalar sky LEVEL + secondary gradient, deep fields +
  1018. No 2D post-plane pattern, no 1007.
- muse_skyslope (PR1054): PLANE component (bx,by) per detector-exposure,
  deep fields. First-order term only.
- muse_diffusebg: fluctuation POWER vs scale (scatter, not mean pattern).
- muse_starflat (PR1076): multiplicative point-source sensitivity maps.
- Other muse_1007* agents on disk (brightflux, colvar, cosmic, ebls, flare,
  hotpixels, nss, orphan, persistence, pmroman, psfspatial, varnative,
  widebin, diff1007): none measures a post-plane sky-flat residual pattern.
- Skydex program-1007 match (2026-12-14): only a Trapezium search and a
  Kepler-transit/exomoon entry touch 1007. Findings listing swept for
  flat/sky-background/sky-slope names: only the sky-levels entry matches.
  No cone search applies (non-positional instrument measurement). Index was
  not rebuilt; existing listing/match output used as recorded here.
Minimal overlap with PR1428 is method (same estimator family) applied to a
disjoint program; if the coordinator judges this duplicative, the STOP
rule applies.

## Question (frozen)
After masking sources in L2 exposures of program 1007 and removing each
detector-exposure's scalar level and plane (the skybg + skyslope terms),
is there a reproducible large-scale (arcminute-to-detector) residual
background PATTERN per (filter,detector) in the DETECTOR frame, repeating
across different pointings and across co-pointed repeats within a visit?
Passing maps are flat-pattern MEASUREMENTS (candidate flat/stray residual
systematics); no astrophysical source, diffuse-background claim, or cause
is claimed under any outcome. No object is claimed; the UNKNOWN-OBJECTS
table is expected empty and the headline is the per-(filter,detector)
verdict table.

Stated discrimination limits (from index metadata, pre-freeze): 1007 is a
SINGLE NIGHT (2026-11-14/15) and roll_ref spans only ~0.92 deg
(239.46-240.38) across the whole program. Cross-night reproducibility
cannot be tested. Detector-frame reproducibility rests on the pointing
changes between visits (pointing steps ~57-1350 arcsec between visits
within a filter, so sky content moves across the detector while the
detector does not) and on the co-pointed repeats (sky and detector both
fixed; repeat agreement alone cannot separate detector-fixed from
sky-fixed structure). A sky-fixed large-scale pattern rotated by <=0.92 deg
cannot be fully separated from a detector-fixed one by this test alone;
this limit is carried into the entry and no stronger claim is made.

## Sample (frozen algorithm, from work/muse_1007persistence/exposures_1007_full.csv only)
That CSV is a metadata-only WCS-header inventory (exp, filt, mjd_mid,
start, exptime, ra_ref, dec_ref, roll_ref, quality, visit, repeat, gaps)
built by the muse_1007persistence agent; it is read read-only here (no
measurements reused), exactly as muse_eclipticskyflat reused the ecliptic
persistence inventory. If it is absent on a rerun machine the manifest
fails loudly; it is not silently rebuilt from pixel data.
- Program 1007 only; all 8 imaging filters (F062, F087, F106, F129, F146,
  F158, F184, F213); quality-OK exposures only (544 in the inventory).
- Per filter: visits (= pointings) in chronological order (17 per filter).
  Selected pointing indices (0-based) = unique(round(linspace(0,16,4)))
  = [0, 5, 11, 16]. For each selected visit take repeats 2 and 3 (the 2nd
  and 3rd exposures in start order; repeat column of the inventory).
  That is 8 exposures per filter.
- Expected (from inventory counts, pre-freeze): 64 exposures
  (8 per filter x 8), 1152 detector-exposures, all 18 detectors,
  144 (filter,detector) groups. Deviations are reported by the manifest
  script, not patched.
- Primary split-half: early pointings [0,5] (4 exposures/filter) vs late
  pointings [11,16] (4 exposures/filter); with exposures in chronological
  order this is also the chronological ceil(n/2) split.
- Frame quality (mechanical, skyflat original): BADQ if usable fraction
  after masking (pre-clip) < 0.20, or kept blocks < 100, or conversion
  metadata missing. BADQ frames are listed and excluded from aggregates
  for that exposure/detector. No frame is excluded because of its
  residual values.

## Per-frame estimator (frozen; muse_skyflat estimator unchanged)
- L2 _cal.asdf range reads (data, dq, dq2) in memory only; L4 bucket
  catalogue per detector-exposure in memory only. Nothing retained.
- Usable pixel: finite data, dq==0 and dq2==0, outside the catalogue mask
  (magnitude discs: m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2,
  else 0.8 arcsec, UNION bbox expanded by 2 px; 1 arcsec = 1/0.1092 px);
  then two symmetric 5-sigma robust clipping passes
  (median +/- 5*1.4826*MAD, recomputed per pass).
- Block grid: 32x32 blocks of 128 px. Block value = median of usable
  pixels, valid iff usable count >= 1000 px AND >= 50% of the block
  (skyflat original rule; 1007 is not the crowded-bulge case).
- Bright variant (dilation control): same, with disc radii x2 for
  mag<19 sources; own plane and grid (Gb, Cb).
- Plane: least-squares plane a + bx*u + by*v over valid blocks
  (u,v in [-1,1] block-centre coordinates, as skyflat). Fractional
  residual f = (G - plane)/a per block. Grid units G = data*SB
  (skyflat Amendment M1 convention, stated here upfront); all analysis
  quantities are per-frame fractional, so the per-frame scalar cancels;
  conversion_megajanskys recorded per frame.

## Per-(filter, detector) statistics (frozen)
- Exposure set for a group: its selected exposures with non-BADQ frames,
  ordered chronologically (= pointing order, then repeat).
- Arcminute map per exposure: 8x8 bins per detector; bin = median of its
  (up to 16) valid 128-px sub-blocks' f values, valid if >=8 sub-blocks
  valid.
- Group-valid bin: arcmin bin valid in >= ceil(2*n_exp/3) exposures of
  the group (for n_exp=8: >=6). Mean map = mean over valid exposures per
  bin (group-valid bins only). Primary amplitude A8 = RMS of the mean
  arcmin map over group-valid bins (1e-3 units). Secondary A32 = RMS of
  the exposure-mean 32x32 f map over blocks valid in >= ceil(2*n/3)
  exposures.
- Split-half reproducibility (PRIMARY gate): early half = first
  ceil(n/2) exposures chronologically (= pointings [0,5]), late half =
  rest (= pointings [11,16]). Half-mean bin valid if valid in >=2
  exposures of that half. r_split = Pearson correlation of the two
  half-mean arcmin maps over bins valid in both halves and group-valid.
- Repeat-split (SECONDARY, descriptive only, not a gate): repeat-2 mean
  map vs repeat-3 mean map (each 4 exposures, valid in >=2), Pearson over
  bins valid in both and group-valid; reported per group as r_repeat.
- Cross-detector control C2: for each other detector j of same filter,
  Pearson(mean_i, mean_j) over intersected group-valid bins (>=20 bins);
  r_xdet = median over j.
- Cross-filter C3: for each other filter, Pearson over intersected valid
  bins; r_xfilt = median over other filters.
- Rotation control C4: r_rot = Pearson(mean_map, 180-deg-rotated map).
- Roll/pointing spreads per filter from the inventory (reported;
  interpretation key, see limits above).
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
  distribution and r_sh distribution (pointing-split). Also the
  false-positive calibration (realisations passing gates 1+2).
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
- Latent/persistence: no single-night/single-exposure feature is claimed;
  the claimed quantity is a multi-exposure aggregate. Sparse latents are
  bounded by block medians + 5-sigma clip + dilation variant; a direct
  preceding-exposure pairing is NOT run (NOT CHECKED, reason: aggregate
  measurement; predecessors within a visit are co-pointed repeats).
  Satellite trails not explicitly masked (stated limitation);
  trail-driven structure is expected to fail the pointing-split gate.
- Known-object/archive checks: not applicable (no objects/positions
  claimed); stated in the entry.

## Decision rules (frozen thresholds, identical numbers to muse_skyflat)
A (filter,detector) group is MEASURABLE iff n_exp >= 4 (with both split
halves having >=2 exposures) and >=40 of 64 arcmin bins are group-valid.
A measurable map is REPRODUCIBLE-PATTERN iff ALL:
  1. A8 > 2 x median(A8_sh)
  2. r_split >= 0.5 AND r_split > p95(r_sh)   [pointing split-half]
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
in work/muse_1007skyflat/ <= 2 GB. Own folders only:
code/muse_1007skyflat/, work/muse_1007skyflat/,
skydex/muse_1007skyflat/. No git/PR/publishing.

## Amendment E1 (2026-12-14, reporting mechanics only, after measure/analyze)
No threshold, sample or estimator value changes. One output property is
reported explicitly in the entry because it conditions reading the frozen
tables: the bright (dilation) variant is unmeasurable in every group
under the frozen >=40-bin rule (per-exposure bright arcmin maps have only
~10-30 of 64 bins; median bright kept blocks 250 of 1024 vs 998 primary),
so gate 3 fails for all groups, including the near-passes that pass gates
1+2. The bright quantities are still tabulated exactly as frozen (NaN).

## Amendment F1 (2026-12-14, focal-plane mechanics fix, BEFORE final entry staging; maps/planted/pixel results unchanged)
The frozen focal-plane delta (mean of f over valid blocks) is
identically ~1e-15: least-squares plane residuals with an intercept sum
to zero over the fitted blocks by construction, so C_fp as first coded
correlates rounding noise (first analyze run: FP-PATTERN 1 of 8 on the
degenerate delta; superseded and recorded here). This is the same
degeneracy the muse_bulgeskyflat sibling documented in its Amendment F1.
Fix: delta per detector-exposure = plane intercept level
(a x conversion_megajanskys, already recorded per frame) divided by the
median level over the 18 detectors of that exposure, minus 1 — the
fractional detector level offset the focal-plane observable was always
meant to be. C_fp definition and the 1000-permutation p99 threshold are
unchanged; only delta lines in 03_analyze change. No map verdict,
planted or pixel result is affected. E1(b) as first written (claiming no
FP pattern from the degenerate delta) is superseded by this fix.

## Deliverables (frozen)
Scripts in code/muse_1007skyflat/ (01_manifest, 02_measure, 03_analyze,
04_planted, 05_figs, 06_make_entry, 07_pixelcheck, l3io copy, run_all.sh,
run_gated.sh); outputs in work/muse_1007skyflat/; PNG figures <=150 KB
each (agent notes sizes; figures are VIEWED by this agent before
finishing via the read tool on copies transferred for viewing only —
viewing is not compute); HANDOFF.md in work/muse_1007skyflat/ updated at
each stage; draft entry in skydex/muse_1007skyflat/<slug>/ with claim:,
reproduce: naming EVERY staged file, images.figure (viewer figure);
staging <=95 files, <4 MB total, <=500 KB/file, <=150 KB/image enforced
by the stage script with if-grep-then-exit leftover-path test, proved
with a planted bad file in a scratch dry run; offline validator
(scripts/check_finding.py --offline) in a scratch copy, exit 0; tables
concatenated with ### headers if needed. Credit exactly:
discoverer "@pmcao"; found_by "@pmcao, with Muse Ember 1.1 (AI agent)"; measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent)
on the public products". Progress line appended to progress-muse.md at
major stages (own line only). No git/PR/publishing by this agent.
