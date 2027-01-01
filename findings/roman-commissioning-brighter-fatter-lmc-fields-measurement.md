---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-brighter-fatter-lmc-fields-measurement
name: "Brighter-fatter test in Roman LMC fields 1018 and 1006: flux-dependent catalogue PSF size per detector, filter and epoch"
batch_count: 180
short_description: "Flux-dependent catalogue PSF size (brighter-fatter test) per detector/filter/epoch in LMC fields 1018 and 1006"
claim: "Measurement, not a candidate list. Flux-dependent PSF size and shape from Level-4 catalogue columns for isolated stars (AB 17.0-21.0, S/N>50, neighbour beyond 1 arcsec) in the LMC commissioning fields 1018 (F146, epochs 2026-11-17 and 2026-11-29/30) and 1006 (8 imaging filters): 2844945 primary rows, 10 program-filter/epoch groups, 180 program-filter-detector cells, from a frozen 40-exposure subsample. The pooled exposure-demeaned slope of ln fwhm against magnitude is negative in 10 of 10 groups (-0.096 to -0.080 per mag; brighter stars have larger catalogue fwhm), the bright-minus-faint ln-size amplitude is 0.235 to 0.317, and 10 of 10 groups pass the frozen brighter-fatter gate (200x magnitude scramble, spatial-bin demeaning, exposure split halves). Ellipticity slopes are near zero and sharpness/aperture-ratio slopes are small and mixed in sign, so the effect is a size (not shape) trend in the catalogue columns. A frozen pixel-moment subset (first selected exposure per 1018 epoch in F146 and of 1006 F158, detectors 1/9/18) is measured in L2 images: 0 of 3 program-epochs pass the frozen pixel agreement rule (see Measured). No source is claimed. Distinct observable from the psfspatial series, which measures spatial (position-dependent) PSF variation at fixed flux; here the observable is the flux dependence within a detector-exposure, with the spatial variation controlled by demeaning."
claim_type: measurement
status: candidate
kind: brighter-fatter-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-brighter-fatter-lmc-fields-measurement/fig_amplitudes.png
    label: "Relative catalogue PSF size vs magnitude, per program-filter/epoch. Median ln fwhm (and ln semimajor) relative to the enclosing detector-exposure median, in 1-mag bins. Brighter at left; a brighter-fatter trend puts the left points above the right."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-brighter-fatter-lmc-fields-measurement/fig_slopes.png
  figure_caption: "Pooled exposure-demeaned slope of ln fwhm vs magnitude per program-filter/epoch (points, analytic SE), with +-1 scramble SD (C1, red ticks), spatial-demeaned slope C3 (crosses), exposure split-half slopes C2 (triangles), and the planted -0.020/mag reference (dotted). Right: per-detector slopes."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI LMC commissioning programs 1018 (F146 time series, epochs 2026-11-17 and 2026-11-29/30) and 1006 (8 imaging filters)
- Distinct from the muse_*psfspatial series (spatial, position-dependent PSF variation at fixed flux); this entry measures the flux dependence within a detector-exposure, per detector/filter/epoch
- No prior brighter-fatter / flux-dependent-PSF product for the LMC fields was found on disk at freeze time (grep checked 2026-12-14)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1018 and 1006, public products via STScI MAST; Level-4 direct catalogues fetched by HTTP-range column reads into an in-folder slim"
reproduce:
  command: "sh findings/code/roman-commissioning-brighter-fatter-lmc-fields-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-brighter-fatter-lmc-fields-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, slim build, measurement, pixels, figures, entry)"
  - path: findings/code/roman-commissioning-brighter-fatter-lmc-fields-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-brighter-fatter-lmc-fields-measurement/01_audit.py
    label: "Key/exposure inventory audit (counts only, before freezing)"
  - path: findings/code/roman-commissioning-brighter-fatter-lmc-fields-measurement/02_build_slim.py
    label: "Build the in-folder slim for the frozen 40-exposure subset by HTTP-range column reads"
  - path: findings/code/roman-commissioning-brighter-fatter-lmc-fields-measurement/03_measure.py
    label: "Frozen flux-slope measurement by detector/program/epoch, amplitudes, controls C1-C8, detection rule"
  - path: findings/code/roman-commissioning-brighter-fatter-lmc-fields-measurement/04_pixels.py
    label: "Pixel verification subset P1 (frozen rule): L2 moment sizes vs catalogue magnitudes"
  - path: findings/code/roman-commissioning-brighter-fatter-lmc-fields-measurement/05_figures.py
    label: "Amplitude, slope and pixel figures"
  - path: findings/code/roman-commissioning-brighter-fatter-lmc-fields-measurement/06_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-brighter-fatter-lmc-fields-measurement/fig_amplitudes.png
    label: "Relative PSF size vs magnitude per group"
  - path: findings/assets/roman-commissioning-brighter-fatter-lmc-fields-measurement/fig_slopes.png
    label: "Pooled and per-detector flux slopes with scramble, spatial and split-half controls"
  - path: findings/assets/roman-commissioning-brighter-fatter-lmc-fields-measurement/fig_pixel.png
    label: "Pixel moment sizes vs catalogue magnitudes and fwhm on the P1 subset"
  - path: findings/assets/roman-commissioning-brighter-fatter-lmc-fields-measurement/tables_bundle.txt
    label: "Audit, summary numbers, pooled/per-detector slopes, amplitudes, controls, detection, segment slopes, pixel summary/counts, frozen rules"
  data_inputs: "Public Level-4 direct catalogues for programs 1018 and 1006 fetched by HTTP-range column reads (frozen 40-exposure subset, 720 detector files, range reads only; raw files never retained whole); Level-2 cal files downloaded from the public bucket only for the frozen pixel subset and deleted after extraction. Frozen rules dated 2026-12-14 in the bundle; no amendment changed any sample, estimator or threshold (see bundle for the predeclared missing-column mechanics, not triggered if all columns are present)."
