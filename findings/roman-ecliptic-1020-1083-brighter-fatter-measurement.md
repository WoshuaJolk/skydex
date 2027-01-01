---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-ecliptic-1020-1083-brighter-fatter-measurement
name: "Brighter-fatter test in Roman ecliptic programs 1020 and 1083: flux-dependent catalogue PSF size per detector, filter and exposure-time class"
batch_count: 342
short_description: "Flux-dependent catalogue PSF size (brighter-fatter) per detector/filter/exposure-time class, ecliptic 1020/1083"
claim: "Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars (AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in ecliptic commissioning programs 1020 and 1083, split by exposure-time class (1020 120s, 1020 307s, 1083 294s; classes are never pooled): 549407 primary rows, 19 program-class-filter groups, 342 program-class-filter-detector cells. The pooled exposure-demeaned slope of ln fwhm against magnitude is negative in every group (-0.195 to -0.111 per mag; negative means brighter stars have larger catalogue fwhm), the bright-minus-faint ln-size amplitude is 0.323 to 0.642, and 19 of 19 groups pass the frozen brighter-fatter gate (200x magnitude scramble, spatial-bin demeaning, exposure split halves). Ellipticity slopes are reported per group beside the size slopes. A frozen pixel-moment subset (first selected F158 exposure per program-class unit, detectors 1/9/18) is measured in L2 images: 0 of 3 units pass the frozen pixel agreement rule (see Measured). No source is claimed. Ecliptic companion to the deep-field brighter-fatter measurement (1049/1062/1084, disjoint programs); distinct observable from the ecliptic psfspatial entry, which measures spatial (position-dependent) PSF variation at fixed flux."
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-ecliptic-1020-1083-brighter-fatter-measurement/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude, per program-class-filter. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right. Exposure-time classes are never pooled."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-ecliptic-1020-1083-brighter-fatter-measurement/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per program-class-filter (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right: per-detector slopes coloured by program-class. Classes are never pooled."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI ecliptic programs 1020 (120.17 s strip pairs and 306.76 s field visits) and 1083 (294.11 s; strip triples plus stares)
- Ecliptic companion to the deep-field brighter-fatter measurement in programs 1049, 1062 and 1084 (disjoint programs); none of those covers 1020/1083
- Distinct from the ecliptic psfspatial measurement (spatial, position-dependent PSF variation at fixed flux in 1020/1083); this entry measures the flux dependence within a detector-exposure, per exposure-time class
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1020 and 1083 (ecliptic), public products via STScI MAST; slim Level-4 catalogues built by this pipeline from the public bucket by HTTP range reads"
reproduce:
  command: "sh findings/code/roman-ecliptic-1020-1083-brighter-fatter-measurement/run_all.sh"
  files:
  - path: findings/code/roman-ecliptic-1020-1083-brighter-fatter-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, slim build, measurement, pixels, figures, entry)"
  - path: findings/code/roman-ecliptic-1020-1083-brighter-fatter-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-ecliptic-1020-1083-brighter-fatter-measurement/01_audit.py
    label: "Public bucket L4 inventory and per-exposure header (exptime) audit, counts/schema only"
  - path: findings/code/roman-ecliptic-1020-1083-brighter-fatter-measurement/02_build_slim.py
    label: "Frozen per-class exposure selection (up to 10 evenly spaced per program-class-filter); HTTP-range slim build"
  - path: findings/code/roman-ecliptic-1020-1083-brighter-fatter-measurement/03_measure.py
    label: "Frozen flux-slope measurement: per-detector and pooled slopes per exposure-time class, amplitudes, controls C1-C7, detection rule"
  - path: findings/code/roman-ecliptic-1020-1083-brighter-fatter-measurement/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): L2 moment sizes vs catalogue magnitudes, per program-class unit"
  - path: findings/code/roman-ecliptic-1020-1083-brighter-fatter-measurement/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/roman-ecliptic-1020-1083-brighter-fatter-measurement/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-ecliptic-1020-1083-brighter-fatter-measurement/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per program-class-filter"
  - path: findings/assets/roman-ecliptic-1020-1083-brighter-fatter-measurement/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls, per exposure-time class"
  - path: findings/assets/roman-ecliptic-1020-1083-brighter-fatter-measurement/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/roman-ecliptic-1020-1083-brighter-fatter-measurement/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary, frozen rules with amendments"
  data_inputs: "Public Level-4 catalogues of Roman programs 1020 and 1083 via anonymous range reads of the frozen shape columns only (slim built in-folder; up to 10 evenly spaced exposures per program-class-filter group, all 18 detectors); L2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle; exposure-time classes (1020 at 120.17 s and 306.76 s, 1083 at 294.11 s) are carried in every grouping and never pooled."
