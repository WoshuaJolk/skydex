---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1007-psf-spatial-variation-measurement
name: "Roman PSF spatial variation maps for program 1007 pointings: per-detector FWHM and ellipticity maps (8 filters)"
batch_count: 288
short_description: "Per-detector PSF FWHM/ellipticity maps for Roman program 1007 (8 filters)"
claim: "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from Level-4 catalogue shapes (fwhm; Tier B also semimajor and detector-frame ellipticity vector) for bright isolated stars (AB 17.5-21.0, S/N>50) in program 1007 only (17 pointings, 8 filters, 544 exposures, one night). Tier A (FWHM; on-disk sibling slim product, which carries no ellipticity or neighbour-distance columns, so the nn>1 arcsec cut cannot be applied there) pools 8950188 primary rows from 544 exposures; Tier B (full shapes incl. nn cut; frozen stride subset of 64/544 exposures, 8 per filter, fetched and slimmed by the pipeline) pools 1022671 primary rows from 64 exposures. On the frozen 4x4 (1024 px) grid the median relative FWHM variation amplitude across detectors is 0.0074 observed (0.0069 signal diagnostic) in Tier A and 0.0102 (0.0062) in Tier B, against position-scramble medians 0.0030 and 0.0089; the Tier B detector-frame ellipticity-vector variation is 0.0079 observed (0.0074 signal diagnostic) against a scramble median 0.0025. Split-half replication, scramble and planted-field controls are reported per tier in the entry and bundle, with the scramble comparison binding where it disagrees with the analytic noise diagnostic. Smoothness scales (Tier A df: 1504, 977, <=512; Tier B de: 2190, 2334, 2352, 2383, 2401, 2410, 2481, 2495; Tier B df: <=512) come from the frozen semivariogram rule. 0 bins pass the frozen Tier B outlier gate, so no outlier table is staged. No per-pointing map is claimed: Tier B covers the 64 stride exposures only (scoped stop stated). Distinct scope from the deep-field, Kepler-tile and M13 PSF spatial measurements and from the per-detector PSF-shape census; no source is claimed."
claim_type: measurement
status: candidate
kind: psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-1007-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector variation maps (4x4 bins, F146). Left column: relative FWHM deviation df from the detector median (Tier A top, Tier B bottom). Right column: detector-frame ellipticity-vector deviation magnitude |de| (Tier B only; the Tier A on-disk product carries no ellipticity columns). Display detector is the largest Tier B F146 A_fwhm_sig detector (a stated display choice)."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1007-psf-spatial-variation-measurement/fig_amplitudes.png
  figure_caption: "Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws). Left: relative FWHM amplitude, Tier A (circles, all on-disk exposures) and Tier B (squares, stride subset), all 8 filters pooled. Right: detector-frame ellipticity-vector amplitude, Tier B only. X marks are tier medians. The position scramble (binding test) is tabulated in the bundle, not plotted."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1007 only (17-pointing mosaic, 8 filters F062-F213, 544 exposures, single night), per (tier,filter,detector)
