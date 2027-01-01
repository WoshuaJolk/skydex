---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-m13-1055-stare-sky-flat-residual-measurement
name: "Roman commissioning: M13 (1055) stare large-scale sky-flat residual reproducibility per detector"
short_description: "Post-plane 1055 M13 stare sky-flat residual reproducibility per detector vs shuffle and split-half controls"
claim: "Large-scale (arcminute) sky-flat / background residual structure is measured in the Roman commissioning M13 stare (program 1055 only), in a sample frozen on 2026-12-14 before any background statistic: 42 exposures (F146 NONE-dither stare 4 per date on 2026-10-02, 2026-11-04 and 2026-11-05; 3 per date for the other seven imaging filters), all 18 detectors, 756 detector-exposures range-read from the public L2/L4 products. Per detector-exposure the scalar level and plane are removed from catalogue-masked 128-px block-MEDIAN sky grids (robust estimator for the crowded core; Amendment A1 mask, see below); the remaining 2D fractional pattern is tested for split-half reproducibility by date (roll_ref 239.00 deg on 2026-10-02 vs 206.21 deg on 2026-11-04/05, a 32.8-degree change, so a detector-frame cross-date pattern cannot be sky-fixed; for F146 the two November dates share roll_ref 206.215 so its date split-half is supplemented by an epoch-pure Oct-versus-November diagnostic), split-half reproducibility by exposure within date, block-shuffle and date-label-shuffle nulls, a bright-mask dilation variant, and a core-exclusion sensitivity that drops every 128-px block whose centre lies within 1.5 arcmin of the M13 centre (250.42342, +36.46154; the centre falls on wfi02 in October and on wfi14 in November). RESULT: 10 of 72 measurable primary (filt,det) maps pass all frozen gates - F087 wfi07 (A8 5.5e-3, shuffle floor 2.0e-3, r_xdate 0.54 vs shuffle p95 0.22, r_labelshuffle p95 0.72, bright-A8 ratio 1.00, core-A8 ratio 1.00, r_xdate_core 0.54, r_xdet 0.28, peak 11.5e-3, DETECTOR-SPECIFIC); F146 wfi06 (A8 11.3e-3, shuffle floor 5.1e-3, r_xdate 0.87 vs shuffle p95 0.18, r_labelshuffle p95 0.99, bright-A8 ratio 1.00, core-A8 ratio 1.00, r_xdate_core 0.87, r_xdet -0.04, peak 49.6e-3, DETECTOR-SPECIFIC); F146 wfi07 (A8 2.4e-3, shuffle floor 0.9e-3, r_xdate 0.87 vs shuffle p95 0.22, r_labelshuffle p95 0.96, bright-A8 ratio 0.99, core-A8 ratio 1.00, r_xdate_core 0.87, r_xdet 0.26, peak 5.6e-3, DETECTOR-SPECIFIC); F146 wfi08 (A8 3.4e-3, shuffle floor 1.3e-3, r_xdate 0.88 vs shuffle p95 0.20, r_labelshuffle p95 0.97, bright-A8 ratio 1.00, core-A8 ratio 1.00, r_xdate_core 0.88, r_xdet 0.17, peak 6.7e-3, DETECTOR-SPECIFIC); F146 wfi12 (A8 4.1e-3, shuffle floor 1.9e-3, r_xdate 0.67 vs shuffle p95 0.16, r_labelshuffle p95 0.97, bright-A8 ratio 0.96, core-A8 ratio 1.00, r_xdate_core 0.67, r_xdet 0.21, peak 10.9e-3, DETECTOR-SPECIFIC); F146 wfi13 (A8 6.4e-3, shuffle floor 2.4e-3, r_xdate 0.95 vs shuffle p95 0.24, r_labelshuffle p95 0.99, bright-A8 ratio 0.98, core-A8 ratio 1.00, r_xdate_core 0.95, r_xdet -0.05, peak 18.6e-3, DETECTOR-SPECIFIC); F146 wfi14 (A8 109.7e-3, shuffle floor 41.6e-3, r_xdate 1.00 vs shuffle p95 0.30, r_labelshuffle p95 1.00, bright-A8 ratio 0.53, core-A8 ratio 0.92, r_xdate_core 1.00, r_xdet -0.37, peak 334.2e-3, DETECTOR-SPECIFIC); F146 wfi16 (A8 3.1e-3, shuffle floor 1.4e-3, r_xdate 0.77 vs shuffle p95 0.16, r_labelshuffle p95 0.96, bright-A8 ratio 0.99, core-A8 ratio 1.00, r_xdate_core 0.77, r_xdet 0.35, peak 6.8e-3, DETECTOR-SPECIFIC); F146 wfi17 (A8 5.8e-3, shuffle floor 2.8e-3, r_xdate 0.65 vs shuffle p95 0.17, r_labelshuffle p95 0.97, bright-A8 ratio 0.98, core-A8 ratio 1.00, r_xdate_core 0.65, r_xdet 0.08, peak 13.4e-3, DETECTOR-SPECIFIC); F213 wfi13 (A8 3.8e-3, shuffle floor 1.5e-3, r_xdate 0.85 vs shuffle p95 0.09, r_labelshuffle p95 0.90, bright-A8 ratio 0.99, core-A8 ratio 1.00, r_xdate_core 0.85, r_xdet 0.19, peak 15.3e-3, DETECTOR-SPECIFIC). Epoch-pure diagnostic (Oct-02 versus November date-mean correlation, computed after the frozen analysis and reported as interpretation, not as a gate): the two 2-date passers are epoch-pure by construction (F087 wfi07 epoch-pure r 0.54; F213 wfi13 epoch-pure r 0.85); for the three-date F146 passers the frozen split-half mixes the two same-roll November dates (both roll_ref 206.215) into the early half, and the epoch-pure values are F146 wfi06 epoch-pure r -0.13 (frozen split-half r 0.87); F146 wfi07 epoch-pure r 0.56 (frozen split-half r 0.87); F146 wfi08 epoch-pure r 0.59 (frozen split-half r 0.88); F146 wfi12 epoch-pure r 0.44 (frozen split-half r 0.67); F146 wfi13 epoch-pure r 0.51 (frozen split-half r 0.95); F146 wfi14 epoch-pure r -0.39 (frozen split-half r 1.00); F146 wfi16 epoch-pure r 0.53 (frozen split-half r 0.77); F146 wfi17 epoch-pure r -0.09 (frozen split-half r 0.65). The F146 wfi14 passer is the November core detector (the core moves from wfi02 in October to wfi14 in November; its A8 of about 110e-3 is the cluster density gradient, and core exclusion at 1.5 arcmin does not remove that extended gradient). Within-date (exposure split-half) reproducibility passes its frozen gates in 25 of 144 measurable (filt,det) groups; median primary amplitude A8 is 7.32e-3 against a block-shuffle floor of 4.93e-3, median cross-date r is 0.23 and median within-date r is 0.40. Planted recovery and pixel-level verification results are in the summary rows and tables. Any passing map is reported as a CANDIDATE reproducible detector-fixed residual pattern only; no astrophysical diffuse-background claim is made, no source is claimed, and no cause is attributed beyond the named controls. Scoped against the deep-field sky-flat entry (PR1428, programs 1049/1062/1084 - this is the 1055 stare only, with rich within-date repeats and a 32.8-degree roll change) and against the M13 persistence, cosmic-ray and hot-pixel measurements (different observables)."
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
  - src: findings/assets/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/fig_rms_split.png
    label: "A amplitude versus shuffle floor. B cross-date r versus null. C within-date versus cross-date r."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/fig_rms_split.png
  figure_caption: "(A) Real arcminute-scale amplitude A8 versus the block-shuffle floor per measurable (filter,detector); stars mark maps passing all frozen gates. (B) Split-half-by-date r against the shuffled p95; dotted line is the frozen r at least 0.5 gate. (C) Within-date exposure split-half r versus cross-date split-half r."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- "Roman WFI 1055 F087 wfi07 sky-flat residual pattern"
