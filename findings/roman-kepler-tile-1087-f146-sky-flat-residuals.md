---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-kepler-tile-1087-f146-sky-flat-residuals
name: "Roman commissioning: Kepler tile 1087 F146 large-scale sky-flat residual pattern reproducibility"
short_description: "Post-plane masked-sky residual per detector vs shuffle, split-half, epoch and dilation controls in 1087"
claim: "Large-scale (arcminute-to-detector) sky-flat and background residual structure is measured in the Roman commissioning Kepler tile (program 1087, F146 only) from masked L2 cal pixels. The 1087 population is 988 exposures (17784 detector-exposures, 28.46223 s, epochs 2026-10-09/10 and 2026-11-03); a sample frozen on 2026-12-14 before measurement pixel-measures 36 exposures (18 per epoch, centre-of-stratum in start order, all 18 detectors, 648 detector-exposures range-read). Per detector-exposure the scalar level and plane are removed; the remaining 2D fractional residual pattern is averaged over exposures in the DETECTOR frame and tested for chronological split-half and epoch-A-vs-B reproducibility against 20 block-shuffle nulls per detector, cross-detector correlations, a 180-degree rotation control and a bright-source-mask dilation variant (disc radii x1.5 for AB<19). The deep-field disc table of PR1428 was adapted for this dense field before measurement (Amendment K1, pilot counts only; no pattern statistic had been computed). RESULT: 1 of 18 measurable detectors pass all frozen gates (wfi18 (A8 31e-3, r_split 0.83, r_epoch 0.83)); median A8 is 6.87e-3 against a median shuffle floor of 6.55e-3, with median r_split 0.233 and median epoch correlation 0.233, and 0 of 360 shuffle realisations pass gates 1 to 3 jointly. Focal-plane level-offset coherence for the all-exposure scope is C_fp 0.25 against permutation p99 0.0268, with 3 of 3 scopes above the permutation p99 (Amendment K2 corrected observable; the frozen mean-residual delta is identically zero by construction). Any passing detector is reported as a CANDIDATE reproducible detector-fixed background residual pattern (candidate flat or stray residual systematic); no astrophysical diffuse-background claim is made, no source is claimed, and no cause is attributed beyond the named controls. Scoped disjoint from PR1428 (deep fields 1049, 1062, 1084 only); the Kepler-tile F146 post-plane mean-pattern reproducibility was unmeasured in the index checked 2026-12-14."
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
  - src: findings/assets/roman-kepler-tile-1087-f146-sky-flat-residuals/fig_rms_split.png
    label: "A amplitude vs shuffle floor. B split-half r vs null. C epoch r vs null."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-kepler-tile-1087-f146-sky-flat-residuals/fig_rms_split.png
  figure_caption: "(A) Real arcminute-scale amplitude A8 vs the block-shuffle floor per detector; stars mark detectors passing all frozen gates. (B) Chronological split-half r against its shuffled p95, with the frozen r>=0.5 line. (C) Epoch A vs B correlation against its shuffled p95."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI 1087 F146 wfi18 sky-flat residual pattern
summary_rows:
- label: Sample measured
  value: "18 detector groups; 18 measurable, 0 unmeasurable"
  dim: "36 exposures pixel-measured from the 988-exposure 1087 F146 population (18 per epoch, centre-of-stratum); 648 detector-exposures range-read, all 18 detectors"
- label: Maps passing ALL frozen gates
  value: "1 of 18 measurable detectors"
  dim: "candidate reproducible detector-frame residual patterns: wfi18"
- label: Pixel-level verification
  value: "1 of 1 finalists PASS"
  dim: "independent 256-px block clipped-mean re-read of finalist frames; corr vs frozen maps wfi18 0.989"
- label: Shuffle false-positive calibration
  value: "0 of 360 block-shuffle realisations pass gates 1 to 3"
  dim: "per-detector 20 realisations, plane refitted per realisation, identical aggregation"
- label: Median amplitude A8
  value: "6.87 x1e-3 fractional arcmin-scale post-plane RMS"
  dim: "shuffle-floor median 6.55 x1e-3 over cross-valid 55.9-arcsec bins"
- label: Split-half reproducibility
  value: "median r_split 0.233 and median r_epoch 0.233"
  dim: "chronological halves coincide with the two epochs for this balanced 18+18 sample; epoch split is the Oct vs Nov test"
- label: Near-passes excluded by dilation gate
  value: "0 detectors pass gates 1 to 3 but fail dilation or bright variant unmeasurable"
  dim: "listed in tables.txt maps_summary with gate_dilation false"
- label: Classifications
  value: "{'DETECTOR-SPECIFIC': 1}"
  dim: "DETECTOR-SPECIFIC if r_split - r_xdet >= 0.2; FIELD-COMMON if r_xdet >= r_split - 0.05"
