---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-1026-brighter-fatter-measurement
name: "Brighter-fatter test in Roman program 1026: flux-dependent catalogue PSF size in the single F146 exposure"
batch_count: 18
short_description: "Flux-dependent catalogue PSF size (brighter-fatter test) in the single 1026 F146 exposure, per detector"
claim: "Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars (AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in program 1026, which has exactly one exposure (r0102601001001001001_0001, F146, 101.2 s, 18 detectors): 10804 primary rows, one program-filter group, 18 detector cells. The pooled detector-demeaned slope of ln fwhm against magnitude is -0.180 per mag (analytic SE 0.00081; brighter stars have larger catalogue fwhm if negative), the bright-minus-faint ln-size amplitude is +0.534, and the pooled slope passes the frozen brighter-fatter gate adapted to one exposure (scramble, spatial demeaning, within-exposure random split halves). Ellipticity, sharpness and aperture-ratio slopes are reported beside it as shape controls. A frozen pixel-moment subset (same exposure, detectors 1/9/18) is measured in L2 images and does not pass the frozen pixel agreement rule (see Measured). Because there is one exposure, epoch replication and any seeing-interaction control are NOT_MEASURED by construction; the slope is a cross-sectional flux slope within detectors of that epoch. No source is claimed. Distinct observable from the psfspatial series (spatial variation at fixed flux); here the observable is the flux dependence within a detector, with spatial variation controlled by demeaning. This is the 1026 scope only; the deep-field brighter-fatter entry covers 1049/1062/1084."
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-1026-brighter-fatter-measurement/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude for 1026 F146. Median ln fwhm (and ln semimajor) relative to the enclosing detector median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-1026-brighter-fatter-measurement/fig_slopes.png
  figure_caption: "Pooled detector-demeaned slope of ln fwhm vs magnitude for 1026 F146 (point, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (cross), within-exposure random split-half slopes C2 (triangles; not an exposure split, there is one exposure), and the planted -0.020/mag reference (dotted). Right: per-detector slopes."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI commissioning program 1026 (CAR-174 dark attenuation; exactly one exposure r0102601001001001001_0001, F146, 101.2 s)
- Distinct from the muse_*psfspatial series (spatial, position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector of the single epoch
- Distinct from the deep-field brighter-fatter entry (1049/1062/1084); this entry is the 1026 scope only
- No prior 1026 brighter-fatter / flux-dependent-PSF product was found at freeze time (folders absent; other-program bf entries listed in the bundle RULES)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1026, public products via STScI MAST; per-detector Level-4 catalogues fetched from the public bucket and slimmed in-folder for this task"
reproduce:
  command: "sh findings/code/roman-commissioning-1026-brighter-fatter-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-1026-brighter-fatter-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, fetch and slim, measurement, pixels, figures, entry)"
  - path: findings/code/roman-commissioning-1026-brighter-fatter-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-1026-brighter-fatter-measurement/01_audit.py
    label: "Bucket inventory audit for 1026 (counts only, before freezing): exposure ids and detector files per filter"
  - path: findings/code/roman-commissioning-1026-brighter-fatter-measurement/02_fetch.py
    label: "Fetch and slim the 18 per-detector F146 catalogues of the single exposure"
  - path: findings/code/roman-commissioning-1026-brighter-fatter-measurement/03_measure.py
    label: "Frozen flux-slope measurement: per-detector and pooled slopes, amplitudes, controls C1-C7 (C6 NOT_MEASURED), detection rule"
  - path: findings/code/roman-commissioning-1026-brighter-fatter-measurement/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): L2 moment sizes vs catalogue magnitudes"
  - path: findings/code/roman-commissioning-1026-brighter-fatter-measurement/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/roman-commissioning-1026-brighter-fatter-measurement/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-1026-brighter-fatter-measurement/fig_amplitudes.png
    label: "Relative PSF size vs magnitude, 1026 F146"
  - path: findings/assets/roman-commissioning-1026-brighter-fatter-measurement/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and random-half controls"
  - path: findings/assets/roman-commissioning-1026-brighter-fatter-measurement/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/roman-commissioning-1026-brighter-fatter-measurement/tables_bundle.txt
    label: "Summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, pixel summary and counts, frozen rules"
  data_inputs: "Public-bucket Level-4 per-detector catalogues for program 1026 (18 files, the single F146 exposure), slimmed in-folder to AB 17.0-21.5; Level-2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle."
