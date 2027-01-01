# muse_kephotpix RULES - FROZEN 2026-12-13 before static-defect counting
Amendments after this file must be dated with reason. Pilot/planted substrates
are excluded from census counts. No git/PRs by this agent.

## Topic and dedup
Static-defect (hot/warm pixel) census, Kepler tile, program 1087 only.
Dedup vs hotpix PR1055 (deep-fields static-defect census): this entry mirrors
the frozen DQ-blind sharp-seed empirical-static method described for PR1055
and the identical PR923/kepcosmic seed maps, applied ONLY to program 1087
(F146, 28.46223 s). No pooled count/rate with PR1055 or PR923 programs is a
headline; a labelled comparison quoting published PR1055 numbers is allowed
if taken from that entry text, otherwise no comparison number is invented.
This is a measurement entry. RTN-like pixels are labelled candidates only,
never established defects.

## Gates (task brief, overrides older AGENTS_COMMON values for this run)
1 worker at a time. Wait while 1-min load >= 40; never start at >= 48.
Thread vars =1 set before numpy import in every script; nice -n 19 and
ionice -c3 where the platform provides them (run_all.sh uses them if present).

## Main sample (frozen; inventory confirms IDs, does not choose survivors)
Same 4 exposures x 18 detectors = 72 detector-exposures as the mirrored
1087 census sample, every detector exactly 4 times (2 per epoch):
- Epoch A 2026-10-09: r0108701001001001001_0001, r0108701001001001001_0002
- Epoch B 2026-11-03: r0108702029001001012_0001, r0108702029001001012_0002
Epoch B is the closest other-date tile to epoch A in the 1087 inventory
(no same-tile revisit); detector-coordinate repeatability, not same-sky
coverage, is the measurement. 00_inventory.py re-lists the public bucket
and fetches only these 4 wcs headers to confirm times/targets/exptime.

## Frozen DQ-blind sharp-seed definition (mirrors PR923/hotpix seed)
Arrays per _cal.asdf: roman/data (SCI), roman/err, roman/dq, 4088x4088.
Valid pixel: finite SCI and ERR, ERR>0, interior (2 px border excluded).
NO DQ bit is used at seed selection (DQ is read only afterwards).
Maps: neigh_med = median of 8 neighbours; excN = SCI - neigh_med.
Seed pixel: local maximum in 3x3 AND excN/ERR >= 10. (sigN = excN/ERR
at the pixel is recorded for every seed.)
Inverted control seed: local minimum AND -excN/ERR >= 10, same code.

## Frozen empirical-static classes (detector coordinates, per detector)
Let k = number of the 4 exposures of that detector in which the pixel is a seed.
- EMPIRICAL STATIC (primary): k >= 3.
- stable4: k == 4. stable3: k == 3.
- Amplitude tiers (secondary, by median sigN over seeded exposures):
  strong tier median sigN >= 20 ("empirical-hot tier");
  weak tier 10 <= median sigN < 20 ("empirical-warm tier").
  Tier names are empirical only; they are NOT the DQ HOT/WARM bits.
- Epoch pattern (secondary): counts by (nA in epoch A 0..2, nB in epoch B 0..2).
  Cross-epoch stable = nA>=1 and nB>=1 (automatic for k>=3).
- RTN-like CANDIDATE (labelled candidate only, never a claimed defect):
  k == 2 with both seeds in one epoch and none in the other
  ((2,0) or (0,2)); i.e. pair-persistent in one epoch, absent in the other.
  Also reported: k==2 split (1,1) as non-RTN-like repeat for contrast.
- Inverted empirical-static control: inverted seed with k_inv >= 3.

## DQ recovery (frozen, computed after blind selection)
Bits: HOT=2048, WARM=4096, DO_NOT_USE=1 (verified in headers/products;
if a bit value is absent from all DQ arrays that is reported, not assumed).
Per pixel per detector: hotcnt/warmcnt = #exposures (0..4) with the bit set.
- recovery_any: bit in >=1 of 4. recovery_majority: bit in >=3 of 4 (secondary).
Primary tables per detector and pooled:
  N_static, N_static & HOT_any, & WARM_any, & (HOT|WARM)_any, & neither,
  & HOT_majority, & WARM_majority;
  DQ-side recall: N_HOTunion, N_WARMunion, fraction also empirical-static;
  precision-style: fraction of empirical-static also DQ HOT/WARM (above).
Confusion counts are the product; no single "efficiency" headline without them.

## Counts/rates (frozen)
Primary product is per-detector counts (18 detectors) of empirical-static
pixels, stable3/stable4, strong/weak tiers, DQ-recovered/neither, and
RTN-like candidates. Secondary rate: counts per 10^6 valid pixels
(valid = interior finite pixels, median per detector over 4 exposures).
No pooling across detectors is a headline if per-detector counts are
heterogeneous; pooled totals are shown as sums with the per-detector table.
Epoch stability: per-detector and pooled (nA,nB) cross-tab for k>=2 pixels;
fraction of empirical-static that is cross-epoch is 100% by construction
for k>=3, so the informative stability numbers are stable4 vs stable3 and
the (2,0)/(0,2) RTN-like candidate counts vs (1,1).

## Planted validation (frozen; wfi01, all 4 exposures, 40 positions/cell)
Positions: quiet in ALL 4 baseline wfi01 frames (finite, < median+4*ERR,
no HOT/WARM DQ bit in any of the 4, not a baseline seed), >14 px apart.
Cells (amplitude in units of that pixel's ERR in that exposure):
- static_strong: +30 single pixel, same detector pixel, all 4 exposures.
- static_weak: +12 single pixel, same pixel, all 4 exposures.
- epochA_only: +30 same pixel, epoch A exposures only (expect RTN-like pattern).
- moving: +30, pixel shifted (+5,+5) px per exposure (expect not static).
- psf_static: Moffat FWHM 1.7 px, peak sig 30, same pixel all 4 (expect NOT seed-static).
- negative_static: -30 same pixel all 4 (expect inverted-static, not real static).
Recovery = planted position is a seed in the stated exposures under the
frozen seed definition; static recovery = k>=3 (and tier by median sigN).

## Controls and limitations pre-stated
- Inverted-static count is the noise/symmetry control for empirical-static.
- Different-pixel (moving) and PSF planted arms bound sky-source leakage:
  a real sky source sits at different detector pixels across dithers/tiles,
  so detector-static persistence should not select it; epoch A pair is only
  ~2 min apart with a small dither, so (2,0) RTN-like candidates can be
  contaminated by near-repeat sky/flat features - hence "candidates only".
- Epoch B is a different tile (~3 deg); stability is detector repeatability.
- Single filter/exposure time (F146 28.46223 s); no full-release census.
- Latent-image test N/A (no sky source claimed; detector census).
- Seed threshold sigN>=10 is a detection floor; weak-tier counts are
  threshold-sensitive and labelled as such.
