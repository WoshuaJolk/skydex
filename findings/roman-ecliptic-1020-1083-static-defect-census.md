---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-ecliptic-1020-1083-static-defect-census
name: "Roman ecliptic programs 1020 and 1083 L2: empirical-static sharp-seed defect census by detector, with DQ HOT and WARM recovery"
short_description: "Empirical-static defect census in ecliptic 1020 and 1083 L2 images by detector, against DQ HOT/WARM maps"
claim: 'Empirical-static sharp-seed defect census in 216 Roman L2 detector-exposures of the ecliptic programs 1020 and 1083 (6 exposures x 18 detectors per program; DQ-blind seed frozen as in PR1055, static = seed in >=5 of 6 exposures of its detector): program 1020 (F062, 306.75962 s, three epoch visits Sep-Nov 2026) has 9498 empirical-static pixels (per detector 61 to 1441, median 397), program 1083 (stepped triples, 294.10974 s, 2026-10-08) has 18575 (per detector 154 to 4539, median 496). Static-DQ HOT/WARM recovery of empirical-static pixels is 92.6% (1020) and 93.4% (1083). RTN-like switching pixels are labelled candidates only (2320 in 1020, 3518 in 1083), never established defects. No sky source is claimed.'
claim_type: measurement
status: candidate
kind: static-defect-pixel-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-ecliptic-1020-1083-static-defect-census/fig_perdetector.webp
    label: "Empirical-static pixels (>=5 of 6 DQ-blind sharp seeds, detector coordinates) per 1e6 valid pixels per detector, with DQ static HOT or WARM (>=5 of 6) pixels as black dots, for program 1020 F062 306 s (left) and program 1083 stepped triples 294 s (right), log scale."
  - src: findings/assets/roman-ecliptic-1020-1083-static-defect-census/fig_classes.webp
    label: "Pooled per-program empirical-static counts (>=5 of 6), the 6/6 subset, the >=4/6 sensitivity count, RTN-like candidates only, and the inverted-static control, log scale."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
  figure: findings/assets/roman-ecliptic-1020-1083-static-defect-census/fig_perdetector.webp
  figure_caption: "Per-detector empirical-static pixel counts against DQ static HOT/WARM counts in the ecliptic 1020 and 1083 samples. Per-detector tables in the bundle are the primary product; pooled totals hide detector-to-detector scatter."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1020 (ecliptic fields, F062 306.75962 s, visits 01/03/04 in Sep-Nov 2026)
- Roman WFI program 1083 (ecliptic fields, stepped triples 294.10974 s, 2026-10-08)
summary_rows:
- label: "1020 F062 306 s (108 det-exp): empirical-static pixels (>=5/6 sharp seeds)"
  value: "9498 pixels (7505 in 6/6, 5889 HOT-tier, 3609 WARM-tier)"
  dim: "per detector 61 to 1441, median 397; static-DQ HOT/WARM recovery 92.6%, any-static-DQ recovery 98.1%"
- label: "1083 triples 294 s (108 det-exp): empirical-static pixels (>=5/6 sharp seeds)"
  value: "18575 pixels (15772 in 6/6, 10665 HOT-tier, 7910 WARM-tier)"
  dim: "per detector 154 to 4539, median 496; static-DQ HOT/WARM recovery 93.4%, any-static-DQ recovery 96.4%"
- label: "RTN-like switching candidates only (seed 2-4 of 6, loose-sig ratio >=3)"
  value: "2320 pixels in 1020 and 3518 pixels in 1083"
  dim: "labelled candidates only, not established defects; inverted-static controls 221266 and 226773 pixels"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning programs 1020 and 1083 (ecliptic fields; L2 calibrated detector images roman/data SCI, roman/err, roman/dq); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, programs 1020 and 1083 (L2 _cal.asdf detector images)
  release: First public commissioning release (bucket listing of 2026-12-09)
