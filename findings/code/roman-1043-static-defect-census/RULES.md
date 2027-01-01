# muse_1043hotpixels RULES - FROZEN 2026-12-14 before any L2 pixel counting for this census
Amendments after this file must be dated with reason. Pilot/planted substrates
are excluded from census counts. No git/PRs/publishing by this agent.

## Topic and dedup
Static-defect (hot/warm pixel) census, program 1043 main pointing only.
Dedup vs hotpix PR1055 (deep-fields 1084/1049 F158 static-defect census,
>=5/6 empirical-static) and kephotpix PR1410 (program 1087 Kepler tile
F146, >=3/4 empirical-static): this entry mirrors the same DQ-blind
sharp-seed empirical-static concept (seed statistic of PR1410/PR1055
family) applied ONLY to program 1043 main pointing, F158. No pooled
count/rate with PR1055 or PR1410 is a headline; a labelled comparison
quoting the published headline numbers from those entries is allowed.
This is a measurement entry. RTN-like pixels are labelled candidates
only, never established defects. No sky source is claimed.

## Gates (task brief)
1 computing worker. Wait while 1-min load >= 40; never start at >= 48.
nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR threads=1 set in shell
and at top of every script before numpy import.

## Audit first (done 2026-12-14 before freezing; headers/catalogue counts only, no L2 pixel values examined)
00_inventory.py listed the public 1043 L2 bucket (719 exposures,
12942 _cal.asdf files) and fetched the wfi01 _wcs.asdf header of every
exposure (work/muse_1043hotpixels/inventory_all.csv). Findings:
- One main pointing: all exposures but one stray F062 (RA 270.13,
  Dec +66.50, 2026-09-21) target RA 294.317-294.321, Dec +46.384-46.388.
  17 dates in 8 filters; typically 32 exposures/date = 8 filters x 4
  repeats (some dates double, 62-66; extra same-day F062 visits).
- Undithered repeats: within an epoch-filter group of 4, target
  positions agree to ~0.00003 deg (~0.1 arcsec), i.e. repeats land on
  the same detector pixel to sub-pixel level (sibling catalogue audit
  similarly: within-epoch repeat scatter a few mas). Within-epoch
  repetition alone therefore cannot separate a defect from a star;
  the cross-epoch roll change is the sky discriminant (next bullet).
- Epochs (the diff1007 sel dates also used by sibling 1043 agents):
  E0 2026-09-20, E1 2026-10-23, E2 2026-11-15. pa_v3 roll (wfi01 _wcs
  headers): 276.65 / 250.88 / 228.11 deg. E0 target is offset from
  E1/E2 by (+0.00413, +0.00389) deg (~15, ~14 arcsec). Baselines
  E1-E0 33.5 d, E2-E1 22.4 d. A sky source therefore sits at very
  different detector pixels in different epochs except near the
  rotation centre; a detector-static pixel repeats in detector
  coordinates in all epochs.
- First-exposure caveat: sibling catalogue audit (muse_1043pmroman)
  found the E0 _0001 frames defective under catalogue cuts (F158
  _0001 kept 892 detections vs ~30k siblings, despite similar raw
  row counts in work/muse_1043deepvar/exposures.csv). Release-wide,
  first exposures of some visits are trailed (AGENTS_COMMON.md).

## Frozen main sample (procedural; 01_select.py applies it to inventory_all.csv)
Program 1043 main pointing, filter F158 (66.41188 s), epochs
E0 2026-09-20 / E1 2026-10-23 / E2 2026-11-15, repeats _0002, _0003,
_0004 of each epoch (sequence _0001 excluded blind in every epoch as
a first exposure, per the audit caveat above; applied before any
pixel counting here, not based on seed counts). 9 exposures x 18
detectors = 162 detector-exposures, every detector exactly 9 times
(3 per epoch):
- E0: r0104301001001004001_0002/_0003/_0004
- E1: r0104304003001005001_0002/_0003/_0004
- E2: r0104305003001005001_0002/_0003/_0004
Excluded: the other 14 dates, other filters, the stray pointing, and
all _0001 repeats. No other-date or pooled-program count is claimed.

## Frozen DQ-blind sharp-seed definition (mirrors PR1410 kephotpix seedlib verbatim)
Arrays per _cal.asdf: roman/data (SCI), roman/err, roman/dq, 4088x4088.
Valid pixel: finite SCI and ERR, ERR>0, interior (2 px border excluded).
NO DQ bit is used at seed selection (DQ read only afterwards).
neigh_med = median of 8 neighbours (non-finite SCI filled with the
128x128 block median for neighbour maps only; candidate validity
still requires original finite SCI/ERR).
Seed: 3x3 local maximum AND (SCI - neigh_med)/ERR >= 10.
Inverted control seed: 3x3 local minimum AND -(SCI-neigh_med)/ERR >= 10.

## Frozen empirical-static classes (detector coordinates, per detector; k = seeds among the 9 exposures)
- EMPIRICAL STATIC (primary): k >= 7 of 9 (proportionate to >=3/4 of
  PR1410 and >=5/6 of PR1055; k>=7 guarantees >=1 seed in every epoch
  since at most 3 seeds per epoch).