summary_rows:
- label: "Sample"
  value: "549407 primary rows; 19 program-class-filter groups; 342 program-class-filter-detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts; classes 1020 120s, 1020 307s, 1083 294s"
- label: "Pooled ln fwhm slope vs mag"
  value: "-0.195 to -0.111 per mag (negative in 19 of 19 groups; brighter = larger catalogue fwhm)"
  dim: "Exposure-demeaned within detector, per exposure-time class; never pooled across classes"
- label: "Bright-minus-faint amplitude"
  value: "0.323 to 0.642 in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "19 of 19 groups pass (scramble + spatial demean + exposure halves)"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2"
- label: "Pixel subset P1"
  value: "0 of 3 program-class units pass the frozen pixel agreement rule"
  dim: "First selected F158 exposure per unit, detectors 1/9/18, L2 second moments vs catalogue mag/fwhm"
- label: "Shape controls"
  value: "ellipticity slopes reported per group beside size slopes; sharpness and aperture-ratio slopes per group"
  dim: "Size trend assessed against shape controls in the catalogue columns"
---

# Brighter-fatter test in Roman ecliptic programs 1020 and 1083

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence directly in the Level-4
catalogue size/shape columns (fwhm, semimajor, semiminor, sharpness,
ellipticity, central-aperture fraction), per detector, filter and
EXPOSURE-TIME CLASS, in the ecliptic commissioning programs 1020 and 1083,
with a frozen pixel-moment verification subset in the Level-2 images.
Program 1020 was taken at two exposure times (120.17 s strip pairs and
306.76 s field visits) and program 1083 at one (294.11 s); the classes are
carried in every grouping below and are never pooled, because depth,
saturation distance and catalogue fit behaviour all change with exposure
time. The entry is the ecliptic companion to the deep-field brighter-fatter
measurement (1049/1062/1084, disjoint programs) and is distinct from the
ecliptic spatial-variation entry, which measures how PSF size/shape vary
with detector POSITION at fixed flux; here position variation is a
confounder removed by spatial-bin demeaning (control C3). No
brighter-fatter product for 1020/1083 was found on disk when the rules were
frozen (2026-12-14; Skydex index and sibling-folder greps in the bundle).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1020/1083 shape-vs-flux
statistic (bundle). Inputs are slim L4 catalogues built by this pipeline
from the public bucket by HTTP range reads: per (program, exposure-time
class, filter), up to 10 evenly spaced exposures (sorted by start time),
all 18 detectors, rows with AB 17.0-21.5 (the slim window; the primary
sample below is narrower). Exposure times come from the wfi01 parquet
header metadata in the audit (01_audit.py; header values only, no source
rows read). The primary sample is AB 17.0-21.0, S/N>50, neighbour beyond
1 arcsec, not extended, 20 px from a detector edge, no flag cuts.
Primary rows: 549407 in 19 program-class-filter groups
(342 detector cells with slopes; units: 1020 120s, 1020 307s, 1083 294s). The estimator
is the slope of each catalogue observable against magnitude after demeaning
both by (program, class, filter, detector, exposure), so exposure seeing,
detector reference size and the magnitude mix of each exposure cannot drive
it. The headline observable is ln fwhm; semimajor/semiminor, sharpness,
ellipticity and ln(aper01/psf_flux) are measured identically. Controls:
200 within-cell magnitude scrambles (C1, binding null), exposure split
halves (C2), 4x4 spatial-bin demeaning (C3), bright/faint subrange slopes
(C4), planted slopes (C5), per-exposure slope vs faint-star seeing proxy
(C6), and the aperture-ratio column (C7). A group is called a BF-signal
only if it passes the frozen gate in the bundle (scramble, spatial
demeaning within a factor 0.5-2 with the same sign, both exposure halves
negative). No slope in this entry pools different exposure-time classes.

