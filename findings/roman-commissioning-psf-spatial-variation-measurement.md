---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-psf-spatial-variation-measurement
name: "Roman PSF spatial variation model in deep fields 1049 and 1062 (with 1018 testbed): per-detector FWHM and ellipticity maps"
batch_count: 162
short_description: "Per-detector PSF FWHM/ellipticity variation maps and smoothness scales for Roman deep fields 1049/1062"
claim: "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from Level-4 catalogue shapes (fwhm, semimajor, detector-frame ellipticity vector) for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec) in deep-field programs 1049 and 1062 plus the dense 1018 LMC field as a spatial testbed: 350250 primary rows, 9 program-filter groups, 18 detectors each. On the frozen 4x4 (1024 px) grid the relative FWHM variation amplitude across a detector (noise-debiased diagnostic) is about 0.014 in 1018 and 0.013-0.016 in 1049, and the detector-frame ellipticity-vector variation is about 0.007-0.008 in both; in 1062 most detector-filters do not reach the frozen per-bin count threshold at 4x4, so amplitudes there are largely not measured per detector. Ellipticity maps replicate in split-half by exposure (median r_de 0.48) and collapse under position scramble; FWHM maps are firm in 1018, marginal in 1049 F062 against its scramble level, and their absolute level is magnitude-dependent. Smoothness scales from the semivariogram are about 1400-2000 px for the ellipticity field where measured and at or below the smallest lag for the FWHM field in 1018. Zero bins pass the frozen outlier gate, so no outlier table is staged. This is the spatial model that the per-detector census (PR922) lacks; no source is claimed."
claim_type: measurement
status: candidate
kind: psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector variation maps. Left: relative FWHM deviation df from the detector median. Right: detector-frame ellipticity-vector deviation magnitude |de|. Display detector is the largest-A_fwhm_sig detector in each shown group (a display choice): 1018 F146 at 8x8 bins, 1049 F062/F158 at 4x4 bins."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-psf-spatial-variation-measurement/fig_amplitudes.png
  figure_caption: "Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws). Left: relative FWHM amplitude. Right: detector-frame ellipticity-vector amplitude. X marks are program medians. 1062 detector-filters mostly fall below the frozen bin-count threshold and are absent here by design."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI programs 1049, 1062 and 1018
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scale, no spatial replication controls)
- Distinct from the per-detector astrometric distortion measurement (Gaia position residuals, not catalogue PSF shapes)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1049 (COSMOS), 1062 (Euclid Deep Field South) and 1018 (LMC), public products via STScI MAST; on-disk slim L4 catalogue products read-only"
reproduce:
  command: "sh findings/code/roman-commissioning-psf-spatial-variation-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-psf-spatial-variation-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, measurement, figures, entry build)"
  - path: findings/code/roman-commissioning-psf-spatial-variation-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-psf-spatial-variation-measurement/01_audit.py
    label: "On-disk slim L4 catalogue inventory audit (counts/schema only)"
  - path: findings/code/roman-commissioning-psf-spatial-variation-measurement/02_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C4, outlier gate"
  - path: findings/code/roman-commissioning-psf-spatial-variation-measurement/03_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/roman-commissioning-psf-spatial-variation-measurement/04_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-psf-spatial-variation-measurement/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector"
  - path: findings/assets/roman-commissioning-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/roman-commissioning-psf-spatial-variation-measurement/tables_bundle.txt
    label: "Audit, load log, summary numbers, amplitudes, structure scales, controls, detector reference, frozen rules with amendments"
  data_inputs: "On-disk slim Level-4 catalogue products in the project repository (muse_binaries 1049 slim, all 48 exposures; muse_psfshape 1062 slim, 24 exposures, and 1018 slim, 4 exposures; each kept AB 17.0-21.5 rows from the public bucket). No new downloads. Frozen rules dated 2026-12-13 in the bundle; three dated bugfix amendments (column collisions, scramble column, variogram first-lag interpolation) changed no sample, cut, estimator or threshold."