- Distinct from roman-commissioning-psf-spatial-variation-measurement (deep fields 1049/1062 plus 1018 testbed; no 1007 content)
- Distinct from roman-commissioning-kepler-tile-psf-spatial-variation-measurement (program 1087 F146 only) and roman-m13-1055-psf-spatial-variation-measurement (program 1055)
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus over 1018/1049/1062; no FWHM spatial maps, no smoothness scale, no spatial replication controls)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1007 (17-pointing mosaic, 8 filters), public products via STScI; on-disk sibling muse_1007varnative slim L4 product (Tier A, read-only) and direct L4 catalogues fetched and slimmed by the pipeline for the frozen Tier B stride subset"
reproduce:
  command: "sh findings/code/roman-1007-psf-spatial-variation-measurement/run_all.sh"
  files:
  - path: findings/code/roman-1007-psf-spatial-variation-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, Tier B fetch/slim, measurement, figures, entry build)"
  - path: findings/code/roman-1007-psf-spatial-variation-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-1007-psf-spatial-variation-measurement/01_audit.py
    label: "On-disk Tier A inventory audit and frozen Tier B stride exposure list (counts/schema only)"
  - path: findings/code/roman-1007-psf-spatial-variation-measurement/02_fetch_slim.py
    label: "Fetch frozen stride-subset direct L4 cats from the public bucket, slim to needed columns, delete raws (resumable)"
  - path: findings/code/roman-1007-psf-spatial-variation-measurement/03_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C4, outlier gate"
  - path: findings/code/roman-1007-psf-spatial-variation-measurement/04_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/roman-1007-psf-spatial-variation-measurement/05_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-1007-psf-spatial-variation-measurement/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per tier/filter/detector"
  - path: findings/assets/roman-1007-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps (F146 display cell)"
  - path: findings/assets/roman-1007-psf-spatial-variation-measurement/tables_bundle.txt
    label: "Audit, load and fetch logs, summary numbers, amplitudes, structure scales, variograms, controls, detector reference, frozen rules"
  data_inputs: "Tier A: on-disk sibling slim Level-4 product (work/muse_1007varnative/points_parts, read-only; fwhm/flux/position columns, no ellipticity, no nn_distance; fetch pre-filter snr>=5, sharpness 0.3-1.3 stated). Tier B: direct per-exposure Level-4 cats for the frozen stride subset (per filter sorted indices 0,9,18,27,36,45,54,63; 64/544 exposures), fetched from the public bucket roman/public/1007/L4 and slimmed by 02_fetch_slim.py (raws deleted). Exposure/visit mapping from work/diff1007/exposure_names_1007.csv read-only. No other downloads. Frozen rules dated 2026-12-13 in the bundle."
summary_rows:
- label: "Tier A sample (FWHM, all exposures)"
  value: "8950188 primary rows from 544 on-disk exposures; 144 (filter,detector) cells reach >=4 bins with n>=20 at 4x4"
  dim: "AB 17.5-21.0, S/N>50, not extended, 20 px edge margin; nn cut unavailable on disk (stated); no flag cuts"
- label: "Tier B sample (full shapes, stride subset)"
  value: "1022671 primary rows from 64 exposures; 144 (filter,detector) cells reach >=4 bins with n>=20 at 4x4"
  dim: "8 exposures per filter at sorted indices 0,9,18,27,36,45,54,63, all 18 detectors; fetched/slimmed by pipeline"
- label: "Tier A FWHM variation (4x4, all filters pooled)"
  value: "A_fwhm 0.0074 obs, 0.0069 signal diagnostic; scramble median 0.0030"
  dim: f"Analytic noise floor 0.0027; exposure split-half median r_df 0.96"
- label: "Tier B variation (4x4, all filters pooled)"
  value: "A_fwhm 0.0102 obs (0.0062 signal); A_e 0.0079 obs (0.0074 signal)"
  dim: f"Scramble medians 0.0089 (FWHM), 0.0025 (ellipticity); split-half r_de 0.83"
- label: "Outlier bins"
  value: "0 Tier B bins pass the frozen outlier gate; no outlier table staged"
  dim: "Gate: 5-sigma analytic deviations in df and de, exposure-half and bright/faint sign agreement"
- label: "Structure scales"
  value: "Tier A df: 1504, 977, <=512; Tier B de: 2190, 2334, 2352, 2383, 2401, 2410, 2481, 2495; Tier B df: <=512"
  dim: "Frozen semivariogram rule per (tier,filter); NOT_MEASURED where <9 detectors qualify (see bundle)"
---

# Roman PSF spatial variation maps for program 1007 pointings