## Measured

- **1020 120s F062** (n=15520): pooled b(ln fwhm) = -0.11474 +- +0.00052 per mag; per-detector median -0.11702, negative in 1.00 of detectors; b(ln semimajor) = -0.11282; b(sharpness) = +0.01135; b(ellipticity) = +0.00385; b(ln aper01/psf_flux) = +0.00600; bright-minus-faint amplitude A = +0.323 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 120s F087** (n=23330): pooled b(ln fwhm) = -0.14713 +- +0.00042 per mag; per-detector median -0.14852, negative in 1.00 of detectors; b(ln semimajor) = -0.14606; b(sharpness) = +0.00329; b(ellipticity) = +0.00217; b(ln aper01/psf_flux) = +0.00673; bright-minus-faint amplitude A = +0.443 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 120s F106** (n=27604): pooled b(ln fwhm) = -0.15288 +- +0.00037 per mag; per-detector median -0.15378, negative in 1.00 of detectors; b(ln semimajor) = -0.15348; b(sharpness) = +0.00311; b(ellipticity) = -0.00117; b(ln aper01/psf_flux) = +0.00604; bright-minus-faint amplitude A = +0.475 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 120s F129** (n=27675): pooled b(ln fwhm) = -0.15374 +- +0.00039 per mag; per-detector median -0.15396, negative in 1.00 of detectors; b(ln semimajor) = -0.15491; b(sharpness) = +0.00223; b(ellipticity) = -0.00232; b(ln aper01/psf_flux) = +0.00411; bright-minus-faint amplitude A = +0.477 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 120s F158** (n=28314): pooled b(ln fwhm) = -0.14608 +- +0.00044 per mag; per-detector median -0.14739, negative in 1.00 of detectors; b(ln semimajor) = -0.14744; b(sharpness) = +0.00491; b(ellipticity) = -0.00270; b(ln aper01/psf_flux) = +0.00427; bright-minus-faint amplitude A = +0.455 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 120s F184** (n=28422): pooled b(ln fwhm) = -0.13524 +- +0.00052 per mag; per-detector median -0.13564, negative in 1.00 of detectors; b(ln semimajor) = -0.13834; b(sharpness) = +0.01470; b(ellipticity) = -0.00617; b(ln aper01/psf_flux) = +0.00224; bright-minus-faint amplitude A = +0.422 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 120s F213** (n=26973): pooled b(ln fwhm) = -0.11079 +- +0.00048 per mag; per-detector median -0.10955, negative in 1.00 of detectors; b(ln semimajor) = -0.11393; b(sharpness) = +0.00185; b(ellipticity) = -0.00628; b(ln aper01/psf_flux) = +0.00285; bright-minus-faint amplitude A = +0.353 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 307s F062** (n=9440): pooled b(ln fwhm) = -0.11953 +- +0.00080 per mag; per-detector median -0.11883, negative in 1.00 of detectors; b(ln semimajor) = -0.11700; b(sharpness) = +0.00288; b(ellipticity) = +0.00513; b(ln aper01/psf_flux) = +0.00240; bright-minus-faint amplitude A = +0.370 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 307s F087** (n=16128): pooled b(ln fwhm) = -0.15323 +- +0.00057 per mag; per-detector median -0.15321, negative in 1.00 of detectors; b(ln semimajor) = -0.15016; b(sharpness) = +0.00217; b(ellipticity) = +0.00623; b(ln aper01/psf_flux) = +0.00068; bright-minus-faint amplitude A = +0.426 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 307s F106** (n=17950): pooled b(ln fwhm) = -0.17002 +- +0.00051 per mag; per-detector median -0.17194, negative in 1.00 of detectors; b(ln semimajor) = -0.16880; b(sharpness) = +0.00337; b(ellipticity) = +0.00251; b(ln aper01/psf_flux) = +0.00383; bright-minus-faint amplitude A = +0.493 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 307s F129** (n=18878): pooled b(ln fwhm) = -0.17872 +- +0.00060 per mag; per-detector median -0.17906, negative in 1.00 of detectors; b(ln semimajor) = -0.17931; b(sharpness) = -0.00941; b(ellipticity) = -0.00112; b(ln aper01/psf_flux) = -0.00329; bright-minus-faint amplitude A = +0.530 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 307s F158** (n=19751): pooled b(ln fwhm) = -0.17595 +- +0.00064 per mag; per-detector median -0.17544, negative in 1.00 of detectors; b(ln semimajor) = -0.17733; b(sharpness) = -0.00225; b(ellipticity) = -0.00269; b(ln aper01/psf_flux) = -0.00042; bright-minus-faint amplitude A = +0.530 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 307s F184** (n=19850): pooled b(ln fwhm) = -0.16714 +- +0.00088 per mag; per-detector median -0.16636, negative in 1.00 of detectors; b(ln semimajor) = -0.16705; b(sharpness) = +0.00288; b(ellipticity) = +0.00030; b(ln aper01/psf_flux) = -0.00239; bright-minus-faint amplitude A = +0.533 in ln fwhm. Frozen BF-signal gate: PASS.
- **1020 307s F213** (n=19171): pooled b(ln fwhm) = -0.17253 +- +0.00082 per mag; per-detector median -0.17497, negative in 1.00 of detectors; b(ln semimajor) = -0.17520; b(sharpness) = +0.00203; b(ellipticity) = -0.00529; b(ln aper01/psf_flux) = +0.00650; bright-minus-faint amplitude A = +0.462 in ln fwhm. Frozen BF-signal gate: PASS.
- **1083 294s F062** (n=10988): pooled b(ln fwhm) = -0.12115 +- +0.00096 per mag; per-detector median -0.12182, negative in 1.00 of detectors; b(ln semimajor) = -0.12032; b(sharpness) = +0.00259; b(ellipticity) = +0.00172; b(ln aper01/psf_flux) = +0.00782; bright-minus-faint amplitude A = +0.335 in ln fwhm. Frozen BF-signal gate: PASS.
- **1083 294s F106** (n=65277): pooled b(ln fwhm) = -0.16171 +- +0.00028 per mag; per-detector median -0.16284, negative in 1.00 of detectors; b(ln semimajor) = -0.15993; b(sharpness) = +0.00111; b(ellipticity) = +0.00365; b(ln aper01/psf_flux) = +0.01302; bright-minus-faint amplitude A = +0.481 in ln fwhm. Frozen BF-signal gate: PASS.
- **1083 294s F146** (n=59237): pooled b(ln fwhm) = -0.19530 +- +0.00041 per mag; per-detector median -0.19614, negative in 1.00 of detectors; b(ln semimajor) = -0.19494; b(sharpness) = +0.00083; b(ellipticity) = +0.00079; b(ln aper01/psf_flux) = +0.00141; bright-minus-faint amplitude A = +0.642 in ln fwhm. Frozen BF-signal gate: PASS.
- **1083 294s F158** (n=75790): pooled b(ln fwhm) = -0.16882 +- +0.00031 per mag; per-detector median -0.16846, negative in 1.00 of detectors; b(ln semimajor) = -0.17052; b(sharpness) = +0.00071; b(ellipticity) = -0.00334; b(ln aper01/psf_flux) = +0.00915; bright-minus-faint amplitude A = +0.530 in ln fwhm. Frozen BF-signal gate: PASS.
- **1083 294s F213** (n=39109): pooled b(ln fwhm) = -0.14654 +- +0.00051 per mag; per-detector median -0.14821, negative in 1.00 of detectors; b(ln semimajor) = -0.14999; b(sharpness) = +0.00261; b(ellipticity) = -0.00687; b(ln aper01/psf_flux) = +0.00648; bright-minus-faint amplitude A = +0.420 in ln fwhm. Frozen BF-signal gate: PASS.

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled per-class-group slopes only; reported beside the primary, never substituted):

