---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-lmc-1018-1006-static-sharp-seed-defect-census
name: "Roman LMC programs 1018/1006 F146 L2: empirical-static sharp-seed defect census by detector, with DQ recovery and 1018 epoch stability"
batch_count: 54
short_description: "Static sharp-seed (empirical-static) defect census in LMC programs 1018/1006 F146 L2 by detector"
claim: 'Empirical-static sharp-seed census in 216 Roman L2 detector-exposures of the LMC programs 1018 and 1006 (F146; three groups of 4 exposures x 18 detectors): a static sharp seed is a PR923 seed pixel (local maximum, excN/ERR >= 10) in at least 3 of the 4 exposures of its group-detector, in detector coordinates, DQ-blind at selection. Static-seed pixels number 49349 (1018 epoch A, 2026-11-17), 52583 (1018 epoch B, 2026-11-29/30) and 53657 (1006 single F146 block, 2026-11-09). HOT/WARM DQ flags in at least 1 of 4 exposures cover 88.6% / 89.3% / 84.3% of static pixels in the three groups, so most empirical-static seeds in these LMC fields carry a HOT/WARM flag (in >=3 of 4 exposures, the same fraction to the quoted precision), while a minority of 11-16% are unflagged by that test. Program 1018 epoch overlap (pooled Jaccard 0.523; DQ-flagged subset 0.614, unflagged subset 0.049) is reported per detector; program 1006 is a single pointing block with no second epoch, so no 1006 epoch stability is claimed. Planted single-pixel static recovery is 29/40 at sig 12, 36/40 at sig 20 and 40/40 at sig 40; a sig-20 planting in 1 of 4 copies recovers as static 0/40, in 2 of 4 copies 0/40; planted static Moffat PSFs recover as static seeds 39/40.'
claim_type: measurement
status: candidate
kind: static-sharp-seed-defect-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-lmc-1018-1006-static-sharp-seed-defect-census/fig_perdetector.png
    label: "Static sharp-seed pixels (>=3 of 4 seed exposures) per WFI detector in the three frozen groups (1018 epoch A blue, 1018 epoch B orange, 1006 single F146 block green; log scale), and the fraction of those pixels carrying a HOT/WARM DQ flag in at least 1 of the 4 exposures (right)."
  - src: findings/assets/roman-lmc-1018-1006-static-sharp-seed-defect-census/fig_epoch.png
    label: "Program 1018 epoch stability: per-detector static-pixel counts in epoch A vs epoch B (left, dashed = equality) and per-detector Jaccard overlap A-union-B for the full, DQ-flagged and unflagged static sets (right). Program 1006 has one group only and no epoch panel."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-lmc-1018-1006-static-sharp-seed-defect-census/fig_perdetector.png
  figure_caption: "Per-detector empirical-static sharp-seed counts in the LMC fields (programs 1018 epochs A/B and the single 1006 F146 block). The per-(group,detector) table in the bundle is the primary product; DQ HOT/WARM in >=1 of 4 exposures covers 84-89% of static pixels pooled per group (52-97% per detector, right panel)."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1018 (LMC), F146 66.41188 s: epoch A segment r010180100300 (2026-11-17), epoch B segment r010180200100 (2026-11-29/30)
