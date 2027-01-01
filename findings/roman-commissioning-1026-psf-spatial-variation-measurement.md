---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-1026-psf-spatial-variation-measurement
name: "Roman PSF spatial variation map in program 1026 (F146, single 101 s exposure): per-detector FWHM and ellipticity maps"
batch_count: 18
short_description: "Single-exposure PSF FWHM/ellipticity variation maps for Roman program 1026 F146"
claim: "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from Level-4 catalogue shapes (fwhm, semimajor, detector-frame ellipticity vector) in program 1026, F146, for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec). Program 1026 is a single 101 s exposure (18 detector catalogues of one exposure id), so every map and amplitude is a single-epoch measurement at that epoch only: no temporal variation, stability or drift is measured or claimed, and the split-half control is a within-exposure random row split, not an exposure split. On the frozen 4x4 (1024 px) grid the entry reports, per detector, the relative FWHM and ellipticity-vector variation amplitudes against an analytic noise floor, semivariogram smoothness scales where the frozen qualifying-detector rule is met, and random-split-half, bright/faint, position-scramble and planted-field controls. Crowding is stated; a crowded stratum (0.3-1 arcsec neighbours) is measured as a comparison only. No source is claimed."
claim_type: measurement
status: candidate
kind: program-1026-psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-1026-psf-spatial-variation-measurement/fig_maps.png
    label: "Per-detector variation maps for the single F146 exposure (4x4 bins), all 18 detectors. Top block: relative FWHM deviation from the detector median. Bottom block: detector-frame ellipticity deviation magnitude. Display only; no detector is singled out as a detection."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-1026-psf-spatial-variation-measurement/fig_amplitudes.png
  figure_caption: "Observed per-detector variation amplitudes (4x4 bins, primary isolated sample, single exposure) against the analytic noise-only floor (Monte Carlo, 2000 draws). X is the detector median. Detectors below the frozen bin-count/row thresholds are absent by design."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1026 (CAR-174: Dark Attenuation), F146, single exposure r0102601001001001001_0001 (101.19905 s, 2026-10-23T04:04:00.853 to 2026-10-23T04:05:45.215 UTC), 18 detector catalogues
- Distinct from roman-commissioning-psf-spatial-variation-measurement (deep fields 1049/1062 + 1018 testbed, pooled per program) and from the bulge 1054 per-subfield entry: this entry is program 1026 only and single-epoch by construction
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scales, no spatial replication controls)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1026 (CAR-174: Dark Attenuation), public products via STScI MAST public bucket; the 18 F146 Level-4 catalogues of the single exposure were slimmed locally, raw files deleted"
reproduce:
  command: "sh findings/code/roman-commissioning-1026-psf-spatial-variation-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-1026-psf-spatial-variation-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, fetch/slim the 18 catalogues, measurement, figures, entry build)"
  - path: findings/code/roman-commissioning-1026-psf-spatial-variation-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-1026-psf-spatial-variation-measurement/01_fetch.py
    label: "Bucket listing verifying exactly one F146 exposure / 18 detector files, sequential download and slimming of the L4 catalogues, header metadata record"
  - path: findings/code/roman-commissioning-1026-psf-spatial-variation-measurement/02_measure.py
    label: "Frozen single-epoch measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C5 (C1 is a within-exposure random split-half), crowding strata, outlier gate"
  - path: findings/code/roman-commissioning-1026-psf-spatial-variation-measurement/03_figures.py
    label: "Amplitude-vs-noise figure and all-detector variation maps for the single exposure"
  - path: findings/code/roman-commissioning-1026-psf-spatial-variation-measurement/04_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-1026-psf-spatial-variation-measurement/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector (single exposure)"
  - path: findings/assets/roman-commissioning-1026-psf-spatial-variation-measurement/fig_maps.png
    label: "All-detector FWHM and ellipticity variation maps (single exposure)"
  - path: findings/assets/roman-commissioning-1026-psf-spatial-variation-measurement/tables_bundle.txt
    label: "Inventory and header, fetch/load logs, summary numbers, crowding strata, amplitudes (primary and crowded), structure scales, controls, detector reference, frozen rules"
  data_inputs: "Public STScI bucket roman/public/1026/L4 F146 _cat.parquet files: the 18 detector catalogues of the single exposure r0102601001001001001_0001 (inventory in bundle). No other downloads. Frozen rules dated 2026-12-13 in the bundle; amendments, if any, are dated there."
