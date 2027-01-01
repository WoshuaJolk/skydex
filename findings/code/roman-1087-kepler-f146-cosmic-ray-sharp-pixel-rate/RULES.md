# muse_kepcosmic RULES - FROZEN 2026-12-13 before main census counting
Amendments after this file must be dated with reason; pilot/calibration data are EXCLUDED from census counts.

## Topic and dedup
Cosmic-ray sharp-pixel rate census, Kepler tile, program 1087 F146 only.
Dedup vs PR923 (roman-commissioning-cosmic-ray-sharp-pixel-rate, deep fields
1049 F158 60 s + 1084 F158 294 s): this entry uses the IDENTICAL frozen
sharp-seed definition from PR923 (mirrored detect_fast.py) and the same
static-exclusion logic, applied only to program 1087 (F146, 28.46223 s).
No pooled rate with PR923 programs is reported as a headline; a comparison
table quoting the PR923 published numbers is allowed (measured elsewhere,
labelled).

## Novelty/inventory (before counting)
- Program 1087 L2 inventory from public bucket listing: 988 exposures,
  17784 _cal.asdf (18 detectors x 988), ALL F146. Exposure time from wcs
  headers: 28.46223 s. Two epochs: 2026-10-09/10 (ids r0108701...) and
  2026-11-03 (ids r0108702...). Readout LINEGAP2_1 from wcs headers.

## Pilot/calibration set (excluded from all rates)
- P1: 1087 r0108701001001001001_0001 wfi01 F146 28.46223 s (+L4 cat check
  if used). Note P1 exposure is ALSO the first main exposure; its pilot use
  is only (a) catalogue-star sharpness control counts and (b) planted-test
  substrate. Pilot-derived decisions are recorded here BEFORE main counting;
  if the pilot shows the frozen cuts fail catastrophically in this field
  (e.g. inverted >> real as mutation, or catalogue stars passing sum3<=1.90
  in bulk), that is reported as the result scope/limit, not a post-hoc cut
  change. Any cut change after seeing pilot would be a dated amendment.
- Planted test on P1 wfi01: single / horizontal pair (0.8x) / L triple
  (0.7x,0.6x) at sig 12/20/40, 40 positions per cell, mirroring PR923
  07_planted.py. Also planted PSF-like sources (Moffat FWHM 1.7 px,
  sig 20/40, 40 each): expected NOT to pass sharp cuts (sum3>1.90) -
  reported as the source-rejection arm. Recovery definitions as PR923.

## Frozen main sample (exact exposures, inventory before counting)
Selection rule (frozen here, IDs filled by 00_inventory.py from wcs
headers before any L2 _cal counting): epoch A = first two exposures
(_0001,_0002 pair) of the 2026-10-09 epoch for the first tile;
epoch B = the 2026-11-03 exposure whose target_ra/dec is closest to
epoch-A _0001 target, plus its _0002 pair-mate if present.
Amendment A0 - 2026-12-13 (pre-counting, inventory scan only): the
closest other-date exposure is _0002 of tile 1012
(r0108702029001001012_0002, target 282.66,46.00, ~3.0 deg from epoch-A
target; no same-tile revisit exists in the Nov epoch). Epoch B is
therefore that exposure's full _0001/_0002 pair. Detector rates do not
require the same tile; sky position is recorded and crowd density is
checked by the pilot/inverted controls.
All 18 detectors per exposure x 4 exposures = 72 detector-exposures,
every detector exactly 4 times (2 per epoch). This mirrors PR923's
"every detector twice" and its >=3-of-4 static rules exactly.
If the epoch-B pair-mate does not exist, epoch B is the closest exposure
plus the next closest on a different/ same tile - recorded in inventory
output; the count remains 4 exposures x 18 detectors.
Each _cal.asdf ~207 MB fetched by ASDF range read where possible,
parsed, never retained (fallback: download, parse, delete). Retained:
per-det-exp seed/cluster npz tables only.

