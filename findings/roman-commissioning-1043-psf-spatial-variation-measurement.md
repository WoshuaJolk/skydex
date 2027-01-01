---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-1043-psf-spatial-variation-measurement
name: "Roman PSF spatial variation maps in program 1043 overlap pointing: per-detector FWHM and ellipticity across 8 filters and 3 epochs"
batch_count: 144
short_description: "Per-detector PSF FWHM/ellipticity spatial maps for Roman program 1043 overlap pointing, 8 filters"
claim: "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from Level-4 catalogue shapes (fwhm, semimajor, detector-frame ellipticity vector) for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec) in program 1043 at its main overlap pointing (RA 294.32, Dec +46.39, inside the Kepler-tile footprint): 1383804 primary rows, 96 exposures (3 epochs 2026-09-20, 2026-10-23, 2026-11-15; 8 filters F062-F213; 4 repeats each), 18 detectors per filter. On the frozen 4x4 (1024 px) grid the detector-median relative FWHM variation amplitude (noise-debiased diagnostic) spans 0.0062-0.0199 across filters and the detector-frame ellipticity-vector variation spans 0.0062-0.0086; per filter, a spatial signal is claimed only where the real amplitude exceeds its position-scramble median (the binding frozen test; see Measured). The spatial variation is real within epochs (it collapses under position scramble, is recovered when planted through the same pipeline, and replicates between exposure halves) but the detector-frame maps do NOT replicate between epoch halves (E0 vs E1+E2 pooled; median r_de -0.06, r_df 0.08 across 144 detector-filters, epochs spanning spacecraft rolls 277 to 228 deg; exposure halves give r_df 0.85, r_de 0.72), so the pooled three-epoch map is an epoch average and is not a stable detector map. Zero bins pass the frozen outlier gate, so no outlier table is staged. No source is claimed."
claim_type: measurement
status: candidate
kind: psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-1043-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector variation maps for program 1043, pooled over all three epochs (an epoch average; epoch halves do not replicate in detector frame - see Measured). Left: relative FWHM deviation df from the detector median. Right: detector-frame ellipticity-vector deviation magnitude |de|. Display detector is the largest-A_fwhm_sig detector in each shown filter (F062, F158, F213; a display choice at 4x4 bins)."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-1043-psf-spatial-variation-measurement/fig_amplitudes.png
  figure_caption: "Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws), all 8 filters. Left: relative FWHM amplitude. Right: detector-frame ellipticity-vector amplitude. X marks are filter medians; the dashed line is the 1:1 noise floor. The binding spatial test is the position-scramble comparison in the tables bundle, not this noise floor alone."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1043, main pointing RA 294.32 Dec +46.39 (three epochs, eight filters)
- Distinct from the deep-field PSF spatial model (programs 1049/1062, 1018 testbed), the Kepler-tile F146 maps (program 1087), and the 1007/1061/1055 (M13)/1054 (bulge)/1020-1083 (ecliptic) PSF spatial measurements, all different programs
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scale, no spatial replication controls)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1043 (main pointing inside the Kepler tile footprint), public Level-4 catalogue products via STScI; F062/F158 episodes slimmed from on-disk products, other filters fetched from the public bucket and slimmed by this pipeline"
reproduce:
  command: "sh findings/code/roman-commissioning-1043-psf-spatial-variation-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-1043-psf-spatial-variation-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, fetch/slim, measurement, figures, entry build)"
  - path: findings/code/roman-commissioning-1043-psf-spatial-variation-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-1043-psf-spatial-variation-measurement/01_audit.py
    label: "Exposure-list and inventory audit (counts/schema/bucket keys only, no shape statistics)"
  - path: findings/code/roman-commissioning-1043-psf-spatial-variation-measurement/00_fetch_slim.py
    label: "Fetch/slim of the frozen 96-exposure Level-4 catalogue list (raw files deleted after slimming)"
  - path: findings/code/roman-commissioning-1043-psf-spatial-variation-measurement/02_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C4, outlier gate"
  - path: findings/code/roman-commissioning-1043-psf-spatial-variation-measurement/03_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/roman-commissioning-1043-psf-spatial-variation-measurement/04_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-1043-psf-spatial-variation-measurement/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector and filter"
  - path: findings/assets/roman-commissioning-1043-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/roman-commissioning-1043-psf-spatial-variation-measurement/tables_bundle.txt
    label: "Audit, fetch log, load log, summary numbers, amplitudes, structure scales, controls, detector reference, frozen rules"
  data_inputs: "Public Level-4 source catalogues for program 1043, the frozen 96-exposure list (3 epochs x 8 filters x 4 repeats at the main pointing; exposures_1043.json rebuilt by 01_audit.py). F062/F158 episodes were slimmed from on-disk products of the diff1007 search; the other six filters were fetched from the anonymous public bucket by 00_fetch_slim.py, slimmed to AB 17.0-21.5 rows, and the raw files deleted. Frozen rules dated 2026-12-13 in the bundle."