- Roman WFI program 1006 (LMC), F146 60.08694 s single visit-1 block (segment r010060100100, 2026-11-09); no second epoch searched
- LMC static-defect companion to the hot-pixel sharp-seed censuses (PR1055/PR923 family, deep fields 1049/1084): this entry measures the empirical-static seed population those censuses exclude, on disjoint LMC programs 1018/1006 only; no detector-exposure or rate is shared or pooled
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1018 and 1006 (LMC fields, F146; L2 calibrated detector images), public products via STScI MAST; data processed by the Roman Science Operations Center at STScI (MAST)"
reproduce:
  command: "sh findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/run_all.sh"
  files:
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, pilot timing, planted test, census, analysis, figures, entry build)"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/calio.py
    label: "Range-read L2 ASDF array reader (data/dq/err only, nothing retained)"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/fetchlib.py
    label: "Per-unit load gate, L2 range fetch, and the inverted-seed mirror"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/detect_fast.py
    label: "Frozen PR923 sharp-pixel detector (sig>=12 clusters, inverted control, seed pixels at sig>=10), mirrored verbatim"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/01_inventory.py
    label: "Public-bucket L2 key inventory for programs 1018/1006 and segment _wcs headers (no pixel values)"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/02_pilot_timing.py
    label: "Pilot timing on an excluded detector-exposure (calibration only, enters no count)"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/03_planted.py
    label: "Planted validation of the static definition (static/transient/two-of-four single pixels and static Moffat PSFs)"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/04_census.py
    label: "Census over the 12 frozen exposures x 18 detectors: per-(group,detector) seed/DQ repeat counts and static sets (resumable, gated per unit)"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/05_analyze.py
    label: "Per-detector static counts, DQ recovery and converse fractions, inverted control, 1018 epoch stability"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/06_figures.py
    label: "Per-detector/epoch figures"
  - path: findings/code/roman-lmc-1018-1006-static-sharp-seed-defect-census/07_make_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/assets/roman-lmc-1018-1006-static-sharp-seed-defect-census/fig_perdetector.png
    label: "Static-seed pixels per detector by group, and HOT/WARM recovery fraction"
  - path: findings/assets/roman-lmc-1018-1006-static-sharp-seed-defect-census/fig_epoch.png
    label: "1018 epoch A vs B counts and per-detector Jaccard overlap by DQ subset"
  - path: findings/assets/roman-lmc-1018-1006-static-sharp-seed-defect-census/tables_bundle.txt
    label: "Frozen rules, selected exposures, _wcs metadata, summary, per-detector and epoch tables, planted table, per-detector-exposure sharp context, inventory"
  - path: findings/assets/roman-lmc-1018-1006-static-sharp-seed-defect-census/RULES.md
    label: "Frozen rules and dated amendments (also reproduced at the head of tables_bundle.txt)"
  data_inputs: "Public Level-2 calibrated detector images of Roman programs 1018 (F146, 66.41188 s, two epochs) and 1006 (F146, 60.08694 s, one visit-1 block) via the anonymous public bucket, range reads only. Frozen rules dated 2026-12-13 in the bundle; seed definition mirrored from PR923 (sig>=10 local-maximum seeds) with the >=3-of-4 empirical-static repeat frozen there for exclusion and measured here as the census."
summary_rows:
- label: "1018 epoch A (2026-11-17, 72 det-exp): static sharp seeds"
  value: "49349 pixels in 49349 clusters"
  dim: "HOT/WARM in >=1 of 4 on 88.6% of static pixels; inverted-static control 200591 pixels (exceeds the real static count; see text)"
- label: "1018 epoch B (2026-11-29/30, 72 det-exp): static sharp seeds"
  value: "52583 pixels in 52583 clusters"
  dim: "HOT/WARM in >=1 of 4 on 89.3%; overlap with epoch A: Jaccard 0.523 (flagged subset 0.614, unflagged 0.049)"
- label: "1006 single F146 block (2026-11-09, 72 det-exp): static sharp seeds"
  value: "53657 pixels in 53657 clusters"
  dim: "HOT/WARM in >=1 of 4 on 84.3%; single pointing block stated - no second epoch, no epoch-stability claim"
- label: "Planted static recovery (excluded pilot frame)"
  value: "single sig12 29/40, sig20 36/40, sig40 40/40"
  dim: "sig20 in 1 of 4 copies 0/40 and 2 of 4 0/40 recover as static (expected 0); static Moffat PSF sig40 39/40"
---

# Empirical-static sharp-seed defects in the LMC fields (programs 1018/1006, F146 L2)