reproduce:
  command: "See attached code bundle and run_all.sh (load gate wait at >=40, never start at >=48, 1 worker, nice 19 ionice c3, threads 1). Range reads only; no calibrated frame retained; scripts rebuild the per-detector tables from the public products."
  files:
  - path: findings/code/roman-ecliptic-1020-1083-static-defect-census/run_all.sh
    label: Gated pipeline in order (load gate, inventory, planted validation, census, analysis, figures, entry build)
  - path: findings/code/roman-ecliptic-1020-1083-static-defect-census/calio.py
    label: Range-read L2 ASDF array reader copied from muse_hotpix (data dq err only, nothing retained)
  - path: findings/code/roman-ecliptic-1020-1083-static-defect-census/seedlib.py
    label: PR1055 DQ-blind sharp-seed detector (sig>=5 loose list, sig>=10 headline cuts, inverted arm)
  - path: findings/code/roman-ecliptic-1020-1083-static-defect-census/00_inventory.py
    label: Repeat-structure audit from the release key index and wfi01 wcs headers (no pixel values)
  - path: findings/code/roman-ecliptic-1020-1083-static-defect-census/02_planted.py
    label: Planted validation on the pilot frame (static transient first-trio moving PSF negative cells)
  - path: findings/code/roman-ecliptic-1020-1083-static-defect-census/01_census.py
    label: Census over the 12 frozen exposures by 18 detectors (resumable per detector-exposure, load-gated)
  - path: findings/code/roman-ecliptic-1020-1083-static-defect-census/03_analyze.py
    label: Per-detector static counts, DQ recovery, RTN-like candidates, inverted control, trio stability, epoch patterns
  - path: findings/code/roman-ecliptic-1020-1083-static-defect-census/04_figs.py
    label: Per-detector and pooled-class figures
  - path: findings/code/roman-ecliptic-1020-1083-static-defect-census/05_make_entry.py
    label: This entry and the tables bundle, numbers read from the measured tables
  - path: findings/assets/roman-ecliptic-1020-1083-static-defect-census/fig_perdetector.webp
    label: Empirical-static versus DQ-static pixels per 1e6 valid pixels per detector and program
  - path: findings/assets/roman-ecliptic-1020-1083-static-defect-census/fig_classes.webp
    label: Pooled static classes, sensitivity counts, RTN-like candidates and inverted control per program
  - path: findings/code/roman-ecliptic-1020-1083-static-defect-census/tables.txt
    label: Frozen rules, inventory, selected exposures, summary, per-detector and epoch tables, planted table, census log
---
## What was measured

This is a detector-pixel census, not a sky-source claim. It mirrors the frozen DQ-blind sharp-seed empirical-static definition of the hotpix deep-fields census (PR1055, roman-wfi-static-defect-pixel-census): a sharp seed is a valid pixel (finite SCI and ERR, ERR>0, 2 px border excluded) that is a 3x3 local maximum with (SCI minus 3x3 median)/ERR >=10, neighbour-max ratio <=0.35 and 3x3 sum ratio <=1.90, with the PR1055 A2 non-finite fill used only for filter arithmetic. No DQ bit plays any part in forming seeds; DQ is read afterwards. An empirical-static pixel seeds in >=5 of the 6 exposures of its (program, detector) at the same detector pixel. Tiers split the static set by median seed significance (>=20 HOT-tier empirical, 10-20 WARM-tier empirical; empirical names only, not DQ bits). RTN-like pixels (seed in 2-4 of 6, loose sig>=5 in 2-4 of 6, loose max/min sig >=3) are labelled candidates only.

Repeat structure was audited first from the release key index and wcs01 headers (00_inventory.py; no pixel values counted before RULES.md froze). Program 1020 has 420 exposures in 140 segments: 70 four-suffix segments at 306.75962 s (pointing pairs stepped 237-290 arcsec between suffix pairs) and 70 two-suffix segments at 120.17387 s. Program 1083 has 240 exposures: 40 three-suffix stepped triples at 294.10974 s (236.7 arcsec steps) plus zero-step stare segments of 24 and 48 exposures, which were not used because same-pixel sky repeats there cannot separate sky from detector. The frozen primary sample is 6 exposures per detector per program, 216 detector-exposures in all: 1020 F062 306 s pairs from visits 01 (2026-09-15), 03 (2026-10-24) and 04 (2026-11-01), taking suffixes 0001 and 0003 of the first F062 segment of each visit (steps 236.7, 290.2 and 290.2 arcsec within pairs, different fields between visits); and 1083 stepped triples in F062 and F158 on 2026-10-08 (same three pointings in both filters, steps 236.7 arcsec). Steps of this size move a sky source by roughly 2000 detector pixels, so a sky core cannot seed at the same detector pixel in >=5 of 6 exposures except through the same-pointing filter pairs in 1083 (which contribute at most 2 of the 6 exposures).

## Per-detector counts and DQ recovery

Program 1020: 9498 empirical-static pixels pooled over 18 detectors (7505 in 6/6; 5889 HOT-tier, 3609 WARM-tier; sensitivity >=4/6 count 22652; analytic random-persistence expectation 0.0 pixels pooled). Per detector the counts run from 61 to 1441 (median 397); the per-detector table is attached and is the product to use for a single-detector number. DQ static HOT bits cover 523304 pixels, WARM 970693, DO_NOT_USE 2096932 (bit in >=5 of 6). Recovery: 92.6% of empirical-static pixels carry a static HOT or WARM bit, 98.1% carry any static bit among HOT/WARM/DO_NOT_USE; conversely 99.4% of static HOT|WARM pixels are not empirical-static at the frozen sharp-seed definition (definition-relative, not a statement that DQ is wrong).