- "Roman WFI 1055 F146 wfi06 sky-flat residual pattern"
- "Roman WFI 1055 F146 wfi07 sky-flat residual pattern"
- "Roman WFI 1055 F146 wfi08 sky-flat residual pattern"
- "Roman WFI 1055 F146 wfi12 sky-flat residual pattern"
- "Roman WFI 1055 F146 wfi13 sky-flat residual pattern"
- "Roman WFI 1055 F146 wfi14 sky-flat residual pattern"
- "Roman WFI 1055 F146 wfi16 sky-flat residual pattern"
- "Roman WFI 1055 F146 wfi17 sky-flat residual pattern"
- "Roman WFI 1055 F213 wfi13 sky-flat residual pattern"
summary_rows:
- label: "Sample measured"
  value: "144 (filt,det) groups; 72 primary-measurable (multi-date filters), 144 within-date measurable"
  dim: "42 exposures frozen 2026-12-14 (F146 4 per date x 3 dates NONE-dither stare; other filters 3 per date), 18 detectors, 756 det-exposures scheduled"
- label: "Primary maps passing ALL frozen gates"
  value: "10 of 72 measurable primary maps"
  dim: "gates are shuffle amplitude, split-half by date, bright-dilation and core-exclusion sensitivity (RULES.md)"