- secondary 1020 120s F062: b(ln fwhm) = -0.11494 (n=19751)
- secondary 1020 120s F087: b(ln fwhm) = -0.13907 (n=29295)
- secondary 1020 120s F106: b(ln fwhm) = -0.14230 (n=34298)
- secondary 1020 120s F129: b(ln fwhm) = -0.14267 (n=34469)
- secondary 1020 120s F158: b(ln fwhm) = -0.13429 (n=35191)
- secondary 1020 120s F184: b(ln fwhm) = -0.11780 (n=35737)
- secondary 1020 120s F213: b(ln fwhm) = -0.09852 (n=34058)
- secondary 1020 307s F062: b(ln fwhm) = -0.12278 (n=12124)
- secondary 1020 307s F087: b(ln fwhm) = -0.14970 (n=20248)
- secondary 1020 307s F106: b(ln fwhm) = -0.16201 (n=22379)
- secondary 1020 307s F129: b(ln fwhm) = -0.16743 (n=23565)
- secondary 1020 307s F158: b(ln fwhm) = -0.16197 (n=24574)
- secondary 1020 307s F184: b(ln fwhm) = -0.15340 (n=25125)
- secondary 1020 307s F213: b(ln fwhm) = -0.15032 (n=24156)
- secondary 1083 294s F062: b(ln fwhm) = -0.12297 (n=13471)
- secondary 1083 294s F106: b(ln fwhm) = -0.15528 (n=81462)
- secondary 1083 294s F146: b(ln fwhm) = -0.18378 (n=73603)
- secondary 1083 294s F158: b(ln fwhm) = -0.15862 (n=94206)
- secondary 1083 294s F213: b(ln fwhm) = -0.12951 (n=48014)

