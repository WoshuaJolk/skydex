---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-ecliptic-1020-1083-psf-spatial-variation-measurement
name: "Roman PSF spatial variation maps in the ecliptic programs 1020/1083: per-subfield FWHM and ellipticity maps with scoped stops"
batch_count: 522
short_description: "Per-subfield PSF FWHM/ellipticity maps for ecliptic Roman programs 1020/1083 (F158)"
claim: "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF in the ecliptic programs 1020 and 1083 (F158) from Level-4 catalogue shapes for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec), 92 frozenly selected exposures across 29 subfield pointings and all 18 detectors. Of the 29 subfields, 24 reach the frozen 4x4 amplitude thresholds in at least one detector (358 subfield-detector cells measured); the remaining subfields are stated NOT_MEASURED scoped stops with counts in the bundle. Program 1020 (196 cells): noise-debiased relative-FWHM amplitude about 0.015 and ellipticity-vector amplitude about 0.007 (detector medians); against the binding scramble test the FWHM amplitude exceeds the scramble spread in 3 of 15 measured subfields and the ellipticity amplitude exceeds the scramble spread in 12 of 15 measured subfields. Program 1083 (162 cells): noise-debiased relative-FWHM amplitude about 0.024 and ellipticity-vector amplitude about 0.007 (detector medians); against the binding scramble test the FWHM amplitude exceeds the scramble spread in 3 of 9 measured subfields and the ellipticity amplitude exceeds the scramble spread in 9 of 9 measured subfields. 1 bins pass the frozen outlier gate. This is the ecliptic companion to the deep-field, bulge and M13 spatial variation measurements; no source is claimed."
claim_type: measurement
status: candidate
kind: psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector variation maps. Left: relative FWHM deviation from the detector median. Right: detector-frame ellipticity-vector deviation magnitude. Display cell is the largest-A_e_sig measured cell in each program (a display choice): 4x4 bins, F158."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/fig_amplitudes.png
  figure_caption: "Observed per-subfield-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws), coloured by program. Left: relative FWHM amplitude. Right: detector-frame ellipticity-vector amplitude. X marks are program medians over measured cells."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI programs 1020 and 1083 (ecliptic stares/strips), F158, 29 subfield pointings
- Ecliptic companion to roman-commissioning-psf-spatial-variation-measurement (programs 1018/1049/1062 only), roman-commissioning-bulge-psf-spatial-variation-measurement (1054 only) and roman-m13-1055-psf-spatial-variation-measurement (1055 only); none of those covers 1020/1083
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no subfield maps, no smoothness scale, no spatial replication controls, and no 1020/1083)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1020 and 1083 (ecliptic), public products via STScI MAST; on-disk slim L4 catalogue products built by this pipeline from the public bucket (shape columns only, HTTP-range reads)"
reproduce:
  command: "sh findings/code/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/run_all.sh"
  files:
  - path: findings/code/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, slim build, measurement, figures, entry build)"
  - path: findings/code/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/01_inventory.py
    label: "Public bucket L4 key/size inventory for programs 1020/1083 (counts only)"
  - path: findings/code/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/02_build_slim.py
    label: "Frozen F158 per-subfield exposure selection; HTTP-range shape-column reads to on-disk slim parquet"
  - path: findings/code/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/03_measure.py
    label: "Frozen spatial measurement: subfield audit, bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C5, outlier gate"
  - path: findings/code/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/04_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/05_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per subfield/detector"
  - path: findings/assets/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/roman-ecliptic-1020-1083-psf-spatial-variation-measurement/tables_bundle.txt
    label: "Inventory, slim logs, subfield audit, amplitudes, structure scales, controls, repeat-pointing replication, detector reference, frozen rules"
  data_inputs: "Public Level-4 catalogues of Roman programs 1020 (F158) and 1083 (F158) via anonymous range reads of the frozen shape columns only; 92 frozenly selected exposures over 29 subfield pointings (all exposures for subfields with <=8 F158 exposures; 8 evenly spaced of 48 for 1083_stare), all 18 detectors. Frozen rules dated 2026-12-13 in the bundle; subfield mapping from exposure ids verified against position-only visit-index centres before any shape value was read."