- label: "Within-date maps passing frozen gates"
  value: "25 of 144"
  dim: "exposure odd/even split-half within date plus shuffle and bright-dilation gates; secondary label, never a cross-date claim"
- label: "Median primary amplitude A8"
  value: "7.32 x1e-3 fractional arcmin-scale RMS"
  dim: "block-shuffle floor median 4.93 x1e-3; A8 is the grand-map RMS over cross-date-valid bins"
- label: "Median split-half correlations"
  value: "cross-date r median 0.23; within-date r median 0.40"
  dim: "date halves span roll_ref 239.00 to 206.21 deg; within-date halves are independent exposures at the same pointing"
- label: "Classifications of primary passers"
  value: "DETECTOR-SPECIFIC 10"
  dim: "DETECTOR-SPECIFIC if r_xdate minus r_xdet at least 0.2; FIELD-COMMON if r_xdet at least r_xdate minus 0.05"
- label: "Epoch-pure Oct-versus-November diagnostic"
  value: "2-date passers F087 wfi07 epoch-pure r 0.54; F213 wfi13 epoch-pure r 0.85; F146 passers F146 wfi06 epoch-pure r -0.13 (frozen split-half r 0.87); F146 wfi07 epoch-pure r 0.56 (frozen split-half r 0.87); F146 wfi08 epoch-pure r 0.59 (frozen split-half r 0.88); F146 wfi12 epoch-pure r 0.44 (frozen split-half r 0.67); F146 wfi13 epoch-pure r 0.51 (frozen split-half r 0.95); F146 wfi14 epoch-pure r -0.39 (frozen split-half r 1.00); F146 wfi16 epoch-pure r 0.53 (frozen split-half r 0.77); F146 wfi17 epoch-pure r -0.09 (frozen split-half r 0.65)"
  dim: "interpretation diagnostic computed after the frozen analysis, not a gate; the F146 frozen split-half early half mixes Oct with Nov-04 at the same November roll"
- label: "Core-exclusion sensitivity"
  value: "per-group A8_core/A8 and r_xdate_core in tables.txt; gate 4 requires ratio at least 0.5 and r at least 0.5"
  dim: "blocks within 1.5 arcmin of the M13 centre (250.42342, +36.46154) dropped; centre is on wfi02, mean excluded blocks per group in tables.txt"
- label: "Planted recovery"
  value: "corr(diff,P)=0.9976 over 64 bins; RMS ratio=1.0343; PASS=True (frozen: corr>=0.9, ratio in [0.5,2.0])"
  dim: "quadrupole P=1e-3 (u^2-v^2)/2 injected into all exposures of one primary group; null plant reported in tables.txt"
- label: "Pixel-level verification"
  value: "finalists verified: 6 (frozen cap 6)"
  dim: "independent 256-px clipped-mean estimator on fresh L2 reads for primary passers (frozen cap 6); details in tables.txt"
- label: "Pilot (crowded-frame determinism)"
  value: "identical_G=True kept_blocks=829 median_abs_f=0.23657"
  dim: "first selected F146 wfi02 frame recomputed twice plus sparse wfi18 sanity run (Amendments A1-A2 in RULES.md)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1055 (M13 stare); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1055
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-filter median measurable arcminute-scale post-plane residual amplitude A8 (fractional x1e-3) with interquartile range"
  plot:
    mode: points
    x_label: "filter central wavelength (micron, nominal)"
    y_label: "median A8 (fractional x1e-3)"
    series:
    - label: "1055 M13 stare median A8"
      color: "#2471a3"
      points:
      - [0.62, 6.298, 6.328]
      - [0.87, 13.295, 10.168]
      - [1.06, 5.438, 7.421]
      - [1.29, 5.525, 7.700]
      - [1.46, 5.560, 6.007]
      - [1.58, 13.748, 15.069]
      - [1.84, 9.357, 14.601]
      - [2.13, 4.810, 4.533]
