# muse_m13hotpixels RULES - FROZEN 2026-12-14 before any program-1055 pixel counting for this task

Frozen before counting: no program-1055 L2 pixel value, seed count, or DQ
value was examined for this census before this file was written. Seen before
freezing: AGENTS_COMMON.md; PLAN_BACKGROUND.md; progress.md / progress-muse.md
tails; the published muse_hotpix PR1055 entry, RULES and code (deep fields
1084/1049 F158, 6 exposures per detector, empirical-static >=5/6);
muse_kephotpix PR1410 RULES/code/entry (1087 F146, >=3/4, epoch-pattern
RTN-like candidates); muse_lmchotpixels and muse_bulgehotpixels RULES
(running siblings, LMC 1018/1006 and bulge 1054 respectively);
muse_m13cosmic RULES/inventory/selection (1055 F146 staring structure,
two dates, 720 + 728 staring exposures, 66.41188 s - inventory facts only);
and the header-level exposure index data/index/exposures_1055.csv for the
12 frozen exposures below (times, filter, pointing, roll only).

## Topic and dedup
Static-defect census for M13, program 1055 staring ONLY, mirroring the
hotpix PR1055 DQ-blind sharp-seed empirical-static method.
- vs hotpix PR1055 (deep fields 1084/1049 F158): method mirrored, sample
  disjoint (1055 F146 stare, 12 exposures). No pooled count or rate with
  PR1055. A labelled comparison quoting PR1055's published claim numbers
  is allowed in the entry; no new PR1055 number is computed here.
- vs muse_kephotpix PR1410 (1087 Kepler tile F146, >=3/4): same family,
  disjoint program/sample; no pooling.
- vs muse_lmchotpixels (LMC 1018/1006) and muse_bulgehotpixels (bulge
  1054), both running: disjoint programs; this entry measures 1055 only.
- vs muse_m13cosmic (1055 F146 cosmic-ray sharp-pixel rate, published):
  that entry counts transient sharp clusters per exposure and uses a
  >=3-of-6-per-date persistent-seed set only as an exclusion. This entry
  makes that persistent population the object, on the same 12-exposure
  subsample, with cross-date tiering, amplitude tiers and DQ recovery.
  No cosmic-ray rate is claimed here.
This is a measurement entry. RTN-like pixels are labelled candidates
only, never established defects, and no sky source is claimed.

## Frozen sample (exact; inventory confirms, does not choose survivors)
Program 1055, F146, 66.41188 s, staring exposures only, all 18 detectors:
- Date 0 (2026-10-02, visit r0105501001001, roll 239.001 deg,
  wfi01 ref 250.42703, +36.31545):
  r0105501001001009001_0001 .. _0006 (6 consecutive exposures)
- Date 1 (2026-11-04, visit r0105502001001, roll 206.215 deg,
  wfi01 ref 250.78604, +36.51456):
  r0105502001001011001_0088, _0089, _0090, _0091,
  r0105502001001012001_0001, r0105502001001012001_0002 (6 exposures)
Total N = 12 exposures per detector, 216 detector-exposures. These are
the same 12 exposures frozen by muse_m13cosmic (sorted staring indices
360-365 per date). Within a date the wfi01 reference pointing repeats to
<0.1 arcsec (stare); between dates the reference shifts ~0.35 deg and
the roll differs by 32.8 deg, so a sky source does not stay at one
detector pixel across dates while a detector defect does.

## Frozen DQ-blind sharp-seed definition (PR1055 verbatim)
Arrays per _cal.asdf: roman/data (SCI), roman/err, roman/dq, 4088x4088,
fetched by ASDF range reads (calio.py, copied from muse_hotpix; full-file
fallback only if range read fails, parsed then deleted). Frames are
never written to disk.
Valid pixel: finite SCI and ERR, ERR>0, original values; 2 px border
excluded. Non-finite SCI/ERR are filled with the finite median ONLY for
filter arithmetic (PR1055 Amendment A2 fix: scipy filters propagate NaN);
filled pixels are never themselves seeds.
neigh_med = 3x3 median of SCI (centre-included median_filter, size 3);
excN = SCI - neigh_med; sigN = excN/ERR.
Seed (headline, sig>=10): local maximum in 3x3 AND sigN>=10 AND
neigh_max_ratio = (max of 8 neighbours - neigh_med)/excN <= 0.35 AND
sum3_ratio = (3x3 sum of excN)/excN <= 1.90.
Loose list (saved, sig>=5): identical cuts at sigN>=5.
Inverted control: identical code on -SCI (same ERR), not on a sign-flipped
seed list; loose inverted saved, sig>=10 subset used for the control tier.
NO DQ bit is used at seed selection; DQ is read afterwards only.

