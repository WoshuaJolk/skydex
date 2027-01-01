---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1061-psf-spatial-variation-measurement
name: "Roman PSF spatial variation maps in program 1061 (Abell 3128), single visit: per-detector FWHM and ellipticity maps"
batch_count: 90
short_description: "Per-detector PSF FWHM/ellipticity variation maps for Roman program 1061 (single visit)"
claim: "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from Level-4 catalogue shapes (fwhm, semimajor, detector-frame ellipticity vector) for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec) in program 1061 (Abell 3128): 102876 primary rows pooled over the single imaging visit (0.282 d, first-to-last imaging exposure mid-times; filters F062, F106, F146, F158, F213), 18 detectors per filter. On the frozen 4x4 (1024 px) grid the median relative FWHM variation amplitude across detectors is 0.0397 observed (0.0281 noise-debiased diagnostic) and the detector-frame ellipticity-vector variation is 0.0102 observed (0.0080 diagnostic), with per-filter values and position-scramble comparisons in the Measured section; the scramble comparison is the binding test where it disagrees with the analytic noise floor. These are within-visit spatial maps pooled over one visit and make no visit-to-visit stability claim. Ellipticity/FWHM replication is assessed by split-half by exposure within the visit and by a bright/faint split; a planted smooth field is recovered through the same binning pipeline. 0 bins pass the frozen outlier gate, so no outlier table is staged. This is the 1061 spatial counterpart to the per-detector census (PR922) and to the deep-field/Kepler/M13/bulge/ecliptic PSF spatial measurements on other programs; no source is claimed."
claim_type: measurement
status: candidate
kind: psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-1061-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector variation maps (program 1061, single visit). Left: relative FWHM deviation df from the detector median. Right: detector-frame ellipticity-vector deviation magnitude |de|. Display detector is the largest-A_fwhm_sig detector in each shown filter (F062, F158, F213 at 4x4 bins; a display choice, not a detection claim)."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1061-psf-spatial-variation-measurement/fig_amplitudes.png
  figure_caption: "Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws), program 1061 single visit. Left: relative FWHM amplitude. Right: detector-frame ellipticity-vector amplitude. Colours are filters; X marks are filter medians. Detector-filters below the frozen bin-count threshold are absent by design."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1061 (Abell 3128 field), single imaging visit 2026-10-26/27 (0.282 d first-to-last imaging mid-times)
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scale, no spatial replication controls)
- Distinct from the PSF spatial variation measurements on other programs (deep fields 1049/1062 with 1018 testbed; Kepler tile 1087; M13 program 1055; bulge program 1054; ecliptic programs 1020/1083); this entry is program 1061 only
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1061 (Abell 3128), public products via STScI MAST; Level-4 catalogue products read through the public bucket (range reads, slimmed locally)"
reproduce:
  command: "sh findings/code/roman-1061-psf-spatial-variation-measurement/run_all.sh"
  files:
  - path: findings/code/roman-1061-psf-spatial-variation-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, slim build, measurement, figures, entry build)"
  - path: findings/code/roman-1061-psf-spatial-variation-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-1061-psf-spatial-variation-measurement/01_inventory.py
    label: "Public-bucket L4 catalogue inventory for program 1061 (counts only, no catalogue content)"
  - path: findings/code/roman-1061-psf-spatial-variation-measurement/02_build_slim.py
    label: "HTTP-range slim build of the frozen columns for all in-scope imaging exposures (AB 17.0-21.5 keep)"
  - path: findings/code/roman-1061-psf-spatial-variation-measurement/03_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C4, outlier gate"
  - path: findings/code/roman-1061-psf-spatial-variation-measurement/04_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/roman-1061-psf-spatial-variation-measurement/05_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-1061-psf-spatial-variation-measurement/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector"
  - path: findings/assets/roman-1061-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/roman-1061-psf-spatial-variation-measurement/tables_bundle.txt
    label: "Inventory, slim log, load log, summary numbers, amplitudes, structure scales, variograms, controls, detector reference, frozen rules"
  data_inputs: "Public Level-4 catalogue products for program 1061 imaging filters (F062, F106, F146, F158, F213) read through the anonymous public bucket by HTTP range (frozen slim columns only). Frozen rules dated 2026-12-13 in the bundle, written before any 1061 shape statistic was computed; estimators copied unchanged from the deep-field PSF spatial measurement."
summary_rows:
- label: "Sample"
  value: "102876 primary rows; 5 filters (F062 36 exposures, F106/F146/F158/F213 18 each), 18 detectors each, single visit 0.282 d"
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts (flag-bit fractions in summary_numbers.txt)"
- label: "Variation amplitudes (4x4, all filters pooled median)"
  value: "A_fwhm 0.0397 obs, 0.0281 signal diagnostic; A_e 0.0102 obs, 0.0080 signal"
  dim: "Per-filter medians, noise floors and scramble levels are in the Measured section and bundle"