reproduce:
  command: "sh code/muse_m13skyflat/run_all.sh"
  files:
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/RULES.md
      label: Frozen rules dated 2026-12-14 before statistics with Amendments A1-A2 (crowded-field mask and pilot sanity)
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/run_all.sh
      label: Commands in order (gated)
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/run_gated.sh
      label: Load-gated single-worker launcher (wait while load at least 40, never start at 48 or above, nice 19 ionice 3, thread vars 1)
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/l3io.py
      label: HTTP range-read helper for public-bucket ASDF arrays (copied from muse_skyflat)
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/01_manifest.py
      label: Frozen sample manifest from the 1055 exposure index (evenly spaced picks per filter and date)
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/00_pilot.py
      label: Pilot determinism gate on the crowded wfi02 F146 frame plus sparse wfi18 sanity run
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/02_measure.py
      label: L2 frames via range reads, Amendment A1 catalogue mask, 5-sigma clips, 128-px block-median grids, bright variant, Ncat and core grids
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/03_analyze.py
      label: Frozen per-(filt,det) statistics with block-shuffle, date-label-shuffle, bright, core, cross-detector, cross-filter, rotation and focal-plane controls
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/04_planted.py
      label: Quadrupole injection through the aggregation pipeline plus null plant
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/07_pixelcheck.py
      label: Finalist pixel-level verification with an independent 256-px clipped-mean estimator on fresh L2 reads
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/08_epoch_diag.py
      label: Epoch-pure Oct-versus-November diagnostic for interpretation (not a gate)
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/05_figs.py
      label: Figures for maps, amplitude versus shuffle, split-half correlations and core sensitivity
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/06_make_entry.py
      label: This entry generator
    - path: findings/code/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/tables.txt
      label: Concatenated tables (manifest, pilot, controls summary, maps summary, planted and pixelcheck reports)
    - path: findings/assets/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/fig_maps.png
      label: Grand, early-half and late-half fractional residual maps for passing groups (or top measurable groups)
    - path: findings/assets/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/fig_rms_split.png
      label: Amplitude versus shuffle floor, cross-date r versus shuffle null, within-date versus cross-date r
    - path: findings/assets/roman-commissioning-m13-1055-stare-sky-flat-residual-measurement/fig_core.png
      label: Core-exclusion and bright-dilation sensitivity per group
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman public bucket L2 cal ASDF range reads and L4 catalogues in memory, plus L2 WCS ASDF for block-centre sky coordinates; exposure index data/index/exposures_1055.csv"
known_check:
  date: "2026-12-14"
  sources:
    - "Skydex index"
  result: "Not applicable (instrument-pattern measurement, no objects or positions claimed); novelty checked against the Skydex program 1055 index query and the deep-field sky-flat entry PR1428 on 2026-12-14"
reported_to: "not yet"
---

## Evidence
Rules were frozen on 2026-12-14 in RULES.md before any background statistic
for program 1055 was computed. Neighbouring measurements read first:
the deep-field sky-flat-residual entry PR1428 (programs 1049/1062/1084,
one exposure per date - this entry is the 1055 stare only, with up to four
exposures per date and a 32.8-degree roll change between 2026-10-02 and
2026-11-04/05), and the M13 persistence, cosmic-ray and hot-pixel
measurements (successor-pixel fluxes, event rates and static defects -
different observables). Two dated amendments precede the measurement:
A1 adapts the catalogue mask to the crowded core (the deep-field disc
ladder masked 99.97 percent of wfi02 pixels in the pilot; the amended
mask is bbox-based with small bright-source discs, full diagnostics in
RULES.md), and A2 moves the pilot sanity bound to a sparse detector.
No per-group amplitude or correlation was computed before A1/A2 were
written. The pilot recomputed the crowded wfi02 F146 frame twice with
identical grids (829 kept blocks) and a sparse wfi18 sanity run at
median |f| 0.0095.

