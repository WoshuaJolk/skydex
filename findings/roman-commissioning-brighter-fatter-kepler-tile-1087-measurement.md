---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-brighter-fatter-kepler-tile-1087-measurement
name: "Brighter-fatter test in the Kepler tile (program 1087, F146): flux-dependent catalogue PSF size per detector"
batch_count: 18
short_description: "Flux-dependent catalogue PSF size (brighter-fatter test) per detector in Kepler tile 1087 F146"
claim: "Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars (AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in Kepler-tile program 1087, F146 only, on a frozen stride-20 subset of exposures: 118620 primary rows in 18 detector cells. The pooled exposure-demeaned slope of ln fwhm against magnitude is -0.12877 +- 0.00017 per mag (negative means brighter stars have larger catalogue fwhm), the bright-minus-faint ln-size amplitude A is +0.394, and the single (1087,F146) group passes the frozen brighter-fatter gate (200x magnitude scramble, spatial-bin demeaning, exposure split halves). Ellipticity slope is +0.00802 per mag; sharpness and aperture-ratio slopes are +0.00353 and -0.00046. A frozen pixel-moment subset (first subset F146 exposure, detectors 1/9/18) is measured in L2 images: pixel rule does not pass (or is not measurable) (see Measured). No source is claimed. Distinct observable from the Kepler-tile PSF spatial-variation measurement, which measures position dependence at fixed flux; here the observable is the flux dependence within a detector-exposure, with spatial variation controlled by demeaning. Distinct program scope from the deep-field brighter-fatter measurement (1049/1062/1084)."
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude for 1087 F146. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude for (1087,F146) (point, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (cross), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right: per-detector slopes."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087 (Kepler mega tile), F146 only
- Distinct from the Kepler-tile PSF spatial-variation measurement (position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector-exposure
- Distinct program scope from the deep-field brighter-fatter measurement (1049, 1062, 1084); no prior 1087 brighter-fatter product was found on disk at freeze time (grep checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1087 (Kepler tile), F146, public products via STScI MAST; direct Level-4 catalogues for a frozen stride subset fetched from the public bucket and slimmed by the pipeline, Level-2 cal files only for the frozen pixel subset"
reproduce:
  command: "sh findings/code/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1087 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/01_audit.py
    label: "On-disk 1087 inventory audit (counts/schema only, before freezing)"
  - path: findings/code/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/02_build1087.py
    label: "Build the 1087 slim for the frozen stride-20 exposure subset from public Level-4 catalogues"
  - path: findings/code/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/03_measure.py
    label: "Frozen flux-slope measurement: per-detector and pooled slopes, amplitudes, controls C1-C7, detection rule"
  - path: findings/code/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): Level-2 moment sizes vs catalogue magnitudes"
  - path: findings/code/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/fig_amplitudes.png
    label: "Relative PSF size vs magnitude for 1087 F146"
  - path: findings/assets/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls"
  - path: findings/assets/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/roman-commissioning-brighter-fatter-kepler-tile-1087-measurement/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary, frozen rules"
  data_inputs: "Direct Level-4 catalogues for the frozen stride-20 subset of 1087 F146 exposures (50 exposures expected, all 18 detectors), fetched from the public bucket roman/public/1087/L4 and slimmed in-folder to AB 17.0-21.5 (raws deleted); exposure universe from the on-disk pm slim file list (read-only, counts only). Level-2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle."
summary_rows:
- label: "Sample"
  value: "118620 primary rows; 18 detector cells (1087 F146)"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Pooled ln fwhm slope vs mag"
  value: "-0.12877 +- 0.00017 per mag (per-detector median -0.12975, negative in 1.00 of detectors)"
  dim: "Exposure-demeaned within detector; b(ln semimajor) -0.12479 per mag"
- label: "Bright-minus-faint amplitude"
  value: "A = +0.394 in ln fwhm (mag 17-18 vs 20-21); A_lnsemi = +0.383"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "PASS for the single (1087,F146) group"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2; planted recovery C5 in Measured"
- label: "Pixel subset P1"
  value: "n=0 kept stars (exp r0108701001001001001_0001); lnR slope +nan per mag, Spearman nan; rule fail/not-measurable"
  dim: "First subset F146 exposure, detectors 1/9/18, Level-2 second moments vs catalogue mag/fwhm"
- label: "Shape controls"
  value: "ellipticity slope +0.00802 per mag; sharpness +0.00353; ln aper01 ratio -0.00046"
  dim: "Size trend assessed against shape and aperture-ratio columns on the same stars"
---

# Brighter-fatter test in the Kepler tile (program 1087, F146)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence directly in the Level-4
catalogue size/shape columns (fwhm, semimajor, semiminor, sharpness,
ellipticity, central-aperture fraction), per detector, in Kepler-tile
program 1087 (F146 only), with a frozen pixel-moment verification subset
in the Level-2 images. It mirrors the deep-field brighter-fatter method
(programs 1049/1062/1084) on this distinct program. It is distinct from
the Kepler-tile PSF spatial-variation measurement in this repository,
which measures how PSF size/shape vary with detector POSITION at a fixed
bright-star sample; here position variation is a confounder and is
removed by spatial-bin demeaning (control C3). No 1087 brighter-fatter
product was found on disk when the rules were frozen (2026-12-14; grep
of code/work/skydex and the Skydex index).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1087 shape-vs-flux
statistic (bundle). Program 1087 is F146-only. The exposure universe is
the 988-exposure pm slim file list; the frozen subset is every 20th
exposure in sorted order (50 expected), all 18 detectors, fetched from
the public Level-4 bucket and slimmed to AB 17.0-21.5 with the full
shape columns. The primary sample is AB 17.0-21.0, S/N>50, neighbour
beyond 1 arcsec, not extended, 20 px from a detector edge, no flag cuts
(118620 primary rows, 18 detector cells). The estimator is the
slope of each catalogue observable against magnitude after demeaning
both by (program, filter, detector, exposure), so exposure seeing,
detector reference size and the magnitude mix of each exposure cannot
drive it. The headline observable is ln fwhm; semimajor/semiminor,
sharpness, ellipticity and ln(aper01/psf_flux) are measured identically.
Controls: 200 within-cell magnitude scrambles (C1, binding null),
exposure split halves (C2), 4x4 spatial-bin demeaning (C3), bright/faint
subrange slopes (C4), planted slopes (C5, synthetic validation through
the estimator), per-exposure slope vs faint-star seeing proxy (C6), and
the aperture-ratio column (C7). The single group is called a BF-signal
only if it passes the frozen gate in the bundle (scramble,
spatial demeaning within a factor 0.5-2 with the same sign, both
exposure halves negative).

## Measured

- **1087 F146** (n=118620): pooled b(ln fwhm) = -0.12877 +- 0.00017 per mag; per-detector median -0.12975, negative in 1.00 of detectors; b(ln semimajor) = -0.12479; b(ln semiminor) = -0.13362; b(sharpness) = +0.00353; b(ellipticity) = +0.00802; b(ln aper01/psf_flux) = -0.00046; bright-minus-faint amplitude A = +0.394 in ln fwhm. Frozen BF-signal gate: PASS.

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slope only; reported beside the primary, never substituted): b(ln fwhm) = -0.11861 per mag (n=148878).

Controls (all values from controls.csv in the bundle): C1 scramble SD 0.00040, |b|/SD 323.2, 99th percentile of |scramble b| 0.00092; C3 spatial-demeaned b -0.12896; C2 halves -0.13039 / -0.12774; C4 bright (17-19) -0.13703, faint (19-21) -0.11747; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r 0.40 (n_exp 47); C7 aperture-ratio slope is the lnaper01ratio pooled slope reported in Measured..

Pixel verification subset P1 (frozen rule: first subset F146 exposure
(r0108701001001001001_0001), detectors 1/9/18, stars AB 17-20 with neighbour beyond
2 arcsec, DQ-clean central 5x5, 11x11 second-moment size R in Level-2
cal images): n=0 kept stars, slope of ln R vs mag
+nan per mag, Spearman(ln R, ln fwhm_cat) = nan;
counts: det1 catalogue 210, finite stamps 210, DQ-excluded 210, kept 0; det9 catalogue 235, finite stamps 235, DQ-excluded 235, kept 0; det18 catalogue 220, finite stamps 220, DQ-excluded 220, kept 0. Frozen pixel rule: fail or not measurable.

The pixel subset is NOT_MEASURED at the frozen rule (fewer than 10 kept stars; per-detector counts above), so the in-image statement is not made from this subset. The catalogue-level measurement stands as measured at the catalogue level.

## Inferred

Separate the three statements the data support. (1) Catalogue level: the
Level-4 size columns (fwhm, semimajor) flux dependence reported above is
the measurement; its robustness is exactly the controls reported
(scramble null, split halves, spatial demeaning, subranges, planted
recovery). Practical consequence: any size-based selection (star/galaxy
separation, sharpness or fwhm cuts, PSF-model priors) applied to these
catalogues must be magnitude-matched, because the catalogue size of a
star changes across AB 17-21 at fixed detector, exposure and position.
(2) Pixel level: see the P1 numbers above; the in-image statement is
only as strong as that subset. (3) Physical attribution: a genuine
brighter-fatter (charge-repulsion) broadening, saturation-adjacent core
clipping, and a flux-dependent catalogue fit/threshold bias can all
produce a negative ln-size slope. The subrange slopes and the
ellipticity slopes are reported for the same reason as in the
deep-field entry: they argue about shape versus size and bright-end
origin in the catalogue columns, without a pooled physical claim. No
brighter-fatter coefficient for the detectors is quoted from the
catalogue slopes alone, because that needs the pixel-level
size-vs-flux relation at fixed true profile, which the P1 subset only
samples.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null,
exposure split-half agreement, spatial-demeaning stability, and
planted-slope recovery at the frozen bands (C5). Three of the 50 subset
exposures are defocus-like in the catalogue (is_extended fraction above
0.98, versus about 0.26 in a typical exposure, with larger median fwhm;
count diagnostic in the bundle), so they contribute essentially no
primary rows and 49 of the 50 exposures appear in the primary sample;
the frozen sample was not changed for this. Limits: the slim
truncates at AB 17.0, so the bright/saturated regime where
brighter-fatter is strongest is not measured here and nothing is
extrapolated to it; the exposure subset is a deterministic stride-20
subset (50 exposures expected) of the 988-exposure tile, not the full
tile; catalogue fwhm/semimajor are Level-4 fit outputs, not raw moments
(only the P1 subset is pixel-measured); per-detector claims are
descriptive (the frozen gate is at the single-group level); no
latent-image test applies because no source is claimed; known-object
checks are not applicable; no external queries were made.