Measurement only. No candidate is claimed. This entry applies to program
1007 (17-pointing mosaic, 8 filters, 544 exposures in one night) the
spatial-model measurement previously made for the deep fields, the Kepler
tile and M13: per-detector FWHM and detector-frame ellipticity deviation
maps on frozen grids, noise floors, smoothness scales, and spatial
replication controls. The neighbouring measurements are different scopes
(see identifiers); none contains a 1007 map.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1007 map was computed
(bundle), after a counts/schema-only audit of the on-disk products. The
primary Tier B star sample is identical to the PR922/deep/kepler/m13
measurements for comparability: AB 17.5-21.0 from psf_flux, S/N>50,
nearest neighbour beyond 1 arcsec, not extended, at least 20 pixels from a
detector edge; no catalogue flag is a cut (flag-bit fractions in the
bundle summary). Two frozen tiers, because of what is on disk:

- **Tier A (FWHM, all exposures, on disk).** The sibling
  muse_1007varnative slim L4 product (read-only) carries fwhm, flux and
  positions for all 544 exposures but no ellipticity, orientation,
  semimajor or nn_distance columns, and its fetch pre-filter
  (S/N>=5, sharpness 0.3-1.3, AB 10-27) is inherited. Tier A primary rows
  are the same cuts minus the nn cut, which cannot be applied from this
  product (stated single difference). 8950188 primary rows from 544
  exposures, pooled in detector coordinates per (filter,detector).
- **Tier B (full shapes, frozen subset).** Direct per-exposure L4 cats for
  the stride subset (per filter sorted indices 0,9,18,27,36,45,54,63;
  64 of 544 exposures, all 18 detectors each), fetched by the pipeline,
  slimmed, raws deleted: 1022671 primary rows from 64 exposures. Tier B
  is the only tier with ellipticity-vector maps and the only tier the
  outlier gate applies to; its FWHM map cross-checks Tier A.

Scoped stop, stated: no per-pointing (visit) map is claimed. Maps pool
pointings in detector coordinates; exposures outside the Tier B stride
are Tier-A-only for FWHM and not measured for ellipticity. Per-exposure
Tier B primary counts (8898 to 18964 per stride exposure,
0 with zero) are in the bundle so the weighting is visible.

Per (tier,filter,detector) a reference is formed from pooled primary rows
(median fwhm; Tier B also median semimajor and detector-frame ellipticity
vector). Maps are per-bin deviations from that reference on frozen grids:
primary 4x4 (1024 px), secondary 2x2 and 8x8 (512 px). Headline amplitudes
are n-weighted rms map deviations over bins with n>=20: A_fwhm for relative
FWHM deviation df and A_e for the detector-frame ellipticity deviation
vector de (Tier B). Noise floors come from a 2000-draw Monte Carlo of bin
medians using analytic MAD-based bin sigmas; headline amplitudes are not
noise-subtracted, and a labelled diagnostic signal amplitude
sqrt(max(A_obs^2-A_noise^2,0)) is reported beside them. Smoothness uses
the semivariogram of each map within a detector (pooled over detectors),
structure scale = first lag where rho(h)=1-gamma(h)/gamma(largest) falls
below 0.5. Program 1007 spans one night, so the exposure split-half tests
detector-frame replication across pointings/exposures, not across epochs.

## Measured

- **Tier A FWHM (144 filter-detector cells at 4x4).** A_fwhm
  median 0.0074 (analytic noise 0.0027,
  signal diagnostic 0.0069). Position-scramble (x10)
  pooled median A_fwhm 0.0030: the scramble comparison is the binding
  test where it disagrees with the analytic diagnostic; per-filter scramble
  medians are in the bundle. Exposure split-half median r_df
  0.96; bright/faint
  split-half r_df 0.49
  with median |bright-faint df| difference
  0.2476, so the Tier A
  absolute FWHM level is magnitude-dependent to that extent (same caveat as
  the neighbouring PSF-spatial measurements). The Tier A pooled observed
  amplitude is about 2.5 times its scramble median and replicates
  strongly by exposure (r_df above), so the tile-wide Tier A FWHM variation
  is a firm detection at that level.