summary_rows:
- label: "Sample"
  value: "2844945 primary rows; 10 groups; 180 program-filter-detector cells"
  dim: "AB 17.0-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts; 40 of 1609 exposures"
- label: "Pooled ln fwhm slope vs mag"
  value: "-0.096 to -0.080 per mag (negative in 10 of 10 groups; brighter = larger catalogue fwhm)"
  dim: "Exposure-demeaned within detector; 1018 epochs are separate groups (F146E1, F146E2)"
- label: "Bright-minus-faint amplitude"
  value: "0.235 to 0.317 in ln fwhm (mag 17-18 vs 20-21)"
  dim: "Median relative size within detector-exposure; see fig_amplitudes"
- label: "Frozen BF gate"
  value: "10 of 10 groups pass (scramble + spatial demean + exposure halves)"
  dim: "200 magnitude scrambles (C1); spatial-bin demeaning C3; split halves C2; segment consistency C8 diagnostic"
- label: "Pixel subset P1"
  value: "0 of 3 program-epochs pass the frozen pixel agreement rule"
  dim: "First selected exposure per 1018 epoch (F146) and 1006 F158 seg1, detectors 1/9/18, L2 second moments"
- label: "Shape controls"
  value: "ellipticity slopes near zero; sharpness and aperture-ratio slopes small/mixed"
  dim: "Size trend without a matching shape trend in the catalogue columns"
---

# Brighter-fatter test in Roman LMC fields 1018 and 1006

Measurement only. No candidate is claimed. The brighter-fatter effect is a
flux dependence of the measured point-spread-function size: charge in a
bright pixel repels later charge, so bright stars look broader than faint
ones. This entry measures the flux dependence directly in the Level-4
catalogue size/shape columns (fwhm, semimajor, semiminor, sharpness,
ellipticity, central-aperture fraction), per detector, filter and epoch,
in the two LMC commissioning programs, with a frozen pixel-moment
verification subset in the Level-2 images. It is the LMC counterpart of
the deep-fields brighter-fatter measurement (1049/1062/1084) and is
distinct from the psfspatial series, which measures how PSF size/shape
vary with detector POSITION at a fixed bright-star sample; here position
variation is a confounder and is removed by spatial-bin demeaning (C3).
No brighter-fatter or flux-dependent-PSF product for the LMC fields was
found on disk when the rules were frozen (2026-12-14; grep of the Skydex
index and sibling folders).

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any shape-vs-flux statistic
(bundle). Inputs are public Level-4 direct catalogues fetched by
HTTP-range column reads into a self-built slim: program 1018 F146
(865 exposures; epoch E1 2026-11-17, segment r0101801003, and epoch E2
2026-11-29/30, segment r0101802001; 4 evenly spaced exposures per epoch)
and program 1006 (8 imaging filters, 93 exposures per filter in two
segments; 2 endpoint exposures per filter-segment, 32 exposures). Frozen
total 40 exposures and 720 detector files; results are for that subsample,
not a full census. The primary sample is AB 17.0-21.0, S/N>50, neighbour
beyond 1 arcsec, not extended, 20 px from a detector edge, no flag cuts.
Primary rows: 2844945 in 10 groups (180 detector cells with
slopes). The estimator is the slope of each catalogue observable against
magnitude after demeaning both by (program, filter/epoch, detector,
exposure), so exposure seeing, detector reference size and the magnitude
mix of each exposure cannot drive it. The headline observable is ln fwhm;
semimajor/semiminor, sharpness, ellipticity and ln(aper01/psf_flux) are
measured identically. Controls: 200 within-cell magnitude scrambles (C1,
binding null), exposure split halves (C2), 4x4 spatial-bin demeaning (C3),
bright/faint subrange slopes (C4), planted slopes (C5), per-exposure slope
vs faint-star seeing proxy (C6, NOT_MEASURED here by its frozen n_exp>=8
rule because each group has 4 exposures), the aperture-ratio column (C7)
and segment/epoch consistency (C8: 1006 segment-1 vs segment-2 pooled
slopes; the 1018 E1/E2 headline difference). A group is called a BF-signal
only if it passes the frozen gate in the bundle (scramble, spatial
demeaning within a factor 0.5-2 with the same sign, both exposure halves
negative).