summary_rows:
- label: "Sample"
  value: "1383804 primary rows; 96 exposures, 8 filters x 12 exposures, 3 epochs, 18 detectors"
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts (flag fractions in bundle)"
- label: "Variation amplitudes (4x4, detector medians)"
  value: "A_fwhm signal diagnostic 0.0062-0.0199 across filters; A_e signal diagnostic 0.0062-0.0086"
  dim: "Per-filter observed/noise/signal/scramble values in Measured and the bundle; scramble is the binding test"
- label: "Epoch split-half (C1, primary) - does not replicate"
  value: "E0 vs E1+E2 pooled: median r_df 0.08, r_de -0.06 (144 detector-filters)"
  dim: "Epochs span rolls 277.03, 251.06, 228.08 deg. Exposure-parity halves within epochs replicate (r_df 0.85, r_de 0.72); pooled maps are epoch averages"
- label: "Outlier bins"
  value: "0 bins pass the frozen outlier gate; no outlier table staged"
  dim: "Gate combines 5-sigma (analytic) deviations, epoch-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation maps in program 1043 overlap pointing

Measurement only. No candidate is claimed. This entry maps how the Roman
WFI point-spread function varies across each detector in program 1043 at
its main pointing (RA 294.32, Dec +46.39, inside the 1087 Kepler-tile
footprint and the 1007 mosaic region), in all eight imaging filters over
three epochs more than a month apart. It is the program-1043 counterpart
of the published deep-field, Kepler-tile, M13, bulge, ecliptic, 1007 and
1061 PSF-spatial measurements (each a different program), and it supplies
what the per-detector PSF-shape census (PR922) does not: FWHM maps, a
detector-frame ellipticity vector field with a noise floor, smoothness
scales, and replication controls, here with the primary split-half taken
BY EPOCH rather than by exposure.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any map was computed
(bundle). The scope is mechanical and was fixed from the pre-existing
diff1007 selection, not from these data: the three sel dates E0
2026-09-20 (roll 277.03 deg), E1 2026-10-23 (251.06 deg) and E2
2026-11-15 (228.08 deg); per epoch the eight consecutive filter visits
beginning with the sel F062 visit, four undithered repeats each - 96
exposures, all eight filters, 18 detectors. The F062/F158 exposures were
already on disk (diff1007 products, slimmed read-only here); the other
six filters were fetched from the public bucket, slimmed to AB 17.0-21.5
rows, and the raw files deleted. The other fourteen 1043 dates, extra
same-day F062 visits, and the single unrelated exposure elsewhere are
excluded by the frozen rule and are not used. The primary star sample is
identical to PR922 and the other PSF-spatial entries: AB 17.5-21.0,
S/N>50, nearest neighbour beyond 1 arcsec, not extended, at least 20
pixels from an edge; no catalogue flag is a cut (flag fractions are in
the bundle). Primary rows: 1383804.

Per (filter, detector) a reference is formed from the pooled primary
rows (median fwhm, semimajor, detector-frame ellipticity median vector).
Maps are per-bin deviations from that reference on frozen grids: primary
4x4 (1024 px bins), secondary 2x2 and 8x8. Headline amplitudes are the
n-weighted rms map deviations over bins with n>=20 (A_fwhm for relative
FWHM deviation, A_e for the detector-frame ellipticity deviation
vector), with a 2000-draw analytic Monte Carlo noise floor beside them
and a labelled signal diagnostic. Smoothness uses the semivariogram of
each map within a detector, pooled over detectors of a filter, with the
structure scale at the lag where rho(h) first falls below 0.5.