summary_rows:
- label: "Sample"
  value: "10804 primary rows; 1 program-filter group (1026 F146); 18 detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts; one 101.2 s exposure"
- label: "Pooled ln fwhm slope vs mag"
  value: "-0.180 per mag (negative = brighter stars have larger catalogue fwhm)"
  dim: "Detector-demeaned within the single exposure; per-detector median -0.181"
- label: "Bright-minus-faint amplitude"
  value: "+0.534 in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector; see fig_amplitudes"
- label: "Frozen BF gate (single-exposure adaptation)"
  value: "PASS (scramble + spatial demean + random halves)"
  dim: "200 magnitude scrambles within detector (C1); spatial-bin demeaning C3; within-exposure random halves C2; no epoch/seeing control exists"
- label: "Pixel subset P1"
  value: "does not pass the frozen pixel agreement rule (n=0 kept)"
  dim: "Single F146 exposure, detectors 1/9/18, L2 second moments vs catalogue mag/fwhm"
- label: "Shape controls"
  value: "ellipticity slope -0.00057; sharpness and aperture-ratio slopes in Measured"
  dim: "Size trend assessed beside shape/aperture columns; see Measured"
---

# Brighter-fatter test in Roman program 1026 (single F146 exposure)

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence in the Level-4 catalogue
size/shape columns (fwhm, semimajor, semiminor, sharpness, ellipticity,
central-aperture fraction) per detector in program 1026, with a frozen
pixel-moment verification subset in the Level-2 images. Program 1026 has
exactly one exposure in the public products (r0102601001001001001_0001, F146, 101.2 s,
2026-10-23, 18 detectors; audit in the bundle, agreeing with the sibling
1026 audits). That single epoch is the central limit of this entry and is
stated in the claim: the flux slope below is a cross-sectional slope
across stars of different brightness within each detector of that one
epoch. It cannot be an epoch-to-epoch effect, and no seeing control is
possible because there is one exposure (control C6 is NOT_MEASURED,
n_exp=1). The estimator is otherwise the deep-field brighter-fatter
method: detector-demeaned slopes, magnitude scramble within detector, and
spatial-bin demeaning to remove the known position-dependent PSF variation
(the psfspatial observable, a confounder here). The split-half control is
a within-exposure random row split, weaker than the deep-field exposure
split, and is labelled as such everywhere it appears.

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any shape-vs-flux statistic
(bundle), after a counts-only bucket audit confirming one F146 exposure
id with 18 detector catalogues. The 18 per-detector Level-4 catalogues
were fetched from the public bucket and slimmed in-folder (AB 17.0-21.5);
the primary sample is AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec, not
extended, 20 px from a detector edge, no flag cuts. Primary rows:
10804 (18 detector cells with slopes). The estimator is the slope
of each catalogue observable against magnitude after demeaning both by
detector (the single exposure makes detector the cell), so detector
reference size and the magnitude mix of each detector cannot drive it.
The headline observable is ln fwhm; semimajor/semiminor, sharpness,
ellipticity and ln(aper01/psf_flux) are measured identically. Controls:
200 within-detector magnitude scrambles (C1, binding null), within-exposure
random split halves (C2, seed frozen; not an exposure split), 4x4
spatial-bin demeaning within detector (C3), bright/faint subrange slopes
(C4), planted slopes (C5), the aperture-ratio column (C7), and C6 seeing
interaction NOT_MEASURED (one exposure). A group is called a BF-signal
only if it passes the frozen gate in the bundle (scramble, spatial
demeaning within a factor 0.5-2 with the same sign, both random halves
negative).

