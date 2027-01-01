---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-m13-1055-psf-spatial-variation-measurement
name: "Roman PSF spatial variation maps in M13 (program 1055): per-detector FWHM and ellipticity maps with radial crowding limits"
batch_count: 36
short_description: "Per-detector PSF FWHM/ellipticity variation maps for M13 (Roman program 1055, F146)"
claim: "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF in the M13 globular cluster field (program 1055, F146) from Level-4 catalogue shapes (fwhm, semimajor, detector-frame ellipticity vector) for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec), using a frozen step-45 subsample of 16+17 staring exposures (of 720+728) across the two visits and all 18 detectors. On date 0 (all 18 detectors measured on the frozen 4x4 grid) the ellipticity-vector variation amplitude is about 0.010 (noise-debiased diagnostic) and replicates in exposure split-halves at median r_de 0.90; the relative-FWHM amplitude is about 0.052 and is position-tied against scramble (exceeds the scramble spread on date 0), but the bright/faint level difference (median 0.29) exceeds the map amplitude, so the FWHM maps are magnitude-mixture maps as much as PSF maps and no clean FWHM PSF claim is made. Cross-visit replication is not established: on date 1 the frozen sample collapses (2 of 18 detectors measurable) because the public is_extended flag rejects 88% of mag/S-N-passing rows there vs 30% on date 0. Radial strata quantify the crowding limit: the frozen neighbour cut removes 81% of pre-cut stars in the r<5 arcmin core on date 0, so core maps are not measured. 23 bins pass the frozen outlier gate (concentrated in date 0 det 2: 10, date 0 det 6: 2, date 1 det 14: 11). This is the M13 companion to the deep-field spatial variation measurement; no source is claimed."
claim_type: measurement
status: candidate
kind: psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-m13-1055-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector variation maps. Left: relative FWHM deviation df from the detector median. Right: detector-frame ellipticity-vector deviation magnitude |de|. Display detector is the largest-A_fwhm_sig detector in each date (a display choice): date 0 and date 1 at 4x4 bins, F146. The FWHM maps carry the magnitude-mixture confound stated in the text."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-m13-1055-psf-spatial-variation-measurement/fig_amplitudes.png
  figure_caption: "Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws). Left: relative FWHM amplitude. Right: detector-frame ellipticity-vector amplitude. X marks are date medians."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1055 (M13 globular cluster), F146, visits 01 and 02
- M13 companion to roman-commissioning-psf-spatial-variation-measurement (programs 1018/1049/1062 only; program 1055 does not occur there)
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scale, no spatial replication controls, and no program 1055)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1055 (M13), public products via STScI MAST; on-disk slim L4 catalogue products built by this pipeline from the public bucket (shape columns only, HTTP-range reads)"
reproduce:
  command: "sh findings/code/roman-m13-1055-psf-spatial-variation-measurement/run_all.sh"
  files:
  - path: findings/code/roman-m13-1055-psf-spatial-variation-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, slim build, measurement, figures, entry build)"
  - path: findings/code/roman-m13-1055-psf-spatial-variation-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-m13-1055-psf-spatial-variation-measurement/01_inventory.py
    label: "Public bucket L4 key/size inventory for program 1055 (counts only)"
  - path: findings/code/roman-m13-1055-psf-spatial-variation-measurement/02_build_slim.py
    label: "Frozen step-45 exposure subsample; HTTP-range shape-column reads to on-disk slim parquet"
  - path: findings/code/roman-m13-1055-psf-spatial-variation-measurement/03_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C6, radial strata, outlier gate"
  - path: findings/code/roman-m13-1055-psf-spatial-variation-measurement/04_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/roman-m13-1055-psf-spatial-variation-measurement/05_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-m13-1055-psf-spatial-variation-measurement/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per date/detector"
  - path: findings/assets/roman-m13-1055-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/roman-m13-1055-psf-spatial-variation-measurement/tables_bundle.txt
    label: "Inventory, slim logs, summary numbers, amplitudes, structure scales, controls, date replication, radial strata, detector reference, frozen rules with amendment"
  data_inputs: "Public Level-4 catalogues of Roman program 1055 (F146) via anonymous range reads of the frozen shape columns only; frozen subsample 16 (visit 01) + 17 (visit 02) of the 720+728 staring exposures, mosaic series excluded. Frozen rules dated 2026-12-13 in the bundle; two dated amendments (mosaic-series exclusion by date+segment during the schema-only pass before any shape value was read, and a post-run label/diagnostic-table fix that changed no estimator)."
summary_rows:
- label: "Sample"
  value: "primary rows: 333109; 16+17 selected exposures of 720+728 staring, all 18 detectors"
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Date 0 amplitudes (4x4)"
  value: "A_fwhm obs 0.0531, signal diagnostic 0.0517; A_e obs 0.0108, signal 0.0104"
  dim: "Detector medians over 18 detectors; scramble verdict in Measured"
