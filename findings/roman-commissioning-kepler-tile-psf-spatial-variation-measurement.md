---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-kepler-tile-psf-spatial-variation-measurement
name: "Roman PSF spatial variation maps in the Kepler tile (program 1087, F146): per-detector FWHM and ellipticity maps"
batch_count: 36
short_description: "Per-detector PSF FWHM/ellipticity variation maps for Kepler tile 1087 F146"
claim: "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from Level-4 catalogue shapes (fwhm, and Tier B semimajor and detector-frame ellipticity vector) for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec) in Kepler-tile program 1087, F146 only. Tier A (FWHM; on-disk pm slim product, which carries no ellipticity columns) pools 2703051 primary rows from 970 on-disk exposures; Tier B (full shapes; frozen every-40th-exposure stride subset of direct L4 cats fetched and slimmed by the pipeline) pools 74926 primary rows from 24 exposures. On the frozen 4x4 (1024 px) grid the median relative FWHM variation amplitude across a detector is 0.0060 observed (0.0057 signal diagnostic) in Tier A and 0.0153 (0.0121) in Tier B, against position-scramble medians 0.0019 and 0.0112; the Tier B detector-frame ellipticity-vector variation is 0.0142 observed (0.0132 signal diagnostic) against a scramble median 0.0052. Split-half replication, scramble and planted-field controls are reported per tier in the entry and bundle, with the scramble comparison binding where it disagrees with the analytic noise diagnostic. Smoothness scales come from the frozen semivariogram rule. 0 bins pass the frozen outlier gate, so no outlier table is staged. Distinct scope from the deep-field PSF spatial measurement (1049/1062/1018) and from the per-detector PSF-shape census; no source is claimed."
claim_type: measurement
status: candidate
kind: psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector variation maps (4x4 bins). Left: relative FWHM deviation df from the detector median. Right: detector-frame ellipticity-vector deviation magnitude |de| (Tier B only; the Tier A pm slim product carries no ellipticity columns). Display detector is the largest-A_fwhm_sig detector in each tier (a display choice): Tier A pools all on-disk exposures, Tier B is the frozen stride subset."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/fig_amplitudes.png
  figure_caption: "Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws). Left: relative FWHM amplitude, Tier A (circles, all on-disk exposures) and Tier B (squares, stride subset). Right: detector-frame ellipticity-vector amplitude, Tier B only. X marks are tier medians."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087 (Kepler tile), F146 only
- Distinct from roman-commissioning-psf-spatial-variation-measurement (deep fields 1049/1062 plus 1018 testbed; no 1087 content)
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus over other programs; no FWHM maps, no smoothness scale, no spatial replication controls)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1087 (Kepler tile), F146, public products via STScI MAST; on-disk pm slim L4 product (Tier A, read-only) and direct L4 catalogues fetched and slimmed by the pipeline (Tier B)"
reproduce:
  command: "sh findings/code/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, Tier B fetch/slim, measurement, figures, entry build)"
  - path: findings/code/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/00_fetch_slim.py
    label: "Fetch frozen stride-subset direct L4 cats from the public bucket, slim to needed columns, delete raws (resumable)"
  - path: findings/code/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/01_audit.py
    label: "On-disk Tier A inventory audit and frozen Tier B stride exposure list (counts/schema only)"
  - path: findings/code/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/02_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C4, outlier gate"
  - path: findings/code/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/03_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/04_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector and tier"
  - path: findings/assets/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/roman-commissioning-kepler-tile-psf-spatial-variation-measurement/tables_bundle.txt
    label: "Audit, load and fetch logs, summary numbers, amplitudes, structure scales, controls, detector reference, frozen rules"
  data_inputs: "Tier A: on-disk pm slim Level-4 product in the project repository (work/pm/kepler1087/roman, read-only; fwhm/flux/position columns, no ellipticity). Tier B: direct per-exposure Level-4 cats for the frozen every-40th-exposure stride subset, fetched from the public bucket roman/public/1087/L4 and slimmed by 00_fetch_slim.py (raws deleted). No other downloads. Frozen rules dated 2026-12-13 in the bundle."
summary_rows:
- label: "Tier A sample (FWHM, tile-wide)"
  value: "2703051 primary rows from 970 on-disk exposures; 18 of 18 detectors reach >=4 bins with n>=20 at 4x4"
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Tier B sample (full shapes, stride subset)"
  value: "74926 primary rows from 24 exposures; 18 of 18 detectors reach >=4 bins with n>=20 at 4x4"
  dim: "Every 40th direct F146 exposure in sorted key order, all 18 detectors; fetched and slimmed by the pipeline"