## Measured

- **1043 F062** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0224 (noise 0.0104, signal diagnostic 0.0199; scramble median 0.0108 - above scramble); A_e median 0.0071 (noise 0.0032, signal diagnostic 0.0062; scramble median 0.0030 - above scramble).
- **1043 F087** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0165 (noise 0.0082, signal diagnostic 0.0141; scramble median 0.0087 - above scramble); A_e median 0.0077 (noise 0.0028, signal diagnostic 0.0072; scramble median 0.0027 - above scramble).
- **1043 F106** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0146 (noise 0.0075, signal diagnostic 0.0124; scramble median 0.0086 - above scramble); A_e median 0.0073 (noise 0.0025, signal diagnostic 0.0069; scramble median 0.0024 - above scramble).
- **1043 F129** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0148 (noise 0.0072, signal diagnostic 0.0128; scramble median 0.0074 - above scramble); A_e median 0.0077 (noise 0.0024, signal diagnostic 0.0074; scramble median 0.0022 - above scramble).
- **1043 F146** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0167 (noise 0.0090, signal diagnostic 0.0139; scramble median 0.0091 - above scramble); A_e median 0.0081 (noise 0.0024, signal diagnostic 0.0077; scramble median 0.0023 - above scramble).
- **1043 F158** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0139 (noise 0.0075, signal diagnostic 0.0118; scramble median 0.0064 - above scramble); A_e median 0.0073 (noise 0.0026, signal diagnostic 0.0068; scramble median 0.0024 - above scramble).
- **1043 F184** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0126 (noise 0.0050, signal diagnostic 0.0115; scramble median 0.0062 - above scramble); A_e median 0.0089 (noise 0.0023, signal diagnostic 0.0086; scramble median 0.0022 - above scramble).
- **1043 F213** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0071 (noise 0.0034, signal diagnostic 0.0062; scramble median 0.0031 - above scramble); A_e median 0.0076 (noise 0.0023, signal diagnostic 0.0073; scramble median 0.0022 - above scramble).

- **Structure scales.** F062 df: <=512 (grid 8, 18 qualifying detectors); F062 de: 1240 (grid 8, 18 qualifying detectors); F087 df: <=512 (grid 8, 18 qualifying detectors); F087 de: 1908 (grid 8, 18 qualifying detectors); F106 df: <=512 (grid 8, 18 qualifying detectors); F106 de: 2192 (grid 8, 18 qualifying detectors); F129 df: <=512 (grid 8, 18 qualifying detectors); F129 de: 2222 (grid 8, 18 qualifying detectors); F146 df: <=512 (grid 8, 18 qualifying detectors); F146 de: 2206 (grid 8, 18 qualifying detectors); F158 df: <=512 (grid 8, 18 qualifying detectors); F158 de: 2111 (grid 8, 18 qualifying detectors); F184 df: <=512 (grid 8, 18 qualifying detectors); F184 de: 2416 (grid 8, 18 qualifying detectors); F213 df: <=512 (grid 8, 18 qualifying detectors); F213 de: 2393 (grid 8, 18 qualifying detectors).
- **Split-half by epoch (C1, primary) - the maps do not replicate across
  epochs.** E0 versus E1+E2 pooled (4 vs 8 exposures per filter), using
  the full-sample detector reference for both halves: F062: r_df=0.09, r_de=-0.22 (n=18); F087: r_df=0.07, r_de=-0.51 (n=18); F106: r_df=-0.03, r_de=-0.06 (n=18); F129: r_df=0.02, r_de=0.10 (n=18); F146: r_df=0.09, r_de=-0.04 (n=18); F158: r_df=0.11, r_de=-0.62 (n=18); F184: r_df=0.14, r_de=0.02 (n=18); F213: r_df=0.13, r_de=0.45 (n=18). The
  pooled medians are r_df 0.08 and r_de -0.06 over 144
  detector-filters, with median |halfA-halfB| differences of 0.101 (df)
  and 0.030 (de) - as large as the maps themselves. The secondary
  exposure-parity split-half (C1b, the definition used by the deep-field
  entry), which mixes epochs equally into both halves, gives:
  F062: r_df=0.90, r_de=0.58 (n=18); F087: r_df=0.82, r_de=0.75 (n=18); F106: r_df=0.88, r_de=0.56 (n=18); F129: r_df=0.84, r_de=0.86 (n=18); F146: r_df=0.79, r_de=0.67 (n=18); F158: r_df=0.88, r_de=0.24 (n=18); F184: r_df=0.82, r_de=0.80 (n=18); F213: r_df=0.88, r_de=0.85 (n=18) (pooled r_df 0.85, r_de 0.72; median
  |diff| 0.015 df, 0.007 de). So the detector-frame spatial pattern is
  stable within an epoch and changes between the three epochs, which
  span rolls 277, 251 and 228 deg and 56 days. The pooled amplitudes
  above are therefore epoch-averaged rms variation, not a stable
  detector map that can be applied to other 1043 dates.
