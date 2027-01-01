---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-1007-sky-flat-residuals
name: "Roman commissioning: large-scale sky-flat residual pattern reproducibility in program 1007"
short_description: "Post-plane residual pattern per detector/filter in 1007 vs shuffle and pointing split-half controls"
claim: "Large-scale (arcminute-to-detector) sky-flat / background residual structure is measured in the Roman commissioning program 1007 from masked L2 cal pixels, in a sample frozen on 2026-12-14 before measurement: 8 exposures per filter (4 of the 17 pointings x repeats 2 and 3; 8 filters, all 18 detectors; 64 exposures, 1152 detector-exposures measured OK) from the single night 2026-11-14/15. Per detector-exposure the scalar level and plane (the sky-background-levels and sky-slope terms) are removed, using 128-px block medians of catalogue-masked pixels (blocks need >=1000 usable px and >=50% of the block; median usable fraction 0.874); the remaining 2D fractional residual pattern is averaged over exposures in the DETECTOR frame and tested for pointing split-half reproducibility (early pointings vs late pointings) against block-shuffle nulls, cross-detector and cross-filter correlations, a 180-degree rotation control, a bright-source disc-mask variant, and a descriptive repeat-split (repeat 2 vs repeat 3). Roll angles span only about 0.78 deg and the program is a single night (index metadata), so cross-night reproducibility cannot be tested and the discrimination between detector-fixed and sky-fixed structure rests on the pointing changes between visits (sky content moves across the detector), not on large roll changes; this limit is stated wherever the result is quoted. RESULT: 0 of 144 measurable (filter,detector) maps pass all frozen gates (none); 0 of 0 finalists pass the pre-stated independent pixel-level verification (corr >= 0.5), leaving 0 verified maps. The block-shuffle calibration gives 0 of 2880 realisations passing the amplitude+reproducibility gates. No filter meets the frozen ensemble criterion (>=5 of 18 detectors in one filter), and the focal-plane (tile-scale) level-offset arrangement exceeds the detector-label permutation p99 in 8 of 8 filters (delta = fractional plane-intercept level offset vs the exposure median, Amendment F1). The bright-disc-mask variant is measurable in 0 of 144 groups under the frozen >=40-bin rule, so the frozen dilation gate fails for every group, including 8 near-passes that pass the amplitude and pointing-split gates (Amendment E1). The median measurable map amplitude is 9.32 x1e-3 against a shuffle floor of 5.55 x1e-3. Passing maps are reported as CANDIDATE reproducible detector-frame background residual patterns (candidate flat/stray residual systematics); no astrophysical diffuse-background claim is made, no source is claimed, and no cause is attributed beyond the named controls. Scoped against the deep-field sky-flat measurement in programs 1049/1062/1084 (PR1428, disjoint programs), PR921 scalar levels, PR1054 plane slopes, the sky-fluctuation-power limits entry, and PR1076 multiplicative star-flat residuals; the post-plane mean-pattern reproducibility in program 1007 was unmeasured in the findings listing checked 2026-12-14."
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
  - src: findings/assets/roman-commissioning-1007-sky-flat-residuals/fig_rms_split.png
    label: "A amplitude vs shuffle floor, B split-half r vs null, C r distributions"
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-1007-sky-flat-residuals/fig_rms_split.png
  figure_caption: "(A) Real arcminute-scale amplitude A8 vs the block-shuffle floor per measurable (filter,detector) in program 1007; stars mark maps passing all frozen gates. (B) Pointing split-half reproducibility r_split against the shuffled p95; the dashed line is the frozen r>=0.5 gate. (C) Split-half r distributions, real vs shuffled."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI 1007 F062 sky-flat residual pattern
- Roman WFI 1007 F087 sky-flat residual pattern
- Roman WFI 1007 F106 sky-flat residual pattern
- Roman WFI 1007 F129 sky-flat residual pattern
- Roman WFI 1007 F146 sky-flat residual pattern
- Roman WFI 1007 F158 sky-flat residual pattern
- Roman WFI 1007 F184 sky-flat residual pattern
- Roman WFI 1007 F213 sky-flat residual pattern
summary_rows:
- label: Sample measured
  value: "144 (filter,detector) groups; 144 measurable, 0 unmeasurable"
  dim: "64 exposures (8 per filter: 4 of 17 pointings x repeats 2 and 3, single night), 18 detectors; 1152 detector-exposures measured OK"
- label: Maps passing ALL frozen gates
  value: "0 of 144 measurable maps"
  dim: "candidate reproducible detector-frame residual patterns: none"
- label: Pixel-level verification
  value: "0 of 0 finalists PASS"
  dim: "independent 256-px-block clipped-mean estimator on fresh L2 range reads; corr vs frozen maps n/a"
- label: Verified headline maps
  value: "0 of 144 measurable maps"
  dim: "maps passing all frozen gates AND the pre-stated pixel-verification threshold corr >= 0.5"