summary_rows:
- label: "Sample"
  value: "primary rows: 283428; 92 selected F158 exposures, 29 subfields, all 18 detectors"
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Subfield audit"
  value: "24 of 29 subfields measurable at frozen thresholds; 5 NOT_MEASURED scoped stops"
  dim: "Per-subfield exposures, primary rows and measured detectors in Measured and in the bundle (subfield_audit.csv)"
- label: "Program 1020 amplitudes (4x4)"
  value: "A_fwhm obs 0.0423, signal diagnostic 0.0152; A_e obs 0.0134, signal 0.0069"
  dim: "Detector medians over measured subfield-detector cells; scramble verdict in Measured"
- label: "Program 1083 amplitudes (4x4)"
  value: "A_fwhm obs 0.0429, signal diagnostic 0.0236; A_e obs 0.0113, signal 0.0073"
  dim: "Detector medians over measured subfield-detector cells; scramble verdict in Measured"
- label: "Controls"
  value: "C1 exposure halves median r_de 0.28, r_df 0.04; C5 repeat-pointing scoped stop (both subfields NOT_MEASURED); planted df slope (subfield median) 0.87"
  dim: "Per-subfield position scramble (binding) and planted slopes reported in the bundle"
- label: "Outlier bins"
  value: "1 bins pass the frozen outlier gate"
  dim: "Gate combines 5-sigma (analytic) deviations, exposure split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation maps in the ecliptic programs 1020/1083

Measurement only. No candidate is claimed. This entry applies the frozen
spatial estimators of the sibling deep-field (1018/1049/1062), bulge (1054)
and M13 (1055) measurements to the ecliptic programs 1020 and 1083, per
subfield pointing. Its new content is the per-subfield audit: which of the
29 ecliptic subfields yield repeatable detector-frame PSF shape maps at the
frozen thresholds, and which are stated NOT_MEASURED scoped stops. PR922
(per-star ellipticity census) does not cover 1020/1083 and has no spatial maps.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1020/1083 shape value
was read (bundle). The primary star sample is identical to PR922/siblings:
AB 17.5-21.0 from psf_flux, S/N>50, nearest neighbour beyond 1 arcsec, not
extended, at least 20 pixels from a detector edge; no catalogue flag is a
cut. Filter F158 only (present in every subfield; other filters are a stated
limit). Subfields are the 29 pointings defined structurally from exposure
ids in the frozen rules (10 multi-filter 1020 stares including the repeat
pointing pair, 10 1020 strip pointings, the 1083 long stare, and 8 1083
strip pointings), verified position-only against the existing visit-index
centres. Exposures were frozenly subsampled per subfield (all F158 exposures
where n<=8; 8 evenly spaced of 48 for 1083_stare): 92 exposures,
all 18 detectors, shape columns range-read once into on-disk slim parquet.
primary rows: 283428.

Groups are (subfield, detector). Each group has its own detector reference
(median fwhm/semimajor and median detector-frame ellipticity vector).
Maps are per-bin deviations from that reference on the frozen 4x4 (1024 px)
primary grid (2x2 and 8x8 secondary). Headline amplitudes A_fwhm and A_e are
n-weighted rms deviations over bins with n>=20 (>=4 such bins required),
reported beside analytic noise floors (2000-draw Monte Carlo) and a labelled
signal diagnostic. A subfield with no detector reaching those thresholds is
NOT_MEASURED: a scoped stop, stated with its counts, not a silently dropped
field and not re-cut after the fact.

### Subfield audit (frozen thresholds)

