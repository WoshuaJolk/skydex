# muse_1007hotpixels RULES - FROZEN 2026-12-14 before any program-1007 SCI pixel was counted for this task

Seen before freezing: AGENTS_COMMON.md; progress.md; progress-muse.md tail and
PLAN_BACKGROUND.md on kurn (read 2026-12-14); published PR1055 method via
sibling muse_kephotpix (1087 mirror of PR1055) read-only; sibling
muse_1007cosmic inventory/RULES structure read-only (program-1007 structure
only). Amendment after this file must be dated with reason and what had
already been seen. Pilot/planted substrates are excluded from census counts.
No git/PRs by this agent. House credit EXACTLY: discoverer
"@pmcao"; found_by "@pmcao, with
Muse Ember 1.1 (AI agent)"; measured_by "@pmcao, with
the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".

## Audit first (metadata only, 00_inventory.py, run 2026-12-14 before pixel counting)
Program 1007 L2: 9792 _cal files, 544 exposures, 136 visits (_0001.._0004
repeats each), 8 filters x 68 exposures. Visit wfi01 target centres cluster
(greedy, new pointing if >0.01 deg from all centroids) into 17 pointings,
8 visits (one per filter) each. Measured overlaps:
- Within (pointing,filter) cell, repeat-to-repeat centre offsets <=0.126 arcsec
  (~1 px): the 4 repeats are subpixel dithers on essentially the same detector
  footprint. Detector-coordinate repeatability within a cell is therefore the
  only repeat axis a cell provides.
- Same pointing across filters: centre spread within a pointing median
  4.32 arcsec, max 7.75 arcsec (~40-70 px). The same sky therefore falls tens
  of pixels away on the detector in another filter at the same named pointing.
- Neighbouring pointing centres are as close as 57 arcsec (next 57, 114, 114,
  114 arcsec): the mosaic heavily overlaps in sky, at detector shifts of
  hundreds of pixels. Pointing instances must not be pooled as if disjoint
  sky, and a detector pixel static across pointings/filters is a much
  stronger detector (not sky) statement than within one cell.
No L2 SCI/ERR/DQ pixel content was read during the audit (bucket key listing
plus 136+ wcs headers only). No 1007 seed/static count was computed before
this freeze.

## Topic and dedup
Static-defect (hot/warm pixel) census, program 1007 ONLY. This entry mirrors
the frozen DQ-blind sharp-seed empirical-static definition of hotpix PR1055
(deep fields 1049/1084 F158, >=5-of-6) as proportionately applied by
muse_kephotpix (1087, >=3-of-4), applied here ONLY to program 1007 cells
(below). Program 1007 does not occur in PR1055 or in the 1087 census; no
pooled count/rate with PR1055/kephotpix/PR923 is a headline. A labelled
comparison quoting published PR1055 numbers (from the kephotpix entry text)
is allowed. Sibling muse_1007cosmic used 1007 L2 exposures of (partly) the
same procedural pointing/filter selection for a cosmic-ray rate with a
static-seed EXCLUSION; this task measures the static set itself, its tiers
and its DQ recovery, on all 18 detectors. Overlap of input exposures with
that sibling is stated in the entry; the observable is different.
Skydex index check 2026-12-14 (match.py --program 1007): no static-defect
entry for program 1007.

## Gates (task brief, overrides older AGENTS_COMMON values for this run)
1 worker at a time, on kurn only (no Mac compute). Wait while 1-min load
>=40; never start at >=48. Thread vars =1 set before numpy import in every
script; nice -n 19 ionice -c3 where provided (run_all.sh).

## Frozen sample (procedural; inventory fills the IDs, no survivor choice)
Pointings 0 and 16 of the 17 sorted by (ra,dec) wcs-target centroid x filters
F062 (66.41188 s) and F146 (60.08694 s) x all 18 detectors x repeats
_0001.._0004 = 16 exposures, 288 detector-exposures, 72 cells of
(pointing, filter, detector) each with exactly 4 repeats. Frozen cell =
(pointing, filter, detector); the four repeats of its visit are the repeat
axis. If inventory had not shown exactly 4 repeats per selected cell,
counting would stop for a dated amendment (it did: 16/16 exposures present).

## Frozen DQ-blind sharp-seed definition (mirrors PR1055/PR923 seed, seedlib.py)
Arrays per _cal.asdf: roman/data (SCI), roman/err, roman/dq, 4088x4088.
Valid pixel: finite SCI and ERR, ERR>0, interior (2 px border excluded).
NO DQ bit is used at seed selection (DQ read only afterwards).
neigh_med = median of 8 neighbours (non-finite SCI filled by 128x128 block
median for the neighbour maps only, as in the mirrored seedlib).
Seed pixel: 3x3 local maximum AND (SCI - neigh_med)/ERR >= 10. sigN recorded.
Inverted control seed: 3x3 local minimum AND -sigN >= 10, same code.