summary_rows:
- label: "Sample"
  value: "primary rows: 10183; single exposure r0102601001001001001_0001, F146 only"
  dim: "Primary: AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Epoch (single)"
  value: "101.19905 s, 2026-10-23T04:04:00.853 to 2026-10-23T04:05:45.215 UTC; one exposure only, no temporal measurement"
  dim: "Program 1026 has one exposure; maps describe this epoch only"
- label: "Variation amplitudes"
  value: "18 of 18 detectors reach the frozen thresholds (>=4 bins with n>=20 and >=200 primary rows). Detector medians: A_fwhm 0.0437 (analytic noise 0.0393, signal diagnostic 0.0180); A_e 0.0128 (noise 0.0103, diagnostic 0.0077); A_semi 0.0474; df range median 0.1548."
  dim: "Detector medians, 4x4 bins n>=20; see Measured for noise floors and scramble comparison"
- label: "Controls"
  value: "C1 within-exposure random split-half: median r_df=0.10, r_de=0.31 (median |half1-half2| df=0.0540, de=0.0146; 18 detectors)"
  dim: "Position scramble (C3) is the binding spatial test; planted-field slopes (C4) in Measured"
- label: "Outlier bins"
  value: "0 bins pass the frozen outlier gate; no outlier table staged"
  dim: "Gate combines 5-sigma analytic deviations, random split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation map in program 1026 (F146, single exposure)

Measurement only. No candidate is claimed. Program 1026 consists of a
single 101 s F146 exposure, so this entry is a single-epoch map set: it
describes the catalogue PSF shapes at that one epoch (header in the
bundle: exposure r0102601001001001001_0001, 2026-10-23T04:04:00.853 to 2026-10-23T04:05:45.215 UTC) and makes no temporal
claim of any kind - no stability, drift or change across epochs is
measured, and none can be from one exposure. The deep-field and bulge
spatial entries pool multiple exposures; this entry cannot, and its
split-half control is therefore a within-exposure random row split
(seed frozen before measurement), which tests within-epoch noise only.
PR922 measured the per-star ellipticity locus per detector; it did not
map FWHM across a detector, did not build a detector-frame ellipticity
vector field with a noise floor, did not measure smoothness scales, and
did not test spatial replication.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1026 shape statistic
was computed (bundle). Inputs are the public Level-4 F146 catalogues of
the one program-1026 exposure (18 detector files; the bucket listing in
the fetch log verifies exactly one exposure id), slimmed locally to
shape columns (raw files deleted). The primary star sample is identical
to the deep-field and bulge entries for comparability: AB 17.5-21.0 from
psf_flux, S/N>50, nearest neighbour beyond 1 arcsec, not extended, at
least 20 pixels from a detector edge; no catalogue flag is a cut.

Crowding for this field: 10401 loose rows, median nn 2.64 arcsec; nn>1 arcsec 10183, 0.3-1 arcsec 218, <=0.3 arcsec 0. The headline maps use the
isolated primary sample above; a crowded stratum (0.3-1 arcsec
neighbours, same other cuts) is measured as comparison C5 only, since
blending can move catalogue shapes.