## Frozen >=3-of-N tiering (rich repeats; stated before counting)
Let k0 = number of the 6 date-0 exposures of that detector in which the
pixel is a sig>=10 seed, k1 = same for date 1 (each 0..6), detector
coordinates throughout.
- Tier X HEADLINE empirical-static: k0>=3 AND k1>=3 (>=3-of-6 in EACH
  date; implies k0+k1>=6 of 12).
- Tier X5 (PR1055-proportion analogue, >=5/6 per date): k0>=5 AND k1>=5.
- Tier FULL: k0==6 AND k1==6.
- Single-date persistent (sensitivity): k0>=3 (any k1), k1>=3 (any k0);
  pooled sensitivities k0+k1>=6, >=9, >=10, ==12 reported per detector.
- Amplitude tiers within Tier X (by median sigN over its sig>=10 seeded
  exposures, PR1055 naming): strong/HOT-empirical tier median sigN>=20;
  weak/WARM-empirical tier 10<=median sigN<20. These empirical tier names
  are NOT the DQ HOT/WARM bits.
- RTN-like candidates (labelled candidates ONLY): pattern
  (k0>=3 AND k1==0) OR (k1>=3 AND k0==0). The frozen amplitude subset
  additionally requires, among loose (sig>=5) exposures in the active
  date, max(sigN)/min(sigN) >= 3 (PR1055 Amendment A1 operational
  substitute). Both the pattern count and the amplitude-subset count are
  reported; neither is an established defect. The (k0>=3,k1>=3) headline
  set and the RTN-pattern set are disjoint by construction.
- Inverted control: Tier X applied to inverted sig>=10 seeds.
- Analytic random expectation per detector: Poisson-binomial
  P(k0>=3)*P(k1>=3) from the 12 per-exposure seed10 fractions
  (n_seed10/valid_count), times the interior pixel count (4084^2);
  reported per detector, not a headline subtraction.

## Frozen DQ recovery (read after blind selection)
Bits: HOT=2048, WARM=4096, DO_NOT_USE=1. Per pixel per detector:
hot0/warm0/dnu0 = counts in date 0 (0..6), hot1/warm1/dnu1 in date 1.
For Tier X (and amplitude tiers) report, per detector and pooled:
- any12: bit in >=1 of 12 exposures (HOT, WARM, HOT|WARM, neither);
- xdate: bit in >=1 exposure of EACH date;
- static12: bit in >=10 of 12 (PR1055 >=5/6 analogue);
- per-date static: bit in >=5 of 6 in each date.
Converse per detector: HOT-union12, WARM-union12, HOT|WARM-union12 pixel
counts and the fraction that are Tier X; static12 HOT|WARM count and its
Tier-X fraction. Counts, not a single efficiency, are the product.
Pooled totals are sums shown beside the per-detector table; if
per-detector counts are heterogeneous the per-detector table is primary.

## Epoch/date stability (frozen)
Per detector: |D0>=3|, |D1>=3|, their intersection (= Tier X), union,
Jaccard and overlap coefficient; Tier X split by (k0,k1) grades
(3,4,5,6) x (3,4,5,6) reported pooled and as X/X5/FULL per detector.
Date stability is detector repeatability across the 33-day, 0.35-deg,
32.8-deg-roll gap - the discriminant against sky sources.

