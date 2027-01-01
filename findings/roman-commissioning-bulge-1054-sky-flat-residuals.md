---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-bulge-1054-sky-flat-residuals
name: "Roman commissioning: large-scale sky-flat residual pattern reproducibility in the bulge field program 1054"
short_description: "Post-plane residual pattern per detector/filter in crowded bulge 1054 vs shuffle and split-half controls"
claim: "Large-scale (arcminute-to-detector) sky-flat / background residual structure is measured in the Roman commissioning Galactic bulge program 1054, a crowded field, from masked L2 cal pixels, in a sample frozen on 2026-12-14 before measurement (Timing Amendment T1 reduces it to 4 exposures per filter on timing mechanics alone): 32 exposures across dates and subfields (8 filters, all 18 detectors; 576 detector-exposures measured OK). Per detector-exposure the scalar level and plane (the sky-background-levels and sky-slope terms) are removed, using 128-px block medians of catalogue-masked pixels (blocks need >=1000 usable px, a frozen crowded-field adaptation; median usable fraction 0.678); the remaining 2D fractional residual pattern is averaged over exposures in the DETECTOR frame and tested for split-half reproducibility across exposures/subfields against block-shuffle nulls, cross-detector and cross-filter correlations, a 180-degree rotation control, and a bright-source bbox-dilation variant (Amendments C1/C1b) Roll angles span only about 1.88 deg in this program (index metadata), so the discrimination between detector-fixed and sky-fixed structure rests on the pointing/subfield changes between exposures, not on large roll changes; this limit is stated wherever the result is quoted. RESULT: 3 of 144 measurable (filter,detector) maps pass all frozen gates (F062 wfi07 A8 12.93e-3 r_split 0.52, F062 wfi10 A8 12.30e-3 r_split 0.61, F087 wfi09 A8 53.28e-3 r_split 0.59); 3 of 3 finalists pass the pre-stated independent pixel-level verification (corr >= 0.5), leaving 3 verified maps. The block-shuffle calibration gives 0 of 2880 realisations passing the amplitude+reproducibility gates. No filter meets the frozen ensemble criterion (>=5 of 18 detectors in one filter), and the focal-plane (tile-scale) level-offset arrangement exceeds the detector-label permutation p99 in 3 of 8 filters. The median measurable map amplitude is 31.2 x1e-3 against a shuffle floor of 21.1 x1e-3. Passing maps are reported as CANDIDATE reproducible detector-fixed background residual patterns (candidate flat/stray residual systematics); no astrophysical diffuse-background claim is made, no source is claimed, and no cause is attributed beyond the named controls. Scoped against the deep-field sky-flat measurement in programs 1049/1062/1084 (PR1428, disjoint program), PR921 scalar levels, PR1054 plane slopes, the sky-fluctuation-power limits entry, and PR1076 multiplicative star-flat residuals; the post-plane mean-pattern reproducibility in program 1054 was unmeasured in the findings listing checked 2026-12-14."
claim_type: measurement
status: candidate
kind: sky-flat-residual-pattern-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-commissioning-bulge-1054-sky-flat-residuals/fig_rms_split.png
    label: "A amplitude vs shuffle floor, B split-half r vs null, C r distributions"
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-bulge-1054-sky-flat-residuals/fig_rms_split.png
  figure_caption: "(A) Real arcminute-scale amplitude A8 vs the block-shuffle floor per measurable (filter,detector) in program 1054; stars mark maps passing all frozen gates. (B) Split-half reproducibility r_split against the shuffled p95; the dashed line is the frozen r>=0.5 gate. (C) Split-half r distributions, real vs shuffled."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI 1054 F062 wfi07 sky-flat residual pattern
- Roman WFI 1054 F062 wfi10 sky-flat residual pattern
- Roman WFI 1054 F087 wfi09 sky-flat residual pattern
summary_rows:
- label: Sample measured
  value: "144 (filter,detector) groups; 144 measurable, 0 unmeasurable"
  dim: "32 exposures (4 per filter across dates/subfields, Timing Amendment T1), 18 detectors; 576 detector-exposures measured OK"