Per detector a reference is formed from primary rows (median fwhm,
semimajor, detector-frame ellipticity median vector). Maps are per-bin
deviations on frozen grids: primary 4x4 (1024 px), secondary 2x2 and
8x8. Headline amplitudes are n-weighted rms map deviations over bins
with n>=20 (cells also need >=200 primary rows): A_fwhm for relative
FWHM deviation and A_e for the detector-frame ellipticity deviation
vector. Noise floors come from a 2000-draw Monte Carlo of bin medians
using analytic MAD-based bin sigmas; headline amplitudes are not
noise-subtracted, and a labelled diagnostic signal amplitude is
reported beside them. Smoothness uses the semivariogram (pooled over
the 18 detectors) with the frozen structure-scale rule.

## Measured

- **Amplitudes.** 18 of 18 detectors reach the frozen thresholds (>=4 bins with n>=20 and >=200 primary rows). Detector medians: A_fwhm 0.0437 (analytic noise 0.0393, signal diagnostic 0.0180); A_e 0.0128 (noise 0.0103, diagnostic 0.0077); A_semi 0.0474; df range median 0.1548. All 18 detectors reach the frozen thresholds.
- **Structure scales.** F146 df: <=1024 (grid 4, 16 qualifying detectors); F146 de: 1690 (grid 4, 16 qualifying detectors).
- **Random split-half within the exposure (C1).** median r_df=0.10, r_de=0.31 (median |half1-half2| df=0.0540, de=0.0146; 18 detectors). This is a
  within-epoch noise replication only; with one exposure there is no
  exposure split and no temporal replication test.
- **Bright/faint split (C2).** median r_df=0.07, r_de=0.15 (median |half1-half2| df=0.3116, de=0.0262; 18 detectors). Any magnitude-level offset in
  the FWHM maps is in the bundle controls table (median absolute half
  differences); FWHM maps should be applied at a matched magnitude mix
  if the bright/faint levels differ.
- **Position scramble (C3, x10).** A_fwhm real median 0.0437 vs position-scramble (x10) 0.0422 (sd 0.0021 across seeds); A_e real 0.0128 vs scramble 0.0096 (sd 0.0004). Where the real amplitude
  is at its scramble level, no spatial detection is claimed for that
  quantity despite the analytic noise diagnostic; the scramble
  comparison is the binding test.
- **Planted field (C4).** df slope 0.66 (rms 0.0440 vs injected truth); de slopes 0.78/0.97 (rms 0.0139). Slopes near 1 validate the
  binning pipeline; low slopes bound the maps.
- **Crowded stratum (C5).** no detector reaches the frozen thresholds in the crowded stratum. Crowded amplitudes are a
  comparison only and are not interpreted as PSF detections.
- **Outlier bins.** 0 4x4 bins pass the frozen gate
  (5-sigma analytic deviation in both df and de, random split-half
  sign/vector agreement, bright/faint df sign agreement).
  No outlier table is staged; full bin tables are rebuilt by run_all.sh.

## Inferred

Within a detector, the catalogue PSF shape varies across the detector at
the level of the amplitudes above at this single epoch; whether that
variation exceeds the binding position-scramble test differs by quantity
(see Measured: the FWHM amplitude must be read against its scramble
level, not only against the analytic noise diagnostic), and the maps
replicate within the epoch (or not) exactly as the random split-half
control states. No cross-epoch replication exists for this program.
Practical consequence, stated cautiously:
catalogue-shape cuts or PSF corrections for this field should use a
local baseline (detector position and magnitude mix matched), not a
single per-detector number. Nothing here constrains how the PSF varied
before or after this exposure; applying these maps to other epochs
would be an assumption, not a measurement.

## Confidence and limits

Confidence rests on the agreeing controls reported above: within-exposure
random split-half replication, scramble collapse, and planted recovery.
Limits: catalogue columns only (no pixel re-measurement); F146 only;
ONE exposure (101.2 s) - single-epoch maps only, no temporal claim;
split-half is within-exposure random, not between exposures; isolated
primary for headline maps (crowded comparison only, blending not
modelled); detector-frame ellipticity is the headline observable
(sky-frame medians in rebuilt bin tables); no latent-image test applies
because no source is claimed; known-object checks are not applicable.
