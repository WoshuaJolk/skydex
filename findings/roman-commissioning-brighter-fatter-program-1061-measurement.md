---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-brighter-fatter-program-1061-measurement
name: "Brighter-fatter test in program 1061 - flux-dependent catalogue PSF size per filter and detector"
batch_count: 90
short_description: "Flux-dependent catalogue PSF size (brighter-fatter test) per filter and detector in program 1061"
claim: "Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars (AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in program 1061, imaging filters F062, F106, F146, F158 and F213, on a frozen deterministic stride subset of 48 expected exposures from the single 2026-10-26/27 visit; 50845 primary rows in 90 filter-detector cells. Per filter the pooled exposure-demeaned slope of ln fwhm against magnitude is negative under the frozen brighter-fatter gate (200x magnitude scramble, spatial-bin demeaning, exposure split halves) in 5 of 5 filter groups; pooled b(ln fwhm) ranges from -0.20096 to -0.11119 per mag across the five filters (negative means brighter stars have larger catalogue fwhm). A frozen pixel-moment subset (first subset F158 exposure, detectors 1/9/18) is measured in Level-2 images and its frozen rule outcome is stated in Measured. No source is claimed. Distinct observable from the program-1061 PSF spatial-variation measurement, which measures position dependence at fixed flux; here the observable is the flux dependence within a detector-exposure, with spatial variation controlled by demeaning. Distinct program scope from the deep-field (1049/1062/1084) and Kepler-tile (1087) brighter-fatter measurements; no prior 1061 brighter-fatter product was found on disk at freeze time."
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-brighter-fatter-program-1061-measurement/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude for program 1061 per filter. Median ln fwhm (solid) and ln semimajor (dashed) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter catalogue trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-brighter-fatter-program-1061-measurement/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per filter for program 1061 (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (cross), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right - per-detector slopes by filter with median bars."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1061, imaging filters F062, F106, F146, F158, F213
- Distinct from the program-1061 PSF spatial-variation measurement (position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector-exposure
- Distinct program scope from the deep-field and Kepler-tile brighter-fatter measurements; no prior 1061 brighter-fatter product was found on disk at freeze time (grep checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1061, public products via STScI MAST; direct Level-4 catalogues for a frozen stride subset fetched from the public bucket and slimmed by the pipeline, Level-2 cal files only for the frozen pixel subset"
reproduce:
  command: "sh findings/code/roman-commissioning-brighter-fatter-program-1061-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-brighter-fatter-program-1061-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1061 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1061-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1061-measurement/01_audit.py
    label: "On-disk 1061 inventory audit (counts/schema only, before freezing)"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1061-measurement/02_build1061.py
    label: "Build the 1061 slim for the frozen stride exposure subset from public Level-4 catalogues"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1061-measurement/03_measure.py
    label: "Frozen flux-slope measurement per filter and detector, amplitudes, controls C1-C7, detection rule"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1061-measurement/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule) Level-2 moment sizes vs catalogue magnitudes"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1061-measurement/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/roman-commissioning-brighter-fatter-program-1061-measurement/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-brighter-fatter-program-1061-measurement/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per filter for program 1061"
  - path: findings/assets/roman-commissioning-brighter-fatter-program-1061-measurement/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls"
  - path: findings/assets/roman-commissioning-brighter-fatter-program-1061-measurement/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/roman-commissioning-brighter-fatter-program-1061-measurement/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary, frozen rules"
  data_inputs: "Direct Level-4 catalogues for the frozen stride subset of 1061 imaging exposures (48 expected, all 18 detectors), fetched from the public bucket roman/public/1061/L4 and slimmed in-folder to AB 17.0-21.5 (raws deleted); exposure universe from data/index/exposures_1061.csv (read-only, counts only), with the on-disk 1061psfspatial slim as audit cross-check only. Level-2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle."
summary_rows:
- label: "Sample"
  value: "50845 primary rows; 90 filter-detector cells (1061, five imaging filters)"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Pooled ln fwhm slope vs mag (F158 headline)"
  value: "-0.17361 +- 0.00082 per mag (per-detector median -0.17413, negative in 1.00 of detectors)"
  dim: "Exposure-demeaned within detector; all five filters in Measured"
- label: "Bright-minus-faint amplitude (F158)"
  value: "A = +0.539 in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "5 of 5 filter groups pass"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2; planted recovery C5 in Measured"
- label: "Pixel subset P1"
  value: "n=4 kept stars (exp r0106101001001006001_0001); lnR slope +nan per mag, Spearman nan; rule fail/not-measurable"
  dim: "First subset F158 exposure, detectors 1/9/18, Level-2 second moments vs catalogue mag/fwhm"
- label: "Shape controls (F158)"
  value: "ellipticity slope -0.00554 per mag; sharpness +0.58282; ln aper01 ratio +0.00106"
  dim: "Size trend assessed against shape and aperture-ratio columns on the same stars"
---

# Brighter-fatter test in program 1061 (flux-dependent catalogue PSF size)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size. Charge in a
bright pixel repels later charge, so bright stars can look broader than
faint ones in a detector. This entry measures the flux dependence directly
in the Level-4 catalogue size and shape columns (fwhm, semimajor,
semiminor, sharpness, ellipticity, central-aperture fraction), per filter
and per detector, in program 1061, with a frozen pixel-moment verification
subset in the Level-2 images. It mirrors the deep-field and Kepler-tile
brighter-fatter methods on this distinct program and visit. It is distinct
from the program-1061 PSF spatial-variation measurement in this
repository, which measures how PSF size and shape vary with detector
POSITION at a fixed bright-star sample; here position variation is a
confounder and is removed by spatial-bin demeaning (control C3). No 1061
brighter-fatter product was found on disk when the rules were frozen
(2026-12-14; grep of the other muse folders and the Skydex index).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1061 shape-vs-flux
statistic (bundle). Program 1061 has 108 imaging exposures in a single
visit on 2026-10-26/27 (F062 36; F106, F146, F158, F213 18 each; GRISM
excluded). The frozen subset is a deterministic stride of the sorted
quality-OK exposure list per filter (F062 every 3rd, each other filter
every 2nd; 48 exposures expected), all 18 detectors, fetched from the
public Level-4 bucket and slimmed to AB 17.0-21.5 with the full shape
columns. The primary sample is AB 17.0-21.0, S/N>50, neighbour beyond
1 arcsec, not extended, 20 px from a detector edge, no flag cuts
(50845 primary rows, 90 filter-detector cells). The estimator is
the slope of each catalogue observable against magnitude after demeaning
both by (program, filter, detector, exposure), so exposure seeing,
detector reference size and the magnitude mix of each exposure cannot
drive it. The headline observable is ln fwhm; semimajor and semiminor,
sharpness, ellipticity and ln(aper01/psf_flux) are measured identically.
Controls are 200 within-cell magnitude scrambles (C1, binding null),
exposure split halves (C2), 4x4 spatial-bin demeaning (C3), bright and
faint subrange slopes (C4), planted slopes (C5, synthetic validation
through the estimator), per-exposure slope vs faint-star seeing proxy
(C6), and the aperture-ratio column (C7). A filter group is called a
BF-signal only if it passes the frozen gate in the bundle (scramble,
spatial demeaning within a factor 0.5-2 with the same sign, both exposure
halves negative).

## Measured

- **1061 F062** (n=8589): pooled b(ln fwhm) = -0.11119 +- 0.00081 per mag; per-detector median -0.10773, negative in 1.00 of detectors; b(ln semimajor) = -0.10839; b(ln semiminor) = -0.11515; b(sharpness) = +0.00390 (per-detector median +0.00276); b(ellipticity) = +0.00572; b(ln aper01/psf_flux) = +0.00254; bright-minus-faint amplitude A = +0.342 in ln fwhm. Frozen BF-signal gate for this filter: PASS. Secondary sample b(ln fwhm) = -0.11602 (n=10799) per mag.
- **1061 F106** (n=10403): pooled b(ln fwhm) = -0.16816 +- 0.00067 per mag; per-detector median -0.16916, negative in 1.00 of detectors; b(ln semimajor) = -0.16758; b(ln semiminor) = -0.16927; b(sharpness) = +0.00229 (per-detector median +0.00124); b(ellipticity) = +0.00122; b(ln aper01/psf_flux) = +0.00419; bright-minus-faint amplitude A = +0.492 in ln fwhm. Frozen BF-signal gate for this filter: PASS. Secondary sample b(ln fwhm) = -0.16432 (n=12474) per mag.
- **1061 F146** (n=10516): pooled b(ln fwhm) = -0.20096 +- 0.00086 per mag; per-detector median -0.20112, negative in 1.00 of detectors; b(ln semimajor) = -0.19983; b(ln semiminor) = -0.20343; b(sharpness) = -0.00061 (per-detector median -0.00161); b(ellipticity) = +0.00242; b(ln aper01/psf_flux) = +0.00278; bright-minus-faint amplitude A = +0.660 in ln fwhm. Frozen BF-signal gate for this filter: PASS. Secondary sample b(ln fwhm) = -0.19223 (n=12583) per mag.
- **1061 F158** (n=10897): pooled b(ln fwhm) = -0.17361 +- 0.00082 per mag; per-detector median -0.17413, negative in 1.00 of detectors; b(ln semimajor) = -0.17639; b(ln semiminor) = -0.17080; b(sharpness) = +0.58282 (per-detector median +0.00116); b(ellipticity) = -0.00554; b(ln aper01/psf_flux) = +0.00106; bright-minus-faint amplitude A = +0.539 in ln fwhm. Frozen BF-signal gate for this filter: PASS. Secondary sample b(ln fwhm) = -0.16324 (n=13024) per mag.
- **1061 F213** (n=10440): pooled b(ln fwhm) = -0.13579 +- 0.00095 per mag; per-detector median -0.13478, negative in 1.00 of detectors; b(ln semimajor) = -0.13978; b(ln semiminor) = -0.13130; b(sharpness) = -0.03692 (per-detector median +0.00300); b(ellipticity) = -0.00799; b(ln aper01/psf_flux) = +0.00372; bright-minus-faint amplitude A = +0.402 in ln fwhm. Frozen BF-signal gate for this filter: PASS. Secondary sample b(ln fwhm) = -0.11521 (n=12917) per mag.

Controls per filter (all values from controls.csv in the bundle):
F062 - C1 scramble SD 0.00145, |b|/SD 76.5, 99th percentile of |scramble b| 0.00388; C3 spatial-demeaned b -0.11215; C2 halves -0.11315 / -0.10922; C4 bright (17-19) -0.11011, faint (19-21) -0.11265; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r 0.13 (n_exp 12).
F106 - C1 scramble SD 0.00180, |b|/SD 93.4, 99th percentile of |scramble b| 0.00426; C3 spatial-demeaned b -0.16897; C2 halves -0.16674 / -0.16997; C4 bright (17-19) -0.17123, faint (19-21) -0.16414; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r -0.32 (n_exp 9).
F146 - C1 scramble SD 0.00204, |b|/SD 98.7, 99th percentile of |scramble b| 0.00502; C3 spatial-demeaned b -0.20192; C2 halves -0.19991 / -0.20227; C4 bright (17-19) -0.21381, faint (19-21) -0.18431; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r -0.49 (n_exp 9).
F158 - C1 scramble SD 0.00175, |b|/SD 99.4, 99th percentile of |scramble b| 0.00407; C3 spatial-demeaned b -0.17465; C2 halves -0.17374 / -0.17345; C4 bright (17-19) -0.18553, faint (19-21) -0.15828; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r 0.45 (n_exp 9).
F213 - C1 scramble SD 0.00155, |b|/SD 87.7, 99th percentile of |scramble b| 0.00404; C3 spatial-demeaned b -0.13486; C2 halves -0.13302 / -0.13928; C4 bright (17-19) -0.15049, faint (19-21) -0.11666; C5 planted recovery lnfwhm -0.02000 (planted -0.020, band -0.020 +- 0.004), ellipticity +0.01000 (planted +0.010, band 0.010 +- 0.004); C6 seeing Pearson r -0.19 (n_exp 9).

Pixel verification subset P1 (frozen rule, first subset F158 exposure
(r0106101001001006001_0001), detectors 1/9/18, stars AB 17-20 with neighbour beyond
2 arcsec, DQ-clean central 5x5, 11x11 second-moment size R in Level-2
cal images) gives n=4 kept stars, slope of ln R vs mag
+nan per mag, Spearman(ln R, ln fwhm_cat) = nan;
counts are det1 catalogue 36, finite stamps 36, DQ-excluded 34, kept 2; det9 catalogue 32, finite stamps 32, DQ-excluded 32, kept 0; det18 catalogue 44, finite stamps 44, DQ-excluded 42, kept 2. Frozen pixel rule outcome is fail or not measurable (stated honestly, not upgraded).

The pixel subset is NOT_MEASURED at the frozen rule (fewer than 10 kept stars; per-detector counts above), so the frozen pixel rule is stated honestly as not measured rather than passed or failed on a slope. The catalogue-level measurement stands as measured at the catalogue level only, with no physical brighter-fatter attribution from pixels.

## Inferred

Separate the three statements the data support. (1) Catalogue level, the
catalogue trend. The Level-4 size columns (fwhm, semimajor) flux
dependence reported above is the measurement; its robustness is exactly
the controls reported (scramble null, split halves, spatial demeaning,
subranges, planted recovery). Practical consequence is that any
size-based selection (star/galaxy separation, sharpness or fwhm cuts,
PSF-model priors) applied to these catalogues must be magnitude-matched,
because the catalogue size of a star changes across AB 17-21 at fixed
detector, exposure and position. (2) Pixel level. See the P1 numbers
above; the in-image statement is only as strong as that subset, and if the
subset is not measurable the pixel rule says so plainly. (3) Physical
attribution. A genuine brighter-fatter (charge-repulsion) broadening,
saturation-adjacent core clipping, and a flux-dependent catalogue fit or
threshold bias can all produce a negative ln-size slope in catalogue
columns. The subrange slopes and the ellipticity slopes are reported for
that reason; they argue about shape versus size and bright-end origin in
the catalogue columns, without a pooled physical claim. No
brighter-fatter coefficient for the detectors is quoted from the
catalogue slopes alone, because that needs the pixel-level size-vs-flux
relation at fixed true profile, which the P1 subset only samples. The
catalogue trend and the physical brighter-fatter attribution are
therefore distinguished throughout this entry and are not conflated.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null,
exposure split-half agreement, spatial-demeaning stability, and
planted-slope recovery at the frozen bands (C5). One shape-control caveat
is stated plainly. The pooled b(sharpness) values for F158 and F213 are
driven by single-detector outliers in the per-detector table (F158 det12
and F213 det13, with very large sharpness slope uncertainties, while their
b(ln fwhm) values are normal); the per-detector median b(sharpness) is
near zero in every filter, and the sharpness control is read from those
medians. The pooled values are left unchanged in the tables and the
headline ln fwhm gate does not use sharpness. Limits follow. The slim
truncates at AB 17.0, so the bright and saturated regime where
brighter-fatter is strongest is not measured here and nothing is
extrapolated to it. The exposure subset is a deterministic stride subset
(48 expected) of the 108 imaging exposures of a single visit, not the
full program and not multi-visit, so no between-visit stability is
claimed. Catalogue fwhm and semimajor are Level-4 fit outputs, not raw
moments (only the P1 subset is pixel-measured, and its frozen rule may be
not-measurable). Per-detector claims are descriptive (the frozen gate is
at the filter level). No latent-image test applies because no source is
claimed. Known-object checks are not applicable. No external queries were
made.