- label: Maps passing ALL frozen gates
  value: "3 of 144 measurable maps"
  dim: "candidate reproducible detector-frame residual patterns: F062 wfi07, F062 wfi10, F087 wfi09"
- label: Pixel-level verification
  value: "3 of 3 finalists PASS"
  dim: "independent 256-px-block clipped-mean estimator on fresh L2 range reads; corr vs frozen maps F062 wfi07 corr 0.995, F062 wfi10 corr 0.991, F087 wfi09 corr 0.991"
- label: Verified headline maps
  value: "3 of 144 measurable maps"
  dim: "maps passing all frozen gates AND the pre-stated pixel-verification threshold corr >= 0.5"
- label: Shuffle false-positive calibration
  value: "0 of 2880 block-shuffle realisations pass gates 1+2 combined"
  dim: "per-map 20 realisations, plane refitted per realisation"
- label: Median amplitude A8
  value: "31.2 x1e-3 (fractional, arcmin-scale post-plane RMS)"
  dim: "shuffle-floor median 21.1 x1e-3; mean over exposures valid in >=2/3 of the group exposures"
- label: Split-half reproducibility
  value: "median r_split 0.036 vs shuffle p95 0.207"
  dim: "chronological exposure halves; roll span over the sample is only about 1.88 deg, so subfield changes carry the discrimination"
- label: Near-passes excluded by the frozen dilation gate
  value: "0 maps pass amplitude+reproducibility but fail or lack the bright-bbox-dilation variant (Amendments C1/C1b)"
  dim: "frozen rule requires a measurable bright variant with A8_bright/A8 >= 0.5 and r_split_bright >= 0.5"
- label: Classifications
  value: "{'ORIGIN-UNRESOLVED': 1, 'FIELD-COMMON': 1, 'DETECTOR-SPECIFIC': 1}"
  dim: "DETECTOR-SPECIFIC means r_split - r_xdet >= 0.2; FIELD-COMMON means r_xdet >= r_split - 0.05"
- label: Filter-common flag
  value: "0 of 3 (r_xfilt >= 0.5)"
  dim: "median cross-filter map correlation per detector"
- label: Focal-plane (tile-scale) coherence
  value: "3 of 8 filters with C_fp > label-permutation p99"
  dim: "18-detector fractional level offsets (plane intercept vs exposure median, Amendment F1) per exposure; 1000 within-exposure label permutations"
- label: Filter ensemble criterion
  value: "NOT met in any filter"
  dim: "frozen rule: >= 5 of 18 detectors REPRODUCIBLE-PATTERN in one filter"
- label: Planted recovery
  value: "corr 0.996, amplitude ratio 1.03 [PASS]"
  dim: "quadrupole pattern injected into all exposures of one group; identical aggregation rerun"
- label: Crowded-field coverage
  value: "median usable fraction 0.678, median kept blocks 1024 of 1024"
  dim: "per detector-exposure after catalogue masking; blocks need >=1000 usable px (stated crowded-field limit)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1054 (Galactic bulge time-domain survey); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1054
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-filter median measurable arcminute-scale post-plane residual amplitude A8 (fractional x1e-3) with MAD, program 1054"
  plot:
    mode: points
    x_label: "filter central wavelength (micron, nominal)"
    y_label: "median A8 (fractional x1e-3)"
    series:
    - label: "program 1054 median A8 per filter"
      color: "#2471a3"
      points:
      - [0.62, 10.92, 2.14]
      - [0.87, 29.22, 7.91]
      - [1.06, 20.19, 6.79]
      - [1.29, 30.36, 5.61]
      - [1.46, 46.61, 9.84]
      - [1.58, 47.47, 11.3]
      - [1.84, 36.4, 8.27]
      - [2.13, 29.32, 5.43]
