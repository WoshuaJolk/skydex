---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1087-f146-unsaturated-nonlinearity-curvature
name: 'Roman Kepler tile program 1087 F146: unsaturated nonlinearity residual curvature per detector vs Gaia prediction'
short_description: 'Kepler 1087 F146 unsaturated curvature vs Gaia: pooled k=0.00637 per flux unit (19303 units, 18 detectors)'
claim: 'Frozen dated rules (2026-12-14, Amendments A1-A7 dated in the attached rules) defined unsaturated per-detector units in Roman program 1087 (Kepler tile, F146 only): sources from the cached Roman sample matched to Gaia DR4 within 1 arcsec (eligible 26675), each observed at least 2 times on one detector in the 988-exposure cache, with no saturated-pixel catalogue flag in any detection (sat_frac=0). Gaia-to-F146 prediction uses the published Kepler-tile transform fitted on catalogue-unsaturated controls (Amendment A5; the frozen faint-slice own fit was withdrawn as truncation-biased): a=15.939 b=0.994 c=-1.322 d=0.222, inliers 11531 of 12421, residual MAD 0.110 mag. Headline units with colour in the calibration range: 19303. Pooled median log10(Roman/Gaia-pred), differential to the predicted-mag 19-20 bin: brightest populated bin (16-17) dlogR=-0.0869 dex (the 15-16 bin has zero headline units: all such units carry a saturated-pixel flag). Full per-bin and per-detector tables attached. Pooled flux-slope k=0.00637 +- 0.00023 dex per unit x (x=1 at predicted mag 19.5); per-detector k values attached. Planted validation PASS=True (injected increment 0.00500 for injected 0.005). Scramble control C2b (logR permutation within detector-by-colour strata, 200 reps, Amendment A7): fraction of scrambles with |k| at least the real pooled value = 0.000. No new celestial object is claimed; UNKNOWN-OBJECTS headline = 0 (all units are matched known Gaia/Roman stars). Saturation tier excluded from headline: 3054 of 23636 units had a saturated-pixel flag.'
claim_type: measurement
status: candidate
kind: unsaturated-nonlinearity-curvature-measurement
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-14'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig1_pooled_bins.png
    label: 'Pooled median differential logR by predicted-mag bin (faint bin is the reference).'
  - src: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig2_perdet_heat.png
    label: 'Per-detector differential logR by predicted-mag bin (dex, n in cells).'
  - src: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig3_k_perdet.png
    label: 'Per-detector flux-slope coefficients k_det with scramble band.'
  - src: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig4_calibration.png
    label: 'Transform (A5) residuals vs colour and vs predicted mag for measurement units.'
  - src: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig5_epoch_split.png
    label: 'Epoch split (Oct vs Nov) pooled bin medians, control C4.'
  - src: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig6_pixel_peak.png
    label: 'Pixel second way: L2 peak pixel vs catalogue mag for the bright subset.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1087 Kepler tile F146 unsaturated nonlinearity measurement
summary_rows:
- label: 'Sample (frozen)'
  value: 'Eligible sources 26675; measurement units 19303 across 18 detectors; calibration inliers 11531'
  dim: 'Single filter F146 program 1087 (28.46 s); per-detector units need at least 2 detections, sat_frac=0'
- label: 'Pooled curvature (differential to faint bin)'
  value: 'Brightest bin dlogR -0.0869 dex; pooled flux-slope k=0.00637 +- 0.00023; planted PASS=True'
  dim: 'Per-bin and per-detector medians in attached tables and figures'
- label: 'UNKNOWN-OBJECTS'
  value: '0 headline (measurement; no object claimed)'
  dim: 'All units are matched known Gaia DR4 and Roman sources'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087; data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia DR4 via cached ESA TAP cone queries (read-only reuse).'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (Kepler tile); Gaia DR4
  release: First public Roman commissioning release; Gaia DR4 and Roman L4 caches reused read-only
