---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-1043-sky-flat-residuals
name: "Roman commissioning: large-scale sky-flat residual pattern in program 1043, epochs E1-E3"
short_description: "Post-plane residual pattern per filter/detector in 1043 vs shuffle, within-epoch and cross-epoch splits"
claim: "Large-scale (arcminute-to-detector) sky-flat residual structure is measured in Roman commissioning program 1043 (main+overlap pointings, epochs E1 2026-09-20 to 2026-10-08, E2 2026-10-14 to 2026-11-06, E3 2026-11-11 to 2026-12-06) from masked L2 cal pixels, in a sample frozen on 2026-12-14 before measurement: 4 exposures per filter (F062, F158) per epoch (earliest and latest date of each epoch, second repeat plus overlap-pointing second repeat where present), all 18 detectors; 24 exposures, 432 detector-exposures measured OK. Per detector-exposure the scalar level and plane are removed (128-px block medians of catalogue-masked pixels, blocks need >=1000 usable px; median usable fraction 0.870). Reproducibility is tested per epoch first: a within-epoch date-split correlation (the two sampled dates inside each epoch), the three pairwise cross-epoch map correlations E1-E2/E1-E3/E2-E3 (headline = their minimum), block-shuffle nulls (20 realisations, identical epoch-split pipeline), cross-detector and cross-filter correlations, a 180-degree rotation control, and a bright-source disc-mask dilation variant. Pooled maps are quoted only with these splits stated alongside. RESULT: 0 of 36 measurable (filter,detector) maps pass all frozen gates (none); 0 of 0 finalists pass the pre-stated independent pixel-level verification (pooled corr >= 0.5), leaving 0 verified maps. The block-shuffle calibration gives 0 of 720 realisations passing gates 1-3 combined. No filter meets the frozen ensemble criterion (>=5 of 18 detectors in one filter). Median measurable pooled amplitude is 14 x1e-3 against a shuffle floor of 9.96 x1e-3 (per-epoch amplitudes in tables.txt). Passing maps are CANDIDATE reproducible detector-fixed background residual patterns (candidate flat/stray residual systematics); no astrophysical claim, no source, and no cause beyond the named controls. Scoped to program 1043 main+overlap pointings only: disjoint from the deep-field sky-flat measurement in programs 1049/1062/1084 (PR1428), the bulge 1054 and other wave-27 skyflat siblings, PR921 scalar levels, PR1054 plane slopes, the sky-fluctuation-power limits, and PR1076 star-flat residuals."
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
  - src: findings/assets/roman-commissioning-1043-sky-flat-residuals/fig_rms_split.png
    label: "A amplitude vs shuffle floor, B cross-epoch r vs null, C cross-epoch r distributions"
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-1043-sky-flat-residuals/fig_rms_split.png
  figure_caption: "(A) Real pooled arcminute-scale amplitude A8 vs the block-shuffle floor per measurable (filter,detector) in program 1043 (pooled = mean of the three epoch maps; per-epoch amplitudes in tables.txt); stars mark maps passing all frozen gates. (B) Cross-epoch minimum-pairwise reproducibility r_cross_min against the shuffled p95; dashed line is the frozen r>=0.5 gate. (C) Cross-epoch r distributions, real vs shuffled. Within-epoch date splits are tabled per group."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI 1043 F062 sky-flat residual pattern
- Roman WFI 1043 F158 sky-flat residual pattern
summary_rows:
- label: Sample measured
  value: "36 (filter,detector) groups; 36 measurable, 0 unmeasurable"
  dim: "24 exposures (4 per filter per epoch across epochs E1-E3, main+overlap pointings), 18 detectors; 432 detector-exposures measured OK"
- label: Maps passing ALL frozen gates
  value: "0 of 36 measurable maps"
  dim: "candidate reproducible detector-frame residual patterns: none"
- label: Pixel-level verification
  value: "0 of 0 finalists PASS"
  dim: "independent 256-px-block clipped-mean estimator on fresh L2 range reads; corr vs frozen pooled maps n/a; per-epoch corrs in tables.txt"
- label: Verified headline maps
  value: "0 of 36 measurable maps"
  dim: "maps passing all frozen gates AND the pre-stated pixel-verification threshold corr >= 0.5 (pooled)"
- label: Shuffle false-positive calibration
  value: "0 of 720 block-shuffle realisations pass gates 1-3 combined"
  dim: "per-map 20 realisations, plane refitted per realisation, identical epoch-split pipeline"
- label: Median amplitude A8 (pooled, splits stated)
  value: "14 x1e-3 (fractional, arcmin-scale post-plane RMS)"
  dim: "shuffle-floor median 9.96 x1e-3; pooled = mean of per-epoch maps over cross-epoch-valid bins; per-epoch A8_E1/E2/E3 in tables.txt"
- label: Epoch reproducibility
  value: "median within-epoch date-split r 0.481, median cross-epoch min-pair r 0.040"
  dim: "within = corr between the two sampled dates inside an epoch (median over epochs); cross = minimum of the E1-E2, E1-E3, E2-E3 pairwise epoch-map correlations"