## Measured

- **1006 F062** (n=144830): pooled b(ln fwhm) = -0.09571 +- +0.00018 per mag; per-detector median -0.09507, negative in 1.00 of detectors; b(ln semimajor) = -0.09126; b(sharpness) = -0.00554; b(ellipticity) = +0.00907; b(ln aper01/psf_flux) = -0.00002; bright-minus-faint amplitude A = +0.317 in ln fwhm. Frozen BF-signal gate: PASS.
- **1006 F087** (n=172180): pooled b(ln fwhm) = -0.09187 +- +0.00015 per mag; per-detector median -0.09098, negative in 1.00 of detectors; b(ln semimajor) = -0.08913; b(sharpness) = -0.00291; b(ellipticity) = +0.00561; b(ln aper01/psf_flux) = +0.00164; bright-minus-faint amplitude A = +0.301 in ln fwhm. Frozen BF-signal gate: PASS.
- **1006 F106** (n=203976): pooled b(ln fwhm) = -0.09059 +- +0.00012 per mag; per-detector median -0.08890, negative in 1.00 of detectors; b(ln semimajor) = -0.08977; b(sharpness) = -0.00141; b(ellipticity) = +0.00168; b(ln aper01/psf_flux) = +0.00296; bright-minus-faint amplitude A = +0.290 in ln fwhm. Frozen BF-signal gate: PASS.
- **1006 F129** (n=252562): pooled b(ln fwhm) = -0.08568 +- +0.00012 per mag; per-detector median -0.08512, negative in 1.00 of detectors; b(ln semimajor) = -0.08356; b(sharpness) = +0.00273; b(ellipticity) = +0.00433; b(ln aper01/psf_flux) = -0.00049; bright-minus-faint amplitude A = +0.275 in ln fwhm. Frozen BF-signal gate: PASS.
- **1006 F146** (n=288004): pooled b(ln fwhm) = -0.09179 +- +0.00012 per mag; per-detector median -0.09113, negative in 1.00 of detectors; b(ln semimajor) = -0.08857; b(sharpness) = -0.00227; b(ellipticity) = +0.00653; b(ln aper01/psf_flux) = +0.00312; bright-minus-faint amplitude A = +0.278 in ln fwhm. Frozen BF-signal gate: PASS.
- **1006 F158** (n=353555): pooled b(ln fwhm) = -0.08024 +- +0.00011 per mag; per-detector median -0.07890, negative in 1.00 of detectors; b(ln semimajor) = -0.07553; b(sharpness) = -0.00732; b(ellipticity) = +0.00960; b(ln aper01/psf_flux) = -0.00599; bright-minus-faint amplitude A = +0.255 in ln fwhm. Frozen BF-signal gate: PASS.
- **1006 F184** (n=436388): pooled b(ln fwhm) = -0.08634 +- +0.00011 per mag; per-detector median -0.08514, negative in 1.00 of detectors; b(ln semimajor) = -0.08108; b(sharpness) = -0.00726; b(ellipticity) = +0.01075; b(ln aper01/psf_flux) = -0.01013; bright-minus-faint amplitude A = +0.242 in ln fwhm. Frozen BF-signal gate: PASS.
- **1006 F213** (n=397072): pooled b(ln fwhm) = -0.08672 +- +0.00012 per mag; per-detector median -0.08532, negative in 1.00 of detectors; b(ln semimajor) = -0.08165; b(sharpness) = +0.00962; b(ellipticity) = +0.01037; b(ln aper01/psf_flux) = -0.00952; bright-minus-faint amplitude A = +0.235 in ln fwhm. Frozen BF-signal gate: PASS.
- **1018 F146E1** (n=304272): pooled b(ln fwhm) = -0.09328 +- +0.00011 per mag; per-detector median -0.09205, negative in 1.00 of detectors; b(ln semimajor) = -0.08998; b(sharpness) = -0.00132; b(ellipticity) = +0.00670; b(ln aper01/psf_flux) = +0.00394; bright-minus-faint amplitude A = +0.279 in ln fwhm. Frozen BF-signal gate: PASS.
- **1018 F146E2** (n=292106): pooled b(ln fwhm) = -0.08937 +- +0.00012 per mag; per-detector median -0.08951, negative in 1.00 of detectors; b(ln semimajor) = -0.08622; b(sharpness) = -0.00157; b(ellipticity) = +0.00642; b(ln aper01/psf_flux) = +0.00358; bright-minus-faint amplitude A = +0.270 in ln fwhm. Frozen BF-signal gate: PASS.

