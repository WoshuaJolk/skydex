---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-deep-field-large-scale-sky-flat-residuals
name: "Roman commissioning: large-scale sky-flat / background residual pattern reproducibility in the deep fields 1049, 1062, 1084"
short_description: "Post-plane masked-sky residual pattern per detector/filter vs shuffle, visit-split and mask-dilation controls"
claim: "Large-scale (arcminute-to-detector) sky-flat / background residual structure is measured in the Roman commissioning deep fields (programs 1049 COSMOS, 1062 EDFS, 1084 NEP-TDF) from masked L2 cal pixels, in a sample frozen on 2026-12-13 before measurement: up to 4 dates per program/filter (second OK exposure per date, all 18 detectors; 34 exposures, 612 detector-exposures; 234 grids reused read-only from the PR1054 sky-slope grids after an exact-reproduction pilot, 378 newly range-read). Per detector-exposure the scalar level and plane (the PR921/PR1054 terms) are removed; the remaining 2D fractional residual pattern is averaged over dates in the DETECTOR frame and tested for visit-split reproducibility against block-shuffle nulls, cross-detector and cross-filter correlations, a 180-degree rotation control, and a doubled bright-source-mask dilation variant; roll angles differ across dates by degrees to tens of degrees, so a detector-frame reproducible pattern cannot be sky-fixed. RESULT: 3 of 214 measurable (program,filter,detector) maps pass all frozen gates — 1049 F062 wfi18 (A8 9.5e-3 fractional arcmin-scale RMS, visit-split r 0.88 against shuffle p95 0.06, x2-bright-mask amplitude ratio 1.08), and 1062 wfi12 in F106 and F184 (A8 7.3e-3 and 5.9e-3, r 0.80 and 0.83) — all classified DETECTOR-SPECIFIC, and all three pixel-verified with an independent 256-px-block clipped-mean estimator (corr 0.971-0.990 vs the frozen maps); the two 1062 wfi12 filter maps correlate at +0.972 with each other and 1049 wfi18's F062/F158 maps at +0.921. The block-shuffle calibration gives 0 of 4280 realisations passing the amplitude+reproducibility gates (expected false positives over all maps ~ 0). No program meets the frozen ensemble criterion (>=5 detectors in >=2 filters), and the focal-plane (tile-scale) level-offset arrangement shows NO coherent cross-date pattern in any of 13 program/filter combinations (0 exceed the detector-label permutation p99); the median measurable map amplitude is 3.28 x1e-3 against a shuffle floor of 2.48 x1e-3, i.e. the typical detector shows no reproducible pattern at this sensitivity. The three passing maps are reported as CANDIDATE reproducible detector-fixed background residual patterns (candidate flat/stray residual systematics of order 0.6-1.0 percent RMS at arcminute scale, peaking at 2.7-3.5 percent near detector edges or corners); no astrophysical diffuse-background claim is made, no source is claimed, and no cause is attributed beyond the named controls. Scoped against PR921 (scalar levels), PR1054 (plane slopes), the sky-fluctuation-power limits entry (variance vs scale) and PR1076 (multiplicative star-flat residuals); the post-plane mean-pattern reproducibility measured here was unmeasured in the index checked 2026-12-13."
claim_type: measurement
status: candidate
kind: sky-flat-residual-pattern-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-commissioning-deep-field-large-scale-sky-flat-residuals/fig_rms_split.png
    label: "A: real vs shuffle amplitude. B: visit-split r vs null. C: r distributions."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-deep-field-large-scale-sky-flat-residuals/fig_rms_split.png
  figure_caption: "(A) Real arcminute-scale amplitude A8 vs the block-shuffle floor per measurable (program,filter,detector); stars mark maps passing all frozen gates. (B) Visit-split reproducibility r_split against the shuffled p95; the dashed line is the frozen r>=0.5 gate. (C) Split-half r distributions, real vs shuffled."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI 1049 F062 wfi18 sky-flat residual pattern