- label: Near-passes excluded by the frozen dilation gate
  value: "0 maps pass amplitude+within+cross gates but fail the bright-disc-mask variant"
  dim: "frozen rule requires A8_bright/A8 >= 0.5 and bright within/cross splits >= 0.5"
- label: Focal-plane (tile-scale) coherence
  value: "pooled 2 of 2 filters and 6 of 6 (filter,epoch) cells above the label-permutation p99"
  dim: "18-detector fractional post-plane level offsets per exposure; 1000 within-exposure label permutations; per-epoch values stated in tables.txt"
- label: Filter ensemble criterion
  value: "NOT met in any filter"
  dim: "frozen rule: >= 5 of 18 detectors REPRODUCIBLE-PATTERN in one filter"
- label: Planted recovery
  value: "pooled corr 0.999, amplitude ratio 1.01 [PASS]; per-epoch corrs E1 0.995, E2 0.996, E3 0.995"
  dim: "quadrupole pattern injected into all exposures of one group; identical epoch-split aggregation rerun"
- label: Coverage
  value: "median usable fraction 0.870, median kept blocks 1022 of 1024"
  dim: "per detector-exposure after catalogue masking; blocks need >=1000 usable px"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1043 (CAR-201 ice characterization imaging, main and overlap pointings); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1043
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-filter median measurable pooled arcminute-scale post-plane residual amplitude A8 (fractional x1e-3) with MAD, program 1043 (epoch splits in tables.txt)"
  plot:
    mode: points
    x_label: "filter central wavelength (micron, nominal)"
    y_label: "median pooled A8 (fractional x1e-3)"
    series:
    - label: "program 1043 median pooled A8 per filter (epoch splits in tables)"
      color: "#2471a3"
      points:
      - [0.62, 11.35, 3.24]
      - [1.58, 18.72, 11.6]
reproduce:
  command: "sh code/muse_1043skyflat/run_all.sh"
  files:
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/RULES.md
      label: Frozen rules (dated 2026-12-14, before any 1043 background statistic) including epoch-split gates and pixel-verification threshold
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/run_all.sh
      label: Commands in order (gated)
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/run_gated.sh
      label: Load-gated single-worker launcher (starts only below load 40, never at 48 or above, nice19 ionice3, thread vars 1)
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/l3io.py
      label: HTTP range-read helper for public-bucket ASDF arrays (copied read-only from muse_skyflat)
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/01_manifest.py
      label: Frozen sample manifest (per filter and epoch E1-E3, earliest/latest dates, second repeat plus overlap second repeat where present)
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/02_measure.py
      label: L2 frames via range reads, catalogue disc+bbox masking, 5-sigma clip, 128-px block medians, primary and bright variants; epoch/pointing tags carried
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/03_analyze.py
      label: Frozen per-(filter,detector) epoch-split statistics with arcmin maps, within-epoch and cross-epoch splits, shuffle and focal-plane controls
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/04_planted.py
      label: Quadrupole injection through the whole epoch-split pipeline plus null plant
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/07_pixelcheck.py
      label: Finalist pixel-level verification with an independent 256-px-block clipped-mean estimator on fresh range reads (pooled and per-epoch corrs)
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/05_figs.py
      label: Figures (pooled mean residual maps, amplitude vs shuffle floor, cross-epoch r, focal-plane patterns)
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/06_make_entry.py
      label: This entry generator (all numbers read from pipeline outputs)
    - path: findings/code/roman-commissioning-1043-sky-flat-residuals/tables.txt
      label: Concatenated tables (maps_summary with per-epoch splits, focalplane_summary per epoch and pooled, planted, pixelcheck, leave-one-detector-out, per-filter aggregate)
    - path: findings/assets/roman-commissioning-1043-sky-flat-residuals/fig_maps.png
      label: Pooled (mean of epoch maps) fractional residual maps for 18 detectors in the chosen filter, common scale
    - path: findings/assets/roman-commissioning-1043-sky-flat-residuals/fig_rms_split.png
      label: Amplitude vs shuffle floor, cross-epoch r vs null, and cross-epoch r distributions
    - path: findings/assets/roman-commissioning-1043-sky-flat-residuals/fig_focalplane.png
      label: Focal-plane fractional level-offset patterns per filter (pooled over epochs; per-epoch in tables.txt)
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman public bucket L2 _cal.asdf range reads and L4 _cat.parquet per detector-exposure (in memory only, nothing retained); sibling exposure list work/muse_1043deepvar/exposures.csv (metadata only)"
known_check:
  date: "2026-12-14"
  sources:
    - "Skydex findings listing"
  result: "Not applicable (instrument-pattern measurement, no objects or positions claimed); novelty checked against the findings listing and on-disk neighbour entries 2026-12-14"
reported_to: "not yet"
---