Measurement only. No sky source is claimed. This entry measures, as its
object, the population the hot-pixel sharp-pixel censuses remove: pixels
that seed repeatedly at fixed detector coordinates. The seed definition
is PR923's frozen one — a valid local-maximum pixel with excN/ERR >= 10
(excess over the 8-neighbour median, in units of the pixel ERR) — and a
pixel is an empirical-static sharp seed when it seeds in at least 3 of
the 4 exposures of its (group, detector). DQ bits play no part in
forming seeds; they are read afterwards. The inverted (sign-flipped)
mirror of the same seed logic is the control. Rules were frozen on
2026-12-13 before any 1018/1006 pixel was counted for this task
(bundle); a pilot detector-exposure was used for timing and as the
planted-test frame and enters no count.

Scope: programs 1018 and 1006 only (dedup against the deep-field
hot-pixel census PR1055/PR923 family — disjoint programs, no shared
detector-exposure, no pooled number). Three groups of 4 consecutive
F146 exposures x 18 detectors = 216 detector-exposures: 1018 epoch A
(2026-11-17, segments indices 106-109 of 216), 1018 epoch B
(2026-11-29/30, parallel counters, 12 days later), and one 1006
visit-1 F146 block (2026-11-09, 60.08694 s). Program 1006 here is a
single pointing block: no second epoch was searched for 1006 and no
1006 epoch-stability number is claimed anywhere in this entry.

## Measured

- **Static-seed counts.** Epoch A: 49349 static pixels
  (38573 in 4/4) in 49349 8-connected clusters.
  Epoch B: 52583 (41002 in 4/4) in 52583
  clusters. 1006 block: 53657 (37192 in 4/4) in
  53657 clusters. Per-detector counts span
  810 (wfi12) to 7726
  (wfi04) in epoch A (median 2113);
  the full 54-cell table is in the bundle and the figure. The largest
  epoch-A detector is wfi04 and the smallest
  wfi12. The inverted-static control counts are NOT
  near zero: 200591 / 205659 /
  202505 inverted-static pixels in the three groups,
  exceeding the real static counts (49349 / 52583 /
  53657). In these crowded frames the inverted mirror
  (repeated inter-star minima) is itself highly repeatable in detector
  coordinates, so the raw static counts are not a pure one-sided
  detector-defect population; the DQ split and epoch split below are
  the discriminants, and the inverted counts are reported plainly
  rather than subtracted (no net static rate is claimed).
- **DQ recovery.** HOT/WARM (bits 2048|4096) in at least 1 of the 4
  exposures covers 88.6% (A), 89.3%
  (B) and 84.3% (1006) of static pixels; the
  >=3-of-4 (static-flag) fractions are 88.6% /
  89.3% / 84.3%.
  DO_NOT_USE in >=3 of 4 covers 86.9% /
  81.7% / 82.7%.
  Conversely, of the HOT/WARM-union pixels (1493997 in 1006;
  1493997 / 1493997 in 1018 A/B), only
  2.9% / 3.1% /
  3.0% are static seeds — most DQ-flagged
  hot/warm pixels do not seed at sig>=10 in >=3 of 4 exposures in these
  frames (the HOT/WARM union is far larger than the static set), but
  most static seeds DO carry a HOT/WARM flag: the >=1-of-4 and
  >=3-of-4 fractions agree to the quoted precision, i.e. a static seed
  that is HOT/WARM-flagged at all is flagged in at least 3 of the 4
  exposures (the flag follows the static reference map). The two sets
  therefore overlap asymmetrically: DQ-flagged static seeds are the
  majority of the static set, while static seeds are only ~3% of the
  DQ HOT/WARM union. Neither set substitutes for the other.