- label: "Controls"
  value: "split-half by exposure and bright/faint correlations per filter in Measured; planted slopes: F062 df slope 1.01, de1 0.80, de2 0.94; F106 df slope 0.95, de1 0.80, de2 0.91; F146 df slope 1.01, de1 0.78, de2 0.93; F158 df slope 0.87, de1 0.77, de2 0.94; F213 df slope 1.13, de1 0.70, de2 0.92"
  dim: "Position scramble (x10) is the binding spatial test; planted field goes through the whole binning pipeline"
- label: "Outlier bins"
  value: "0 bins pass the frozen outlier gate; no outlier table staged"
  dim: "Gate combines 5-sigma (analytic) deviations, exposure split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation maps in program 1061 (Abell 3128), single visit

Measurement only. No candidate is claimed. **Single visit:** program 1061
imaging consists of one visit (first-to-last imaging exposure mid-times span
0.282 d, 2026-10-26T21:01 to 2026-10-27T03:48 UTC). Every map here is a
within-visit spatial map pooled over that visit's exposures in detector
coordinates. Nothing here tests visit-to-visit, night-to-night or long-term
PSF stability, and no such claim is made. This entry is the spatial-model
companion for program 1061 to the per-detector PSF-shape census (PR922) and
to the PSF spatial measurements on other programs (deep fields, Kepler tile,
M13, bulge, ecliptic); those entries measure different fields, and PR922
has no FWHM maps, smoothness scales or spatial replication controls.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1061 shape statistic was
computed (bundle). The primary star sample is identical to PR922 for
comparability: AB 17.5-21.0 from psf_flux, S/N>50, nearest neighbour beyond
1 arcsec, not extended, at least 20 pixels from a detector edge; no
catalogue flag is a cut (flag-bit fractions for primary rows are in
summary_numbers.txt in the bundle). Inputs are the program-1061 imaging
Level-4 catalogues (F062, F106, F146, F158, F213; all exposures in the
public-bucket inventory), read by HTTP range and slimmed to the frozen
columns keeping AB 17.0-21.5 rows (inventory and slim logs in the bundle).
Primary rows: 102876. The GRISM block (including a second GRISM-only
block on 2026-11-08) is out of scope: spectroscopic catalogue shapes are
not imaging-PSF shapes.

Per (filter, detector) a reference is formed from the pooled primary rows
(median fwhm, semimajor, detector-frame ellipticity median vector). Maps
are per-bin deviations from that reference on frozen grids: primary 4x4
(1024 px bins), secondary 2x2 and 8x8 (512 px). The headline variation
amplitudes are n-weighted rms map deviations over bins with n>=20:
A_fwhm for relative FWHM deviation df=(fwhm_bin-fwhm_det)/fwhm_det, and A_e
for the detector-frame ellipticity deviation vector de. Noise floors come
from a 2000-draw Monte Carlo of bin medians using analytic MAD-based bin
sigmas; headline amplitudes are not noise-subtracted, and a labelled
diagnostic signal amplitude sqrt(max(A_obs^2-A_noise^2,0)) is reported
beside them. Smoothness uses the semivariogram of each map within a
detector (pooled over detectors of a filter), with the structure scale
defined as the lag where rho(h)=1-gamma(h)/gamma(largest) first falls
below 0.5.

## Measured

- **1061 F062** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0384 (noise 0.0183, signal diagnostic 0.0344, position-scramble median 0.0198); A_e median 0.0089 (noise 0.0048, signal diagnostic 0.0075, scramble median 0.0045); df range median 0.1277.
- **1061 F106** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0376 (noise 0.0306, signal diagnostic 0.0217, position-scramble median 0.0307); A_e median 0.0095 (noise 0.0069, signal diagnostic 0.0065, scramble median 0.0068); df range median 0.1387.
- **1061 F146** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0400 (noise 0.0314, signal diagnostic 0.0271, position-scramble median 0.0343); A_e median 0.0105 (noise 0.0072, signal diagnostic 0.0076, scramble median 0.0069); df range median 0.1462.
- **1061 F158** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0412 (noise 0.0278, signal diagnostic 0.0281, position-scramble median 0.0327); A_e median 0.0111 (noise 0.0073, signal diagnostic 0.0087, scramble median 0.0067); df range median 0.1508.
- **1061 F213** (18 of 18 detectors reach >=4 bins with n>=20): A_fwhm median 0.0375 (noise 0.0157, signal diagnostic 0.0311, position-scramble median 0.0293); A_e median 0.0125 (noise 0.0066, signal diagnostic 0.0108, scramble median 0.0061); df range median 0.1298.

- **Position scramble vs real (C3, x10; binding test).** F062 FWHM real/scramble 1.94x, ellipticity real/scramble 1.97x; F106 FWHM real/scramble 1.23x, ellipticity real/scramble 1.40x; F146 FWHM real/scramble 1.17x, ellipticity real/scramble 1.51x; F158 FWHM real/scramble 1.26x, ellipticity real/scramble 1.65x; F213 FWHM real/scramble 1.28x, ellipticity real/scramble 2.05x.
  Where a real median amplitude is at its scramble level, no spatial
  detection is claimed for that filter/quantity regardless of the analytic
  noise diagnostic; where it is well above scramble, the spatial pattern
  is position-tied rather than a sampling artefact. Per-filter scramble
  medians and spreads are in controls_pooled.csv in the bundle.