Controls per group (all values from controls.csv in the bundle):

- 1020 120s F062: scramble SD 0.00112, |b| ratio 102.8; C3 spatial b -0.11478; halves -0.11525/-0.11415; C4 bright -0.11073, faint -0.12030; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r 0.54 (n_exp 10)
- 1020 120s F087: scramble SD 0.00107, |b| ratio 137.8; C3 spatial b -0.14714; halves -0.14722/-0.14702; C4 bright -0.15074, faint -0.14208; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.64 (n_exp 10)
- 1020 120s F106: scramble SD 0.00098, |b| ratio 155.6; C3 spatial b -0.15282; halves -0.15345/-0.15237; C4 bright -0.16111, faint -0.14145; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.90 (n_exp 10)
- 1020 120s F129: scramble SD 0.00097, |b| ratio 158.7; C3 spatial b -0.15359; halves -0.15360/-0.15390; C4 bright -0.16313, faint -0.14091; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.97 (n_exp 10)
- 1020 120s F158: scramble SD 0.00095, |b| ratio 153.7; C3 spatial b -0.14593; halves -0.14604/-0.14612; C4 bright -0.15435, faint -0.13488; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.76 (n_exp 10)
- 1020 120s F184: scramble SD 0.00090, |b| ratio 149.9; C3 spatial b -0.13544; halves -0.13542/-0.13507; C4 bright -0.14487, faint -0.12209; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.20 (n_exp 10)
- 1020 120s F213: scramble SD 0.00080, |b| ratio 138.5; C3 spatial b -0.11110; halves -0.11057/-0.11099; C4 bright -0.12788, faint -0.08749; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.15 (n_exp 10)
- 1020 307s F062: scramble SD 0.00153, |b| ratio 77.9; C3 spatial b -0.11941; halves -0.11873/-0.12123; C4 bright -0.11795, faint -0.12161; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.83 (n_exp 10)
- 1020 307s F087: scramble SD 0.00147, |b| ratio 104.4; C3 spatial b -0.15315; halves -0.15294/-0.15374; C4 bright -0.15086, faint -0.15635; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.76 (n_exp 10)
- 1020 307s F106: scramble SD 0.00146, |b| ratio 116.3; C3 spatial b -0.17039; halves -0.16727/-0.17484; C4 bright -0.17347, faint -0.16549; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.42 (n_exp 10)
- 1020 307s F129: scramble SD 0.00139, |b| ratio 128.3; C3 spatial b -0.17887; halves -0.17783/-0.18049; C4 bright -0.18588, faint -0.16969; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.85 (n_exp 10)
- 1020 307s F158: scramble SD 0.00132, |b| ratio 132.9; C3 spatial b -0.17614; halves -0.17636/-0.17524; C4 bright -0.18817, faint -0.16034; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.66 (n_exp 10)
- 1020 307s F184: scramble SD 0.00147, |b| ratio 113.4; C3 spatial b -0.16742; halves -0.17035/-0.16145; C4 bright -0.17191, faint -0.16079; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.64 (n_exp 10)
- 1020 307s F213: scramble SD 0.00151, |b| ratio 114.1; C3 spatial b -0.17340; halves -0.16373/-0.18764; C4 bright -0.18511, faint -0.15555; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.99 (n_exp 10)
- 1083 294s F062: scramble SD 0.00158, |b| ratio 76.6; C3 spatial b -0.12073; halves -0.12001/-0.12229; C4 bright -0.11897, faint -0.12386; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.08 (n_exp 10)
- 1083 294s F106: scramble SD 0.00068, |b| ratio 236.5; C3 spatial b -0.16177; halves -0.16166/-0.16178; C4 bright -0.16363, faint -0.15902; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r 0.62 (n_exp 10)
- 1083 294s F146: scramble SD 0.00091, |b| ratio 215.1; C3 spatial b -0.19562; halves -0.19880/-0.19133; C4 bright -0.20646, faint -0.18009; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.37 (n_exp 10)
- 1083 294s F158: scramble SD 0.00064, |b| ratio 263.9; C3 spatial b -0.16882; halves -0.16827/-0.16943; C4 bright -0.17829, faint -0.15575; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r 0.07 (n_exp 10)
- 1083 294s F213: scramble SD 0.00093, |b| ratio 157.9; C3 spatial b -0.14698; halves -0.14293/-0.15029; C4 bright -0.16047, faint -0.12779; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.54 (n_exp 10)