- label: "Tier A FWHM variation (4x4)"
  value: "A_fwhm 0.0060 obs, 0.0057 signal diagnostic; scramble median 0.0019"
  dim: "Analytic noise floor 0.0019; exposure split-half median r_df 0.79"
- label: "Tier B variation (4x4)"
  value: "A_fwhm 0.0153 obs (0.0121 signal); A_e 0.0142 obs (0.0132 signal)"
  dim: "Scramble medians 0.0112 (FWHM), 0.0052 (ellipticity); split-half r_de 0.43"
- label: "Outlier bins"
  value: "0 bins pass the frozen Tier B outlier gate; no outlier table staged"
  dim: "Gate combines 5-sigma (analytic) deviations in df and de, exposure split-half agreement and bright/faint df sign agreement"
---

# Roman PSF spatial variation maps in the Kepler tile (program 1087, F146)

Measurement only. No candidate is claimed. This entry applies to the Kepler
tile (program 1087, F146 only) the spatial-model measurement previously made
for the deep fields 1049/1062 with the 1018 testbed: per-detector FWHM and
detector-frame ellipticity deviation maps on frozen grids, noise floors,
smoothness scales, and spatial replication controls. The neighbouring
deep-field measurement and the PR922 per-detector census are different
scopes (see identifiers); neither contains a 1087 map.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any Kepler map was computed
(bundle). The primary star sample is identical to PR922 and to the
deep-field measurement for comparability: AB 17.5-21.0 from psf_flux,
S/N>50, nearest neighbour beyond 1 arcsec, not extended, at least 20 pixels
from a detector edge; no catalogue flag is a cut (flag-bit fractions are in
the bundle summary). Two frozen tiers, because of what is on disk:

- **Tier A (FWHM, tile-wide).** The on-disk pm slim L4 product for 1087
  (read-only) carries fwhm and positions but no ellipticity, orientation or
  semimajor columns. All 988 on-disk exposure files
  are pooled in detector coordinates: 2703051 primary rows from 970
  exposures. Tier A measures the FWHM map over the whole tile.
- **Tier B (full shapes, frozen subset).** Direct per-exposure F146 L4 cats
  for every 40th exposure in sorted key order (25
  exposures fetched by the audit stride, 24 of them contributing primary
  rows; all 18 detectors each), fetched by the pipeline, slimmed to
  the needed columns, raws deleted. 74926 primary rows. Tier B is the only
  tier with ellipticity-vector maps and the only tier the outlier gate
  applies to; its FWHM map cross-checks Tier A.

Per detector a reference is formed from pooled primary rows (median fwhm,
and Tier B median semimajor and detector-frame ellipticity vector). Maps are
per-bin deviations from that reference on frozen grids: primary 4x4
(1024 px bins), secondary 2x2 and 8x8 (512 px). Headline amplitudes are
n-weighted rms map deviations over bins with n>=20: A_fwhm for relative FWHM
deviation df and A_e for the detector-frame ellipticity deviation vector de
(Tier B). Noise floors come from a 2000-draw Monte Carlo of bin medians using
analytic MAD-based bin sigmas; headline amplitudes are not noise-subtracted,
and a labelled diagnostic signal amplitude sqrt(max(A_obs^2-A_noise^2,0)) is
reported beside them. Smoothness uses the semivariogram of each map within a
detector (pooled over detectors), structure scale = first lag where
rho(h)=1-gamma(h)/gamma(largest) falls below 0.5. Tier A exposures are many
distinct pointings of the mosaic pooled in detector coordinates, so the
exposure split-half tests detector-frame replication across pointings.

## Measured

- **Tier A FWHM (18 detectors at 4x4: 18).** A_fwhm median
  0.0060 (analytic noise 0.0019,
  signal diagnostic 0.0057); df range median
  0.0210. Position-scramble (x10) median A_fwhm
  0.0019 (sd across scrambles
  0.0002): the scramble comparison
  is the binding test where it disagrees with the analytic diagnostic. The
  Tier A observed amplitude is about 3.1 times
  its scramble median and the exposure split-half replicates at r_df
  0.79, so the tile-wide Tier A FWHM map is a firm
  detection; its bright/faint level difference is large (C2 below), so its
  absolute level is magnitude-dependent.