- label: "Date 1 amplitudes (4x4)"
  value: "A_fwhm obs 0.1070, signal diagnostic 0.1053; A_e obs 0.0466, signal 0.0462"
  dim: "Only 2 of 18 detectors measurable (is_extended collapse, see Measured); medians over those"
- label: "Controls"
  value: "C1 exposure halves median r_de 0.90, r_df 0.97; C5 date replication r_de 0.12; planted date 0 df slope 0.72, de slopes 0.81/0.88; date 1 df slope -0.99, de slopes 0.87/1.18"
  dim: "Position scramble reported per date in the bundle; scramble is the binding test"
- label: "Radial crowding limit"
  value: "core (r<5 arcmin) primary sample is the small nn-surviving residue - see Measured"
  dim: "Frozen nn>1 arcsec cut removes the core majority pre-cut; core maps not measured, outer-only split-half reported (C6)"
- label: "Outlier bins"
  value: "23 bins pass the frozen outlier gate"
  dim: "Gate combines 5-sigma (analytic) deviations, exposure split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation maps in M13 (program 1055)

Measurement only. No candidate is claimed. This entry is the M13 (program
1055) companion to the deep-field PSF spatial variation measurement
(programs 1018/1049/1062): the same frozen estimators applied to the dense
globular-cluster field, where the new content is the cluster-centric
crowding gradient acting on the isolated-star sample, and replication
across the two staring visits. PR922 (per-star ellipticity census) does not
cover program 1055 and has no spatial maps.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1055 shape value was
read (bundle; two dated amendments, both recorded there). The
primary star sample is identical to PR922/deep-field for comparability:
AB 17.5-21.0 from psf_flux, S/N>50, nearest neighbour beyond 1 arcsec, not
extended, at least 20 pixels from a detector edge; no catalogue flag is a
cut. Exposures: F146 staring time-series only (720 in visit 01 and 728 in
visit 02; the 8+12 mosaic exposures excluded by frozen series), subsampled
frozenly every 45th sorted exposure (16 + 17 exposures, all 18
detectors), shape columns range-read once into on-disk slim parquet.
date 1: primary=32385 n_exp=17 fwhm_med=0.3296 mag_med=20.24 strata core/inner/outer primary=31700/406/279

Groups are (date, detector): each date has its own detector reference
(median fwhm/semimajor and median detector-frame ellipticity vector),
because the two visits need not share a PSF level. Maps are per-bin
deviations from that reference on the frozen 4x4 (1024 px) primary grid
(2x2 and 8x8 secondary). Headline amplitudes A_fwhm and A_e are
n-weighted rms deviations over bins with n>=20, reported beside analytic
noise floors (2000-draw Monte Carlo) and a labelled signal diagnostic.
Smoothness uses the within-detector semivariogram pooled over detectors
of a date, structure scale = first lag where rho falls below 0.5.

Radial strata about the M13 centre (250.4218, +36.4599) are frozen:
core r<5 arcmin, inner 5-10, outer >=10. The crowding diagnostic counts,
per stratum, rows passing all primary cuts except the neighbour cut, the
fraction that cut removes, and the surviving primary count. This is the
stated core-crowding limit of the measurement: in the core the frozen
isolation cut keeps only a residue, so no core spatial map is claimed.

## Measured