- **Tier B FWHM and ellipticity (144 cells at 4x4).** A_fwhm
  median 0.0102 (noise 0.0079,
  signal 0.0062); A_e median 0.0079
  (noise 0.0026, signal 0.0074).
  Scramble pooled medians: A_fwhm 0.0089, A_e 0.0025; the
  ratios of observed to scramble medians are the binding detection test
  per tier and are tabulated per filter in the bundle. Exposure split-half:
  r_df 0.21, r_de
  0.83. Bright/faint:
  r_df 0.31, r_de
  0.28 (differences
  0.2465 df,
  0.0151 de). Per-filter
  observed/scramble ratios: Tier B FWHM 1.1-1.7x across the 8 filters
  (marginal; no firm Tier B FWHM detection is claimed, Tier A is the FWHM
  tier) and Tier B ellipticity 2.5-3.9x (exceeds scramble, and
  replicates by exposure, but the bright/faint ellipticity maps replicate
  weakly as shown, so the Tier B ellipticity pattern is magnitude-mix
  dependent in this subset). Where a scramble ratio is near unity for a
  cell group, this entry does not claim a detection for that group; the
  bundle carries the per-filter numbers.
- **Structure scales.** Tier A df: 1504, 977, <=512; Tier B de: 2190, 2334, 2352, 2383, 2401, 2410, 2481, 2495; Tier B df: <=512. Scales are read from the frozen
  semivariogram rule on the finest qualifying grid; NOT_MEASURED means
  fewer than 9 detectors reached 16 usable bins there.
- **Planted field (C4).** A known field (3% sinusoidal relative FWHM
  pattern; Tier B also a 0.02 ellipticity vector pattern) injected before
  binning is recovered pooled with slope 0.93
  and rms 0.0082 in Tier A, and slope
  0.93 (rms
  0.0110) for df and
  0.81/
  0.90 (rms
  0.0094) for de components in Tier B,
  i.e. pipeline attenuation is measured per tier, not assumed.
- **Outlier bins.** 0 Tier B 4x4 bins pass the frozen gate
  (5-sigma analytic deviation in both df and de, exposure-half sign/vector
  agreement, bright/faint df sign agreement). No outlier table is staged;
  full bin tables are rebuilt by run_all.sh from the audited inputs.

## Inferred

Within-detector PSF structure in program 1007 is quantified per tier
above: the binding (all-exposure, scramble-tested) FWHM variation is the
Tier A level, while the Tier B subset carries the ellipticity-vector
variation at its A_e level, on the structure scales listed. Tier A and
Tier B FWHM scales need not agree: Tier A pools all 544 exposures in
detector coordinates with no nn cut, Tier B pools 64 stride exposures
with the nn cut, so pooling and sample differ by construction. Catalogue
searches in these pointings that model the PSF per detector should budget
a position- and filter-dependent term of these sizes (fit per
(filter,detector) from the same catalogue shapes), and FWHM-based
star/galaxy cuts should use a local, magnitude-matched baseline if the C2
level difference is large. Tier B ellipticity numbers describe the frozen
stride subset (64/544 exposures), not every 1007 exposure; the subset is
detector-frame representative by construction (stride over sorted exposure
ids per filter, all detectors), but it is not the whole program.

## Confidence and limits

Detection confidence for each map rests on the agreement of the analytic
noise floor, the position scramble (binding), exposure split-half
replication, and planted recovery, all reported per tier above; where they
disagree the entry states the scramble level rather than the diagnostic.
Catalogue shape columns only (no pixel re-measurement); bright isolated
sample only; Tier A has no ellipticity or nn inputs on disk, so
ellipticity maps rest on Tier B alone and Tier A primary rows include
close neighbours the nn cut would remove (stated); the inherited Tier A
sharpness pre-range (0.3-1.3) is part of the on-disk product; sky-frame
ellipticity medians are in the rebuilt Tier B bin tables; program 1007 is
a single night (no epoch replication); per-pointing maps are not measured
(scoped stop above); no latent-image test applies because no source is
claimed; known-object checks are not applicable. No sample, cut, estimator
or threshold changed after the frozen rules.