- **Structure scales.** 1061 F062 df: <=512 (grid 8, 18 qualifying detectors); 1061 F062 de: <=512 (grid 8, 18 qualifying detectors); 1061 F106 df: <=512 (grid 8, 16 qualifying detectors); 1061 F106 de: <=512 (grid 8, 16 qualifying detectors); 1061 F146 df: <=512 (grid 8, 17 qualifying detectors); 1061 F146 de: <=512 (grid 8, 17 qualifying detectors); 1061 F158 df: <=512 (grid 8, 18 qualifying detectors); 1061 F158 de: <=512 (grid 8, 18 qualifying detectors); 1061 F213 df: <=512 (grid 8, 16 qualifying detectors); 1061 F213 de: 1729 (grid 8, 16 qualifying detectors).
  NOT_MEASURED means fewer than 9 detectors reached 16 usable bins at the
  frozen rule; no coarser grid was substituted after seeing the counts.
  In 1061 every scale is at or below the finest (512 px) lag except the
  F213 ellipticity field (1729 px), i.e. the measured variation is
  predominantly bin-to-bin at the finest grid probed rather than a
  smooth detector-scale gradient, F213 ellipticity excepted.
- **Split-half by exposure (C1).** Median correlations between odd/even
  exposure-half maps, per filter (df / de): F062: r_df=0.94, r_de=0.72 (n=18); F106: r_df=0.88, r_de=0.58 (n=18); F146: r_df=0.90, r_de=0.63 (n=18); F158: r_df=0.90, r_de=0.60 (n=18); F213: r_df=0.88, r_de=0.66 (n=18). Exposure-id order
  interleaves the mosaic pointings, so both halves span the visit; this is
  exposure-to-exposure spatial replication within the single visit, not
  visit-to-visit replication.
- **Bright/faint split (C2).** Per filter (df / de): F062: r_df=0.20, r_de=0.08 (n=18); F106: r_df=-0.04, r_de=0.01 (n=18); F146: r_df=-0.08, r_de=0.01 (n=18); F158: r_df=-0.10, r_de=0.00 (n=18); F213: r_df=0.08, r_de=0.35 (n=18). Pooled
  over all 90 detector-filters the bright/faint correlations are
  effectively zero (median r_df -0.02, r_de 0.05; median bright/faint
  |df| difference 0.30, against 0.010 for the exposure split-half, and
  median |de| difference 0.021 against 0.008). The within-visit spatial
  patterns therefore replicate strongly by exposure (C1) but do NOT
  replicate across magnitude halves in program 1061: the maps are
  magnitude-mix dependent (the catalogue FWHM level is strongly
  magnitude-dependent, and the ellipticity deviation pattern here is
  likewise not transferable across magnitude mixes, F213 r_de=0.35
  excepted). They must be applied only at a matched magnitude mix, and
  no magnitude-independent PSF spatial correction is claimed.
- **Planted field (C4).** A known field (3% sinusoidal relative FWHM
  pattern; 0.02 ellipticity vector pattern) injected before binning is
  recovered, per filter, as: F062 df slope 1.01, de1 0.80, de2 0.94; F106 df slope 0.95, de1 0.80, de2 0.91; F146 df slope 1.01, de1 0.78, de2 0.93; F158 df slope 0.87, de1 0.77, de2 0.94; F213 df slope 1.13, de1 0.70, de2 0.92. Slopes near 1 with small
  rms mean the binning pipeline does not materially attenuate smooth
  planted fields; slopes far from 1 bound, rather than validate, the maps
  for that filter.
- **Outlier bins.** 0 4x4 bins pass the frozen gate (5-sigma
  analytic deviation in both df and de, exposure-half sign/vector agreement,
  and bright/faint df sign agreement). No outlier table is staged; the full bin tables are rebuilt by run_all.sh from the public products.

## Inferred

Within a detector, in this single visit, the PSF shape deviates from its
detector median by the amplitudes above (per filter, in the Measured
section). Analyses that model the PSF per detector for program 1061 should
therefore budget a position-dependent term of the measured size (or fit it
per detector from the same catalogue shapes, at matched magnitude mix for
FWHM), rather than assuming one PSF number per detector. Because the data
are a single 0.282 d visit, this entry cannot say whether the same maps
would be recovered on a later visit; pooling this visit's exposures in
detector coordinates is the only spatial statement the visit supports.

## Confidence and limits

Confidence in the within-visit, magnitude-matched maps rests on the
controls reported beside each number: strong exposure split-half
replication within the visit, position-scramble collapse (the binding
test), and planted-field recovery through the whole pipeline. The
bright/faint control does not agree (C2 above), which limits the maps
to a matched magnitude mix; that limit is part of the measurement, not
a caveat that can be dropped. Catalogue shape columns only (no pixel re-measurement); bright
isolated sample only; single visit (0.282 d) with mosaic pointings pooled
in detector coordinates; detector-frame ellipticity is the headline
observable (sky-frame medians are in the rebuilt bin tables); no
latent-image test applies because no source is claimed; known-object
checks are not applicable.