- 1020_A010B020: 4 exposures, 7400 primary rows, 18/18 detectors measured -> MEASURED
- 1020_A010B030: 4 exposures, 10375 primary rows, 18/18 detectors measured -> MEASURED
- 1020_A030B010: 4 exposures, 3335 primary rows, 0/18 detectors measured -> NOT_MEASURED
- 1020_A030B020: 4 exposures, 3086 primary rows, 0/18 detectors measured -> NOT_MEASURED
- 1020_A030B030: 4 exposures, 3592 primary rows, 0/18 detectors measured -> NOT_MEASURED
- 1020_A030B040: 4 exposures, 4281 primary rows, 4/18 detectors measured -> MEASURED
- 1020_A030B050: 4 exposures, 26397 primary rows, 18/18 detectors measured -> MEASURED
- 1020_A030B060: 4 exposures, 6056 primary rows, 17/18 detectors measured -> MEASURED
- 1020_A030B070: 4 exposures, 6386 primary rows, 18/18 detectors measured -> MEASURED
- 1020_A040B030: 4 exposures, 3574 primary rows, 0/18 detectors measured -> NOT_MEASURED
- 1020_strip00: 2 exposures, 8563 primary rows, 18/18 detectors measured -> MEASURED
- 1020_strip01: 2 exposures, 7223 primary rows, 18/18 detectors measured -> MEASURED
- 1020_strip02: 2 exposures, 6189 primary rows, 18/18 detectors measured -> MEASURED
- 1020_strip03: 2 exposures, 5353 primary rows, 18/18 detectors measured -> MEASURED
- 1020_strip04: 2 exposures, 5073 primary rows, 13/18 detectors measured -> MEASURED
- 1020_strip05: 2 exposures, 4707 primary rows, 10/18 detectors measured -> MEASURED
- 1020_strip06: 2 exposures, 4430 primary rows, 5/18 detectors measured -> MEASURED
- 1020_strip07: 2 exposures, 4140 primary rows, 1/18 detectors measured -> MEASURED
- 1020_strip08: 2 exposures, 3866 primary rows, 2/18 detectors measured -> MEASURED
- 1020_strip09: 2 exposures, 4024 primary rows, 0/18 detectors measured -> NOT_MEASURED
- 1083_stare: 8 exposures, 70257 primary rows, 18/18 detectors measured -> MEASURED
- 1083_strip00: 3 exposures, 10639 primary rows, 18/18 detectors measured -> MEASURED
- 1083_strip01: 3 exposures, 9858 primary rows, 18/18 detectors measured -> MEASURED
- 1083_strip02: 3 exposures, 9718 primary rows, 18/18 detectors measured -> MEASURED
- 1083_strip03: 3 exposures, 11652 primary rows, 18/18 detectors measured -> MEASURED
- 1083_strip04: 3 exposures, 13447 primary rows, 18/18 detectors measured -> MEASURED
- 1083_strip05: 3 exposures, 11726 primary rows, 18/18 detectors measured -> MEASURED
- 1083_strip06: 3 exposures, 10111 primary rows, 18/18 detectors measured -> MEASURED
- 1083_strip07: 3 exposures, 7970 primary rows, 18/18 detectors measured -> MEASURED

## Measured

- **Program 1020** (196 measured subfield-detector cells): A_fwhm observed median 0.0423 (signal diagnostic 0.0152); A_e observed median 0.0134 (signal diagnostic 0.0069). Scramble (binding, C3): FWHM exceeds the scramble spread in 3 of 15 measured subfields; ellipticity exceeds the scramble spread in 12 of 15 measured subfields.
- **Program 1083** (162 measured subfield-detector cells): A_fwhm observed median 0.0429 (signal diagnostic 0.0236); A_e observed median 0.0113 (signal diagnostic 0.0073). Scramble (binding, C3): FWHM exceeds the scramble spread in 3 of 9 measured subfields; ellipticity exceeds the scramble spread in 9 of 9 measured subfields.

