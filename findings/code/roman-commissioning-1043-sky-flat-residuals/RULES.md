# muse_1043skyflat — large-scale sky-flat residual measurement, program 1043 — FROZEN RULES

Frozen 2026-12-14 (kurn clock date), BEFORE any program-1043 background
statistic (block median, plane, residual map, RMS, correlation, shuffle
quantile) was computed for this search. What had been done at freeze time:
read AGENTS_COMMON.md, PLAN_BACKGROUND.md, progress-muse.md tail (kurn
copies); read in full the muse_skyflat RULES.md/HANDOFF.md (PR1428, deep
fields 1049/1062/1084) and the muse_bulgeskyflat RULES.md (program 1054
adaptation, wave 27); read the muse_1043persistence RULES/HANDOFF and
muse_1043deepvar RULES (sibling 1043 epoch-block definitions and exposure
inventory); inventory ONLY of program-1043 exposure metadata (dates,
filters, exposure names/start order in the sibling deepvar exposure list,
tile/pointing segments in exposure names). No 1043 pixel value, block
median, plane fit, residual map or pattern statistic has been computed
or viewed by this agent. The estimator family and gate numbers are copied
unchanged from muse_skyflat (PR1428) unless an adaptation is stated here
with its reason, frozen before measurement.

## Novelty gate (checked first, 2026-12-14) — PASS, duplicate stop NOT triggered
- muse_skyflat (PR1428; roman-commissioning-deep-field-large-scale-sky-flat-residuals):
  post-plane 2D mean-pattern reproducibility per (program,filter,detector)
  across visits in programs 1049/1062/1084 only (214 measurable maps, 3 pass).
  Program 1043 is NOT in its sample; no 1043 number is re-measured or pooled.
- muse_bulgeskyflat (wave 27, program 1054 only) and the other wave-27
  skyflat siblings (kepskyflat = program 1087 Kepler tile, m13skyflat,
  eclipticskyflat by folder name/topic): disjoint programs. This entry is
  program 1043 main+overlap pointings only.
- muse_skybg (PR921, scalar sky levels + gradient magnitude, deep fields),
  muse_skyslope (PR1054, plane component only, deep fields), muse_diffusebg
  (fluctuation power vs scale, deep fields), muse_starflat (PR1076,
  multiplicative star-sensitivity maps, deep fields): different observables
  and/or different programs; none measures a post-plane 2D residual pattern
  in program 1043.
- Sibling 1043 agents (deepvar, persistence, brightflux, cosmic, hotpixels,
  colvar213, ebls, alert4, flare, nss distorter topics by folder): none
  measures the large-scale sky-flat/background residual pattern. Dedup vs
  skyflat-deep (PR1428) and wave-27 skyflat siblings is by program:
  1043-only here, no pooled cross-program statistic anywhere in this entry.
- This is a non-positional instrument measurement; no cone search applies.
  The Skydex index was checked by program (1043) in sibling entries;
  no 1043 sky-flat entry exists (findings swept by name for flat/sky-pattern
  in the skyflat HANDOFF). If the coordinator judges this duplicative of
  any entry above, the STOP rule applies.

## Question (frozen)
After masking sources in L2 exposures of program 1043 and removing each
detector-exposure's scalar level and plane (the skybg + skyslope terms),
is there a reproducible large-scale (arcminute-to-detector) residual
background PATTERN per (filter,detector) in the DETECTOR frame, repeating
(a) between the two dates sampled within each epoch, and (b) across the
three epochs E1/E2/E3? Passing maps are flat-pattern MEASUREMENTS
(candidate detector-fixed flat/stray residual systematics); no
astrophysical source, diffuse-background claim, or physical cause is
claimed under any outcome. No object is claimed; the UNKNOWN-OBJECTS
table is expected empty and the headline is the per-(filter,detector)
verdict table with per-epoch amplitudes.

Epoch discipline (brief, frozen): quantities are computed per epoch
first. A pooled (all-epoch) map is reported ONLY alongside its epoch
splits (per-epoch amplitudes, within-epoch date-split correlations, and
the three pairwise cross-epoch correlations). No pooled number is ever
presented without the split stated next to it in the same table/figure.