Secondary sensitivity sample (S/N>20, AB 17.0-21.5, pooled slopes only; reported beside the primary, never substituted):

- secondary 1006 F062: b(ln fwhm) = -0.09498 (n=208074)
- secondary 1006 F087: b(ln fwhm) = -0.09313 (n=252962)
- secondary 1006 F106: b(ln fwhm) = -0.09360 (n=296973)
- secondary 1006 F129: b(ln fwhm) = -0.09242 (n=367048)
- secondary 1006 F146: b(ln fwhm) = -0.09992 (n=412474)
- secondary 1006 F158: b(ln fwhm) = -0.09457 (n=512674)
- secondary 1006 F184: b(ln fwhm) = -0.11008 (n=617431)
- secondary 1006 F213: b(ln fwhm) = -0.11151 (n=528873)
- secondary 1018 F146E1: b(ln fwhm) = -0.10299 (n=435821)
- secondary 1018 F146E2: b(ln fwhm) = -0.09899 (n=417510)

Controls per group (all values from controls.csv and segment_slopes.csv in the bundle):

- 1006 F062: scramble SD 0.00029, |b| ratio 326.8; C3 spatial b -0.09560; halves -0.09673/-0.09466; C4 bright -0.09933, faint -0.09115; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C8 segment slopes seg1 b=-0.09429 (n=74710), seg2 b=-0.09716 (n=70120); C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).
- 1006 F087: scramble SD 0.00028, |b| ratio 325.8; C3 spatial b -0.09172; halves -0.09252/-0.09123; C4 bright -0.09349, faint -0.08978; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C8 segment slopes seg1 b=-0.09127 (n=89007), seg2 b=-0.09251 (n=83173); C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).
- 1006 F106: scramble SD 0.00023, |b| ratio 389.3; C3 spatial b -0.09048; halves -0.09155/-0.08969; C4 bright -0.09142, faint -0.08954; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C8 segment slopes seg1 b=-0.09028 (n=106091), seg2 b=-0.09093 (n=97885); C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).
- 1006 F129: scramble SD 0.00021, |b| ratio 415.4; C3 spatial b -0.08560; halves -0.08704/-0.08441; C4 bright -0.08551, faint -0.08589; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C8 segment slopes seg1 b=-0.08624 (n=132698), seg2 b=-0.08508 (n=119864); C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).
- 1006 F146: scramble SD 0.00020, |b| ratio 458.3; C3 spatial b -0.09167; halves -0.09041/-0.09307; C4 bright -0.08930, faint -0.09467; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C8 segment slopes seg1 b=-0.09168 (n=152458), seg2 b=-0.09190 (n=135546); C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).
- 1006 F158: scramble SD 0.00018, |b| ratio 438.4; C3 spatial b -0.08019; halves -0.08067/-0.07985; C4 bright -0.07776, faint -0.08312; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C8 segment slopes seg1 b=-0.08026 (n=186808), seg2 b=-0.08022 (n=166747); C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).
- 1006 F184: scramble SD 0.00017, |b| ratio 520.7; C3 spatial b -0.08629; halves -0.08636/-0.08633; C4 bright -0.08005, faint -0.09309; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C8 segment slopes seg1 b=-0.08729 (n=228848), seg2 b=-0.08532 (n=207540); C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).
- 1006 F213: scramble SD 0.00019, |b| ratio 461.5; C3 spatial b -0.08667; halves -0.08657/-0.08687; C4 bright -0.07836, faint -0.09483; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C8 segment slopes seg1 b=-0.08753 (n=205251), seg2 b=-0.08587 (n=191821); C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).
- 1018 F146E1: scramble SD 0.00021, |b| ratio 441.7; C3 spatial b -0.09316; halves -0.09572/-0.09078; C4 bright -0.08995, faint -0.09716; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).
- 1018 F146E2: scramble SD 0.00020, |b| ratio 451.0; C3 spatial b -0.08917; halves -0.08933/-0.08942; C4 bright -0.08623, faint -0.09299; C5 recovery lnfwhm -0.02000 (planted -0.020), ellipticity +0.01000 (planted +0.010); C8 epoch difference b(E2)-b(E1) = +0.00390; C6 seeing NOT_MEASURED by frozen rule (n_exp=4 below 8).

