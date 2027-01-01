---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-brighter-fatter-program-1043-measurement
name: "Brighter-fatter test in program 1043: flux-dependent catalogue PSF size per epoch and filter"
batch_count: 108
short_description: "Flux-dependent catalogue PSF size (brighter-fatter test) per epoch and filter in program 1043"
claim: "Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars (AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in program 1043, filters F062 and F158, in the three sibling epoch blocks E1/E2/E3, on a frozen stride-3 subset of exposures: 927775 primary rows in 108 epoch-filter-detector cells and 6 epoch-filter groups. The pooled exposure-demeaned slopes of ln fwhm against magnitude range from -0.135 to -0.117 per mag across the groups (negative means brighter stars have larger catalogue fwhm), and 6 of 6 groups pass the frozen brighter-fatter gate (200x magnitude scramble, spatial-bin demeaning, exposure split halves). A frozen pixel-moment subset (first subset exposure per group, detectors 1/9/18) is measured in L2 images and passes the frozen pixel rule in 0 of 6 groups (see Measured). No source is claimed. Distinct observable from the program-1043 PSF spatial-variation measurement, which measures position dependence at fixed flux; here the observable is the flux dependence within a detector-exposure, with spatial variation controlled by demeaning. Distinct program scope from the deep-field and Kepler-tile brighter-fatter measurements (1049/1062/1084 and 1087)."
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-brighter-fatter-program-1043-measurement/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude for program 1043. Median ln fwhm relative to the enclosing detector-exposure median, in 1-mag bins, per epoch and filter. Brighter at left; a brighter-fatter trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-brighter-fatter-program-1043-measurement/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per (epoch,filter) group (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right: per-detector slopes."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1043, filters F062 and F158, epochs E1 E2 E3
- Distinct from the program-1043 PSF spatial-variation measurement (position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector-exposure
- Distinct program scope from the deep-field and Kepler-tile brighter-fatter measurements (1049/1062/1084 and 1087); no prior 1043 brighter-fatter product was found on disk at freeze time (grep checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1043, F062 and F158, public products via STScI MAST; direct Level-4 catalogues for a frozen stride subset fetched from the public bucket and slimmed by the pipeline, Level-2 cal files only for the frozen pixel subset"
reproduce:
  command: "sh findings/code/roman-commissioning-brighter-fatter-program-1043-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-brighter-fatter-program-1043-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1043 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1043-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1043-measurement/01_audit.py
    label: "On-disk 1043 inventory audit (counts/schema only, before freezing)"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1043-measurement/02_build1043.py
    label: "Build the 1043 slim for the frozen stride-3 exposure subset from public Level-4 catalogues"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1043-measurement/03_measure.py
    label: "Frozen flux-slope measurement per epoch and filter: per-detector and pooled slopes, amplitudes, controls C1-C7, detection rule"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1043-measurement/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): Level-2 moment sizes vs catalogue magnitudes per group"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1043-measurement/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1043-measurement/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-brighter-fatter-program-1043-measurement/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per epoch and filter"
  - path: findings/assets/roman-commissioning-brighter-fatter-program-1043-measurement/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls"
  - path: findings/assets/roman-commissioning-brighter-fatter-program-1043-measurement/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes on the P1 subset per group"
  - path: findings/assets/roman-commissioning-brighter-fatter-program-1043-measurement/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary, frozen rules"
  data_inputs: "Direct Level-4 catalogues for the frozen stride-3 subset of 1043 F062/F158 exposures (expected about 66 exposures, all 18 detectors), fetched from the public bucket roman/public/1043/L4 and slimmed in-folder to AB 17.0-21.5 (raws deleted); exposure universe from the sibling deepvar exposure list (read-only, counts only). Level-2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle."
summary_rows:
- label: "Sample"
  value: "927775 primary rows; 108 epoch-filter-detector cells; 6 epoch-filter groups"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Pooled ln fwhm slopes vs mag"
  value: "range -0.135 to -0.117 per mag across 6 groups (negative = brighter broader)"
  dim: "Exposure-demeaned within detector; per-group values in Measured"
- label: "Frozen BF gate"
  value: "6 of 6 groups PASS"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2; planted recovery C5 in Measured"
- label: "Pixel subset P1"
  value: "frozen pixel rule PASS in 0 of 6 groups (see Measured for n per group)"
  dim: "First subset exposure per group, detectors 1/9/18, Level-2 second moments vs catalogue mag/fwhm"
- label: "Shape controls"
  value: "per-group ellipticity, sharpness and aperture-ratio slopes in Measured"
  dim: "Size trend assessed against shape and aperture-ratio columns on the same stars"
---

# Brighter-fatter test in program 1043 (F062 and F158, epochs E1-E3)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence directly in the Level-4
catalogue size/shape columns (fwhm, semimajor, semiminor, sharpness,
ellipticity, central-aperture fraction), per epoch and filter, in program
1043 (F062 and F158), with a frozen pixel-moment verification subset in
the Level-2 images. It mirrors the deep-field and Kepler-tile
brighter-fatter methods on this distinct program. It is distinct from
the program-1043 PSF spatial-variation measurement in this repository,
which measures how PSF size/shape vary with detector POSITION at a fixed
bright-star sample; here position variation is a confounder and is
removed by spatial-bin demeaning (control C3). No 1043 brighter-fatter
product was found on disk when the rules were frozen (2026-12-14; grep
of code/work/skydex and the Skydex index).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1043 shape-vs-flux
statistic (bundle). The exposure universe is the sibling 191-exposure
F062/F158 list; epoch blocks are the sibling definitions E1
2026-09-20 to 2026-10-08, E2 2026-10-14 to 2026-11-06 and E3
2026-11-11 to 2026-12-06. The frozen subset is every 3rd exposure in
sorted order within each (epoch, filter) (about 66 exposures expected),
all 18 detectors, fetched from the public Level-4 bucket and slimmed to
AB 17.0-21.5 with the full shape columns. The primary sample is AB
17.0-21.0, S/N>50, neighbour beyond 1 arcsec, not extended, 20 px from a
detector edge, no flag cuts (927775 primary rows, 108 cells,
6 groups). The estimator is the slope of each catalogue
observable against magnitude after demeaning both by (program, filter,
detector, exposure), so exposure seeing, detector reference size and
the magnitude mix of each exposure cannot drive it. The headline
observable is ln fwhm; semimajor/semiminor, sharpness, ellipticity and
ln(aper01/psf_flux) are measured identically. Controls: 200 within-cell
magnitude scrambles (C1, binding null), exposure split halves (C2),
4x4 spatial-bin demeaning (C3), bright/faint subrange slopes (C4),
planted slopes (C5, synthetic validation through the estimator),
per-exposure slope vs faint-star seeing proxy (C6), and the
aperture-ratio column (C7). A group is called a BF-signal only if it
passes the frozen gate in the bundle (scramble, spatial demeaning
within a factor 0.5-2 with the same sign, both exposure halves
negative). Filter-level pooled slopes across epochs are reported only
beside their epoch splits: F062 across all epochs (reported only beside the epoch splits above): b(ln fwhm) = -0.11834 +- 0.00011 per mag (n=337912). F158 across all epochs (reported only beside the epoch splits above): b(ln fwhm) = -0.13425 +- 0.00010 per mag (n=589863).

## Measured

- **E1 F062** (n=89149): pooled b(ln fwhm) = -0.11665 +- 0.00021 per mag; per-detector median -0.11793, negative in 1.00 of detectors; b(ln semimajor) = -0.11321; b(ln semiminor) = -0.12078; b(sharpness) = +0.00280; b(ellipticity) = +0.00693; b(ln aper01/psf_flux) = -0.00267; bright-minus-faint amplitude A = +0.338 in ln fwhm (A_lnsemi +0.328); frozen BF-signal gate PASS (scramble SD 0.00046, p99 0.00122, C3 spatial -0.11657, C2 halves -0.11530 / -0.11776); C4 bright (17-19) -0.11393, faint (19-21) -0.12019; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r -0.86 (n_exp 10); secondary sample b(ln fwhm) = -0.11405 per mag; pixel P1 n=0 kept (exp r0104301001001001001_0001), slope lnR +nan per mag, Spearman nan, frozen pixel rule fail or not measurable; counts det1 catalogue 3, finite stamps 3, DQ-excluded 3, kept 0; det9 catalogue 5, finite stamps 5, DQ-excluded 5, kept 0; det18 catalogue 2, finite stamps 2, DQ-excluded 2, kept 0.

- **E1 F158** (n=175604): pooled b(ln fwhm) = -0.13400 +- 0.00019 per mag; per-detector median -0.13316, negative in 1.00 of detectors; b(ln semimajor) = -0.13449; b(ln semiminor) = -0.13333; b(sharpness) = -0.00004; b(ellipticity) = -0.00101; b(ln aper01/psf_flux) = +0.00056; bright-minus-faint amplitude A = +0.417 in ln fwhm (A_lnsemi +0.421); frozen BF-signal gate PASS (scramble SD 0.00037, p99 0.00095, C3 spatial -0.13391, C2 halves -0.13335 / -0.13455); C4 bright (17-19) -0.14155, faint (19-21) -0.12362; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r -0.88 (n_exp 10); secondary sample b(ln fwhm) = -0.12318 per mag; pixel P1 n=0 kept (exp r0104301001001004001_0001), slope lnR +nan per mag, Spearman nan, frozen pixel rule fail or not measurable; counts det1 catalogue 59, finite stamps 59, DQ-excluded 59, kept 0; det9 catalogue 45, finite stamps 45, DQ-excluded 45, kept 0; det18 catalogue 53, finite stamps 53, DQ-excluded 53, kept 0.

- **E2 F062** (n=130010): pooled b(ln fwhm) = -0.11930 +- 0.00018 per mag; per-detector median -0.11917, negative in 1.00 of detectors; b(ln semimajor) = -0.11743; b(ln semiminor) = -0.12168; b(sharpness) = +0.00276; b(ellipticity) = +0.00378; b(ln aper01/psf_flux) = +0.00017; bright-minus-faint amplitude A = +0.348 in ln fwhm (A_lnsemi +0.343); frozen BF-signal gate PASS (scramble SD 0.00038, p99 0.00083, C3 spatial -0.11915, C2 halves -0.11922 / -0.11940); C4 bright (17-19) -0.11735, faint (19-21) -0.12186; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r -0.78 (n_exp 13); secondary sample b(ln fwhm) = -0.11653 per mag; pixel P1 n=0 kept (exp r0104303006001001001_0001), slope lnR +nan per mag, Spearman nan, frozen pixel rule fail or not measurable; counts det1 catalogue 254, finite stamps 254, DQ-excluded 254, kept 0; det9 catalogue 230, finite stamps 229, DQ-excluded 229, kept 0; det18 catalogue 225, finite stamps 224, DQ-excluded 224, kept 0.

- **E2 F158** (n=218145): pooled b(ln fwhm) = -0.13410 +- 0.00017 per mag; per-detector median -0.13315, negative in 1.00 of detectors; b(ln semimajor) = -0.13555; b(ln semiminor) = -0.13229; b(sharpness) = +0.00383; b(ellipticity) = -0.00293; b(ln aper01/psf_flux) = +0.00433; bright-minus-faint amplitude A = +0.421 in ln fwhm (A_lnsemi +0.427); frozen BF-signal gate PASS (scramble SD 0.00036, p99 0.00094, C3 spatial -0.13401, C2 halves -0.13439 / -0.13376); C4 bright (17-19) -0.14182, faint (19-21) -0.12350; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r 0.86 (n_exp 11); secondary sample b(ln fwhm) = -0.12311 per mag; pixel P1 n=2 kept (exp r0104303006001004001_0001), slope lnR +nan per mag, Spearman nan, frozen pixel rule fail or not measurable; counts det1 catalogue 514, finite stamps 514, DQ-excluded 514, kept 0; det9 catalogue 491, finite stamps 489, DQ-excluded 489, kept 0; det18 catalogue 461, finite stamps 461, DQ-excluded 459, kept 2.

- **E3 F062** (n=118753): pooled b(ln fwhm) = -0.11853 +- 0.00018 per mag; per-detector median -0.12010, negative in 1.00 of detectors; b(ln semimajor) = -0.11686; b(ln semiminor) = -0.12069; b(sharpness) = +0.00246; b(ellipticity) = +0.00339; b(ln aper01/psf_flux) = +0.00199; bright-minus-faint amplitude A = +0.343 in ln fwhm (A_lnsemi +0.338); frozen BF-signal gate PASS (scramble SD 0.00040, p99 0.00099, C3 spatial -0.11846, C2 halves -0.11830 / -0.11876); C4 bright (17-19) -0.11569, faint (19-21) -0.12228; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r -0.03 (n_exp 12); secondary sample b(ln fwhm) = -0.11613 per mag; pixel P1 n=0 kept (exp r0104305001001001001_0001), slope lnR +nan per mag, Spearman nan, frozen pixel rule fail or not measurable; counts det1 catalogue 298, finite stamps 298, DQ-excluded 298, kept 0; det9 catalogue 306, finite stamps 304, DQ-excluded 304, kept 0; det18 catalogue 245, finite stamps 244, DQ-excluded 244, kept 0.

- **E3 F158** (n=196114): pooled b(ln fwhm) = -0.13463 +- 0.00018 per mag; per-detector median -0.13363, negative in 1.00 of detectors; b(ln semimajor) = -0.13610; b(ln semiminor) = -0.13292; b(sharpness) = +0.00431; b(ellipticity) = -0.00295; b(ln aper01/psf_flux) = +0.00419; bright-minus-faint amplitude A = +0.423 in ln fwhm (A_lnsemi +0.430); frozen BF-signal gate PASS (scramble SD 0.00034, p99 0.00088, C3 spatial -0.13451, C2 halves -0.13457 / -0.13469); C4 bright (17-19) -0.14268, faint (19-21) -0.12364; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r -0.02 (n_exp 10); secondary sample b(ln fwhm) = -0.12336 per mag; pixel P1 n=33 kept (exp r0104305001001005001_0001), slope lnR +0.00201 per mag, Spearman 0.200, frozen pixel rule fail or not measurable; counts det1 catalogue 521, finite stamps 521, DQ-excluded 512, kept 9; det9 catalogue 500, finite stamps 498, DQ-excluded 489, kept 9; det18 catalogue 444, finite stamps 441, DQ-excluded 426, kept 15.

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slopes only;
reported beside the primary per group above, never substituted).

The pixel moments do NOT agree with the catalogue slopes at the frozen pixel rule in any group (fail or not measurable, per-group counts above), so the catalogue-level flux dependence is a property of the Level-4 catalogue fit/size columns on this subset, not a demonstrated in-image broadening of the same size. The catalogue measurement stands as measured; a physical brighter-fatter interpretation is not claimed from it.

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
planted-slope recovery at the frozen bands (C5). Limits: the slim
truncates at AB 17.0, so the bright/saturated regime where
brighter-fatter is strongest is not measured here and nothing is
extrapolated to it; the exposure subset is a deterministic stride-3
subset of the sibling 191-exposure F062/F158 universe, not the full
program; the other 1043 filters (F087, F106, F129, F146, F184, F213;
88 exposures each in the bucket index) are not measured here;
catalogue fwhm/semimajor are Level-4 fit outputs, not raw moments
(only the P1 subset is pixel-measured); per-detector claims are
descriptive (the frozen gate is at the epoch-filter group level); no
latent-image test applies because no source is claimed; known-object
checks are not applicable; no external queries were made.