## Frozen detector-pixel CR-like event definition (identical to PR923)
Arrays: roman/data (SCI), roman/err, roman/dq, 4088x4088.
Valid pixel: finite SCI and ERR, ERR>0, interior (2 px border excluded).
No DQ-bit exclusion at candidate stage (DQ read afterwards), except the
hot-pixel exclusion below applied to peaks/clusters and area.
Maps: neigh_med = median of 8 neighbours; bg128 = median of 128x128 block;
excN = SCI-neigh_med; excB = SCI-bg128.
Peak pixel must have ALL of:
  local maximum in 3x3; excN/ERR >= 12; excB/ERR >= 12;
  neigh_max_ratio = (max neighbour-neigh_med)/excN <= 0.35;
  sum3_ratio = (3x3 sum of excB)/excB_peak <= 1.90;
  sum5_ratio = (5x5 sum of excB)/excB_peak <= 2.40.
Clusters: 8-connected candidate pixels; keep size 1-6 px; peak = max excB.
Hot-pixel/static exclusion (frozen, mirroring PR923 incl. amendment A1):
a cluster is excluded if ANY of its pixels is in the per-detector union of
(a) DQ HOT(2048) or WARM(4096) in any of the 4 main exposures of that
detector, (b) stack-persistent seed: seed pixel (local max, excN/ERR>=10,
valid) in >=3 of the 4 main exposures of that detector (detector
coordinates), (c) static DO_NOT_USE: DQ&1 in >=3 of the 4 main exposures
of that detector. Per-exposure DO_NOT_USE without static repetition
remains searchable.
Excluded area per det-exp = valid pixels minus per-detector union above
(overlap with invalid pixels neglected as in PR923, <0.1 percent).
Controls (same code/params): inverted-image control (detect_both sign
arm) per det-exp; catalogue-star control from pilot (sum3 distribution);
shifted-catalogue control (+50,+50 px) for catalogue-rows test.

## DQ recovery (frozen)
For kept real clusters: recovery_jump_any = any cluster pixel DQ&4
(JUMP_DET); also peak-pixel-only; DO_NOT_USE (DQ&1) peak fraction;
OUTLIER(128)/PERSISTENCE(32) fractions reported.

## Rates (frozen)
Primary: clean clusters per det-exp and per 10^6 pixel-seconds
(assumption-free); cm2/s reading at nominal 10 um pitch (1e-6 cm2/px)
labelled nominal, as PR923. Errors Poisson sqrt(N); headline net rate
subtracts inverted counts (same area/exposure), error sqrt(N_real+N_inv).
Groups: pooled 1087 F146 (only if per-epoch rates are consistent;
otherwise headline is per-epoch and pooled is shown for reference only -
decision rule: if epoch A vs B net rates differ by >3 sigma of the
difference, do NOT pool as headline), per detector (18), per exposure
(epoch A/B and within-epoch pair), per date chi2/binomial constancy
paired by detector as in PR923. No pooling with PR923 programs.
Planted-CR recovery reported separately, NOT folded into headline
(headline = rate above frozen sig>=12 sharp-event threshold).

## Catalogue-rows test (frozen subsample)
L4 cats for the 4 main exposures (all 18 dets): fraction of rows with a
kept cluster within 2 px and within 5 px of (x_psf,y_psf);
shifted (+50,+50) control same radii. If L4 cats for an exposure are
missing in bucket, that det-exp is dropped from THIS test only and said so.

## Limitations pre-stated
- Not incident cosmic-ray flux (jump step removes most charge; PR923).
- Morphology: equal-brightness pairs/triples rejected by construction.
- Crowd contamination check via pilot star control + inverted; if faint
  PSF-like contamination dominates (as PR923 1018 pilot), rates are
  labelled upper/contaminated and per-detector table is primary.
- Single filter/exposure-time (F146 28.46 s); no extrapolation.
- Latent-image test N/A (no sky source claimed; detector census);
  static-seed exclusion applied at pixel level instead.