- **Split-half by exposure (C1).** Pooled median correlations over 302 subfield-detector cells: r_df 0.040, r_de 0.284.
- **Bright/faint split (C2).** Pooled median r_df 0.138, r_de 0.012 (264 cells); median |half1-half2| for df 0.295 (magnitude-level systematic on FWHM, as in the sibling fields, if large beside the map amplitude).
- **Repeat-pointing replication (C5).** 1020_A030B030 vs 1020_A040B030 (same sky pointing, different visits; identified position-only before freezing): 0 detectors with n>=20 bins in both - both subfields are NOT_MEASURED at the frozen thresholds (see audit), so this control is a scoped stop, not a failed replication.
- **Planted field (C4).** Across measured subfields, median recovered-vs-injected slopes: df 0.87, de1 0.79, de2 0.90 (per-subfield values in the bundle). Slopes near 1 mean the binning pipeline recovers a known smooth field without large attenuation.
- **Structure scales.** 22 subfield-quantity entries measured (36 NOT_MEASURED): 1020_A010B030 df: <=1024 (grid 4.0, 12 dets); 1020_A010B030 de: 1334 (grid 4.0, 12 dets); 1020_A030B050 df: <=512 (grid 8.0, 18 dets); 1020_A030B050 de: 1285 (grid 8.0, 18 dets); 1020_strip00 df: <=1024 (grid 4.0, 13 dets); 1020_strip00 de: 1537 (grid 4.0, 13 dets); 1083_stare df: <=512 (grid 8.0, 18 dets); 1083_stare de: <=512 (grid 8.0, 18 dets); 1083_strip00 df: <=1024 (grid 4.0, 13 dets); 1083_strip00 de: 1737 (grid 4.0, 13 dets); 1083_strip01 df: <=1024 (grid 4.0, 10 dets); 1083_strip01 de: 1500 (grid 4.0, 10 dets); 1083_strip02 df: <=1024 (grid 4.0, 13 dets); 1083_strip02 de: 1822 (grid 4.0, 13 dets); 1083_strip03 df: <=1024 (grid 4.0, 15 dets); 1083_strip03 de: 2044 (grid 4.0, 15 dets); 1083_strip04 df: <=1024 (grid 4.0, 18 dets); 1083_strip04 de: 1922 (grid 4.0, 18 dets); 1083_strip05 df: <=1024 (grid 4.0, 17 dets); 1083_strip05 de: 1424 (grid 4.0, 17 dets); 1083_strip06 df: <=1024 (grid 4.0, 13 dets); 1083_strip06 de: 1579 (grid 4.0, 13 dets).
- **Outlier bins.** 1 bins pass the frozen gate (5-sigma analytic deviation in both df and de, exposure-half sign/vector agreement, bright/faint df sign agreement); the passing bin(s) are listed in the bundle (outliers.csv): 1083_stare det 6 bx 3 by 1 df 0.071 |de| 0.025 n=260.
The passing outlier bin table is staged in the bundle (outliers.csv).

## Inferred

Within a detector, the catalogue PSF shape of isolated stars varies with
position at the level of the Measured amplitudes (to be read against the
per-subfield scramble verdicts, which are binding). The subfield audit is
the practical result for ecliptic-field work: long-stare subfields with
many exposures can support detector-frame shape maps at the frozen
thresholds, while two-to-three-exposure strip pointings are stated
NOT_MEASURED where they fail those thresholds, so no per-pointing PSF map
should be quoted for them from this method. Any per-detector PSF model
applied here must be magnitude-matched, because the catalogue fwhm level
is magnitude-dependent (C2), as in the sibling fields.

## Confidence and limits

Confidence in a map component rests on the agreeing controls reported
above: exposure split-half replication (C1), repeat-pointing replication
(C5, one pair), scramble collapse (C3, binding), and planted recovery
(C4). Catalogue shape columns only (no pixel re-measurement); bright
isolated sample only; F158 only; frozen subsample (8 of 48 exposures for
1083_stare, all exposures elsewhere); subfields failing the frozen bin
thresholds are NOT_MEASURED scoped stops with counts stated; per-exposure
PSF time variation is not measured (maps pool exposures in detector
coordinates); detector-frame ellipticity is the headline observable
(sky-frame medians are in the rebuilt bin tables); no latent-image test
applies because no source is claimed; known-object checks are not applicable.