- label: Focal-plane coherence
  value: "3 of 3 scopes (all, epoch A, epoch B) with C_fp above label-permutation p99"
  dim: "per-exposure fractional level offsets a_corr over median a_corr minus 1 (Amendment K2); the frozen mean-residual delta is identically zero by the intercept fit (maxabs 1.8e-15), so it carries no sensitivity; 1000 within-exposure permutations"
- label: Planted recovery
  value: "corr 1 amplitude ratio 1 [PASS]"
  dim: "quadrupole 1e-3*(u2-v2)/2 injected into all sample exposures of one detector; identical aggregation rerun"
- label: Pilot determinism
  value: "corr 1.0 max abs diff 0.0 [PASS]"
  dim: "one sample frame measured twice through the identical path; 1005 kept blocks"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087 (Kepler tile); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-detector mean arcminute-scale post-plane residual amplitude A8 (fractional x1e-3) against the block-shuffle floor"
  plot:
    mode: points
    x_label: "detector number"
    y_label: "A8 (fractional x1e-3)"
    series:
    - label: "per-detector median-mean A8 (third value is the shuffle floor)"
      color: "#2471a3"
      points:
      - [1, 7.889, 8.005]
      - [2, 4.536, 5.388]
      - [3, 5.626, 5.164]
      - [4, 11.08, 13.87]
      - [5, 4.842, 4.907]
      - [6, 9.948, 14.01]
      - [7, 5.278, 5.161]
      - [8, 6.167, 6.525]
      - [9, 7.571, 6.583]
      - [10, 7.582, 7.312]
      - [11, 8.526, 6.949]
      - [12, 13.12, 14.86]
      - [13, 5.454, 5.731]
      - [14, 5.174, 4.823]
      - [15, 5.957, 5.05]
      - [16, 5.752, 5.244]
      - [17, 14.02, 14.32]
      - [18, 30.98, 14.87]
    - label: "median block-shuffle A8 floor"
      color: "#b03a2e"
      points:
      - [1, 8.005, 0]
      - [2, 5.388, 0]
      - [3, 5.164, 0]
      - [4, 13.87, 0]
      - [5, 4.907, 0]
      - [6, 14.01, 0]
      - [7, 5.161, 0]
      - [8, 6.525, 0]
      - [9, 6.583, 0]
      - [10, 7.312, 0]
      - [11, 6.949, 0]
      - [12, 14.86, 0]
      - [13, 5.731, 0]
      - [14, 4.823, 0]
      - [15, 5.05, 0]
      - [16, 5.244, 0]
      - [17, 14.32, 0]
      - [18, 14.87, 0]
reproduce:
  command: "sh code/muse_kepskyflat/run_all.sh"
  files:
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/RULES.md
      label: Frozen rules dated 2026-12-14 before any pattern statistic, with Amendments K1 and M1
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/run_all.sh
      label: Commands in order (gated load below 40, never at 48 or above)
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/run_gated.sh
      label: Load-gated single-worker launcher (nice 19, ionice 3, thread variables 1)
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/l3io.py
      label: HTTP range-read helper for public-bucket ASDF arrays (copied read-only from muse_skyflat)
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/01_manifest.py
      label: Frozen 36-exposure sample (18 per epoch, centre-of-stratum from the 988-exposure inventory)
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/00_pilot.py
      label: Pilot determinism check (one frame measured twice, identical grids required)
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/02_measure.py
      label: L2 range reads, catalogue masking, 5-sigma clip, 128-px block grids, primary and bright planes
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/03_analyze.py
      label: Frozen per-detector statistics (arcmin maps, A8 and A32, split-half and epoch r, shuffle and focal-plane controls)
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/04_planted.py
      label: Quadrupole injection through the whole pipeline plus null plant
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/07_pixelcheck.py
      label: Finalist pixel-level verification with independent 256-px-block clipped-mean estimator on fresh range reads
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/05_figs.py
      label: Figures (mean residual maps per detector, amplitude and reproducibility vs shuffle, focal-plane patterns)
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/06_make_entry.py
      label: This entry generator
    - path: findings/code/roman-kepler-tile-1087-f146-sky-flat-residuals/tables.txt
      label: Concatenated tables (maps_summary, focalplane_summary, planted, pixelcheck, shuffle summary)
    - path: findings/assets/roman-kepler-tile-1087-f146-sky-flat-residuals/fig_maps.png
      label: Mean fractional residual maps for all 18 detectors, common scale
    - path: findings/assets/roman-kepler-tile-1087-f146-sky-flat-residuals/fig_rms_split.png
      label: Amplitude vs shuffle floor, split-half r vs null, epoch r vs null
    - path: findings/assets/roman-kepler-tile-1087-f146-sky-flat-residuals/fig_focalplane.png
      label: Focal-plane fractional level-offset patterns (mean map per detector and epoch A vs B)
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman public bucket program 1087 L2 cal ASDF range reads and L4 catalogue parquets in memory; exposure inventory timings copied read-only from the Kepler cosmic-ray census"
known_check:
  date: "2026-12-14"
  sources:
    - "Skydex index"
  result: "Not applicable (instrument-pattern measurement, no objects or positions claimed); novelty checked against the Skydex index and repo findings 2026-12-14"