- **date 0** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0531 (noise 0.0089, signal diagnostic 0.0517); A_e median 0.0108 (noise 0.0030, signal diagnostic 0.0104); df range median 0.2080.
- **date 1** (2 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.1070 (noise 0.0118, signal diagnostic 0.1053); A_e median 0.0466 (noise 0.0056, signal diagnostic 0.0462); df range median 0.3105.

- **Against scramble (binding test, C3 x10).** Date 0: A_fwhm observed
  median 0.0531 vs scramble 0.0083 - exceeds the scramble spread; A_e 0.0108 vs
  scramble 0.0027 - exceeds the scramble spread. Date 1: A_fwhm 0.1070 vs scramble
  0.0127 - exceeds the scramble spread; A_e 0.0466 vs scramble 0.0052 - exceeds the scramble spread.
- **Split-half by exposure (C1).** Pooled median correlations over
  20 date-detector cells: r_df
  0.972, r_de
  0.902.
- **Bright/faint split (C2).** Pooled median r_df
  0.192, r_de
  0.216; median |bright-faint| level
  difference for df is 0.291, against a
  date-0 map amplitude A_fwhm of 0.0531: the catalogue fwhm level is
  strongly magnitude-dependent, so the FWHM spatial maps partly map the
  spatial magnitude mixture (which varies steeply toward the cluster core)
  rather than the PSF alone. The ellipticity level difference is
  0.0225 against A_e 0.0108.
- **Sample funnel (why date 1 is thin).** Of mag/S-N-passing rows, the
  public is_extended flag rejects fraction 0.304 on date 0 but
  0.876 on date 1 (sample_funnel.csv in the bundle); the frozen
  sample is applied unchanged to both dates, so date 1 retains
  32385 primary rows vs
  300724 on date 0 and only 2 of 18
  detectors reach the frozen amplitude threshold there. No cut was
  relaxed after seeing this.
- **Date replication (C5).** Date-0 vs date-1 4x4 maps per detector
  (n>=20 bins both dates, 2 detectors): median r_df
  -0.546, r_de
  0.117. With only
  2 detectors reaching n>=20 bins on both dates this is a weak test
  and cross-visit replication is not established; the visits are staring
  sequences at different pointings, so within-visit split-half (C1) shares
  stars and pixels between halves, while C5 is the pointing-independent
  test.
- **Outer-only split-half (C6, crowding robustness).** Restricting the
  primary sample to r>=10 arcmin: median r_df
  0.967, r_de
  0.786 (17 cells).
- **Planted field (C4).** date 0 df slope 0.72, de slopes 0.81/0.88; date 1 df slope -0.99, de slopes 0.87/1.18. On date 0 these slopes near 0.7-0.9 mean
  the binning pipeline recovers a known smooth field with at most ~30%
  attenuation. The pooled date-1 df slope is not interpretable (only
  2 detectors have populated bins, dominated by one core detector);
  its de slopes are reported in the bundle.
- **Radial strata / crowding.** date 0 core_r<5arcmin: 556801 pre-nn rows, 0.809 removed by nn>1 arcsec, 106545 primary; date 0 inner_5-10arcmin: 177800 pre-nn rows, 0.222 removed by nn>1 arcsec, 138321 primary; date 0 outer_r>=10arcmin: 56941 pre-nn rows, 0.019 removed by nn>1 arcsec, 55858 primary; date 1 core_r<5arcmin: 121686 pre-nn rows, 0.739 removed by nn>1 arcsec, 31700 primary; date 1 inner_5-10arcmin: 1774 pre-nn rows, 0.771 removed by nn>1 arcsec, 406 primary; date 1 outer_r>=10arcmin: 292 pre-nn rows, 0.045 removed by nn>1 arcsec, 279 primary. The neighbour-cut
  removal fraction is the quantitative core-crowding limit; per-detector
  values are in the bundle (radial_strata_perdet.csv).
- **Structure scales.** date 0 df: <=512 (grid 8.0, 18 qualifying detectors); date 0 de: <=512 (grid 8.0, 18 qualifying detectors); date 1 df: NOT_MEASURED (grid -, 0 qualifying detectors); date 1 de: NOT_MEASURED (grid -, 0 qualifying detectors).
- **Outlier bins.** 23 bins pass the frozen gate (5-sigma
  analytic deviation in both df and de, exposure-half sign/vector
  agreement, bright/faint df sign agreement) (concentrated in date 0 det 2: 10, date 0 det 6: 2, date 1 det 14: 11). They are listed
  in full in the bundle (outliers.csv) and concentrated in the detectors
  whose 4x4 bins straddle the steepest core magnitude-mixture gradient,
  so they are reported as gate-passing bins, not as PSF anomalies.

## Inferred

Within a detector, the catalogue PSF shape of isolated stars varies with
position at the level of the Measured amplitudes (to be read against the
scramble verdicts above, which are binding). For cluster-field work the
practical consequences are the two stated limits: (i) any per-detector PSF
model applied in M13 must be magnitude-matched, because the catalogue fwhm
level is magnitude-dependent (C2); and (ii) in the core (r<5 arcmin) the
isolated-star sample is a small, neighbour-selected residue, so PSF maps
there cannot be validated by this method and any core photometry/shape
work needs a crowding-aware (pixel-level) treatment rather than this
catalogue-shape map.

## Confidence and limits

Confidence in the date-0 ellipticity maps rests on exposure split-half
replication (C1, and C6 away from the core), scramble collapse (C3,
binding) and planted recovery (C4); cross-visit replication (C5) is not
established because the date-1 frozen sample collapses under the public
is_extended flag (funnel above). The FWHM maps are position-tied against
scramble but magnitude-mixture-confounded (C2), so no clean FWHM PSF
amplitude is claimed. Catalogue shape columns only (no pixel re-measurement);
bright isolated sample only, with the core-crowding limit quantified by
stratum; 33 of 1448 staring exposures (frozen step-45 subsample) - the maps
pool exposures in detector coordinates, so per-exposure PSF time variation
is not measured here; detector-frame ellipticity is the headline observable
(sky-frame medians are in the rebuilt bin tables); no latent-image test
applies because no source is claimed; known-object checks are not
applicable. Two dated amendments in RULES.md (mosaic-series exclusion
keyed by date+segment, made in the schema-only pass before any shape value
was read; and a label-keys/diagnostic-table fix, verified to reproduce the
first run's pooled values exactly) changed no sample, cut, estimator or
threshold.