- label: Shuffle false-positive calibration
  value: "0 of 2880 block-shuffle realisations pass gates 1+2 combined"
  dim: "per-map 20 realisations, plane refitted per realisation"
- label: Median amplitude A8
  value: "9.32 x1e-3 (fractional, arcmin-scale post-plane RMS)"
  dim: "shuffle-floor median 5.55 x1e-3; mean over exposures valid in >=2/3 of the group exposures"
- label: Pointing split-half reproducibility
  value: "median r_split 0.134 vs shuffle p95 0.200"
  dim: "early pointings vs late pointings; roll span over the sample is only about 0.78 deg on a single night, so pointing changes carry the discrimination"
- label: Repeat-split reproducibility (descriptive)
  value: "median r_repeat 0.843"
  dim: "repeat-2 mean map vs repeat-3 mean map per group; co-pointed repeats alone cannot separate detector-fixed from sky-fixed structure"
- label: Near-passes excluded by the frozen dilation gate
  value: "8 maps pass amplitude+reproducibility but fail or lack the bright-disc-mask variant"
  dim: "frozen rule requires a measurable bright variant with A8_bright/A8 >= 0.5 and r_split_bright >= 0.5; the bright variant is measurable in 0 of 144 groups (Amendment E1)"
- label: Focal-plane (tile-scale) coherence
  value: "8 of 8 filters with C_fp > label-permutation p99"
  dim: "18-detector fractional plane-intercept level offsets per exposure (delta vs exposure median, Amendment F1); 1000 within-exposure label permutations; median |delta| 0.0129"
- label: Filter ensemble criterion
  value: "NOT met in any filter"
  dim: "frozen rule: >= 5 of 18 detectors REPRODUCIBLE-PATTERN in one filter"
- label: Planted recovery
  value: "corr 0.997, amplitude ratio 1.03 [PASS]"
  dim: "quadrupole pattern injected into all exposures of one group; identical aggregation rerun"
- label: Coverage
  value: "median usable fraction 0.874, median kept blocks 998 of 1024"
  dim: "per detector-exposure after catalogue masking; blocks need >=1000 usable px and >=50% of the block"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1007; data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1007
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-filter median measurable arcminute-scale post-plane residual amplitude A8 (fractional x1e-3) with MAD, program 1007"
  plot:
    mode: points
    x_label: "filter central wavelength (micron, nominal)"
    y_label: "median A8 (fractional x1e-3)"
    series:
    - label: "program 1007 median A8 per filter"
      color: "#2471a3"
      points:
      - [0.62, 11.91, 4.24]
      - [0.87, 7.688, 1.3]
      - [1.06, 8.988, 3.27]
      - [1.29, 9.037, 2.7]
      - [1.46, 6.032, 1.02]
      - [1.58, 10.2, 3.26]
      - [1.84, 12.84, 2.79]
      - [2.13, 3.908, 0.616]
reproduce:
  command: "sh code/muse_1007skyflat/run_all.sh"
  files:
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/RULES.md
      label: Frozen rules (dated 2026-12-14, before any background statistic) including sample, estimator, gates and pixel-verification threshold
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/run_all.sh
      label: Commands in order (gated)
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/run_gated.sh
      label: Load-gated single-worker launcher (starts only below load 40, never at 48 or above, nice19 ionice3, thread vars 1)
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/l3io.py
      label: HTTP range-read helper for public-bucket ASDF arrays (copied read-only from muse_skyflat)
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/01_manifest.py
      label: Frozen sample manifest (4 pointings x repeats 2 and 3 per filter from the persistence-agent WCS inventory, read-only)
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/02_measure.py
      label: L2 frames via range reads, catalogue disc and bbox masking plus doubled bright discs in the variant, 5-sigma clip, 128-px block medians, primary and bright variants
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/03_analyze.py
      label: Frozen per-(filter,detector) statistics with arcmin maps, pointing split-half and repeat-split r, shuffle and focal-plane controls
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/04_planted.py
      label: Quadrupole injection through the whole pipeline plus null plant
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/07_pixelcheck.py
      label: Finalist pixel-level verification with an independent 256-px-block clipped-mean estimator on fresh range reads
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/05_figs.py
      label: Figures (mean residual maps, amplitude vs shuffle floor, split-half r, focal-plane patterns)
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/06_make_entry.py
      label: This entry generator (all numbers read from pipeline outputs)
    - path: findings/code/roman-commissioning-1007-sky-flat-residuals/tables.txt
      label: Concatenated tables (maps_summary, focalplane_summary, planted, pixelcheck, leave-one-detector-out, per-filter aggregate)
    - path: findings/assets/roman-commissioning-1007-sky-flat-residuals/fig_maps.png
      label: Mean fractional residual maps for 18 detectors in the chosen filter, common scale
    - path: findings/assets/roman-commissioning-1007-sky-flat-residuals/fig_rms_split.png
      label: Amplitude vs shuffle floor, pointing split-half r vs null, and r distributions
    - path: findings/assets/roman-commissioning-1007-sky-flat-residuals/fig_focalplane.png
      label: Focal-plane fractional level-offset patterns per filter
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman public bucket L2 _cal.asdf range reads and L4 _cat.parquet per detector-exposure (in memory only, nothing retained); WCS inventory work/muse_1007persistence/exposures_1007_full.csv for sample selection (metadata only)"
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
disjoint program 1007: the post-plane MEAN residual pattern per
detector/filter and its reproducibility across pointings (primary
pointing split-half) and across co-pointed repeats (descriptive
repeat-split). Program 1007 covers 17 pointings x 8 filters in a single
night (2026-11-14/15), each visit repeated 4 times co-pointed; the frozen
sample takes pointings 0, 5, 11 and 16 (chronological) and repeats 2 and
3 per filter. The pixel-verification threshold corr >= 0.5 is stated in
RULES.md itself.