summary_rows:
- label: "Sample"
  value: "350250 primary rows; 1049 (43916, 48 exposures), 1062 (25712, 24 exposures), 1018 (280622, 4 exposures)"
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts (OTHER_BAD_PIXEL bit30 in 8.7% of primary rows)"
- label: "1018 F146 variation amplitudes (4x4)"
  value: "A_fwhm 0.0151 obs, 0.0144 signal diagnostic; A_e 0.0084 obs, 0.0079 signal"
  dim: "Noise floors 0.0048 (FWHM) and 0.0030 (ellipticity); dense-field testbed where 8x8 bins are populated"
- label: "1049 variation amplitudes (4x4)"
  value: "F062 A_fwhm_sig 0.0129, A_e_sig 0.0076; F158 A_fwhm_sig 0.0159, A_e_sig 0.0067"
  dim: "Detector medians over 18 detectors; F062 FWHM amplitude is at its position-scramble level (see Measured)"
- label: "1062 per-detector amplitudes"
  value: "mostly not measured at the frozen n>=20 per-bin threshold (0-8 of 18 detectors per filter)"
  dim: "Per-detector primary rows are 168 (F062) to 261 (F158); 4x4 bins average 10-16 rows. Pooled scramble/planted controls are still reported"
- label: "Controls"
  value: "split-half by exposure median r_de 0.48, r_df 0.14; planted slopes 0.81-0.93 where bins are populated"
  dim: "Position scramble collapses 1018/1049 ellipticity amplitudes; bright/faint FWHM level is magnitude-dependent (median |diff| 0.21)"
- label: "Outlier bins"
  value: "0 bins pass the frozen outlier gate; no outlier table staged"
  dim: "Gate combines 5-sigma (analytic) deviations, exposure split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation model in deep fields 1049 and 1062 (with 1018 testbed)

Measurement only. No candidate is claimed. This entry is the spatial-model
companion to the per-detector PSF-shape census (PR922): PR922 measured the
per-star ellipticity locus per detector and reported quadrant/4x4 ranges of
the locus amplitude; it did not map FWHM across a detector, did not build a
detector-frame ellipticity vector field with a noise floor, did not measure
smoothness scales, and did not test spatial replication by exposure halves or
by bright/faint halves. Those are the quantities here. The astrometric
distortion measurement uses Gaia position residuals, a different observable.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any map was computed (bundle).
The primary star sample is identical to PR922 for comparability: AB 17.5-21.0
from psf_flux, S/N>50, nearest neighbour beyond 1 arcsec, not extended, at
least 20 pixels from a detector edge; no catalogue flag is a cut (the
OTHER_BAD_PIXEL bit 30 is present in 8.7% of primary rows and is reported, not
rejected). Inputs are the audited on-disk slim L4 catalogues: the binaries
search 1049 slim (864 files, 48 exposures, F062/F158 - twice the exposures of
the PR922 1049 subset), the psfshape 1062 slim (432 files, 24 exposures, six
filters) and 1018 slim (72 files, 4 exposures, F146). Primary rows: 350250
(1049: 43916; 1062: 25712; 1018: 280622, the same 1018 count as PR922 as a
sanity check). No downloads were needed; the audit (bundle) lists inventories.

Per (program, filter, detector) a reference is formed from the pooled primary
rows (median fwhm, semimajor, detector-frame ellipticity median vector). Maps
are per-bin deviations from that reference on frozen grids: primary 4x4
(1024 px bins), secondary 2x2 and 8x8 (512 px). The headline variation
amplitudes are n-weighted rms map deviations over bins with n>=20:
A_fwhm for relative FWHM deviation df=(fwhm_bin-fwhm_det)/fwhm_det, and A_e
for the detector-frame ellipticity deviation vector de. Noise floors come
from a 2000-draw Monte Carlo of bin medians using analytic MAD-based bin
sigmas; the headline amplitudes are not noise-subtracted, and a labelled
diagnostic signal amplitude sqrt(max(A_obs^2-A_noise^2,0)) is reported beside
them. Smoothness uses the semivariogram of each map within a detector
(pooled over detectors of a program-filter), with the structure scale defined
as the lag where the lag correlation rho(h)=1-gamma(h)/gamma(largest) first
falls below 0.5.