reported_to: "not yet"
---

## Evidence
Sample and estimator frozen in RULES.md (2026-12-14) before any background
pattern statistic; Amendment K1 adapts the PR1428 deep-field disc table for
the dense Kepler field using pilot counts only (the frozen table masked
53-81 percent of pixels here and its bright variant 91-99.5 percent), and
Amendment M1 records the pilot floating-point pass criterion. The method
follows PR1428 (post-plane 2D mean-pattern reproducibility) in the disjoint
Kepler tile: scalar level and plane removed per detector-exposure, mean
pattern in the detector frame, chronological split-half, epoch A versus B,
block-shuffle nulls, cross-detector and rotation controls, bright-mask
dilation, focal-plane label permutations, a planted quadrupole and
finalist pixel verification. Only 36 of the 988 population exposures are
pixel-measured (648 detector-exposures); the 988 are the sampling frame.

## Measured
UNKNOWN-OBJECTS: none — no astrophysical source or object is claimed; the
headline is the verdict table below (an instrument-product measurement).
Verdict counts over the 18 detector groups: 18 measurable, 1
REPRODUCIBLE-PATTERN, 17 NO-REPRODUCIBLE-PATTERN, 0
UNMEASURABLE. Frozen gates: A8 above twice the median block-shuffle A8;
r_split and r_epoch each at least 0.5 and above their per-detector shuffled
p95; bright-mask dilation amplitude ratio at least 0.5 with bright r_split
and r_epoch at least 0.5. DETECTOR-SPECIFIC iff r_split - r_xdet >= 0.2.

| det | n_exp | A8 | shuffle | r_split | shuf p95 | r_epoch | epoch p95 | A8b/A8 | r_split_b | r_xdet | classification |
|---|---|---|---|---|---|---|---|---|---|---|---|
| wfi18 | 36 (18A+18B) | 31 | 14.9 | 0.83 | 0.23 | 0.83 | 0.23 | 1 | 0.85 | 0.076 | DETECTOR-SPECIFIC |

Median measurable A8 6.87e-3 against shuffle floor 6.55e-3;
0 of 360 shuffle realisations pass gates 1 to 3 jointly. 0
detectors pass gates 1 to 3 but fail the frozen dilation gate. Focal-plane
coherence: 3 of 3 scopes above the permutation p99
(all-exposure scope C_fp 0.25 against permutation p99 0.0268). Full per-detector quantities in tables.txt.

## Controls
Block-shuffle (20 realisations per detector with plane refitted, also the
false-positive calibration); chronological split-half; epoch A vs B split;
cross-detector map correlations; 180-degree rotation; bright-mask dilation
(x1.5 disc radii for AB<19); focal-plane level-offset detector-label
permutation (1000, vectorised; Amendment K2); planted quadrupole through
the whole pipeline; pilot
determinism; finalist pixel-level re-measurement with an independent
256-px-block clipped-mean estimator (1 of 1 PASS).

## Confidence
Statements are limited to the frozen 36-exposure sample (648
detector-exposures; 18 per epoch) at the 55.9-arcsec bin scale. The other
952 population exposures were not pixel-read, so the stated shuffle floors
and planted ratio are the sensitivity limits for this sample, not for all
988 exposures. Persistence and latent images are bounded by block medians
over at least 1000 pixels, the 5-sigma clip and the dilation variant; a
direct preceding-exposure latent pairing was NOT run (no single-exposure
feature is claimed). Satellite trails are not explicitly masked; any
trail-driven structure is expected to fail the split-half and epoch gates.
The adapted Kepler disc table (Amendment K1) is less conservative for
bright-star wings than the deep-field table; the dilation control is the
guard and its outcome is reported per detector.

## Left out
L3 coadd pixels are not measured (detector attribution is lost in resampled
coadds; the tile-scale term is addressed by the focal-plane observable).
Cross-filter tests are not applicable (F146 only by design). Sky-frame
(roll-rotated) stacking is not attempted. Live validator on the real corpus
is the coordinator check. No objects and no candidates outside the
instrument-pattern verdicts.