Discrimination limit (stated pre-freeze, from sibling inventory): 1043
within-date repeats are same-pointing (median displacement <=2.5 px) and
cross-date returns to a tile are <=~1 px, so sky content on a detector is
nearly identical between repeats; detector-frame reproducibility rests on
the pattern repeating when the pointing/tile changes (main vs overlap
pointing, cross-date tile returns) and across epochs, NOT on large roll
changes. Roll_ref values for the selected exposures are taken from the
public _wcs-derived sibling index where available and reported; any
sky-fixed vs detector-fixed ambiguity at small roll change is carried
into the entry as a stated limit.

## Sample (frozen algorithm, from the sibling 1043 exposure list only)
Exposure list: work/muse_1043deepvar/exposures.csv (191 exposure-filter
rows, F062+F158, 2026-09-20..2026-12-06; the established 1043
main+overlap pointing list used by sibling 1043 agents; read-only).
- Epoch blocks (sibling definition, adopted unchanged): E1 =
  2026-09-20..2026-10-08 (6 dates), E2 = 2026-10-14..2026-11-06 (6 dates),
  E3 = 2026-11-11..2026-12-06 (5 dates).
- Filters: F062 and F158 only (the sibling 1043 cache filters; other tile
  filters are out of scope and stated as a limit).
- Per (filter, epoch): dates = earliest and latest date of that epoch in
  the exposure list for that filter. Per selected date, in chronological
  start order for that (date, filter): take exposure #2 (the second in
  start order; first-repeat guard as in muse_skyflat), and take the
  second exposure of the overlap pointing (exposure-name segment chars
  8:11 == "002") on that date if present, else exposure #3 in start
  order. Pointing tag (main/overlap/repeat3) recorded per exposure.
  Expected: 24 exposures (2 filters x 3 epochs x 2 dates x 2) = 432
  detector-exposures, all 18 detectors. Deviations reported by the
  manifest script, not patched.
- Frame quality (mechanical, muse_skyflat rule): BADQ if usable fraction
  after masking (pre-clip) < 0.20, or kept blocks < 100, or conversion
  metadata missing. BADQ frames listed and excluded for that
  detector/exposure. No frame excluded because of its residual values.

## Per-frame estimator (frozen; muse_skyflat estimator, bulge block rule)
- L2 _cal.asdf range reads (data, dq, dq2) in memory only; L4 bucket
  catalogue per detector-exposure in memory only. Nothing retained.
- Usable pixel: finite data, dq==0 and dq2==0, outside the catalogue mask
  (magnitude discs: m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2,
  else 0.8 arcsec, UNION bbox expanded by 2 px; 1 arcsec = 1/0.1092 px);
  then two symmetric 5-sigma robust clipping passes
  (median +/- 5*1.4826*MAD, recomputed per pass).
- Block grid: 32x32 blocks of 128 px. Block value = median of usable
  pixels, valid iff usable count >= 1000 px (absolute; bulgeskyflat
  crowded-field adaptation, adopted so the validity rule is identical
  across the skyflat family). Coverage counts retained.
- Bright variant (dilation control): same, disc radii x2 for mag<19;
  own plane and grid (Gb, Cb).
- Plane: OLS a + bx*u + by*v over valid blocks (u,v block-centre coords
  in [-1,1] as muse_skyflat). Fractional residual f = (G - plane)/a.
  Grid units G = data*SB (skyslope convention); all analysis quantities
  are per-frame fractional, so the per-frame scalar cancels;
  conversion_megajanskys recorded per frame.

## Per-(filter, detector) statistics (frozen, epoch-split)
- Exposure set per group: selected exposures ordered chronologically,
  each tagged (epoch, date-slot 0/1 within epoch, pointing).
- Arcminute map per exposure: 8x8 bins per detector; bin = median of its
  (up to 16) valid 128-px sub-blocks' f values, valid if >=8 valid.
- Per-epoch map: mean over the epoch's exposures (bin valid in >=3 of
  the epoch's 4 exposures; if fewer exposures survive BADQ, bin valid in
  >= ceil(2/3 * n_epoch_surviving)). Per-epoch amplitude A8_e = RMS of
  the per-epoch arcmin map over bins valid in ALL epochs present
  (cross-epoch-valid bins), reported per epoch. SECONDARY A32 as before
  on the pooled 32x32 mean (reported with splits, never alone).