- **Tier B FWHM and ellipticity (18 detectors at 4x4: 18).**
  A_fwhm median 0.0153 (noise 0.0101,
  signal 0.0121); A_e median 0.0142
  (noise 0.0055, signal 0.0132);
  df range median 0.0553. Scramble medians:
  A_fwhm 0.0112,
  A_e 0.0052. The Tier B FWHM
  amplitude is only about 1.4 times its
  scramble median, so the Tier B FWHM map alone is marginal and no firm
  Tier B FWHM detection is claimed; Tier A is the FWHM tier. The Tier B
  ellipticity amplitude is about 2.7 times its
  scramble median and replicates by exposure (r_de 0.43),
  but the bright/faint ellipticity maps do not replicate (C2 r_de
  -0.08), so the Tier B ellipticity pattern is
  magnitude-mix dependent in this subset. Tier B primary counts per stride
  exposure range from 0 to 15740 (1 of the 25 fetched
  exposures contribute zero primary rows; the first nine exposures in
  sorted order contribute 87% of Tier B primary rows), so
  Tier B is effectively weighted toward those exposures; no cut was changed
  after seeing this.
- **Structure scales.** tier A df: 2136 (grid 8, 18 qualifying detectors); tier B df: <=512 (grid 8, 18 qualifying detectors); tier B de: 2160 (grid 8, 18 qualifying detectors). Scales are read from the frozen
  semivariogram rule on the finest qualifying grid; NOT_MEASURED means
  fewer than 9 detectors reached 16 usable bins there.
- **Split-half by exposure (C1).** Median correlations between odd/even
  exposure-half maps per detector: Tier A r_df 0.79
  (n=18 detectors); Tier B r_df 0.32,
  r_de 0.43 (n=18). Median half-to-half
  |df| differences: Tier A 0.0051,
  Tier B 0.0175
  (Tier B ellipticity 0.0444).
- **Bright/faint split (C2).** Tier A r_df 0.50
  (median |bright-faint df| difference 0.2257);
  Tier B r_df 0.40, r_de -0.08
  (differences 0.2328 df,
  0.0329 de). A large bright/faint
  df level difference means the FWHM level is magnitude-dependent in this
  sample and maps must be applied at a matched magnitude mix.
- **Planted field (C4).** A known field (3% sinusoidal relative FWHM
  pattern; Tier B also a 0.02 ellipticity vector pattern) injected before
  binning is recovered with slope 0.93 and
  rms 0.0065 in Tier A, and slope
  0.99 (rms 0.0163)
  for df and 0.68/0.93
  (rms 0.0157) for de components in Tier B,
  i.e. pipeline attenuation is measured, not assumed.
- **Outlier bins.** 0 Tier B 4x4 bins pass the frozen gate
  (5-sigma analytic deviation in both df and de, exposure-half sign/vector
  agreement, bright/faint df sign agreement). No outlier table is staged;
  full bin tables are rebuilt by run_all.sh from the audited inputs.

## Inferred

Within-detector PSF structure in the Kepler tile is quantified per tier
above: the binding (tile-wide, scramble-tested) FWHM variation is the
Tier A level, A_fwhm 0.0060 observed with structure scale
from the list below, while the Tier B subset FWHM amplitude is larger but
only marginal against its scramble; the detector-frame ellipticity locus
moves at the Tier B A_e level (0.0142 observed) on its
structure scale. The Tier A and Tier B FWHM scales need not agree: Tier A
pools 970 exposures (many pointings and visits) in detector coordinates
and Tier B pools 24 stride exposures with very uneven primary counts,
so pooling breadth differs by construction. Catalogue searches in this tile that model the PSF per detector
should budget a position-dependent term of these sizes (fit per detector
from the same catalogue shapes), and FWHM-based star/galaxy cuts should use a
local, magnitude-matched baseline if the C2 level difference is large.
Tier B ellipticity numbers describe the frozen stride subset of exposures,
not every 1087 exposure; the subset is detector-frame representative by
construction (stride over sorted exposure ids, all detectors), but it is
not the whole tile.

## Confidence and limits

Detection confidence for each map rests on the agreement of the analytic
noise floor, the position scramble (binding), exposure split-half
replication, and planted recovery, all reported per tier above; where they
disagree the entry states the scramble level rather than the diagnostic.
Catalogue shape columns only (no pixel re-measurement); bright isolated
sample only; Tier A has no ellipticity inputs on disk (pm slim product), so
ellipticity maps rest on Tier B alone, whose per-exposure primary counts
range 0 to 15740 over the 25 fetched stride exposures
(1 contributes zero; 970 of the 988 Tier A
files contribute at least one primary row); sky-frame ellipticity medians are in
the rebuilt Tier B bin tables; no latent-image test applies because no
source is claimed; known-object checks are not applicable. Dated amendments
in the bundle record a figure-text mechanics fix and this entry-text
sharpening; no sample, cut, estimator or threshold changed.