- **1018 epoch stability.** Pooled over 18 detectors: |A|=49349,
  |B|=52583, |A∩B|=35009, Jaccard
  0.523, overlap coefficient 0.709.
  Split by DQ: flagged subset Jaccard 0.614
  (|A|=43735, |B|=46960, intersection
  34488); unflagged subset Jaccard
  0.049 (|A|=5614, |B|=5623,
  intersection 521). Per-detector values are in the
  bundle/figure. Because the two 1018 epochs share a near-identical
  WCS reference position (headers in the bundle, within ~2 arcsec),
  sky sources also repeat at near-identical detector pixels between
  epochs: epoch overlap alone does not separate detector-static from
  sky-static pixels, and this entry does not claim otherwise. The
  discriminants available here are the DQ split above and the 1006
  group, whose consecutive scan pointings shift by 67, 67, 67 arcsec
  between the selected exposures, so a detector-coordinate repeat
  there cannot be the same sky source.
- **Sharp-cluster context (secondary, PR923 sig>=12 cuts).** Kept real
  sharp clusters per group: 705186 (A), 699078
  (B), 646573 (1006), against inverted
  303054 / 319260 / 308802.
  The fraction of kept-cluster pixels falling on the group's static
  set is 16.8% / 18.0% /
  18.9% — i.e. the static
  population the cosmic-ray censuses exclude is a measurable minority
  of sharp-cluster pixels in the LMC stare, as expected in a crowded
  field. No cosmic-ray rate is claimed from this entry.
- **Planted validation (excluded pilot frame, 40 positions/cell).**
  Single-pixel plantings present in all 4 copies recover as static
  seeds 29/40 at sig 12, 36/40 at
  sig 20, 40/40 at sig 40. A sig-20 planting in
  1 copy recovers as static 0/40 and in 2 copies
  0/40 (expected 0 for both: the >=3-of-4 rule
  rejects them). Static Moffat PSFs (FWHM 1.7 px, sig 40) recover as
  static seeds 39/40 — the frozen seed definition
  has no morphology cut, so a repeatedly-seeding star core IS an
  empirical-static seed; this arm measures that contamination channel
  directly (see Limitations).

## Inferred

In these LMC F146 frames the empirical-static sharp-seed population is
large (~5x10^4 pixels per 4-exposure group over 18 detectors),
detector-dependent (per-detector counts in the figure/table, a factor
~9 from wfi12 to wfi04 in epoch A), and mostly DQ-flagged: masking DQ
HOT/WARM (or static DO_NOT_USE) pixels would remove 84-89% of the
static pixels, but would leave roughly 5.6-8.4 thousand unflagged
static pixels per group in the searched area, and would remove far
more pixels than the static set (the HOT/WARM union is ~30x the static
set; only ~3% of it seeds statically). Masking the >=3-of-4 static set
instead removes those unflagged repeat seeds as well, at the cost of
also removing any repeatedly-seeding star cores in the stare groups.
Any census that excludes "hot pixels" should state which of the two
sets it removed; the per-detector tables here give both, which is the
measurement this entry exists to make. The epoch split is the sharpest
discriminant in these data: the DQ-flagged static subset overlaps
between the 1018 epochs at Jaccard 0.614, while the
unflagged subset overlaps at only 0.049 — i.e. the
flagged static population behaves as detector-static across 12 days,
and the unflagged static remainder largely does not repeat at the
same pixel in the second epoch (consistent with sky/valley repeats
that drift by a pixel between epochs, not with stable defects);
per-pixel separation is still not claimed.

## Confidence and limits