- Roman WFI 1062 F106 wfi12 sky-flat residual pattern
- Roman WFI 1062 F184 wfi12 sky-flat residual pattern
summary_rows:
- label: Sample measured
  value: "234 (prog,filt,det) groups; 214 measurable, 20 unmeasurable"
  dim: "34 exposures (up to 4 dates per prog/filt, second OK exposure per date), 18 detectors; 234 det-exposures reused from the PR1054 grids, 378 newly range-read"
- label: Maps passing ALL frozen gates
  value: "3 of 214 measurable maps"
  dim: "candidate reproducible detector-frame residual patterns: 1049 F062 wfi18, 1062 F106 wfi12, 1062 F184 wfi12"
- label: Pixel-level verification (Amendment V1)
  value: "3 of 3 finalists PASS"
  dim: "independent re-read of the finalists' L2 frames: 256-px blocks, 3-pass 4-sigma-clipped means, own plane; corr vs frozen maps 1049/F062/wfi18 0.990, 1062/F106/wfi12 0.978, 1062/F184/wfi12 0.972"
- label: Shuffle false-positive calibration
  value: "0 of 4280 block-shuffle realisations pass the amplitude+reproducibility gates"
  dim: "per-map 20 realisations, plane refitted per realisation; expected false positives over all maps ~ 0"
- label: Median amplitude A8
  value: "3.28 x1e-3 (fractional, arcmin-scale post-plane RMS)"
  dim: "shuffle-floor median 2.48 x1e-3; A8 is the date-mean map RMS over cross-date-valid 55.9-arcsec bins"
- label: Visit-split reproducibility
  value: "median r_split 0.348 vs shuffle p95 0.220"
  dim: "date halves (independent visits); roll angles differ across dates by deg-tens of deg"
- label: Near-passes excluded by the frozen dilation gate
  value: "8 maps pass amplitude+reproducibility but fail/unmeasurable dilation"
  dim: "frozen rule requires measurable x2 bright-mask variant; listed in tables.txt maps_summary"
- label: Classifications
  value: "{'DETECTOR-SPECIFIC': 3}"
  dim: "DETECTOR-SPECIFIC: r_split - r_xdet >= 0.2; FIELD-COMMON: r_xdet >= r_split - 0.05"
- label: Filter-common flag
  value: "1 of 3 (r_xfilt >= 0.5)"
  dim: "median cross-filter map correlation per detector within program"
- label: Cross-filter agreement of the two multi-filter finalists
  value: "1062 wfi12 F106-vs-F184 map corr +0.972; 1049 wfi18 F062-vs-F158 +0.921"
  dim: "descriptive post-gate correlation over common valid bins; the 1049 F158 wfi18 map itself fails the frozen dilation gate (bright variant unmeasurable)"
- label: Focal-plane (tile-scale) coherence
  value: "0 of 13 (prog,filt) with C_fp > label-permutation p99"
  dim: "18-detector fractional post-plane level offsets; 1000 within-date label permutations"
- label: Program-level ensemble criterion
  value: "NOT met in any program"
  dim: "frozen rule: >= 5 of 18 detectors REPRODUCIBLE-PATTERN in >= 2 filters of one program"
- label: Planted recovery
  value: "corr 0.992, amplitude ratio 1.01 [PASS]"
  dim: "quadrupole P=1e-3*(u^2-v^2)/2 injected into all dates of one (prog,filt,det); whole pipeline rerun"
- label: Pilot (reuse validation)
  value: "corr 1.000000, median|dG|/a 0.0 [PASS]"
  dim: "one reused frame recomputed with this pipeline vs stored PR1054 grid"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning programs 1049, 1062 and 1084; data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, programs 1049, 1062, 1084
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-(program,filter) median measurable arcminute-scale post-plane residual amplitude A8 (fractional x1e-3) with MAD, against the block-shuffle floor"
  plot:
    mode: points
    x_label: "filter central wavelength (micron, nominal)"
    y_label: "median A8 (fractional x1e-3)"
    series:
    - label: "program 1049 (COSMOS) median A8"
      color: "#2471a3"
      points:
      - [0.62, 5.011, 1]
      - [1.58, 3.091, 0.76]
    - label: "program 1062 (EDFS) median A8"
      color: "#2471a3"
      points:
      - [0.62, 3.751, 1.05]
      - [0.87, 3.298, 0.731]
      - [1.06, 3.102, 0.69]
      - [1.29, 2.62, 0.362]
      - [1.58, 2.607, 0.488]
      - [1.84, 3.595, 0.694]
    - label: "program 1084 (NEP-TDF) median A8"
      color: "#2471a3"
      points:
      - [0.87, 4.056, 1.16]
      - [1.06, 3.949, 2.06]
      - [1.29, 2.728, 0.819]
      - [1.58, 3.226, 1.1]
      - [1.84, 3.714, 1.01]