reproduce:
  command: "sh code/muse_bulgeskyflat/run_all.sh"
  files:
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/RULES.md
      label: Frozen rules (dated 2026-12-14, before any background statistic) including crowded-field adaptations and pixel-verification threshold
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/run_all.sh
      label: Commands in order (gated)
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/run_gated.sh
      label: Load-gated single-worker launcher (starts only below load 40, never at 48 or above, nice19 ionice3, thread vars 1)
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/l3io.py
      label: HTTP range-read helper for public-bucket ASDF arrays (copied read-only from muse_skyflat)
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/01_manifest.py
      label: Frozen sample manifest (4 exposures per filter across dates and subfields per Timing Amendment T1, first OK exposure per filter-date dropped)
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/02_measure.py
      label: L2 frames via range reads, catalogue bbox masking (Amendment C1 crowded estimator) with mag<19 bboxes dilated by 6 px per side in the bright variant, 5-sigma clip, 128-px block medians, primary and bright variants
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/03_analyze.py
      label: Frozen per-(filter,detector) statistics with arcmin maps, split-half r, shuffle and focal-plane controls
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/04_planted.py
      label: Quadrupole injection through the whole pipeline plus null plant
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/07_pixelcheck.py
      label: Finalist pixel-level verification with an independent 256-px-block clipped-mean estimator on fresh range reads
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/05_figs.py
      label: Figures (mean residual maps, amplitude vs shuffle floor, split-half r, focal-plane patterns)
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/06_make_entry.py
      label: This entry generator (all numbers read from pipeline outputs)
    - path: findings/code/roman-commissioning-bulge-1054-sky-flat-residuals/tables.txt
      label: Concatenated tables (maps_summary, focalplane_summary, planted, pixelcheck, leave-one-detector-out, per-filter aggregate)
    - path: findings/assets/roman-commissioning-bulge-1054-sky-flat-residuals/fig_maps.png
      label: Mean fractional residual maps for 18 detectors in the chosen filter, common scale
    - path: findings/assets/roman-commissioning-bulge-1054-sky-flat-residuals/fig_rms_split.png
      label: Amplitude vs shuffle floor, split-half r vs null, and r distributions
    - path: findings/assets/roman-commissioning-bulge-1054-sky-flat-residuals/fig_focalplane.png
      label: Focal-plane fractional level-offset patterns per filter
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman public bucket L2 _cal.asdf range reads and L4 _cat.parquet per detector-exposure (in memory only, nothing retained); data/index/exposures_1054.csv"
known_check:
  date: "2026-12-14"
  sources:
    - "Skydex findings listing"
  result: "Not applicable (instrument-pattern measurement, no objects or positions claimed); novelty checked against the findings listing and on-disk neighbour entries 2026-12-14"
reported_to: "not yet"
---

## Evidence
Sample and estimator frozen in RULES.md (2026-12-14) before any background
statistic; the neighbouring measurements were read first (deep-field
sky-flat pattern PR1428 in programs 1049/1062/1084, PR921 scalar levels,
PR1054 plane slopes, sky-fluctuation-power limits, PR1076 star-flat
residuals) and this entry measures the term they leave out, in the
disjoint program 1054: the post-plane MEAN residual pattern per
detector/filter and its reproducibility across exposures at different
subfields. Crowded-field adaptations frozen before measurement: blocks
valid at >=1000 usable px rather than >=50 percent of a block, BADQ at
usable fraction <0.10, group bins valid in >=2/3 of exposures, and the
pixel-verification threshold corr >= 0.5 stated in RULES.md itself.
Amendment C1 (dated 2026-12-14, before any pattern statistic; trigger was coverage mechanics only: the disc+bbox mask saturates at 1054 source densities, 186090 catalogue rows on the profiled detector) replaces the primary mask with bbox-only masking and makes the bright variant dilate mag<19 bboxes by 6 px per side (Amendment C1b, after the disc variant left zero usable blocks). The first quality-OK exposure of each filter-date is dropped by the
frozen sample rule (first exposures of some 1054 visits are trailed).