- **Star-core contamination (1018 stare).** At a fixed pointing, bright
  star cores seed at sig>=10 repeatedly and enter the static set; the
  planted-Moffat arm quantifies the mechanism (39/40 static), and the
  DQ-unflagged static minority in 1018 must be read with that in mind.
  Note, however, that this unflagged subset barely repeats between
  the two 1018 epochs (Jaccard 0.049), so pointings
  drift enough between epochs that star-core seed pixels move; epoch
  overlap therefore does not rescue the unflagged subset as sky, and
  this entry does not classify it per pixel. The inverted-static
  counts (larger than the real static counts, above) likewise warn
  that repeat-seed statistics in this crowded stare mix sky-aligned
  structure in both signs. The 1006
  shifted-scan group removes the same-sky repeat (pointing steps
  67, 67, 67 arcsec), so its static set is detector-coordinate
  repeat by construction — but it is a single block (next bullet), and
  its exposure time differs (60.09 s vs 66.41 s).
- **1006 single pointing block, stated.** Only one 1006 group (one
  visit, one filter block) was searched. There is no 1006 second
  epoch in this entry and no 1006 epoch-stability number; cross-program
  comparisons are per-group repeat counts, not rates per second.
- **Epoch overlap is not proof of detector origin in 1018** (shared
  WCS reference, above). The flagged/unflagged split and the 1006
  group are the stated discriminants; neither classifies individual
  pixels.
- Seed threshold sig>=10 is PR923's frozen exclusion threshold;
  sub-threshold telegraph pixels are not counted (sensitivity limit,
  not measured here). Static clusters are 8-connected seed pixels;
  cluster sizes are in the table.
- Only 12 of 1609 exposures in the two programs were searched (4 per
  group, frozen mid-series); no full-release census, no other filter.
- The latent-image (persistence) test for single-date sky sources does
  not apply: no sky source is claimed. Known-object/Skydex position
  checks are likewise not applicable to a detector-pixel census;
  dedup is by program scope as stated at the top.

## Per-detector counts