reproduce:
  command: "sh code/muse_skyflat/run_all.sh"
  files:
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/RULES.md
      label: Frozen rules (dated, before any background statistic) with Amendment M1 (grid convention mechanics)
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/run_all.sh
      label: Commands in order (gated)
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/run_gated.sh
      label: Load-gated single-worker launcher (load<27, never >=32, nice19 ionice3, thread vars=1)
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/l3io.py
      label: HTTP range-read helper for public-bucket ASDF arrays (copied read-only from muse_skyslope)
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/01_manifest.py
      label: Frozen sample manifest (up to 4 dates per prog/filt, second OK exposure per date; stages reused grids)
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/00_pilot.py
      label: Pilot recompute of one reused frame, exact-match gate vs stored PR1054 grid
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/02_measure.py
      label: New frames via L2 range reads, catalogue masking (discs+bbox), 5-sigma clip, 128-px block grids, primary+bright planes
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/03_analyze.py
      label: Frozen per-(prog,filt,det) statistics (arcmin maps, A8/A32, visit-split r, shuffle/C2/C3/C4/C5 controls, focal-plane coherence)
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/04_planted.py
      label: Quadrupole injection through the whole pipeline + null plant
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/07_pixelcheck.py
      label: Finalist pixel-level verification (Amendment V1) with independent 256-px-block clipped-mean estimator, fresh L2 range reads
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/05_figs.py
      label: Figures (mean residual maps per program, amplitude vs shuffle floor, visit-split r, focal-plane patterns)
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/06_make_entry.py
      label: This entry generator
    - path: findings/code/roman-commissioning-deep-field-large-scale-sky-flat-residuals/tables.txt
      label: Concatenated tables (maps_summary, focalplane_summary, planted, leave_one-det_out, per-prog/filt aggregate)
    - path: findings/assets/roman-commissioning-deep-field-large-scale-sky-flat-residuals/fig_maps.png
      label: Mean fractional residual maps, 18 detectors per program (chosen filter), common scale
    - path: findings/assets/roman-commissioning-deep-field-large-scale-sky-flat-residuals/fig_rms_split.png
      label: Amplitude vs shuffle floor; visit-split r vs null; r distributions
    - path: findings/assets/roman-commissioning-deep-field-large-scale-sky-flat-residuals/fig_focalplane.png
      label: Focal-plane (tile-scale) fractional level-offset patterns per program
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman public bucket L2 _cal.asdf (range reads) and L4 _cat.parquet; muse_skyslope stored grids reused read-only; work/transients/cat local catalogues for focal-plane geometry"
known_check:
  date: "2026-12-13"
  sources:
    - "Skydex index"
  result: "Not applicable (instrument-pattern measurement, no objects or positions claimed); novelty checked against the Skydex index and repo findings 2026-12-13"
reported_to: "not yet"
---

## Evidence
Sample and estimator frozen in RULES.md (2026-12-13) before any background
statistic; the four neighbouring measurements (PR921 scalar levels, PR1054
plane slopes, sky-fluctuation-power limits, PR1076 star-flat residuals) were
read in full first and this entry measures the term they leave out: the
post-plane MEAN residual pattern per detector/filter and its reproducibility
across independent visits. The 13 earliest-date exposures reuse the PR1054
block grids after an exact-reproduction pilot (correlation 1.000000, median
|dG|/a = 0.0, identical kept-block counts). Amendments, all dated in
RULES.md: M1 grid-convention mechanics (before the pilot), V1 finalist
pixel-verification (threshold written before it ran), F1 figure choice.