viewer_data:
  export_pill: 'Unsaturated F146 residual curvature per detector vs Gaia prediction in the Kepler tile'
  plot:
    mode: line
    x_label: Predicted F146 mag bin centre
    y_label: Pooled median differential logR (dex)
    y_ref: 0.0
    series:
    - label: 'Pooled dlogR by predicted-mag bin'
      color: '#257de0'
      points:
      - [16.5, -0.0869, 0.0]
      - [17.5, -0.0216, 0.0]
      - [18.5, -0.0210, 0.0]
      - [19.5, 0.0000, 0.0]
reproduce:
  command: 'See run_all.sh in the attached code bundle; it lists every step in order (inventory, source build, per-exposure detector scan, transform application per Amendment A5, curvature analysis with controls, planted validation, pixel subset, figures, entry). Per-exposure catalogues and Gaia caches are read-only inputs; detector-unit tables are rebuilt by the scan and are not attached.'
  files:
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/run_all.sh
    label: 'attached file run_all.sh'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/RULES.md
    label: 'attached file RULES.md'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/00_inventory.py
    label: 'attached file 00_inventory.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/01_build.py
    label: 'attached file 01_build.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/02_scan.py
    label: 'attached file 02_scan.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/03_fit.py
    label: 'attached file 03_fit.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/04_analyze.py
    label: 'attached file 04_analyze.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/05_planted.py
    label: 'attached file 05_planted.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/06_pixels.py
    label: 'attached file 06_pixels.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/07_figs.py
    label: 'attached file 07_figs.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/08_entry.py
    label: 'attached file 08_entry.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/gated_run.py
    label: 'attached file gated_run.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/calio.py
    label: 'attached file calio.py'
  - path: findings/code/roman-1087-f146-unsaturated-nonlinearity-curvature/tables.txt
    label: 'attached file tables.txt'
  - path: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig1_pooled_bins.png
    label: 'attached figure fig1_pooled_bins.png'
  - path: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig2_perdet_heat.png
    label: 'attached figure fig2_perdet_heat.png'
  - path: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig3_k_perdet.png
    label: 'attached figure fig3_k_perdet.png'
  - path: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig4_calibration.png
    label: 'attached figure fig4_calibration.png'
  - path: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig5_epoch_split.png
    label: 'attached figure fig5_epoch_split.png'
  - path: findings/assets/roman-1087-f146-unsaturated-nonlinearity-curvature/fig6_pixel_peak.png
    label: 'attached figure fig6_pixel_peak.png'
  - path: findings/roman-1087-f146-unsaturated-nonlinearity-curvature.md
    label: 'this entry'
---

## Evidence

Rules were frozen in a dated file on 2026-12-14 before any flux-ratio residual was computed (Amendments A1-A7 are dated in the attached rules: A1-A2 before residuals; A3 mechanics; A4 detector-unit sample size; A5 calibration replacement after the frozen fit proved truncation-biased; A6 clipped slopes; A7 scramble-control design fix — no flux threshold was changed after seeing the headline bins). Dedup: wave-32 siblings cover disjoint footprints (deep fields and bulge); the published Kepler bright-flux measurement covers saturated G<13 cores at pixel level, while this entry covers unsaturated catalogue-level curvature anchored on faint stars. The Skydex program-1087 index contains no unsaturated-nonlinearity entry. Roman positions are the cached sample positions; Gaia DR4 positions were propagated to the Roman epoch by the predecessor match (separation cut 1 arcsec applied here). Program 1087 is single-filter F146.

## Measured