- Within-epoch split r_within_e: corr(epoch date-slot-0 mean map,
  date-slot-1 mean map) over cross-epoch-valid bins (each slot mean over
  its 2 exposures, nanmean of available). Headline within statistic =
  MEDIAN of r_within_e over epochs with both slots present.
- Cross-epoch splits: r_xepoch pairs = corr(E1,E2), corr(E1,E3),
  corr(E2,E3) over cross-epoch-valid bins. Headline cross statistic =
  MINIMUM of the available pairs (r_cross_min); all pairs tabled.
- Pooled map (secondary, always with splits stated): mean of the
  per-epoch maps (equal weight per epoch) over cross-epoch-valid bins;
  A8_pooled = its RMS. Chronological-half r_split (first/second half of
  all exposures) also reported as a secondary split.
- Cross-detector C2: median Pearson of pooled map vs other detectors
  (same filter) over intersected valid bins (>=20 bins) = r_xdet, on the
  pooled map AND reported per epoch in the tables (median over epochs).
- Cross-filter C3: r_xfilt = median corr vs the other filter, pooled +
  per epoch.
- Rotation C4: r_rot on pooled map (180-deg rotation).
- Focal-plane observable: per frame delta = mean f over valid blocks.
  Per (filter, epoch): C_fp_e = mean pairwise Pearson of the 18-detector
  delta vectors across exposure pairs within the epoch; pooled-filter
  C_fp reported only with the three per-epoch values stated. Null = 1000
  permutations of detector labels within each exposure (seed 20261213),
  per epoch and pooled.
- Roll/pointing spreads per (filter,epoch) reported (interpretation key).

## Controls and planted tests (frozen, all computed and reported)
- C1 block-shuffle: per frame permute kept G values among kept block
  positions (seed 20261213 + 1000*frame_index + realisation), refit
  plane, rerun the IDENTICAL epoch-split pipeline. 20 realisations:
  A8_sh (pooled), r_within_sh (median over epochs), r_cross_sh (min
  pairwise) distributions per group. False-positive calibration:
  realisations passing gates 1-3 counted.
- C2 cross-detector, C3 cross-filter, C4 rotation (above).
- C5 bright-mask dilation: full pipeline on Gb (A8_bright pooled,
  r_within_bright median, r_cross_min_bright).
- C6 leave-one-detector-out: per-filter ensemble median A8 over
  REPRODUCIBLE maps dropping each detector; range reported.
- Planted recovery: P(u,v) = 1e-3*(u^2-v^2)/2 added to f grids of ALL
  exposures of ONE group = (F158, wfi07) if measurable, else first
  measurable in sorted (filter,detector) order; identical epoch-split
  aggregation. PASS iff corr(pooled differential mean map, binned P)
  >= 0.9 AND RMS ratio in [0.5, 2.0]; per-epoch differential corrs also
  reported. Null plant P=0 reported (differential RMS 0 by construction;
  operative null is C1). Planted failure voids any claim.
- Pixel verification (threshold frozen HERE, before results): for each
  REPRODUCIBLE-PATTERN group, fresh L2 range reads, independent
  estimator (256-px blocks, per-block 3-pass 4-sigma-clipped MEAN,
  usable >=1000 px, same catalogue mask and pixel clip, own plane,
  2x2 binning to arcmin, same epoch validity). PASS iff corr(pooled
  pixel map, frozen pooled map) >= 0.5 over common bins; per-epoch
  pixel corrs vs frozen per-epoch maps also reported. Maps failing are
  reported FAIL and not carried as verified in the headline count.
- Latent/persistence: no single-date/single-exposure feature claimed;
  the claimed quantity is a multi-exposure/multi-epoch aggregate.
  Sparse latents bounded by block medians (>=1000 px) + 5-sigma clip +
  dilation variant; direct preceding-exposure pairing NOT run (NOT
  CHECKED, reason: aggregate measurement, sibling 1043 persistence
  entry already brackets latents on this program).
- Known-object/archive checks: not applicable (no objects/positions
  claimed); stated in the entry.