## Evidence
Sample and estimator frozen in RULES.md (2026-12-14) before any 1043
background statistic; neighbours read first (PR1428 deep-field sky-flat
in 1049/1062/1084, wave-27 bulge 1054 skyflat, PR921 scalar levels,
PR1054 plane slopes, sky-fluctuation-power limits, PR1076 star-flat).
This entry measures the post-plane MEAN residual pattern per
(filter,detector) in program 1043 main+overlap pointings only, with the
epoch discipline stated in the claim: per-epoch maps first, within-epoch
date splits and all three cross-epoch pairwise correlations tabled, and
pooled maps (mean of epoch maps, equal weight per epoch) quoted only
with those splits alongside. Companion latent/persistence behaviour on
this program is measured separately (program 1043 persistence entry);
no latent pairing is run here (aggregate measurement).

Discrimination limit (stated): within-date repeats in 1043 are
same-pointing and cross-date returns to a tile are near-identical in
detector coordinates, so the pattern test rests on repetition across
pointings (main vs overlap), sampled dates and epochs, not on large
roll changes. roll_ref is not carried in the sibling 1043 exposure
index used for the manifest and is recorded as unmeasured (NaN) in the
frames table; no roll-based claim is made.

## Measured
UNKNOWN-OBJECTS: none — no astrophysical source or object is claimed; the
headline is the verdict table below, a flat-field pattern measurement.
Verdict counts over the 36 frozen (filter,detector) groups:
36 measurable, of which 0 REPRODUCIBLE-PATTERN and
36 NO-REPRODUCIBLE-PATTERN; 0 UNMEASURABLE.
Epoch sample counts (exposures per epoch/filter): {('E1', 'F062'): 4, ('E1', 'F158'): 4, ('E2', 'F062'): 4, ('E2', 'F158'): 4, ('E3', 'F062'): 4, ('E3', 'F158'): 4}.
Gates (frozen): pooled A8 > 2x shuffle floor; within-epoch median
date-split r >= 0.5 and > shuffle p95; cross-epoch minimum-pairwise r
>= 0.5 and > shuffle p95; bright variant A8_bright/A8 >= 0.5 with bright
within/cross splits >= 0.5; all three epochs measurable.

| filt | det | n_exp | A8 pooled | A8 E1 | A8 E2 | A8 E3 | shuf floor | r_within med | r_cross min | A8b/A8 | r_within_bright | r_crossmin_bright | r_xdet | classification |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (none) | | | | | | | | | | | | | | |

Pixel-level verification (independent 256-px-block clipped-mean
estimator on fresh range reads, pre-stated pooled threshold
corr >= 0.5; per-epoch corrs in tables.txt): 0 of 0
finalists PASS (none). Only maps passing
both frozen gates and pixel verification (0) are carried as
verified headline patterns. Shuffle calibration: 0 of 720
realisations pass gates 1-3 combined. Near-passes excluded by the
dilation gate: 0. Median pooled A8 14e-3 vs shuffle
floor 9.96e-3; median within-epoch r 0.481, median
cross-epoch min-pair r 0.040. Focal-plane coherence: pooled
2 of 2 filters and 6 of
6 (filter,epoch) cells above the permutation p99 (full
per-epoch table in tables.txt). Coverage: median usable fraction
0.870, median kept blocks 1022 of 1024.

## Controls
Block-shuffle (20 realisations per group, plane refitted, identical
epoch-split pipeline; also the false-positive calibration);
within-epoch date splits; all three cross-epoch pairwise splits;
cross-detector and cross-filter correlations (pooled and per epoch in
tables); 180-degree rotation; bright-source disc-mask variant;
leave-one-detector-out; focal-plane detector-label permutation
(1000 per filter-epoch cell and pooled); planted quadrupole through
the whole pipeline (pooled corr 0.999, amplitude ratio 1.01, PASS);
finalist pixel-level re-measurement with an independent estimator.

## Confidence
Limited to the frozen sample (24 exposures, 432
detector-exposures OK), F062/F158 only, and the 55.9-arcsec arcmin bin
scale. Only two dates per epoch are sampled, so within-epoch splits
compare those two dates (main/overlap pointings where present), and
cross-epoch splits rest on three epoch maps. Persistence/latents are
bounded by >=1000-px block medians, the 5-sigma clip and the dilation
variant; a direct preceding-exposure latent pairing was NOT run here
(aggregate measurement; see the program 1043 persistence entry).
Satellite trails are not explicitly masked; trail-driven structure is
expected to fail the split gates. roll_ref is unmeasured in the frames
table (not in the sibling index), so detector-vs-sky attribution rests
on pointing/epoch repetition as stated, not on roll.

## Left out
Other 1043 filters (F087/F106/F129/F146/F184/F213 tile exposures) are
not measured (scope: F062/F158 sibling cache filters). L3 coadd pixels
are not measured (detector attribution lost in resampling; the
tile-scale term is addressed by the focal-plane observable). Sky-frame
stacking is not attempted. Live validator on the real corpus is the
coordinator's check. No objects outside the instrument-pattern verdicts.