## Measured
UNKNOWN-OBJECTS: none — no astrophysical source or object is claimed; the
headline is the verdict table below, a flat-field / background residual
pattern measurement (an instrument-product observable). Verdict counts
over the 144 frozen (filter,detector) groups: 144 measurable,
of which 3 REPRODUCIBLE-PATTERN and 141
NO-REPRODUCIBLE-PATTERN; 0 UNMEASURABLE. The maps passing all
frozen gates (A8 = exposure-mean arcmin-scale fractional RMS x1e-3;
gates: A8 > 2x block-shuffle floor; split-half r >= 0.5 and > per-map
shuffle p95; bright-bbox-dilation variant A8_bright/A8 >= 0.5 and
r_split_bright >= 0.5):

| filt | det | n_exp | A8 | shuf floor | r_split | shuf p95 | A8b/A8 | r_split_bright | r_xdet | classification |
|---|---|---|---|---|---|---|---|---|---|---|
| F062 | wfi07 | 4 | 12.93 | 5.08 | 0.52 | 0.16 | 0.95 | 0.57 | 0.45 | ORIGIN-UNRESOLVED |
| F062 | wfi10 | 4 | 12.30 | 5.57 | 0.61 | 0.19 | 0.96 | 0.65 | 0.58 | FIELD-COMMON |
| F087 | wfi09 | 4 | 53.28 | 20.43 | 0.59 | 0.21 | 0.89 | 0.61 | 0.06 | DETECTOR-SPECIFIC |

Pixel-level verification (independent 256-px-block clipped-mean
estimator on fresh range reads, pre-stated threshold corr >= 0.5):
3 of 3 finalists PASS (F062 wfi07 corr 0.995, F062 wfi10 corr 0.991, F087 wfi09 corr 0.991).
Only maps passing both the frozen gates and pixel verification (3)
are carried as verified headline patterns. Shuffle false-positive
calibration: 0 of 2880 block-shuffle realisations pass gates 1+2.
Near-passes excluded by the frozen dilation gate: 0.
Median measurable A8 31.2e-3 vs shuffle floor 21.1e-3
(x1e-3); median split-half r 0.036 vs shuffle p95 0.207.
Focal-plane level-offset coherence: 3 of 8 filters
above the 1000-permutation label null p99. Roll span in the measured
sample is about 1.88 deg (index metadata), a stated limit:
subfield/pointing changes, not roll, separate detector-fixed from
sky-fixed structure here. Crowded-field coverage: median usable
fraction 0.678 and median kept blocks 1024 of
1024 per detector-exposure. Full per-group quantities in tables.txt.

## Controls
Block-shuffle (20 realisations per group, plane refitted per realisation;
also the false-positive calibration); chronological split-half per group
(for single-date filters the halves are subfield sequences within the
date); cross-detector and cross-filter map correlations; 180-degree
rotation; bright-source bbox-dilation variant; leave-one-detector-out;
focal-plane detector-label permutation (1000 per filter); planted
quadrupole through the whole pipeline (corr 0.996, amplitude ratio 1.03, PASS);
finalist pixel-level re-measurement with an independent estimator.

## Confidence
Statements are limited to the frozen sample (32 exposures,
576 detector-exposures measured OK) and the 55.9-arcsec bin
scale of the primary statistic. Crowding is the main limit: catalogue
masking in the bulge field leaves a median usable fraction of
0.678; blocks below 1000 usable px are excluded, unmasked
faint-star PSF wings may contribute a common term that the dilation
control bounds but cannot remove, and saturated-star bleeds are
excluded only where DQ-flagged. Persistence/latent images are bounded
by >=1000-px block medians, the 5-sigma clip and the dilation variant;
a direct preceding-exposure latent pairing was NOT run (aggregate
measurement, no single-exposure feature claimed). Satellite trails are
not explicitly masked (stated limitation); trail-driven structure is
expected to fail the split-half gate. The ~1.88 deg roll span
(instead of the tens of degrees available in the deep fields) is a
further stated limit on detector-vs-sky attribution.

## Left out
L3 coadd pixels are not measured (detector attribution is lost in
resampled coadds; the tile-scale term is addressed by the focal-plane
observable). Sky-frame stacking is not attempted. Live validator on the
real corpus is the coordinator's check. No objects, and no candidates
outside the instrument-pattern verdicts.