## Frozen empirical-static definition (per cell, detector coordinates)
k = number of the cell's 4 repeats in which the pixel is a seed.
- EMPIRICAL STATIC (primary, per cell): k >= 3. stable4 k==4, stable3 k==3.
- Tiers by median sigN over seeded repeats: strong >=20 ("empirical-hot
  tier"), weak 10-20 ("empirical-warm tier"). Empirical only, NOT DQ bits.
- Repeat-pattern cross-tab k=0..4 per cell. Half-pattern CANDIDATES ONLY:
  k==2 with seeds exactly in repeats {1,2} or exactly in {3,4} (labelled
  candidates only, never established defects; repeats are ~80 s apart so
  this is a within-cell repeat-pattern label, not an RTN identification).
- Inverted empirical-static control: inverted seed k_inv >= 3 (per cell).

## Aggregations (frozen; cell-instance vs unique pixel kept separate)
Per-cell counts are primary. Aggregations report BOTH:
(a) cell-instance sums (a detector pixel static in m cells counts m times);
(b) unique (detector,pixel) counts (static in >=1 searched cell).
Per-detector table (18): cell-instance static, unique static, static in
>=2 cells, static in both pointings (any filter), static in both filters
(any pointing), stable4/stable3 instances, tiers, inverted instances,
half-pattern candidates, DQ recovery (below, on cell-instances).
Per-pointing (2) and per-filter (2) tables: cell-instance sums and unique
(detector,pixel) within the group. Pooled totals are sums shown with the
per-detector table; no pooled rate is a headline over heterogeneous detectors.
Secondary rate: counts per 10^6 valid pixels (median valid per detector-cell).

## DQ recovery (frozen, computed after blind selection)
Bits HOT=2048, WARM=4096, DO_NOT_USE=1. Per cell-pixel: bit counts over the
cell's 4 repeats. recovery_any: >=1 of 4. recovery_majority: >=3 of 4.
Per cell/detector/pooled: N_static, & HOT_any, & WARM_any, & (HOT|WARM)_any,
& neither, & HOT_majority, & WARM_majority, & DNU_any/majority; converse
DQ-side: HOT-union, WARM-union, fraction also empirical-static (same cell).
Both directions reported; no single efficiency headline without the counts.

## Planted validation (frozen; cell p00 F062 wfi01, its 4 repeats, 40 positions/cell)
Positions: quiet in ALL 4 baseline frames (finite, < median+4*ERR, no
HOT/WARM DQ bit in any, not a baseline seed, 7x7 finite), >14 px apart.
Cells (amplitude in units of that pixel's ERR in that exposure):
- static_strong: +30 single pixel, same pixel, all 4 repeats.
- static_weak: +12 single pixel, same pixel, all 4 repeats.
- firsthalf_only: +30 same pixel, repeats 1-2 only (expect half-pattern, not static).
- moving: +30, pixel shifted (+5,+5) px per repeat (expect not static at nominal pixel).
- psf_static: Moffat FWHM 1.7 px, peak sig 30, same pixel all 4 (report as measured;
  a seeding PSF core is the star-core leakage channel).
- negative_static: -30 same pixel all 4 (expect inverted-static only).
Recovery = planted position is a seed in the stated repeats under the frozen
definition; static recovery = k>=3 (tier by median sigN). Planted substrate
excluded from census counts; its unplanted census count enters once via census.

## Controls and limitations pre-stated
- Inverted-static control through identical logic bounds symmetric noise.
- Within-cell repeats are ~1 px apart: a bright star core seeding at the same
  detector pixel in >=3 repeats enters the static set (psf_static arm measures
  this channel). Cross-pointing (>=57 arcsec sky shift) and cross-filter
  (~4-8 arcsec) persistence at one detector pixel are reported as separate
  unique-pixel aggregates precisely because they exclude sky more strongly;
  they are not the primary per-cell definition.
- Pointing instances overlap heavily (57 arcsec nearest centres): per-pointing
  counts share sky but not detector pixels; no disjoint-sky claim is made.
- Only 2/17 pointings, 2/8 filters (all 18 detectors), one date (2026-11-14/15).
  No full-program or full-release census. Weak tier is threshold-sensitive (sig>=10 floor).
- Latent-image test N/A (no sky source claimed; detector census). Skydex
  position matching / known-object checks N/A to detector coordinates.