- Sensitivity (not headline): k>=6, k>=8, k==9 counts also reported.
- Amplitude tiers (secondary, median sigN over seeded exposures):
  strong tier median sigN >= 20 ("empirical-hot tier"); weak tier
  10 <= median sigN < 20 ("empirical-warm tier"). Tier names are
  empirical only, NOT the DQ HOT/WARM bits.
- Epoch pattern (n0,n1,n2), each 0..3, cross-tabulated for k>=2
  pixels per detector and pooled. Cross-epoch-complete = seeded in
  all 3 epochs (automatic for k>=7).
- RTN-like CANDIDATE (labelled candidate only, never a claimed
  defect): >=2 seeds in exactly one epoch and 0 in the other two
  (patterns (2,0,0)/(3,0,0) and permutations). Contrast patterns
  (k==2 split across epochs) reported alongside.
- Inverted empirical-static control: inverted seed k_inv >= 7.

## Frozen DQ recovery (computed after blind selection)
Bits HOT=2048, WARM=4096, DO_NOT_USE=1. Per pixel per detector:
hotcnt/warmcnt/dnucnt = #exposures (0..9) with bit set.
Primary: recovery_any = bit in >=1 of 9. Secondary majority:
>=5 of 9, and >=7 of 9 counts. Per detector and pooled:
N_static, N_static & HOT_any, & WARM_any, & (HOT|WARM)_any, & neither,
& HOT/WARM majority counts; DQ-side unions and fraction also
empirical-static. Confusion counts are the product.

## Counts/rates (frozen)
Primary product is per-detector counts (18 detectors): empirical-
static, k==9/8/7 splits, strong/weak tiers, DQ-recovered/neither,
RTN-like candidates, inverted-static. Secondary rate: per 10^6 valid
pixels (median valid count per detector over 9 exposures). Pooled
totals shown as sums only. Epoch stability: (n0,n1,n2) patterns,
k==9 vs k==8 vs k==7 split, RTN-like candidate counts vs split
contrast patterns.

## Planted validation (frozen; wfi01, all 9 exposures, 40 positions/cell)
Positions: quiet in ALL 9 baseline wfi01 frames (finite,
< median+4*ERR, no HOT/WARM DQ bit in any, not a baseline seed),
>14 px apart, 7x7 neighbourhood finite. Cells (amplitude in units
of that pixel's ERR in that exposure):
- static_strong: +30 single pixel, same pixel, all 9 (expect static).
- static_weak: +12 single pixel, same pixel, all 9 (expect static).
- epochE0_only: +30 same pixel, E0's 3 repeats only (expect
  RTN-like pattern, not static).
- moving: +30, pixel shifted (+5,+5) px per exposure in
  chronological order (expect not static at nominal pixel).
- psf_static: Moffat FWHM 1.7 px, peak sig 30, same pixel all 9
  (report measured; PSF cores may seed - contamination channel).
- negative_static: -30 same pixel all 9 (expect inverted-static).
Recovery = planted position is a seed in the stated exposures under
the frozen seed; static recovery = k>=7 (tier by median sigN).

## Controls and limitations pre-stated
- Inverted-static count is the noise/symmetry control.
- Undithered within-epoch repeats: a star sits on the same detector
  pixel in all 3 repeats of an epoch, so (a) within-epoch-only
  RTN-like candidates can be star/flat features - hence candidates
  only; (b) cross-epoch static (k>=7) is protected by the 23-26 deg
  roll changes + E0 pointing offset, except near the rotation
  centre and by chance alignments. No per-pixel sky veto (DQ-blind
  frozen design); planted PSF/moving arms bound the leakage.
- 3 epochs / 9 exposures of 719 in program 1043, one filter (F158);
  no full-release census, no pooling with PR1055/PR1410.
- Latent-image test N/A (no sky source claimed). Skydex position
  matching N/A (detector coordinates).
- Seed floor sig>=10: weak tier is threshold-sensitive by construction.

## Amendment A1 - 2026-12-14 (mechanics only, before any census counting; planted-script overflow)
First planted attempt crashed in the moving cell (IndexError: index 4088
out of bounds): with 9 exposures the (+5,+5) px/exposure shift reaches
+40 px, overflowing the frame edge for nominal positions drawn up to
4075. Fix: planted nominal positions are drawn from [12,4030) so every
shifted stamp stays in-frame. Frozen cells, amplitudes, quiet-position
criteria (>14 px apart, seed-free, HOT/WARM-free in all 9 frames) and
all census definitions unchanged. No census pixel had been counted.

## Amendment A2 - 2026-12-14 (mechanics only; pattern-encoding bug, before entry drafting)
First analyze pass encoded epoch patterns (n0,n1,n2) in base 3, which
collides when a digit is 3 (e.g. (0,3,3) and (1,1,0) share a code).
Epoch-pattern cross-tabs (epoch_patterns.csv, headline patterns dict,
pat_split2 contrast) from that pass are INVALID and were regenerated
with a base-4 encoding (code = 16*n0 + 4*n1 + n2). All headline counts
computed from direct boolean masks (static tiers, DQ confusion,
RTN-like candidate mask, epoch 2-of-3 counts) were unaffected and
unchanged. Frozen definitions unchanged.