- **Transform (Amendment A5):** quadratic BP-RP transform reused read-only from the published Kepler-tile bright-flux fit on catalogue-unsaturated controls (inliers 11531 of 12421, residual MAD 0.110 mag, colour range 0.71 to 2.59). The frozen faint-slice own fit was withdrawn before any valid residual (dependent-variable truncation; slope 0.275); an own wide-selection diagnostic fit (slope 0.963) is tabled as a cross-check only. Per-detector differential binning absorbs faint-bin zeropoints.
- **Pooled curvature:** differential bin medians (dex) are in the tables; brightest populated bin (16-17) dlogR = -0.0869. Pooled flux-slope k = 0.00637 +- 0.00023 dex per unit x (x = 1 at predicted mag 19.5). Per-detector k and bin medians are tabled and plotted; detectors differ in unit counts (tile geometry), stated in the tables.
- **Controls:** faint-bin per-detector offsets chi2 = 647.5 for 17 dof (C1; per-detector offsets range -0.268 to 0.028 dex, detector 1 is the faint outlier — per-detector differential binning absorbs these). Scramble C2b (logR permutation within detector-by-colour strata, 200 reps, Amendment A7): fraction with pooled |k| at least real = 0.000; max-|k_det| scramble exceedance fraction = 0.000. The originally frozen F_pred-shuffle control (C2) is mechanically invalid (scramble median k printed in tables, labelled invalid) and is not quoted as evidence. Colour-split pooled k differs: blue 0.00485 +- 0.00026, red 0.00879 +- 0.00042 (C3) — part of the flux trend is colour/transform associated, stated plainly. Epoch split C4 is NOT MEASURABLE here: 0 units have at least 2 detections in both epochs (units have only 2 detections total in this tile); the figure panel states this rather than showing empty axes as agreement. Aperture-ratio diagnostic by bin is in the tables (C6): median aper08/psf rises brightward in the tabled bins.
- **Planted validation (C5):** PASS = True. Injected curvature increment recovered 0.00500 for injected 0.005; null increment 0.00000 (threshold 3 sigma).
- **Pixel second way:** seeded bright subset n = 36 (unit mag 16.96 to 17.48), pixel PASS = 36, saturated-DQ in 5x5 = 0, nonlinear-DQ = 0, read errors = 0. All subset stars are unsaturated at pixel level with aperture/psf ratios in the tabled range; the subset validates the catalogue flux scale at mag ~17, while the brightest headline bin (predicted mag 16-17) rests on the catalogue saturated-flag rule.
- **Saturation tier (excluded from headline):** 3054 of 23636 units had a saturated-pixel catalogue flag; counts by measured-mag bin are in the tables. These units are the saturated regime measured at pixel level by the bright-flux sibling, not modelled here as nonlinearity.
- **UNKNOWN-OBJECTS:** 0. No object is claimed; every unit is a matched known source, and no outlier-object table is applicable to a curvature measurement.

## Inferred

A flux-dependent residual is detector nonlinearity after the pipeline linearity correction only to the extent that it survives the controls above; the entry states the per-control numbers rather than asserting the interpretation. Two caveats are load-bearing here: the colour-split slopes differ (red larger than blue), so part of the trend is colour/transform associated and a pure detector-nonlinearity attribution is NOT claimed for the pooled slope; and the per-detector bin-16 medians are heterogeneous (tabled per detector), so the pooled value describes the unit-weighted mix, not a universal per-detector constant. The epoch control is not measurable in this tile (C4). The faint anchor [19,20) is assumed linear, so all curvatures are differential lower bounds relative to that anchor.

## Confidence

High for the internal arithmetic (frozen estimator, planted recovery, scramble distribution). Moderate for attribution to detector nonlinearity (Gaia mean magnitudes average over variability; colour-transform extrapolation from the faint anchor to bright stars is assumed and tested only by the colour split). The per-detector ranking is only as firm as the per-detector unit counts in the tables.

## Left out

- Stars brighter than the cache sample limit and saturated units: counted in the saturation tier, not in headline medians.
- Deep-field and bulge siblings: disjoint footprints, reported separately; no pooled cross-program curvature is claimed.
- Unmatched or crowded sources (isolation and match cuts): counted in the cut-flow table, not measured.
- Latent/persistence test: not applicable (no source claimed; census units with at least 2 detections), stated in the rules.
- Spectroscopy or variability vetting per star: not attempted; variability is a scatter term guarded by controls C2-C4.

## Open questions

- Does the same per-detector ranking appear in the deep-field sibling (same detectors, longer exposures, other filters)?
- Does the curvature follow peak-pixel counts (per-exposure) rather than total flux, as a true nonlinearity should? The pixel subset is a first check.

## Reproduce

The attached code bundle contains the frozen dated rules with Amendments A1-A7, the gated run_all.sh, every pipeline script in order, the copied range reader, and this entry generator. Every number in this entry is in the attached tables bundle.