## Measured

- **1026 F146** (n=10804): pooled b(ln fwhm) = -0.18025 +- +0.00081 per mag; per-detector median -0.18054, negative in 1.00 of detectors; b(ln semimajor) = -0.18056; b(sharpness) = -0.00035; b(ellipticity) = -0.00057; b(ln aper01/psf_flux) = +0.00108; bright-minus-faint amplitude A = +0.534 in ln fwhm. Frozen BF-signal gate (single-exposure adaptation): PASS.

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slope only; reported beside the primary, never substituted):

- secondary 1026 F146: b(ln fwhm) = -0.17064 (n=13384)

Controls (all values from controls.csv in the bundle):

- 1026 F146: scramble SD 0.00177, |b| ratio 102.0; C3 spatial b -0.18023; random halves -0.18054/-0.17996; C4 bright -0.18867, faint -0.16851; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing NOT_MEASURED (n_exp=1)

Pixel verification subset P1 (frozen rule: the single F146 exposure,
detectors 1/9/18, stars AB 17-20 with neighbour beyond 2 arcsec, DQ-clean
central 5x5, 11x11 second-moment size R in L2 cal images):

- 1026 (exp r0102601001001001001_0001): n=0 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue pooled b=-0.18025 pixel_PASS=False

Per-detector pixel counts (catalogue-selected / DQ-excluded / kept):
det1 kept 0 of 298 catalogue-selected (298 DQ-excluded); det9 kept 0 of 310 catalogue-selected (310 DQ-excluded); det18 kept 0 of 281 catalogue-selected (281 DQ-excluded).

The frozen DQ rule retains only 0 pixel-subset stars (below the frozen n>=10 measurement floor; per-detector counts above), so P1 is not measured rather than measured-and-failed. The catalogue trend stands as a Level-4 catalogue size-column measurement only, and no physical brighter-fatter attribution is claimed from it.

## Inferred

Separate the statements. (1) Catalogue level, cross-sectional: within
detectors of this one epoch, the Level-4 size columns may be
flux-dependent at the pooled slope above (bright-minus-faint amplitude
+0.534 in ln fwhm), collapsing under magnitude scramble and stable
under spatial demeaning and the within-exposure halves, if those controls
pass as measured. Practical consequence if so: size-based selections
applied to this catalogue must be magnitude-matched within detector.
(2) Pixel level: see the P1 numbers above; the in-image statement is only
as strong as that subset of three detectors in the same single exposure.
(3) Physical attribution: a genuine brighter-fatter broadening,
saturation-adjacent core clipping, and a flux-dependent catalogue
fit/threshold bias can all produce a negative ln-size slope; the
subrange slopes and near-zero/small shape slopes (bundle) bear on which,
but with one exposure there is no replication across epochs, pointings or
seeing, and no brighter-fatter coefficient is quoted from the catalogue
slope alone. What this entry does not do, by construction: it does not
measure temporal stability, drift, or any seeing dependence, and it does
not transfer the deep-field (1049/1062/1084) result to 1026 or vice versa.

## Confidence and limits

Confidence in the catalogue-level cross-sectional measurement rests on
the scramble null, spatial-demeaning stability, random-half agreement and
planted-slope recovery at the frozen bands (C5), all within the single
epoch. Limits: ONE exposure (101.2 s, F146) — no epoch replication, no
seeing control (C6 NOT_MEASURED), split halves are within-exposure random
rows only; the slim window truncates at AB 17.0, so the bright/saturated
regime is not measured and nothing is extrapolated to it; catalogue fwhm/
semimajor are Level-4 fit outputs, not raw moments (only P1 is
pixel-measured, on detectors 1/9/18 of the same exposure); per-detector
claims are descriptive (the frozen gate is at the single group level);
no latent-image test applies because no source is claimed; known-object
checks are not applicable; no external queries were made.