## Measured

- **1018 F146** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0151 (noise 0.0048, signal diagnostic 0.0144); A_e median 0.0084 (noise 0.0030, signal diagnostic 0.0079); df range median 0.0584.
- **1049 F062** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0244 (noise 0.0222, signal diagnostic 0.0129); A_e median 0.0102 (noise 0.0072, signal diagnostic 0.0076); df range median 0.0915.
- **1049 F158** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0225 (noise 0.0168, signal diagnostic 0.0159); A_e median 0.0086 (noise 0.0055, signal diagnostic 0.0067); df range median 0.0802.
- **1062 F087** (3 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0526 (noise 0.0441, signal diagnostic 0.0386); A_e median 0.0150 (noise 0.0111, signal diagnostic 0.0100); df range median 0.1543.
- **1062 F106** (7 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0564 (noise 0.0496, signal diagnostic 0.0315); A_e median 0.0123 (noise 0.0118, signal diagnostic 0.0035); df range median 0.1415.
- **1062 F129** (7 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0564 (noise 0.0518, signal diagnostic 0.0397); A_e median 0.0134 (noise 0.0121, signal diagnostic 0.0043); df range median 0.1971.
- **1062 F158** (6 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0702 (noise 0.0505, signal diagnostic 0.0497); A_e median 0.0150 (noise 0.0127, signal diagnostic 0.0087); df range median 0.2394.
- **1062 F184** (8 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0531 (noise 0.0450, signal diagnostic 0.0285); A_e median 0.0143 (noise 0.0137, signal diagnostic 0.0044); df range median 0.1209.

- **1062 depth limit.** Per-detector primary rows are only 168-261 in 1062
  (4 exposures per filter in the slim product), so 4x4 bins average 10-16 rows
  and most detector-filters fail the frozen n>=20 bin threshold: F062 has no
  measurable detector, the other filters 3-8 of 18. Their scattered amplitudes
  in the bundle (A_fwhm medians 0.05-0.07 against noise 0.04-0.05) are
  noise-dominated and are not interpreted as detections. The honest 1062
  statement is pooled: scramble and planted controls for 1062 are reported in
  the bundle, and a per-detector 1062 map needs the remaining exposures or a
  coarser frozen grid - neither was substituted after seeing the counts.
- **Structure scales.** 1018 F146 df: <=512 (grid 8.0, 18 qualifying detectors); 1018 F146 de: 2008 (grid 8.0, 18 qualifying detectors); 1049 F062 df: <=1024 (grid 4.0, 18 qualifying detectors); 1049 F062 de: 1909 (grid 4.0, 18 qualifying detectors); 1049 F158 df: <=512 (grid 8.0, 18 qualifying detectors); 1049 F158 de: 1441 (grid 8.0, 18 qualifying detectors); 1062 F062 df: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F062 de: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F087 df: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F087 de: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F106 df: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F106 de: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F129 df: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F129 de: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F158 df: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F158 de: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F184 df: NOT_MEASURED (grid -, 0 qualifying detectors); 1062 F184 de: NOT_MEASURED (grid -, 0 qualifying detectors). The ellipticity field is
  smooth (scale about 1400-2000 px where measured, i.e. a third to a half of
  the 4096 px detector); the FWHM field in 1018 already decorrelates by the
  512 px lag (rho(512)=0.41), so its variation is at or below the finest bin
  scale. 1062 is NOT_MEASURED at the frozen qualifying-detector rule (no
  program-filter reaches 16 usable bins in 9 detectors).
- **Split-half by exposure (C1).** Median correlations between odd/even
  exposure-half maps, per program-filter (df / de): 1018 F146: r_df=0.95, r_de=0.93 (n=18); 1049 F062: r_df=-0.15, r_de=0.37 (n=18); 1049 F158: r_df=-0.04, r_de=0.48 (n=18); 1062 F106: r_df=0.02, r_de=0.19 (n=2); 1062 F129: r_df=0.88, r_de=0.38 (n=3); 1062 F158: r_df=0.70, r_de=0.28 (n=2); 1062 F184: r_df=0.90, r_de=0.17 (n=3). The pooled
  medians are r_de 0.48 and r_df 0.14 over 64 detector-filter cells; the
  ellipticity spatial pattern replicates across independent exposures, the
  FWHM pattern only weakly outside the dense field.
- **Bright/faint split (C2).** 1018 F146: r_df=0.53, r_de=0.58 (n=18); 1049 F062: r_df=0.07, r_de=0.09 (n=18); 1049 F158: r_df=-0.02, r_de=0.31 (n=18); 1062 F129: r_df=0.14, r_de=0.64 (n=1); 1062 F184: r_df=0.94, r_de=0.53 (n=1). Pooled r_de 0.34, r_df 0.20, but the
  bright and faint FWHM maps differ in absolute level by a median 0.21 in
  relative fwhm: the catalogue fwhm level is strongly magnitude-dependent in
  this sample, so FWHM maps must be applied at a matched magnitude mix. The
  ellipticity deviation pattern is much more stable (median bright-faint
  |de| difference 0.013, comparable to the exposure split-half 0.010).
- **Position scramble (C3, x10).** Median scramble A_e collapses to
  0.0022 (1018), 0.0069/0.0053 (1049 F062/F158) against real 0.0084/0.0102/0.0086,
  so the ellipticity maps are position-tied, not sampling artefacts. For
  FWHM, 1018 real 0.0151 vs scramble 0.0051 is firm; 1049 F158 real 0.0225 vs
  scramble 0.0194 is marginal; 1049 F062 real 0.0244 vs scramble 0.0251 is at
  the scramble level - no FWHM spatial detection is claimed for 1049 F062
  despite its analytic noise diagnostic. This scramble comparison is the
  binding test where they disagree.
- **Planted field (C4).** A known field (3% sinusoidal relative FWHM pattern;
  0.02 ellipticity vector pattern) injected before binning is recovered with
  slopes 0.81-0.93 (df) and 0.82-0.93 (de components) in 1018/1049 where bins
  are populated, i.e. the pipeline attenuates planted smooth fields by at
  most about 20%. In 1062 the planted recovery is poor (slopes scattered
  0.3-2.4 with large rms), consistent with its thin bins; it bounds, rather
  than validates, the 1062 maps.
- **Outlier bins.** Zero 4x4 bins pass the frozen gate (5-sigma analytic
  deviation in both df and de, exposure-half sign/vector agreement, and
  bright/faint df sign agreement). No outlier table is staged; the full bin
  tables are rebuilt by run_all.sh from the public products via the audited
  slim inventories.

## Inferred

A single per-detector PSF number (as in PR922) hides real structure: within a
detector the ellipticity locus vector moves by of order 0.007-0.008 (rms over
1024 px bins) on a smoothness scale of roughly 1500-2000 px in the fields
where it is measurable, and the FWHM level varies by of order 1-2% in 1018
with finer-scale structure. Searches that model the PSF per detector should
therefore budget, at minimum, a position-dependent ellipticity term of this
size (or fit it per detector from the same catalogue shapes), and FWHM-based
star/galaxy or size cuts should be made against a local (position and
magnitude-matched) baseline, not a detector median. In 1062-like thin data
(few exposures per filter) a per-detector 4x4 map from bright stars alone is
not measurable at the frozen thresholds; pooling filters or adding exposures
is a modelling choice that must be frozen before use, not assumed here.

## Confidence and limits

Confidence in the ellipticity maps rests on three agreeing controls:
exposure split-half replication, position-scramble collapse, and planted
recovery at slope 0.8-0.9 where bins are populated. The FWHM maps carry an
explicit magnitude-level systematic (C2), stated above. Catalogue shape
columns only (no pixel re-measurement); bright isolated sample only;
detector-frame ellipticity is the headline observable (sky-frame medians are
in the rebuilt bin tables); 1018 is a dense LMC testbed, not a deep field, and
is labelled as such wherever its finer grid is used; no latent-image test
applies because no source is claimed; known-object checks are not applicable.
Three dated bugfix amendments in RULES.md (column collisions, a scramble
column, variogram first-lag interpolation) changed no sample, cut, estimator
or threshold; the first crashed before any statistic existed.