## Measured
Sample: 42 exposures (F146 4 per date on three dates, other filters 3 per
date; 1055 only, quality OK, all 18 detectors). Estimator: catalogue-masked
128-px block medians with 5-sigma clipping (Amendment A1 mask), per-frame
plane removed, fractional residuals; grand, date-half and exposure-half
arcminute maps per (filter,detector). Headline numbers are in the summary
rows; every group is tabulated in tables.txt (maps_summary) with A8, its
block-shuffle floor, r_xdate and r_wdate against their shuffle p95 values,
date-label-shuffle p95, bright and core-exclusion ratios, cross-detector
and cross-filter correlations, rotation correlation, roll values and
catalogue-density means. Core-exclusion sensitivity is therefore stated
per group, and as gate 4 for the primary verdict.

UNKNOWN-OBJECTS: none - no astrophysical source or object is claimed;
this is an instrument-pattern measurement. Verdict summary:

Primary REPRODUCIBLE-PATTERN groups (all frozen gates passed):
- F087 wfi07 (A8 5.5e-3, shuffle floor 2.0e-3, r_xdate 0.54 vs shuffle p95 0.22, r_labelshuffle p95 0.72, bright-A8 ratio 1.00, core-A8 ratio 1.00, r_xdate_core 0.54, r_xdet 0.28, peak 11.5e-3, DETECTOR-SPECIFIC)
- F146 wfi06 (A8 11.3e-3, shuffle floor 5.1e-3, r_xdate 0.87 vs shuffle p95 0.18, r_labelshuffle p95 0.99, bright-A8 ratio 1.00, core-A8 ratio 1.00, r_xdate_core 0.87, r_xdet -0.04, peak 49.6e-3, DETECTOR-SPECIFIC)
- F146 wfi07 (A8 2.4e-3, shuffle floor 0.9e-3, r_xdate 0.87 vs shuffle p95 0.22, r_labelshuffle p95 0.96, bright-A8 ratio 0.99, core-A8 ratio 1.00, r_xdate_core 0.87, r_xdet 0.26, peak 5.6e-3, DETECTOR-SPECIFIC)
- F146 wfi08 (A8 3.4e-3, shuffle floor 1.3e-3, r_xdate 0.88 vs shuffle p95 0.20, r_labelshuffle p95 0.97, bright-A8 ratio 1.00, core-A8 ratio 1.00, r_xdate_core 0.88, r_xdet 0.17, peak 6.7e-3, DETECTOR-SPECIFIC)
- F146 wfi12 (A8 4.1e-3, shuffle floor 1.9e-3, r_xdate 0.67 vs shuffle p95 0.16, r_labelshuffle p95 0.97, bright-A8 ratio 0.96, core-A8 ratio 1.00, r_xdate_core 0.67, r_xdet 0.21, peak 10.9e-3, DETECTOR-SPECIFIC)
- F146 wfi13 (A8 6.4e-3, shuffle floor 2.4e-3, r_xdate 0.95 vs shuffle p95 0.24, r_labelshuffle p95 0.99, bright-A8 ratio 0.98, core-A8 ratio 1.00, r_xdate_core 0.95, r_xdet -0.05, peak 18.6e-3, DETECTOR-SPECIFIC)
- F146 wfi14 (A8 109.7e-3, shuffle floor 41.6e-3, r_xdate 1.00 vs shuffle p95 0.30, r_labelshuffle p95 1.00, bright-A8 ratio 0.53, core-A8 ratio 0.92, r_xdate_core 1.00, r_xdet -0.37, peak 334.2e-3, DETECTOR-SPECIFIC)
- F146 wfi16 (A8 3.1e-3, shuffle floor 1.4e-3, r_xdate 0.77 vs shuffle p95 0.16, r_labelshuffle p95 0.96, bright-A8 ratio 0.99, core-A8 ratio 1.00, r_xdate_core 0.77, r_xdet 0.35, peak 6.8e-3, DETECTOR-SPECIFIC)
- F146 wfi17 (A8 5.8e-3, shuffle floor 2.8e-3, r_xdate 0.65 vs shuffle p95 0.17, r_labelshuffle p95 0.97, bright-A8 ratio 0.98, core-A8 ratio 1.00, r_xdate_core 0.65, r_xdet 0.08, peak 13.4e-3, DETECTOR-SPECIFIC)
- F213 wfi13 (A8 3.8e-3, shuffle floor 1.5e-3, r_xdate 0.85 vs shuffle p95 0.09, r_labelshuffle p95 0.90, bright-A8 ratio 0.99, core-A8 ratio 1.00, r_xdate_core 0.85, r_xdet 0.19, peak 15.3e-3, DETECTOR-SPECIFIC)
Epoch-pure Oct-versus-November diagnostic for the passers (interpretation, not a gate): 2-date passers F087 wfi07 epoch-pure r 0.54; F213 wfi13 epoch-pure r 0.85. F146 passers F146 wfi06 epoch-pure r -0.13 (frozen split-half r 0.87); F146 wfi07 epoch-pure r 0.56 (frozen split-half r 0.87); F146 wfi08 epoch-pure r 0.59 (frozen split-half r 0.88); F146 wfi12 epoch-pure r 0.44 (frozen split-half r 0.67); F146 wfi13 epoch-pure r 0.51 (frozen split-half r 0.95); F146 wfi14 epoch-pure r -0.39 (frozen split-half r 1.00); F146 wfi16 epoch-pure r 0.53 (frozen split-half r 0.77); F146 wfi17 epoch-pure r -0.09 (frozen split-half r 0.65). For F146 the frozen split-half early half is Oct+Nov04 against Nov05, and Nov04/Nov05 share roll_ref 206.215, so F146 frozen r_xdate partly tests November-versus-November reproducibility; negative epoch-pure values (wfi06, wfi14, wfi17) are consistent with cluster light redistributing in detector frame across the roll change. F146 wfi14 is the November core detector (A8 about 110e-3, core gradient); its frozen pass is reported with that caveat, and core exclusion at 1.5 arcmin does not remove the extended cluster gradient (core ratio 0.92 in tables.txt).
Within-date reproducible groups (25): F062 wfi01; F062 wfi04; F062 wfi05; F062 wfi07; F062 wfi08; F062 wfi10; F062 wfi16; F062 wfi18; F087 wfi07; F087 wfi08; F129 wfi16; F146 wfi02; F146 wfi04; F146 wfi06; F146 wfi07; F146 wfi08; F146 wfi09; F146 wfi12; F146 wfi13; F146 wfi14; F146 wfi16; F146 wfi17; F184 wfi07; F213 wfi04; F213 wfi13