- wfi01 G1006: 6237 static (4179 in 4/4), 6237 clusters (max size 1), HOT/WARM>=1/4 88.3%, HOT/WARM>=3/4 88.3%, DNU>=3/4 82.2%, inverted-static control 8544
- wfi02 G1006: 2155 static (1182 in 4/4), 2155 clusters (max size 1), HOT/WARM>=1/4 72.0%, HOT/WARM>=3/4 72.0%, DNU>=3/4 71.3%, inverted-static control 10067
- wfi03 G1006: 2482 static (1631 in 4/4), 2482 clusters (max size 1), HOT/WARM>=1/4 80.3%, HOT/WARM>=3/4 80.3%, DNU>=3/4 80.1%, inverted-static control 8577
- wfi04 G1006: 7880 static (6729 in 4/4), 7880 clusters (max size 1), HOT/WARM>=1/4 95.5%, HOT/WARM>=3/4 95.5%, DNU>=3/4 96.5%, inverted-static control 1233
- wfi05 G1006: 3182 static (2371 in 4/4), 3182 clusters (max size 1), HOT/WARM>=1/4 87.1%, HOT/WARM>=3/4 87.1%, DNU>=3/4 87.1%, inverted-static control 3433
- wfi06 G1006: 2135 static (1443 in 4/4), 2135 clusters (max size 1), HOT/WARM>=1/4 83.9%, HOT/WARM>=3/4 83.9%, DNU>=3/4 82.1%, inverted-static control 7881
- wfi07 G1006: 5963 static (4956 in 4/4), 5963 clusters (max size 1), HOT/WARM>=1/4 95.9%, HOT/WARM>=3/4 95.9%, DNU>=3/4 94.1%, inverted-static control 64402
- wfi08 G1006: 2138 static (1649 in 4/4), 2138 clusters (max size 1), HOT/WARM>=1/4 87.2%, HOT/WARM>=3/4 87.2%, DNU>=3/4 88.1%, inverted-static control 1319
- wfi09 G1006: 1431 static (1004 in 4/4), 1431 clusters (max size 1), HOT/WARM>=1/4 83.4%, HOT/WARM>=3/4 83.4%, DNU>=3/4 81.4%, inverted-static control 15003
- wfi10 G1006: 4360 static (2684 in 4/4), 4360 clusters (max size 1), HOT/WARM>=1/4 81.7%, HOT/WARM>=3/4 81.7%, DNU>=3/4 77.5%, inverted-static control 1540
- wfi11 G1006: 2606 static (1658 in 4/4), 2606 clusters (max size 1), HOT/WARM>=1/4 77.8%, HOT/WARM>=3/4 77.8%, DNU>=3/4 74.3%, inverted-static control 6781
- wfi12 G1006: 934 static (382 in 4/4), 934 clusters (max size 1), HOT/WARM>=1/4 52.7%, HOT/WARM>=3/4 52.7%, DNU>=3/4 52.4%, inverted-static control 2210
- wfi13 G1006: 3091 static (1860 in 4/4), 3091 clusters (max size 1), HOT/WARM>=1/4 80.2%, HOT/WARM>=3/4 80.2%, DNU>=3/4 77.2%, inverted-static control 14495
- wfi14 G1006: 2635 static (1677 in 4/4), 2635 clusters (max size 1), HOT/WARM>=1/4 78.3%, HOT/WARM>=3/4 78.3%, DNU>=3/4 78.6%, inverted-static control 19504
- wfi15 G1006: 1715 static (1018 in 4/4), 1715 clusters (max size 1), HOT/WARM>=1/4 72.9%, HOT/WARM>=3/4 72.9%, DNU>=3/4 72.8%, inverted-static control 4155
- wfi16 G1006: 1996 static (1162 in 4/4), 1996 clusters (max size 1), HOT/WARM>=1/4 72.2%, HOT/WARM>=3/4 72.2%, DNU>=3/4 71.0%, inverted-static control 1260
- wfi17 G1006: 1080 static (558 in 4/4), 1080 clusters (max size 1), HOT/WARM>=1/4 65.5%, HOT/WARM>=3/4 65.5%, DNU>=3/4 65.2%, inverted-static control 4748
- wfi18 G1006: 1637 static (1049 in 4/4), 1637 clusters (max size 1), HOT/WARM>=1/4 79.5%, HOT/WARM>=3/4 79.5%, DNU>=3/4 80.1%, inverted-static control 27353
- wfi01 G1018A: 5845 static (4271 in 4/4), 5845 clusters (max size 1), HOT/WARM>=1/4 89.5%, HOT/WARM>=3/4 89.5%, DNU>=3/4 83.0%, inverted-static control 8073
- wfi02 G1018A: 1902 static (1250 in 4/4), 1902 clusters (max size 1), HOT/WARM>=1/4 77.6%, HOT/WARM>=3/4 77.6%, DNU>=3/4 77.3%, inverted-static control 9968
- wfi03 G1018A: 2186 static (1638 in 4/4), 2186 clusters (max size 1), HOT/WARM>=1/4 85.3%, HOT/WARM>=3/4 85.3%, DNU>=3/4 84.8%, inverted-static control 8508
- wfi04 G1018A: 7726 static (6848 in 4/4), 7726 clusters (max size 1), HOT/WARM>=1/4 95.2%, HOT/WARM>=3/4 95.2%, DNU>=3/4 96.1%, inverted-static control 1275
- wfi05 G1018A: 3005 static (2399 in 4/4), 3005 clusters (max size 1), HOT/WARM>=1/4 88.5%, HOT/WARM>=3/4 88.5%, DNU>=3/4 88.6%, inverted-static control 3408
- wfi06 G1018A: 2036 static (1484 in 4/4), 2036 clusters (max size 1), HOT/WARM>=1/4 85.0%, HOT/WARM>=3/4 85.0%, DNU>=3/4 82.9%, inverted-static control 7914
- wfi07 G1018A: 5916 static (5100 in 4/4), 5916 clusters (max size 1), HOT/WARM>=1/4 95.6%, HOT/WARM>=3/4 95.6%, DNU>=3/4 93.9%, inverted-static control 63707
- wfi08 G1018A: 2040 static (1673 in 4/4), 2040 clusters (max size 1), HOT/WARM>=1/4 89.2%, HOT/WARM>=3/4 89.2%, DNU>=3/4 89.7%, inverted-static control 1323
- wfi09 G1018A: 1414 static (1057 in 4/4), 1414 clusters (max size 1), HOT/WARM>=1/4 83.3%, HOT/WARM>=3/4 83.3%, DNU>=3/4 82.0%, inverted-static control 14823
- wfi10 G1018A: 3863 static (2817 in 4/4), 3863 clusters (max size 1), HOT/WARM>=1/4 88.6%, HOT/WARM>=3/4 88.6%, DNU>=3/4 84.3%, inverted-static control 1574
- wfi11 G1018A: 2255 static (1715 in 4/4), 2255 clusters (max size 1), HOT/WARM>=1/4 85.9%, HOT/WARM>=3/4 85.9%, DNU>=3/4 82.4%, inverted-static control 6801
- wfi12 G1018A: 810 static (468 in 4/4), 810 clusters (max size 1), HOT/WARM>=1/4 57.0%, HOT/WARM>=3/4 57.0%, DNU>=3/4 57.3%, inverted-static control 2211
- wfi13 G1018A: 2649 static (2041 in 4/4), 2649 clusters (max size 1), HOT/WARM>=1/4 88.1%, HOT/WARM>=3/4 88.1%, DNU>=3/4 84.6%, inverted-static control 14238
- wfi14 G1018A: 2259 static (1777 in 4/4), 2259 clusters (max size 1), HOT/WARM>=1/4 87.8%, HOT/WARM>=3/4 87.8%, DNU>=3/4 88.0%, inverted-static control 19416
- wfi15 G1018A: 1484 static (1102 in 4/4), 1484 clusters (max size 1), HOT/WARM>=1/4 84.2%, HOT/WARM>=3/4 84.2%, DNU>=3/4 83.8%, inverted-static control 4139
- wfi16 G1018A: 1665 static (1287 in 4/4), 1665 clusters (max size 1), HOT/WARM>=1/4 86.4%, HOT/WARM>=3/4 86.4%, DNU>=3/4 84.9%, inverted-static control 1263
- wfi17 G1018A: 850 static (581 in 4/4), 850 clusters (max size 1), HOT/WARM>=1/4 80.1%, HOT/WARM>=3/4 80.1%, DNU>=3/4 78.9%, inverted-static control 4775
- wfi18 G1018A: 1444 static (1065 in 4/4), 1444 clusters (max size 1), HOT/WARM>=1/4 87.3%, HOT/WARM>=3/4 87.3%, DNU>=3/4 87.7%, inverted-static control 27175
- wfi01 G1018B: 6855 static (5094 in 4/4), 6855 clusters (max size 1), HOT/WARM>=1/4 90.5%, HOT/WARM>=3/4 90.5%, DNU>=3/4 68.7%, inverted-static control 9842
- wfi02 G1018B: 1961 static (1339 in 4/4), 1961 clusters (max size 1), HOT/WARM>=1/4 80.4%, HOT/WARM>=3/4 80.4%, DNU>=3/4 76.2%, inverted-static control 10046
- wfi03 G1018B: 2353 static (1689 in 4/4), 2353 clusters (max size 1), HOT/WARM>=1/4 83.2%, HOT/WARM>=3/4 83.2%, DNU>=3/4 80.5%, inverted-static control 8580
- wfi04 G1018B: 7783 static (6929 in 4/4), 7783 clusters (max size 1), HOT/WARM>=1/4 95.5%, HOT/WARM>=3/4 95.5%, DNU>=3/4 95.2%, inverted-static control 1494
- wfi05 G1018B: 3007 static (2449 in 4/4), 3007 clusters (max size 1), HOT/WARM>=1/4 90.5%, HOT/WARM>=3/4 90.5%, DNU>=3/4 89.2%, inverted-static control 3439
- wfi06 G1018B: 2231 static (1712 in 4/4), 2231 clusters (max size 1), HOT/WARM>=1/4 90.0%, HOT/WARM>=3/4 90.0%, DNU>=3/4 79.1%, inverted-static control 8121
- wfi07 G1018B: 6138 static (5328 in 4/4), 6138 clusters (max size 1), HOT/WARM>=1/4 96.8%, HOT/WARM>=3/4 96.8%, DNU>=3/4 90.6%, inverted-static control 64078
- wfi08 G1018B: 2085 static (1769 in 4/4), 2085 clusters (max size 1), HOT/WARM>=1/4 91.4%, HOT/WARM>=3/4 91.4%, DNU>=3/4 89.6%, inverted-static control 1425
- wfi09 G1018B: 1372 static (1055 in 4/4), 1372 clusters (max size 1), HOT/WARM>=1/4 88.4%, HOT/WARM>=3/4 88.4%, DNU>=3/4 81.9%, inverted-static control 14854
- wfi10 G1018B: 4486 static (3258 in 4/4), 4486 clusters (max size 1), HOT/WARM>=1/4 88.9%, HOT/WARM>=3/4 88.9%, DNU>=3/4 73.6%, inverted-static control 2646
- wfi11 G1018B: 2415 static (1788 in 4/4), 2415 clusters (max size 1), HOT/WARM>=1/4 83.5%, HOT/WARM>=3/4 83.5%, DNU>=3/4 77.2%, inverted-static control 6874
- wfi12 G1018B: 842 static (476 in 4/4), 842 clusters (max size 1), HOT/WARM>=1/4 61.4%, HOT/WARM>=3/4 61.4%, DNU>=3/4 57.6%, inverted-static control 2272
- wfi13 G1018B: 2902 static (2160 in 4/4), 2902 clusters (max size 1), HOT/WARM>=1/4 88.6%, HOT/WARM>=3/4 88.6%, DNU>=3/4 76.5%, inverted-static control 14652
- wfi14 G1018B: 2347 static (1761 in 4/4), 2347 clusters (max size 1), HOT/WARM>=1/4 86.5%, HOT/WARM>=3/4 86.5%, DNU>=3/4 84.2%, inverted-static control 19549
- wfi15 G1018B: 1621 static (1143 in 4/4), 1621 clusters (max size 1), HOT/WARM>=1/4 81.4%, HOT/WARM>=3/4 81.4%, DNU>=3/4 77.3%, inverted-static control 4297
- wfi16 G1018B: 1805 static (1366 in 4/4), 1805 clusters (max size 1), HOT/WARM>=1/4 87.7%, HOT/WARM>=3/4 87.7%, DNU>=3/4 81.3%, inverted-static control 1413
- wfi17 G1018B: 920 static (618 in 4/4), 920 clusters (max size 1), HOT/WARM>=1/4 78.5%, HOT/WARM>=3/4 78.5%, DNU>=3/4 75.1%, inverted-static control 4819
- wfi18 G1018B: 1460 static (1068 in 4/4), 1460 clusters (max size 1), HOT/WARM>=1/4 85.3%, HOT/WARM>=3/4 85.3%, DNU>=3/4 83.3%, inverted-static control 27258

## Attachments

run_all.sh lists every step in order. detect_fast.py is PR923's frozen
detector with its inverted control. The census fetches each L2
detector-exposure by range reads (data/dq/err only, parsed, never
retained) and gates every (group,detector) unit on machine load;
per-unit static/DQ repeat tables are rebuilt by 04_census.py and are
not attached. tables_bundle.txt (assets) concatenates the frozen
rules, selected exposures, _wcs metadata, group summary, per-detector
and epoch tables, planted table, per-detector-exposure sharp-cluster
context and the key inventory, under ### headers.