## Measured
UNKNOWN-OBJECTS: none — no astrophysical source or object is claimed; the
headline of this entry is the verdict table below, a flat-field /
background residual pattern measurement (an instrument-product
observable). Verdict counts over the 234 frozen
(program,filter,detector) groups: 214 measurable, of which 3
REPRODUCIBLE-PATTERN (all classified DETECTOR-SPECIFIC) and
211 NO-REPRODUCIBLE-PATTERN; 20 UNMEASURABLE. The
maps passing all frozen gates (A8 = date-mean arcmin-scale fractional
RMS x1e-3; frozen gates: A8 > 2x block-shuffle floor; visit-split
r_split >= 0.5 and > per-map shuffle p95; x2 bright-mask dilation
A8_bright/A8 >= 0.5 and r_split_bright >= 0.5; DETECTOR-SPECIFIC iff
r_split - r_xdet >= 0.2):

| prog | filt | det | dates | A8 | shuf floor | r_split | shuf p95 | A8b/A8 | r_split_bright | r_xdet | classification |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1049 | F062 | wfi18 | 3 | 9.49 | 3.17 | 0.88 | 0.06 | 1.08 | 0.88 | 0.06 | DETECTOR-SPECIFIC |
| 1062 | F106 | wfi12 | 2 | 7.33 | 2.42 | 0.80 | 0.13 | 0.68 | 0.86 | 0.23 | DETECTOR-SPECIFIC |
| 1062 | F184 | wfi12 | 2 | 5.92 | 2.55 | 0.83 | 0.26 | 1.10 | 0.81 | 0.27 | DETECTOR-SPECIFIC |

All three are pixel-verified with an independent 256-px-block
clipped-mean estimator at corr 0.971-0.990 vs the frozen maps
(Amendment V1). 1062 wfi12's two filter maps correlate +0.972; 1049
wfi18's F062/F158 maps +0.921 (its F158 map passes
amplitude+reproducibility but its bright-mask variant is unmeasurable,
so the frozen dilation gate excludes it; 8 such near-passes are listed
in maps_summary). 211 measurable maps show no reproducible
pattern (median A8 3.28e-3 vs shuffle floor 2.48e-3); 0
of 4280 shuffle realisations pass the amplitude+reproducibility gates.
Focal-plane (tile-scale) level-offset coherence: 0 of
13 (program,filter) above the label-permutation p99. Full per-map
quantities in tables.txt.

## Controls
Block-shuffle (20 realisations per map, plane refitted per realisation;
also the false-positive calibration); visit-split halves (independent
dates, roll differences 3.5-88 deg); cross-detector and cross-filter map
correlations; 180-degree rotation; doubled bright-source-mask dilation;
leave-one-detector-out; focal-plane detector-label permutation (1000);
planted quadrupole through the whole pipeline (recovered corr 0.992,
amplitude ratio 1.01); exact-reproduction pilot against the reused grids;
finalist pixel-level re-measurement (Amendment V1).

## Confidence
Statements are limited to the frozen sample (34 exposures; 612
detector-exposures; up to 4 dates per program/filter) and the 55.9-arcsec
bin scale of the primary statistic; the 128-px block medians, the masking
rule and the plane removal follow PR1054/PR921 exactly. Persistence/latent
images are bounded by block medians, the 5-sigma clip and the bright-mask
dilation variant; a direct preceding-exposure latent pairing was NOT run
(no single-date feature is claimed). Satellite trails are not explicitly
masked (stated limitation inherited from the neighbours); any trail-driven
structure is expected to fail the visit-split gate.

## Left out
L3 coadd pixels are not measured (detector attribution is lost in
resampled coadds; the tile-scale term is addressed by the focal-plane
observable). Sky-frame (roll-rotated) stacking is not attempted; the
detector-frame reproducibility with large roll differences is the
discriminator. Live validator on the real corpus is the coordinator's
check. No objects, no candidates outside the instrument-pattern verdicts.