## Controls
Block-shuffle null (20 realisations per group, plane refitted) sets the
amplitude floor and split-correlation nulls. The date-label shuffle
(200 realisations, primary groups) tests whether the date grouping itself
carries the cross-date correlation. The bright-dilation variant (gate 3)
tests source-wing leakage; the core-exclusion variant (gate 4) drops
blocks within 1.5 arcmin of the M13 centre via per-frame WCS block-centre
sky coordinates. Cross-detector, cross-filter and 180-degree rotation
correlations classify any pattern; focal-plane delta coherence is tested
against detector-label permutations for the multi-date filters. Planted
quadrupole recovery through the aggregation and independent-estimator
pixel verification of passers are reported in tables.txt.

## Confidence
Measured quantities are the tabulated amplitudes, correlations and gate
outcomes. A primary pass means the pattern repeats across the roll change
in detector frame and survives the bright and core controls; its cause
(flat-field error, stray light, detector effect) is not identified by
these controls and is not claimed. Within-date passes only show the
pattern repeats among exposures at one pointing/roll. Median floors and
the planted recovery amplitude define the stated sensitivity; groups
below the gates are quantified limits at those floors, per group.

## Left out
Not checked: a direct preceding-exposure latent (persistence) pixel
pairing (the claimed quantity is a multi-date aggregate bounded by block
medians, sigma clipping, dilation and core exclusion; that observable is
measured for F146 by the separate M13 persistence entry); satellite-trail
masking (none applied; trail structure is not expected to reproduce under
the date and exposure splits); sky-frame (roll-rotated) stacking
(detector-frame reproducibility across the roll change is the test);
L3 coadds (detector attribution is lost in resampling, as in PR1428);
known-object archive checks (no objects or positions are claimed).
Figures were viewed by the agent after generation.