Program 1083: 18575 empirical-static pixels pooled (15772 in 6/6; 10665 HOT-tier, 7910 WARM-tier; sensitivity >=4/6 count 21531; random expectation 0.0). Per detector 154 to 4539 (median 496). DQ static HOT 523304, WARM 970693, DO_NOT_USE 2320450. Recovery HOT/WARM static 93.4%, any-static 96.4%, false rate 98.8%.

The inverted-image control through the identical repeat logic gives 221266 inverted-static pixels in 1020 and 226773 in 1083 (cold/low pixels, reported as control, not hot defects). Read the real static counts beside these controls and beside the random-persistence expectations in the table.

## Comparison with PR1055 (labelled, not pooled)

PR1055 reported 6,045 pixels seed-positive in >=5 of 6 exposures across deep fields 1084 F158 294 s (3 dates) and 1049 F158 60 s (3 dates), 4,293 HOT-tier and 1,752 WARM-tier, with static-DQ HOT/WARM recovery 94.3% (any static bit 99.9%) and 99.6% of static DQ HOT/WARM pixels not empirical-static. Those numbers use >=5-of-6 persistence as here, on F158 deep-field exposures; they are quoted only as the published reference. No count or rate in this entry is pooled with PR1055, PR1410 (1087), PR1426 (1054) or PR1458 (1018/1006).

## Epoch and split stability

1020 position-trio split (seed >=2/3 in suffix-0001 exposures of the three visits versus >=2/3 in suffix-0003 exposures): 25566 versus 24365 pixels pooled, overlap 22202, Jaccard 0.801. 1083 filter-trio split (F062 >=2/3 versus F158 >=2/3): 29727 versus 22763, overlap 20111, Jaccard 0.621. Epoch-pattern counts for pixels seeding in >=2 exposures are in the attached epoch_patterns table (1020 patterns by visit counts, 1083 by filter counts); the largest patterns are listed in the bundle summary. For empirical-static pixels (k>=5) cross-epoch presence is automatic, so the informative stability numbers are 6/6 versus exactly-5/6 and the trio overlaps above. RTN-like candidates (2320 in 1020, 3518 in 1083) are labelled candidates only (3105 of the 1083 candidates are on detector 04, where the F062 trio set is far larger than the F158 trio set, a concentration reported without further interpretation): six sparse epochs cannot prove random-telegraph behaviour, and no individual candidate is claimed as a defect.

## Planted validation

On copies of the pilot frame (first 1020 exposure, wfi01), 40 quiet positions per cell: static_strong (sig 30 in all 6 copies) per-copy seeds 40/40/40/40/40/40, static 40/40; static_weak (sig 12) per-copy 37/37/37/37/37/37, static 37/40; transient (sig 30, copy 0 only) per-copy 40/0/0/0/0/0, static 0/40; first_trio (sig 30, copies 0-2) per-copy 40/40/40/0/0/0, static 0/40; moving (sig 30, shifted 5,5 px per copy) per-copy at the shifted pixel 40/40/39/40/40/40, static at the nominal pixel 0/40; psf_static (Moffat FWHM 1.7 px, peak sig 30, all copies) centre-seed per-copy 0/0/0/0/0/0, static 0/40; negative_static (-30) inverted-static 39/40 with per-copy inverted seeds 39/39/39/39/39/39. Planted recovery is reported separately and is not folded into any census count. The PSF arm bounds the same-pixel star-core channel under the sharp cuts: a PSF core that seeds repeatedly at one detector pixel would enter the static set, and the measured arm shows whether it does under these cuts.

## Limitations and what was not checked

Only 12 exposures are measured (6 per detector per program) of 660 ecliptic exposures in the release; 1020 is F062 at 306 s and 1083 is the stepped triples only (120 s pairs, other filters and the 1083 stare segments are not measured). Empirical-static is a repeat statistic under frozen cuts, not a physical defect catalogue: pixels seeding below sig 10, broad warm pixels without a sharp neighbour excess, and defects present in fewer than 5 of 6 exposures are missed by construction, and the WARM tier is threshold-sensitive. The latent-image test is not applicable (no sky source is claimed) and no external catalogue position check applies to detector coordinates. Sub-threshold telegraph behaviour, other filters, and any time evolution beyond the sampled epochs were not checked.

## Attachments

run_all.sh lists every step in order. calio.py is the range-read L2 reader. seedlib.py is the frozen PR1055 sharp-seed detector. 00_inventory.py is the repeat-structure audit. 02_planted.py is the planted validation. 01_census.py is the gated census. 03_analyze.py builds per-detector tables, DQ confusion counts, stability splits and candidate counts. 04_figs.py makes the figures. 05_make_entry.py regenerates this entry and tables.txt. tables.txt bundles the frozen rules, inventory, selected exposures, summary, per-detector table, epoch patterns, planted table and per-detector-exposure census log; bulky per-pixel lists are rebuilt by 01_census.py and 03_analyze.py and are not attached.