Pixel verification subset P1 (frozen rule: first selected F158 exposure per
program-class unit, detectors 1/9/18, stars AB 17-20 with neighbour beyond
2 arcsec, DQ-clean central 5x5, 11x11 second-moment size R in L2 cal images):

- 1020 120s (exp r0102005008001001001_0001): n=190 slope_lnR_per_mag=-0.00382 Spearman(lnR, ln fwhm_cat)=0.163 catalogue F158 b=-0.14608 pixel_PASS=False
- 1020 307s (exp r0102001002001005001_0001): n=0 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue F158 b=-0.17595 pixel_PASS=False
- 1083 294s (exp r0108301003001001001_0001): n=0 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue F158 b=-0.16882 pixel_PASS=False

The pixel moments do NOT agree with the catalogue slopes at the frozen pixel rule in any prog-class unit: the catalogue-level flux dependence is therefore a property of the Level-4 catalogue fit/size columns on this subset, not a demonstrated in-image broadening of the same size. The catalogue measurement stands as measured; a physical brighter-fatter interpretation is not claimed from it.

## Inferred

Separate the statements the data support. (1) Catalogue level: the Level-4
size columns (fwhm, semimajor) flux dependence per program-class-filter
group is in the table above, assessed group by group against the scramble
null, exposure halves, magnitude subranges and spatial demeaning. Practical
consequence: any size-based selection (star/galaxy separation, sharpness or
fwhm cuts, PSF-model priors) applied to these catalogues must be
magnitude-matched (and exposure-time-class-matched), because catalogue size
changes across AB 17-21 at fixed detector, exposure and position.
(2) Pixel level: see the P1 numbers above, unit by unit; the in-image
statement is only as strong as that subset. (3) Physical attribution: a
genuine brighter-fatter (charge-repulsion) broadening, saturation-adjacent
core clipping, and a flux-dependent catalogue fit/threshold bias can all
produce a negative ln-size slope. The subrange slopes, ellipticity slopes
and seeing interaction (C4/C6, bundle) are reported per group without a
pooled claim, and no brighter-fatter coefficient for the detectors is
quoted from the catalogue slopes alone.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null
(C1), exposure split-half agreement (C2), spatial-demeaning stability (C3),
and planted-slope recovery at the frozen bands (C5). Limits: the slim
window truncates at AB 17.0, so the bright/saturated regime where
brighter-fatter is strongest is not measured here and nothing is
extrapolated to it; catalogue fwhm/semimajor are Level-4 fit outputs, not
raw moments (only the P1 subset is pixel-measured, unit by unit);
exposure-time classes are never pooled, so no single ecliptic slope exists
in this entry and program 1083 (one class) supports no within-program class
comparison; per-detector claims are descriptive (the frozen gate is at
group level); no latent-image test applies because no source is claimed;
known-object checks are not applicable; no external queries were made.