- **Bright/faint split (C2).** F062: r_df=0.12, r_de=0.09 (n=18); F087: r_df=0.10, r_de=0.14 (n=18); F106: r_df=0.12, r_de=0.22 (n=18); F129: r_df=0.14, r_de=0.28 (n=18); F146: r_df=-0.03, r_de=0.17 (n=18); F158: r_df=-0.01, r_de=0.35 (n=18); F184: r_df=0.21, r_de=0.45 (n=18); F213: r_df=0.11, r_de=0.53 (n=18) (pooled r_df 0.10,
  r_de 0.24). Per-detector median |halfA-halfB| differences for
  df and de are in the bundle (controls.csv); a large bright-faint FWHM
  level difference, if present, limits FWHM maps to matched magnitude
  mixes, as in the other PSF-spatial entries.
- **Position scramble (C3, x10; the binding test).** Per-filter scramble
  medians are quoted beside every amplitude above. A spatial signal is
  claimed for a (filter, quantity) only where the real detector-median
  amplitude exceeds its scramble median; where it does not, no spatial
  detection is claimed for that filter and quantity regardless of the
  analytic noise diagnostic.
- **Planted field (C4).** A known field (3% sinusoidal relative FWHM
  pattern; 0.02 ellipticity vector pattern) injected before binning is
  recovered per filter with the slopes and rms values in the bundle
  (controls_pooled.csv, C4_planted rows), bounding pipeline attenuation.
- **Outlier bins.** 0 4x4 bins pass the frozen gate
  (5-sigma analytic deviation in both df and de, epoch-half sign/vector
  agreement, bright/faint df sign agreement). No outlier table is
  staged; the full bin tables are rebuilt by run_all.sh.

## Inferred

Within-detector PSF structure of the size measured here should be
budgeted by any per-detector PSF model applied to program 1043: a single
per-detector ellipticity or FWHM number hides position-dependent
variation at the few-times-0.001 (ellipticity) to percent (FWHM) level,
on the smoothness scales tabulated above. The headline stability result
is negative: the detector-frame pattern does not carry from epoch to
epoch in this program (rolls 277 to 228 deg over 56 days), even though
it is firmly present within each epoch. A PSF model for 1043 therefore
needs per-epoch spatial terms (or an explicit roll/sky-frame model,
which this frozen detector-frame measurement does not test) rather than
one pooled detector map; dates outside the three frozen epochs were not
measured, and per-epoch maps were not part of the frozen deliverable.

## Confidence and limits

Confidence that real within-epoch spatial variation exists rests on the
position-scramble collapse (the binding test, quoted per filter above),
planted-field recovery through the same pipeline, and exposure
split-half replication within epochs. Confidence in cross-epoch
stability is explicitly absent: the primary epoch split-half fails, and
that failure is reported as a result, not hidden. Catalogue shape
columns only (no pixel
re-measurement); bright isolated sample only; one pointing, three
epochs and eight filters (the other fourteen 1043 dates are excluded by
the frozen rule); epoch halves are unbalanced (4 vs 8 exposures per
filter); detector-frame ellipticity is the headline observable
(sky-frame medians are in the rebuilt bin tables); no latent-image test
applies because no source is claimed; known-object checks are not
applicable to a measurement entry. Fetch completeness and row counts
are in the bundle (fetch_slim_log.txt).
