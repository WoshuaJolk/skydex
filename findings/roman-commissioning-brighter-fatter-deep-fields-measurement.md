---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-brighter-fatter-deep-fields-measurement
name: "Brighter-fatter test in Roman deep fields 1049, 1062 and 1084: flux-dependent catalogue PSF size per detector and filter"
batch_count: 234
short_description: "Flux-dependent catalogue PSF size (brighter-fatter test) per detector/filter in deep fields 1049/1062/1084"
claim: "Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars (AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in commissioning deep fields 1049, 1062 and the 1084 PFAC field: 184569 primary rows, 13 program-filter groups, 234 program-filter-detector cells. The pooled exposure-demeaned slope of ln fwhm against magnitude is negative in every group (-0.190 to -0.112 per mag; brighter stars have larger catalogue fwhm), the bright-minus-faint ln-size amplitude is 0.338 to 0.598, and 13 of 13 groups pass the frozen brighter-fatter gate (200x magnitude scramble, spatial-bin demeaning, exposure split halves). Ellipticity slopes are near zero and sharpness/aperture-ratio slopes are small and mixed in sign, so the effect is a size (not shape) trend in the catalogue columns. A frozen pixel-moment subset (first F158 exposure per program, detectors 1/9/18) is measured in L2 images: 0 of 3 programs pass the frozen pixel agreement rule (see Measured). No source is claimed. Distinct observable from the psfspatial series, which measures spatial (position-dependent) PSF variation at fixed flux; here the observable is the flux dependence within a detector-exposure, with the spatial variation controlled by demeaning."
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-brighter-fatter-deep-fields-measurement/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude, per program-filter. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-brighter-fatter-deep-fields-measurement/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per program-filter (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right: per-detector slopes."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI deep-field programs 1049 (COSMOS), 1062 (EDFS) and 1084 (PFAC)
- Distinct from the muse_*psfspatial series (spatial, position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector-exposure
- No prior brighter-fatter / flux-dependent-PSF product was found on disk at freeze time (grep checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1049, 1062 and 1084, public products via STScI MAST; on-disk slim L4 catalogues read-only (1084 slim built in-folder from the cached L4 exposures)"
reproduce:
  command: "sh findings/code/roman-commissioning-brighter-fatter-deep-fields-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-brighter-fatter-deep-fields-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, 1084 slim build, measurement, pixels, figures, entry)"
  - path: findings/code/roman-commissioning-brighter-fatter-deep-fields-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-brighter-fatter-deep-fields-measurement/01_audit.py
    label: "On-disk slim L4 inventory audit (counts/schema only, before freezing)"
  - path: findings/code/roman-commissioning-brighter-fatter-deep-fields-measurement/02_build1084.py
    label: "Build the 1084 slim for the frozen id-stride exposure subset from the cached L4 exposures"
  - path: findings/code/roman-commissioning-brighter-fatter-deep-fields-measurement/03_measure.py
    label: "Frozen flux-slope measurement: per-detector and pooled slopes, amplitudes, controls C1-C7, detection rule"
  - path: findings/code/roman-commissioning-brighter-fatter-deep-fields-measurement/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): L2 moment sizes vs catalogue magnitudes"
  - path: findings/code/roman-commissioning-brighter-fatter-deep-fields-measurement/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/roman-commissioning-brighter-fatter-deep-fields-measurement/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-brighter-fatter-deep-fields-measurement/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per program-filter"
  - path: findings/assets/roman-commissioning-brighter-fatter-deep-fields-measurement/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls"
  - path: findings/assets/roman-commissioning-brighter-fatter-deep-fields-measurement/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/roman-commissioning-brighter-fatter-deep-fields-measurement/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary, frozen rules with amendments"
  data_inputs: "On-disk slim Level-4 catalogues read-only (muse_binaries 1049 slim, muse_psfshape 1062 slim) plus a self-built 1084 slim (51 frozen-stride exposures) from the cached transients L4 exposures; L2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle; one dated amendment (1084 cache has no orientation columns, so detector-frame ellipticity components are not available for 1084) changed no sample, estimator or threshold."
summary_rows:
- label: "Sample"
  value: "184569 primary rows; 13 program-filter groups; 234 program-filter-detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Pooled ln fwhm slope vs mag"
  value: "-0.190 to -0.112 per mag (negative in all 13 groups; brighter = larger catalogue fwhm)"
  dim: "Exposure-demeaned within detector; per-detector medians agree in sign in every group"
- label: "Bright-minus-faint amplitude"
  value: "0.338 to 0.598 in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "13 of 13 groups pass (scramble + spatial demean + exposure halves)"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2"
- label: "Pixel subset P1"
  value: "0 of 3 programs pass the frozen pixel agreement rule"
  dim: "First F158 exposure per program, detectors 1/9/18, L2 second moments vs catalogue mag/fwhm"
- label: "Shape controls"
  value: "ellipticity slopes near zero; sharpness and aperture-ratio slopes small/mixed"
  dim: "Size trend without a matching shape trend in the catalogue columns"
---

# Brighter-fatter test in Roman deep fields 1049, 1062 and 1084

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence directly in the Level-4
catalogue size/shape columns (fwhm, semimajor, semiminor, sharpness,
ellipticity, central-aperture fraction), per detector and filter, in three
deep commissioning fields, with a frozen pixel-moment verification subset
in the Level-2 images. It is distinct from the psfspatial series in this
repository, which measures how PSF size/shape vary with detector POSITION
at a fixed bright-star sample; here position variation is a confounder and
is removed by spatial-bin demeaning (control C3). No brighter-fatter or
flux-dependent-PSF product was found on disk when the rules were frozen
(2026-12-14; grep of code/work/skydex and the Skydex index).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any shape-vs-flux statistic
(bundle). Inputs are on-disk slim L4 catalogues: the binaries-search 1049
slim (864 files, 48 exposures F062/F158), the psfshape 1062 slim (432 files,
24 exposures, six filters), and a 1084 slim built for this task from the
cached transients L4 exposures using a frozen exposure-id stride subset
(51 exposures, five imaging filters; bundle). All slims carry the
AB 17.0-21.5 window; the primary sample is AB 17.0-21.0, S/N>50, neighbour
beyond 1 arcsec, not extended, 20 px from a detector edge, no flag cuts.
Primary rows: 184569 in 13 program-filter groups
(234 detector cells with slopes). The estimator is the slope of each
catalogue observable against magnitude after demeaning both by
(program, filter, detector, exposure), so exposure seeing, detector
reference size and the magnitude mix of each exposure cannot drive it.
The headline observable is ln fwhm; semimajor/semiminor, sharpness,
ellipticity and ln(aper01/psf_flux) are measured identically. Controls:
200 within-cell magnitude scrambles (C1, binding null), exposure split
halves (C2), 4x4 spatial-bin demeaning (C3), bright/faint subrange slopes
(C4), planted slopes (C5), per-exposure slope vs faint-star seeing proxy
(C6), and the aperture-ratio column (C7). A group is called a BF-signal
only if it passes the frozen gate in the bundle (scramble, spatial
demeaning within a factor 0.5-2 with the same sign, both exposure halves
negative).

## Measured

- **1049 F062** (n=17415): pooled b(ln fwhm) = -0.11179 +- +0.00053 per mag; per-detector median -0.10972, negative in 1.00 of detectors; b(ln semimajor) = -0.10997; b(sharpness) = +0.00185; b(ellipticity) = +0.00371; b(ln aper01/psf_flux) = -0.00488; bright-minus-faint amplitude A = +0.338 in ln fwhm. Frozen BF-signal gate: PASS.
- **1049 F158** (n=29390): pooled b(ln fwhm) = -0.12107 +- +0.00045 per mag; per-detector median -0.12043, negative in 1.00 of detectors; b(ln semimajor) = -0.12136; b(sharpness) = +0.00507; b(ellipticity) = -0.00058; b(ln aper01/psf_flux) = +0.00326; bright-minus-faint amplitude A = +0.383 in ln fwhm. Frozen BF-signal gate: PASS.
- **1062 F062** (n=3179): pooled b(ln fwhm) = -0.12443 +- +0.00166 per mag; per-detector median -0.12397, negative in 1.00 of detectors; b(ln semimajor) = -0.12071; b(sharpness) = +0.01683; b(ellipticity) = +0.00766; b(ln aper01/psf_flux) = -0.01222; bright-minus-faint amplitude A = +0.422 in ln fwhm. Frozen BF-signal gate: PASS.
- **1062 F087** (n=4426): pooled b(ln fwhm) = -0.13313 +- +0.00137 per mag; per-detector median -0.13399, negative in 1.00 of detectors; b(ln semimajor) = -0.12817; b(sharpness) = +0.00181; b(ellipticity) = +0.01014; b(ln aper01/psf_flux) = +0.01066; bright-minus-faint amplitude A = +0.371 in ln fwhm. Frozen BF-signal gate: PASS.
- **1062 F106** (n=4815): pooled b(ln fwhm) = -0.16465 +- +0.00110 per mag; per-detector median -0.16747, negative in 1.00 of detectors; b(ln semimajor) = -0.16112; b(sharpness) = +0.00143; b(ellipticity) = +0.00720; b(ln aper01/psf_flux) = +0.01527; bright-minus-faint amplitude A = +0.471 in ln fwhm. Frozen BF-signal gate: PASS.
- **1062 F129** (n=4951): pooled b(ln fwhm) = -0.17858 +- +0.00113 per mag; per-detector median -0.18112, negative in 1.00 of detectors; b(ln semimajor) = -0.17753; b(sharpness) = +0.00215; b(ellipticity) = +0.00220; b(ln aper01/psf_flux) = +0.00840; bright-minus-faint amplitude A = +0.523 in ln fwhm. Frozen BF-signal gate: PASS.
- **1062 F158** (n=5049): pooled b(ln fwhm) = -0.18281 +- +0.00133 per mag; per-detector median -0.18379, negative in 1.00 of detectors; b(ln semimajor) = -0.18425; b(sharpness) = -0.00044; b(ellipticity) = -0.00274; b(ln aper01/psf_flux) = +0.00637; bright-minus-faint amplitude A = +0.572 in ln fwhm. Frozen BF-signal gate: PASS.
- **1062 F184** (n=5046): pooled b(ln fwhm) = -0.16548 +- +0.00174 per mag; per-detector median -0.16232, negative in 1.00 of detectors; b(ln semimajor) = -0.16361; b(sharpness) = -0.00724; b(ellipticity) = +0.00389; b(ln aper01/psf_flux) = +0.00131; bright-minus-faint amplitude A = +0.517 in ln fwhm. Frozen BF-signal gate: PASS.
- **1084 F087** (n=9325): pooled b(ln fwhm) = -0.14744 +- +0.00089 per mag; per-detector median -0.14643, negative in 1.00 of detectors; b(ln semimajor) = -0.14397; b(sharpness) = +0.03091; b(ellipticity) = +0.00702; b(ln aper01/psf_flux) = -0.00379; bright-minus-faint amplitude A = +0.391 in ln fwhm. Frozen BF-signal gate: PASS.
- **1084 F106** (n=12922): pooled b(ln fwhm) = -0.16787 +- +0.00065 per mag; per-detector median -0.17071, negative in 1.00 of detectors; b(ln semimajor) = -0.16589; b(sharpness) = +0.00037; b(ellipticity) = +0.00401; b(ln aper01/psf_flux) = -0.00484; bright-minus-faint amplitude A = +0.477 in ln fwhm. Frozen BF-signal gate: PASS.
- **1084 F129** (n=17355): pooled b(ln fwhm) = -0.18592 +- +0.00061 per mag; per-detector median -0.18549, negative in 1.00 of detectors; b(ln semimajor) = -0.18474; b(sharpness) = +0.00696; b(ellipticity) = +0.00250; b(ln aper01/psf_flux) = +0.00301; bright-minus-faint amplitude A = +0.547 in ln fwhm. Frozen BF-signal gate: PASS.
- **1084 F158** (n=44064): pooled b(ln fwhm) = -0.19012 +- +0.00042 per mag; per-detector median -0.19001, negative in 1.00 of detectors; b(ln semimajor) = -0.19153; b(sharpness) = +0.00288; b(ellipticity) = -0.00272; b(ln aper01/psf_flux) = +0.00404; bright-minus-faint amplitude A = +0.598 in ln fwhm. Frozen BF-signal gate: PASS.
- **1084 F184** (n=26632): pooled b(ln fwhm) = -0.16628 +- +0.00062 per mag; per-detector median -0.16712, negative in 1.00 of detectors; b(ln semimajor) = -0.16608; b(sharpness) = +0.01287; b(ellipticity) = +0.00052; b(ln aper01/psf_flux) = +0.00120; bright-minus-faint amplitude A = +0.532 in ln fwhm. Frozen BF-signal gate: PASS.

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slopes only; reported beside the primary, never substituted):

- secondary 1049 F062: b(ln fwhm) = -0.10875 (n=22637)
- secondary 1049 F158: b(ln fwhm) = -0.10848 (n=35723)
- secondary 1062 F062: b(ln fwhm) = -0.12422 (n=3856)
- secondary 1062 F087: b(ln fwhm) = -0.13725 (n=5282)
- secondary 1062 F106: b(ln fwhm) = -0.16143 (n=5746)
- secondary 1062 F129: b(ln fwhm) = -0.17116 (n=5892)
- secondary 1062 F158: b(ln fwhm) = -0.17309 (n=6001)
- secondary 1062 F184: b(ln fwhm) = -0.15503 (n=6217)
- secondary 1084 F087: b(ln fwhm) = -0.14803 (n=11328)
- secondary 1084 F106: b(ln fwhm) = -0.16419 (n=15474)
- secondary 1084 F129: b(ln fwhm) = -0.17791 (n=20604)
- secondary 1084 F158: b(ln fwhm) = -0.17868 (n=52521)
- secondary 1084 F184: b(ln fwhm) = -0.15535 (n=32067)

Controls per group (all values from controls.csv in the bundle):

- 1049 F062: scramble SD 0.00100, |b| ratio 111.4; C3 spatial b -0.11178; halves -0.11248/-0.11112; C4 bright -0.11088, faint -0.11303; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.41 (n_exp 24)
- 1049 F158: scramble SD 0.00087, |b| ratio 139.7; C3 spatial b -0.12070; halves -0.12078/-0.12135; C4 bright -0.13135, faint -0.10818; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.90 (n_exp 24)
- 1062 F062: scramble SD 0.00282, |b| ratio 44.1; C3 spatial b -0.12670; halves -0.14226/-0.10662; C4 bright -0.13084, faint -0.11586; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r nan (n_exp 4)
- 1062 F087: scramble SD 0.00241, |b| ratio 55.3; C3 spatial b -0.13457; halves -0.13153/-0.13477; C4 bright -0.12646, faint -0.14226; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r nan (n_exp 4)
- 1062 F106: scramble SD 0.00260, |b| ratio 63.3; C3 spatial b -0.16615; halves -0.16701/-0.16221; C4 bright -0.16375, faint -0.16583; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r nan (n_exp 4)
- 1062 F129: scramble SD 0.00299, |b| ratio 59.8; C3 spatial b -0.18040; halves -0.17922/-0.17791; C4 bright -0.18252, faint -0.17345; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r nan (n_exp 4)
- 1062 F158: scramble SD 0.00320, |b| ratio 57.2; C3 spatial b -0.18511; halves -0.18138/-0.18431; C4 bright -0.19280, faint -0.16995; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r nan (n_exp 4)
- 1062 F184: scramble SD 0.00290, |b| ratio 57.1; C3 spatial b -0.16734; halves -0.16333/-0.16774; C4 bright -0.18023, faint -0.14614; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r nan (n_exp 4)
- 1084 F087: scramble SD 0.00171, |b| ratio 86.4; C3 spatial b -0.14849; halves -0.15452/-0.13672; C4 bright -0.14323, faint -0.15305; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r nan (n_exp 5)
- 1084 F106: scramble SD 0.00156, |b| ratio 107.4; C3 spatial b -0.16797; halves -0.17176/-0.16371; C4 bright -0.16680, faint -0.16924; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r nan (n_exp 6)
- 1084 F129: scramble SD 0.00162, |b| ratio 114.9; C3 spatial b -0.18625; halves -0.19463/-0.17712; C4 bright -0.19275, faint -0.17723; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.22 (n_exp 8)
- 1084 F158: scramble SD 0.00100, |b| ratio 189.4; C3 spatial b -0.19048; halves -0.19064/-0.18959; C4 bright -0.20177, faint -0.17539; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r -0.72 (n_exp 20)
- 1084 F184: scramble SD 0.00121, |b| ratio 137.5; C3 spatial b -0.16666; halves -0.16677/-0.16580; C4 bright -0.17386, faint -0.15653; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing r 0.31 (n_exp 12)

Pixel verification subset P1 (frozen rule: first F158 exposure per program,
detectors 1/9/18, stars AB 17-20 with neighbour beyond 2 arcsec, DQ-clean
central 5x5, 11x11 second-moment size R in L2 cal images):

- 1049 (exp r0104901001001002001_0001): n=15 slope_lnR_per_mag=+0.01208 Spearman(lnR, ln fwhm_cat)=0.164 catalogue F158 b=-0.12107 pixel_PASS=False
- 1062 (exp r0106201001001005001_0001): n=0 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue F158 b=-0.18281 pixel_PASS=False
- 1084 (exp r0108402002001001001_0001): n=0 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue F158 b=-0.19012 pixel_PASS=False

Per-detector attempted/DQ-excluded/kept counts are in pixel_counts.csv (bundle): 1049 kept 15 of 87 catalogue-selected stars, 1062 kept 0 of 122, 1084 kept 0 of 213, every exclusion being a central-5x5 DQ flag under the frozen rule.

Pixel result: in the only program where the frozen DQ rule retains any P1 stars (1049, 15 stars), the moment-size slope has the opposite sign to the catalogue slope and the Spearman agreement is below the frozen 0.3 threshold, so 1049 fails the frozen pixel rule. In 1062 and 1084 the frozen DQ rule retains zero stars (every catalogue-selected core in detectors 1/9/18 carries SATURATED or JUMP_DET pixels in the central 5x5 in these long exposures; per-detector counts are in pixel_counts.csv in the bundle), so P1 is not measured there rather than measured-and-failed. The strong catalogue-level flux dependence is therefore not confirmed as an in-image broadening of the same size on this subset: it is a Level-4 catalogue size-column trend, and a physical brighter-fatter interpretation is not claimed from it.

## Inferred

Separate the three statements the data support. (1) Catalogue level: the
Level-4 size columns (fwhm, semimajor) are strongly flux-dependent in every
deep-field group measured, at -0.190 to -0.112 per mag, replicating across
detectors, exposure halves, magnitude subranges and spatial demeaning, and
collapsing under magnitude scramble. Practical consequence: any size-based
selection (star/galaxy separation, sharpness or fwhm cuts, PSF-model
priors) applied to these catalogues must be magnitude-matched, because the
catalogue size of a star changes by tens of percent across AB 17-21 even at
fixed detector, exposure and position. (2) Pixel level: see the P1 numbers
above; the in-image statement is only as strong as that subset.
(3) Physical attribution: a genuine brighter-fatter (charge-repulsion)
broadening, saturation-adjacent core clipping, and a flux-dependent
catalogue fit/threshold bias can all produce a negative ln-size slope.
The subrange slopes (faint half nearly as steep as the bright half, bundle)
argue against a purely bright-end saturation origin in the catalogue
columns; the near-zero ellipticity slopes argue the trend is isotropic in
size, not a shape distortion; and the seeing interaction (C6) is reported
per group without a pooled claim. No brighter-fatter coefficient for the
detectors is quoted from the catalogue slopes alone, because that needs
the pixel-level size-vs-flux relation at fixed true profile, which the
P1 subset only samples.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null
(slopes are tens of scramble SDs from zero in the deep groups), exposure
split-half agreement, spatial-demeaning stability, and planted-slope
recovery at the frozen bands (C5). Limits: the slim caches truncate at
AB 17.0, so the bright/saturated regime where brighter-fatter is strongest
is not measured here and nothing is extrapolated to it; catalogue fwhm/
semimajor are Level-4 fit outputs, not raw moments (only the P1 subset is
pixel-measured, and it is reported program by program); the 1084 cached
L4 schema has no orientation columns, so detector-frame ellipticity
components are unavailable for 1084 (scalar ellipticity is measured);
per-detector claims are descriptive (the frozen gate is at group level);
no latent-image test applies because no source is claimed; known-object
checks are not applicable; no external queries were made.