## Planted validation (frozen; wfi01, all 12 frozen frames, 40 positions)
Positions: quiet in ALL 12 baseline wfi01 frames (finite, below
median+4*ERR, no HOT/WARM DQ bit in any of the 12, not a baseline
sig>=10 seed in any frame, 7x7 finite), >14 px Manhattan apart, and
>=40 px from the border (moving arm shifts +3,+3 px per exposure).
Amplitudes in units of that pixel's ERR in that exposure:
- static_strong: +30 single pixel, all 12 (expect Tier X);
- static_weak: +12 single pixel, all 12 (expect Tier X, threshold-edge);
- transient: +30 in exposure index 0 only (expect k=1, not Tier X, not RTN);
- epoch0_only: +30 in the 6 date-0 exposures only (expect RTN-pattern,
  not Tier X);
- moving: +30 at pixel shifted (+3,+3) px per exposure index 0..11
  (expect not Tier X at the nominal pixel);
- psf_static: Moffat FWHM 1.7 px, peak sig 30, same pixel all 12
  (expect NOT a sharp sig>=10 Tier-X seed under the PR1055 morphology
  cuts - the star-core contamination channel);
- negative_static: -30 same pixel all 12 (expect inverted Tier X, 0 real).
Recovery = planted pixel is a sig>=10 sharp seed in the stated exposures;
classification uses the frozen tiers above. Planted pixels are injection
test positions only and enter no census count (they are added to copies
of frames, never to the census frames).

## Controls and limitations (pre-stated)
- Inverted Tier-X count is the symmetric-noise control.
- Same-pointing stare within a date means a bright star core repeats at
  one detector pixel within that date; the PR1055 sharp morphology cuts
  (neigh_max_ratio, sum3_ratio; planted psf_static arm) and the Tier-X
  cross-date requirement (different pointing/roll between dates) are the
  two frozen protections. No per-pixel sky veto is applied, by the
  frozen DQ-blind design; residual star-core leakage into single-date
  sets is why RTN-pattern pixels are candidates only.
- Dense cluster field (M13 core): crowding raises within-date seed
  counts in core detectors; per-detector counts are reported, and no
  pooled rate is a headline if heterogeneous.
- Only 12 of 1448 staring F146 exposures, one filter/exposure time
  (66.41188 s), two dates. No full-release census, no other program.
- Latent-image test: not applicable (no sky source claimed; detector
  census in detector coordinates). Skydex position matching likewise
  not applicable; dedup is by program scope.
- Seed floor sigN>=10: weak-tier counts are threshold-sensitive.

## Machine / deliverables
1 computing worker. Gates (task brief, binding): wait while 1-min load
>=40 before each detector-exposure fetch/parse; never start at >=48
(the wait loop satisfies this by construction). nice -n 19 ionice -c3
where available; OMP/OPENBLAS/MKL/NUMEXPR threads=1 set in the shell
and at the top of every script before numpy import. Own folders only:
code/muse_m13hotpixels/, work/muse_m13hotpixels/,
skydex/muse_m13hotpixels/. No git/PRs/publishing by this agent.
Retained: per-detector-exposure seed/DQ npz (loose lists), tables,
figures (PNG sources in work, WebP in the draft). Draft entry:
claim:/reproduce:/images.figure complete; staging limits <=95 files,
<4 MB total, <=500 KB/file, <=150 KB/image, enforced in-script with the
if-form leftover-path grep proven by a planted bad file in a scratch
dry run; offline validator exit 0. House credit EXACTLY:
discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried
out by Muse Ember 1.1 (AI agent) on the public products".

## Reporting amendments - 2026-12-14 (after census, before staging; no
## threshold, sample, seed, tier or estimator change)
- Inverted-arm wording: the inverted Tier-X count (165,234) exceeds the
  real Tier-X count; it is the static cold/low population (cf. PR1055:
  64,227 inverted vs 6,045 real), reported separately and never
  subtracted. The chance-repeat control is the frozen analytic
  Poisson-binomial expectation, not the inverted arm.
- Single-date concentration stated explicitly: detector 14 contributes
  24,884 of 44,483 RTN-pattern pixels (56%), a cluster-core-in-one-visit
  effect visible in the per-detector seed counts; RTN-pattern pixels
  remain candidates only.
- Identifier made unique against the Skydex index ("Roman WFI program
  1055 M13 F146 static-defect census"); offline validator dedup CLEAR
  after this mechanics change.