## Measured
UNKNOWN-OBJECTS: none — no astrophysical source or object is claimed; the
headline is the verdict table below, a flat-field / background residual
pattern measurement (an instrument-product observable). Verdict counts
over the 144 frozen (filter,detector) groups: 144 measurable,
of which 0 REPRODUCIBLE-PATTERN and 144
NO-REPRODUCIBLE-PATTERN; 0 UNMEASURABLE. The maps passing all
frozen gates (A8 = exposure-mean arcmin-scale fractional RMS x1e-3;
gates: A8 > 2x block-shuffle floor; pointing split-half r >= 0.5 and >
per-map shuffle p95; bright-disc-mask variant A8_bright/A8 >= 0.5 and
r_split_bright >= 0.5):

| filt | det | n_exp | A8 | shuf floor | r_split | shuf p95 | A8b/A8 | r_split_bright | r_xdet | r_repeat | classification |
|---|---|---|---|---|---|---|---|---|---|---|---|
| (none) | | | | | | | | | | | |

Pixel-level verification (independent 256-px-block clipped-mean
estimator on fresh range reads, pre-stated threshold corr >= 0.5):
0 of 0 finalists PASS (none).
Only maps passing both the frozen gates and pixel verification (0)
are carried as verified headline patterns. Shuffle false-positive
calibration: 0 of 2880 block-shuffle realisations pass gates 1+2.
Near-passes excluded by the frozen dilation gate: 8.
Median measurable A8 9.32e-3 vs shuffle floor 5.55e-3
(x1e-3); median pointing split-half r 0.134 vs shuffle p95 0.200;
median repeat-split r 0.843 (descriptive). Focal-plane
level-offset coherence: 8 of 8 filters above the
1000-permutation label null p99 (delta = fractional plane-intercept
level offset vs the exposure median, Amendment F1; median |delta|
0.0129). The bright variant is measurable in
0 of 144 groups, so gate 3 fails everywhere.
Roll span in the measured sample is
about 0.78 deg (index metadata) and the program is a single
night, stated limits: pointing changes, not roll or repeat visits
separate detector-fixed from sky-fixed structure here, and cross-night
reproducibility is untested. Coverage: median usable fraction
0.874 and median kept blocks 998 of 1024 per
detector-exposure. Full per-group quantities in tables.txt.

## Controls
Block-shuffle (20 realisations per group, plane refitted per
realisation; also the false-positive calibration); pointing split-half
per group (primary gate) and repeat-split (descriptive);
cross-detector and cross-filter map correlations; 180-degree rotation;
bright-source disc-mask variant; leave-one-detector-out; focal-plane
detector-label permutation (1000 per filter); planted quadrupole
through the whole pipeline (corr 0.997, amplitude ratio 1.03, PASS);
finalist pixel-level re-measurement with an independent estimator.

## Confidence
Statements are limited to the frozen sample (64 exposures,
1152 detector-exposures measured OK) and the 55.9-arcsec bin
scale of the primary statistic. The single-night coverage and the
~0.78 deg roll span (instead of the tens of degrees available
in the deep fields) are stated limits on detector-vs-sky attribution and
on any claim of persistence beyond one night. Unmasked faint-source PSF
wings may contribute a common term that the dilation control bounds but
cannot remove, and saturated-star bleeds are excluded only where
DQ-flagged. Persistence/latent images are bounded by block medians, the
5-sigma clip and the dilation variant; a direct preceding-exposure
latent pairing was NOT run (aggregate measurement over pointings and
repeats, no single-exposure feature claimed; predecessors within a visit
are co-pointed repeats). Satellite trails are not explicitly masked
(stated limitation); trail-driven structure is expected to fail the
pointing split-half gate.

## Left out
L3 coadd pixels are not measured (detector attribution is lost in
resampled coadds; the tile-scale term is addressed by the focal-plane
observable). Sky-frame stacking is not attempted. Live validator on the
real corpus is the coordinator's check. No objects, and no candidates
outside the instrument-pattern verdicts.