## Decision rules (frozen thresholds, muse_skyflat gate numbers)
A (filter,detector) group is MEASURABLE iff >=2 exposures survive in
each of at least 2 epochs, at least 2 dates are represented, and >=40
of 64 arcmin bins are cross-epoch-valid (valid in every epoch present;
for REPRODUCIBLE a group must have all 3 epochs measurable).
A measurable map is REPRODUCIBLE-PATTERN iff ALL (all three epochs
present and measurable):
  1. A8_pooled > 2 x median(A8_sh_pooled)
  2. r_within_median >= 0.5 AND r_within_median > p95(r_within_sh)
  3. r_cross_min >= 0.5 AND r_cross_min > p95(r_cross_sh_min)
  4. A8_bright/A8_pooled >= 0.5 AND r_within_bright_median >= 0.5
     AND r_cross_min_bright >= 0.5
Classification (every REPRODUCIBLE map): DETECTOR-SPECIFIC if
r_cross_min - r_xdet_pooled >= 0.2; FIELD-COMMON if r_xdet_pooled >=
r_cross_min - 0.05; else ORIGIN-UNRESOLVED. SYMMETRIC flag if
r_rot >= r_cross_min. FILTER-COMMON flag if r_xfilt_pooled >= 0.5.
Ensemble: a filter has a reproducible large-scale pattern iff >=5 of
18 detectors are REPRODUCIBLE-PATTERN in that filter. Everything else
reported as measured amplitude/limit per epoch with shuffle floors
(quantified nulls per map). FP-PATTERN per (filter,epoch) iff
C_fp_e > its permutation p99; pooled FP reported only with splits.

## Machine discipline (frozen)
kurn only, NO Mac compute (scripts may be authored in the synced tree
and scp'd; every execution runs on kurn). 1 computing worker. Gates:
wait while 1-min load >= 40, NEVER start at >= 48 (launcher refuses
>=40). nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR = 1 in shell AND
at top of every script before numpy import. No frame/catalogue retained
on disk; retained footprint in work/muse_1043skyflat/ <= 2 GB. Own
folders only: code/muse_1043skyflat/, work/muse_1043skyflat/,
skydex/muse_1043skyflat/. No git/PR/publishing.

## Deliverables (frozen)
Scripts in code/muse_1043skyflat/ (01_manifest, 02_measure, 03_analyze,
04_planted, 05_figs, 06_make_entry, 07_pixelcheck, l3io copy, run_all.sh,
run_gated.sh); outputs in work/muse_1043skyflat/; small PNG figures
(<=150 KB each) examined via downloaded copies before finishing (agent
views figures through the harness image reader on synced copies; if
image viewing fails, record NOT VIEWED plainly); HANDOFF.md in
work/muse_1043skyflat/ updated per stage with real-vs-control numbers.
Draft Skydex entry in skydex/muse_1043skyflat/ with claim:, reproduce:
naming EVERY staged file, images.figure (viewer figure); staging <=95
files, <4 MB total, <=500 KB per file, <=150 KB per image, enforced by
the stage script with an if-grep-then-exit leftover-path test (never
`! grep` under set -e), proved with a planted bad file in a scratch dry
run; offline validator (scripts/check_finding.py --offline) in a
scratch copy, exit 0; minor tables concatenated with ### headers.
Credit exactly: discoverer "@pmcao"; found_by
"@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried
out by Muse Ember 1.1 (AI agent) on the public products".

## Amendment FP-1 (2026-12-14, mechanics fix to the focal-plane observable only)
After the first full chain (432/432 frames OK, planted PASS), the
focal-plane delta as coded in 03_analyze was found degenerate: delta =
mean of the fractional post-plane residual f over the same valid blocks
used to fit the plane is identically ~0 (OLS with intercept), so the
stored grad/rms values (~1e-13) carry no information. This is the same
construction as the inherited skyflat/bulge code. Fix (mechanics only;
no gate, threshold, sample or headline statistic changes): per frame,
delta = (a_det - median_over_detectors(a_exp)) / median_over_detectors
(a_exp), where a is that detector-exposure's own plane intercept.
03_analyze is rerun from the stored grids; maps_summary headline
quantities must be unchanged by construction (the fix touches only the
focal-plane section). The per-epoch and pooled C_fp values in
focalplane_summary.csv are superseded by the rerun; the superseded
values are recorded in HANDOFF.