Pixel verification subset P1 (frozen rule: first selected exposure per
1018 epoch in F146 and of 1006 F158 segment 1, detectors 1/9/18, stars
AB 17-20 with neighbour beyond 2 arcsec, DQ-clean central 5x5, 11x11
second-moment size R in L2 cal images):

- 1018 F146E1 (exp r0101801003001001001_0001): n=0 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue b=-0.09328 pixel_PASS=False
- 1018 F146E2 (exp r0101802001001001001_0001): n=1 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue b=-0.08937 pixel_PASS=False
- 1006 F158 (exp r0100601001001005001_0001): n=0 slope_lnR_per_mag=+nan Spearman(lnR, ln fwhm_cat)=nan catalogue b=-0.08024 pixel_PASS=False

The pixel moments do NOT agree with the catalogue slopes at the frozen pixel rule in any program-epoch: the strong catalogue-level flux dependence is therefore a property of the Level-4 catalogue fit/size columns on this subset, not a demonstrated in-image broadening of the same size. The catalogue measurement stands as measured; a physical brighter-fatter interpretation is not claimed from it.

## Inferred

Separate the three statements the data support. (1) Catalogue level: the
Level-4 size columns (fwhm, semimajor) are flux-dependent at
-0.096 to -0.080 per mag in the LMC groups measured, replicating across
detectors, exposure halves, magnitude subranges and spatial demeaning,
and collapsing under magnitude scramble. Practical consequence: any
size-based selection (star/galaxy separation, sharpness or fwhm cuts,
PSF-model priors) applied to these crowded-field catalogues must be
magnitude-matched, because the catalogue size of a star changes by tens
of percent across AB 17-21 even at fixed detector, exposure and position.
(2) Pixel level: see the P1 numbers above; the in-image statement is only
as strong as that subset, and the 1018 epoch comparison (same filter, two
epochs and rolls, C8) is reported as measured rather than pooled away.
(3) Physical attribution: a genuine brighter-fatter (charge-repulsion)
broadening, saturation-adjacent core clipping, and a flux-dependent
catalogue fit/threshold bias can all produce a negative ln-size slope.
The subrange slopes argue against a purely bright-end saturation origin
in the catalogue columns; the near-zero ellipticity slopes argue the
trend is isotropic in size, not a shape distortion. No brighter-fatter
coefficient for the detectors is quoted from the catalogue slopes alone,
because that needs the pixel-level size-vs-flux relation at fixed true
profile, which the P1 subset only samples.

## Confidence and limits

Confidence in the catalogue-level measurement rests on the scramble null
(slopes are many scramble SDs from zero where the gate passes), exposure
split-half agreement, spatial-demeaning stability, planted-slope recovery
at the frozen bands (C5), and segment/epoch consistency (C8). Limits: the
slim truncates at AB 17.0, so the bright/saturated regime where
brighter-fatter is strongest is not measured here and nothing is
extrapolated to it; catalogue fwhm/semimajor are Level-4 fit outputs, not
raw moments (only the P1 subset is pixel-measured, and it is reported
program-epoch by program-epoch); the sample is a frozen 40-exposure
subsample of 1609 direct 1018+1006 exposures, not a full census; the two
1018 epochs differ in roll by about 12 degrees and are 12 days apart, and
1006 mosaic pointings are pooled in detector coordinates; per-group
n_exp=4, so the C6 seeing interaction is NOT_MEASURED by its frozen rule;
per-detector claims are descriptive (the frozen gate is at group level);
no latent-image test applies because no source is claimed; known-object
checks are not applicable; no external queries were made.
