---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-bulge-psf-spatial-variation-measurement
name: "Roman PSF spatial variation maps in bulge program 1054 (F146): per-subfield FWHM and ellipticity maps"
batch_count: 432
short_description: "Per-subfield PSF FWHM/ellipticity variation maps for Roman bulge program 1054 F146"
claim: "Measurement, not a candidate list. Per-subfield, per-detector spatial maps of the Roman WFI PSF from Level-4 catalogue shapes (fwhm, semimajor, detector-frame ellipticity vector) in bulge program 1054, F146 only, for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec), using 4 evenly spaced exposures per subfield (sequence _0001 excluded) across the 6 bulge subfields. On the frozen 4x4 (1024 px) grid the entry reports, per subfield, the relative FWHM and ellipticity-vector variation amplitudes against an analytic noise floor, semivariogram smoothness scales where the frozen qualifying-detector rule is met, and split-half-by-exposure, bright/faint, position-scramble and planted-field controls. Crowding is stated per subfield (neighbour-distance strata); a crowded stratum (0.3-1 arcsec neighbours) is measured as a comparison only, because blending can move catalogue shapes. This is the bulge per-subfield counterpart of the deep-field spatial model; no source is claimed."
claim_type: measurement
status: candidate
kind: bulge-psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-bulge-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-subfield variation maps (F146, 4x4 bins). Left: relative FWHM deviation from the detector median. Right: detector-frame ellipticity deviation magnitude. Display detector is the largest-A_fwhm_sig detector in each subfield (a display choice)."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-bulge-psf-spatial-variation-measurement/fig_amplitudes.png
  figure_caption: "Observed per-detector variation amplitudes (4x4 bins, primary isolated sample) against the analytic noise-only floor (Monte Carlo, 2000 draws), coloured by subfield. X marks are subfield medians. Detectors below the frozen bin-count/row thresholds are absent by design."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1054 (bulge), F146, subfields 0-5
- Distinct from roman-commissioning-psf-spatial-variation-measurement (deep fields 1049/1062 + 1018 testbed, pooled per program): this entry is bulge 1054 only, mapped per subfield, with crowding strata stated
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scales, no spatial replication controls)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1054 (bulge survey), public products via STScI MAST public bucket; selected F146 Level-4 catalogues slimmed locally, raw files deleted"
reproduce:
  command: "sh findings/code/roman-commissioning-bulge-psf-spatial-variation-measurement/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-bulge-psf-spatial-variation-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, fetch/slim selected exposures, measurement, figures, entry build)"
  - path: findings/code/roman-commissioning-bulge-psf-spatial-variation-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-commissioning-bulge-psf-spatial-variation-measurement/01_fetch.py
    label: "Bucket listing, frozen evenly-spaced exposure selection per subfield, sequential download and slimming of F146 L4 catalogues"
  - path: findings/code/roman-commissioning-bulge-psf-spatial-variation-measurement/02_measure.py
    label: "Frozen per-subfield measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C5, crowding strata, outlier gate"
  - path: findings/code/roman-commissioning-bulge-psf-spatial-variation-measurement/03_figures.py
    label: "Amplitude-vs-noise figure and example per-subfield variation maps"
  - path: findings/code/roman-commissioning-bulge-psf-spatial-variation-measurement/04_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/roman-commissioning-bulge-psf-spatial-variation-measurement/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector and subfield"
  - path: findings/assets/roman-commissioning-bulge-psf-spatial-variation-measurement/fig_maps.png
    label: "Example per-subfield FWHM and ellipticity variation maps"
  - path: findings/assets/roman-commissioning-bulge-psf-spatial-variation-measurement/tables_bundle.txt
    label: "Inventory, fetch/load logs, summary numbers, crowding strata, amplitudes (primary and crowded), structure scales, controls, detector reference, frozen rules"
  data_inputs: "Public STScI bucket roman/public/1054/L4 F146 _cat.parquet files for the frozen selected exposures (4 per subfield, sequence _0001 excluded; inventory in bundle). No other downloads. Frozen rules dated 2026-12-13 in the bundle; amendments, if any, are dated there."
summary_rows:
- label: "Sample"
  value: "primary rows: 2696505; 24 exposures (4 per subfield target), F146 only"
  dim: "Primary: AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Crowding"
  value: "sf0: 1617351 loose rows, median nn 0.93 arcsec, nn>1 arcsec 708425, 0.3-1 arcsec 906575; sf1: 614352 loose rows, median nn 1.31 arcsec, nn>1 arcsec 426580, 0.3-1 arcsec 186658; sf2: 647208 loose rows, median nn 1.26 arcsec, nn>1 arcsec 435805, 0.3-1 arcsec 209980; sf3: 503061 loose rows, median nn 1"
  dim: "Per-subfield neighbour-distance strata on the loose mag/S-N sample (bundle crowding_strata.csv)"
- label: "Variation amplitudes"
  value: "- **Subfield 0 F146** (18 of 18 detectors reach >=4 bins with n>=20 and >=200 primary rows): A_fwhm median 0.0383 (noise 0.0047, signal diagnostic 0.0380); A_e median 0.0062 (noise 0.0014, signal diagnostic 0.0060); df range median 0.1304.; - **Subfield 1 F146** (18 of 18 detectors reach >=4 bins with n>=20 and >=200 primary rows): A_fwhm median 0.0122 (noise 0.0055, signal diagnostic 0.0100); A_e"
  dim: "Detector medians per subfield, 4x4 bins n>=20; see Measured for noise floors and scramble comparison"
- label: "Controls"
  value: "C1 exposure halves: sf0: r_df=0.87, r_de=0.40 (n=18); sf1: r_df=0.63, r_de=0.02 (n=18); sf2: r_df=0.81, r_de=0.76 (n=18); sf3: r_df=0.61, r_de=-0.19 (n=18); sf4: r_df=0.51, r_de=0.89 (n=18); sf5: r_df=0.12, r_de=0.30 (n=18)"
  dim: "Position scramble (C3) is the binding spatial test; planted-field slopes (C4) in Measured"
- label: "Outlier bins"
  value: "19 bins pass the frozen outlier gate; see bundle"
  dim: "Gate combines 5-sigma analytic deviations, exposure split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation maps in bulge program 1054 (F146)

Measurement only. No candidate is claimed. This entry is the bulge
per-subfield counterpart of the deep-field spatial model: the deep-field
entry pools each program/filter/detector, whereas here every bulge
subfield (6 pointings) is mapped separately per detector, because the
bulge fields differ strongly in crowding and a pooled map would mix
them. PR922 measured the per-star ellipticity locus per detector; it did
not map FWHM across a detector per subfield, did not build a
detector-frame ellipticity vector field with a noise floor, did not
measure smoothness scales, and did not test spatial replication.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1054 shape statistic
was computed (bundle). Inputs are public Level-4 F146 catalogues for
program 1054, slimmed locally to shape columns (raw files deleted).
Exposures: 4 per subfield, evenly spaced in exposure-id order from the
pool excluding sequence _0001 (first-exposure trailing is reported for
some 1054 visits; the exclusion is blind to shapes). Subfield comes
from the exposure-id digit, verified for each selected exposure against
its wfi01 footprint centroid (positions only; failures logged in the
fetch log and dropped). The primary star sample is identical to the
deep-field entry for comparability: AB 17.5-21.0 from psf_flux, S/N>50,
nearest neighbour beyond 1 arcsec, not extended, at least 20 pixels
from a detector edge; no catalogue flag is a cut.

Crowding is a stated axis in the bulge. Per subfield, the loose
mag/S-N sample splits by neighbour distance as: sf0: 1617351 loose rows, median nn 0.93 arcsec, nn>1 arcsec 708425, 0.3-1 arcsec 906575; sf1: 614352 loose rows, median nn 1.31 arcsec, nn>1 arcsec 426580, 0.3-1 arcsec 186658; sf2: 647208 loose rows, median nn 1.26 arcsec, nn>1 arcsec 435805, 0.3-1 arcsec 209980; sf3: 503061 loose rows, median nn 1.36 arcsec, nn>1 arcsec 361134, 0.3-1 arcsec 140960; sf4: 594789 loose rows, median nn 1.20 arcsec, nn>1 arcsec 380857, 0.3-1 arcsec 212331; sf5: 571079 loose rows, median nn 1.28 arcsec, nn>1 arcsec 383704, 0.3-1 arcsec 184495. The
headline maps use the isolated primary sample above; a crowded stratum
(0.3-1 arcsec neighbours, same other cuts) is measured as comparison
C5 only, since blending can move catalogue shapes.

Per (subfield, detector) a reference is formed from pooled primary rows
(median fwhm, semimajor, detector-frame ellipticity median vector).
Maps are per-bin deviations on frozen grids: primary 4x4 (1024 px),
secondary 2x2 and 8x8. Headline amplitudes are n-weighted rms map
deviations over bins with n>=20 (cells also need >=200 primary rows):
A_fwhm for relative FWHM deviation and A_e for the detector-frame
ellipticity deviation vector. Noise floors come from a 2000-draw Monte
Carlo of bin medians using analytic MAD-based bin sigmas; headline
amplitudes are not noise-subtracted, and a labelled diagnostic signal
amplitude is reported beside them. Smoothness uses the semivariogram
(pooled over detectors of a subfield) with the frozen structure-scale
rule.

## Measured

- **Subfield 0 F146** (18 of 18 detectors reach >=4 bins with n>=20 and >=200 primary rows): A_fwhm median 0.0383 (noise 0.0047, signal diagnostic 0.0380); A_e median 0.0062 (noise 0.0014, signal diagnostic 0.0060); df range median 0.1304.
- **Subfield 1 F146** (18 of 18 detectors reach >=4 bins with n>=20 and >=200 primary rows): A_fwhm median 0.0122 (noise 0.0055, signal diagnostic 0.0100); A_e median 0.0031 (noise 0.0010, signal diagnostic 0.0029); df range median 0.0470.
- **Subfield 2 F146** (18 of 18 detectors reach >=4 bins with n>=20 and >=200 primary rows): A_fwhm median 0.0039 (noise 0.0054, signal diagnostic 0.0000); A_e median 0.0038 (noise 0.0009, signal diagnostic 0.0037); df range median 0.0124.
- **Subfield 3 F146** (18 of 18 detectors reach >=4 bins with n>=20 and >=200 primary rows): A_fwhm median 0.0072 (noise 0.0058, signal diagnostic 0.0036); A_e median 0.0030 (noise 0.0011, signal diagnostic 0.0028); df range median 0.0271.
- **Subfield 4 F146** (18 of 18 detectors reach >=4 bins with n>=20 and >=200 primary rows): A_fwhm median 0.0215 (noise 0.0056, signal diagnostic 0.0208); A_e median 0.0029 (noise 0.0009, signal diagnostic 0.0027); df range median 0.0854.
- **Subfield 5 F146** (18 of 18 detectors reach >=4 bins with n>=20 and >=200 primary rows): A_fwhm median 0.0048 (noise 0.0057, signal diagnostic 0.0000); A_e median 0.0024 (noise 0.0010, signal diagnostic 0.0022); df range median 0.0169.
- **Subfields without measurable detectors.** All six subfields have at least one measurable detector.
- **Structure scales.** subfield 0 F146 df: 1936 (grid 8, 18 qualifying detectors); subfield 0 F146 de: 2285 (grid 8, 18 qualifying detectors); subfield 1 F146 df: 1428 (grid 8, 18 qualifying detectors); subfield 1 F146 de: 2478 (grid 8, 18 qualifying detectors); subfield 2 F146 df: 767 (grid 8, 18 qualifying detectors); subfield 2 F146 de: 2494 (grid 8, 18 qualifying detectors); subfield 3 F146 df: 700 (grid 8, 18 qualifying detectors); subfield 3 F146 de: 2393 (grid 8, 18 qualifying detectors); subfield 4 F146 df: <=512 (grid 8, 18 qualifying detectors); subfield 4 F146 de: 2469 (grid 8, 18 qualifying detectors); subfield 5 F146 df: <=512 (grid 8, 18 qualifying detectors); subfield 5 F146 de: 2372 (grid 8, 18 qualifying detectors).
- **Split-half by exposure (C1).** Median correlations between
  odd/even exposure-half maps per subfield (df / de): sf0: r_df=0.87, r_de=0.40 (n=18); sf1: r_df=0.63, r_de=0.02 (n=18); sf2: r_df=0.81, r_de=0.76 (n=18); sf3: r_df=0.61, r_de=-0.19 (n=18); sf4: r_df=0.51, r_de=0.89 (n=18); sf5: r_df=0.12, r_de=0.30 (n=18).
- **Bright/faint split (C2).** sf0: r_df=0.94, r_de=0.29 (n=18); sf1: r_df=0.04, r_de=0.32 (n=17); sf2: r_df=0.19, r_de=0.20 (n=14); sf3: r_df=-0.18, r_de=0.16 (n=12); sf4: r_df=0.02, r_de=0.06 (n=11); sf5: r_df=-0.14, r_de=-0.01 (n=13). Any magnitude-level offset
  in the FWHM maps is in the bundle controls table (median absolute
  half differences); FWHM maps must be applied at a matched magnitude
  mix if the bright/faint levels differ.
- **Position scramble (C3, x10).** sf0: A_fwhm real 0.0383 vs scramble 0.0047; A_e real 0.0062 vs scramble 0.0011; sf1: A_fwhm real 0.0122 vs scramble 0.0015; A_e real 0.0031 vs scramble 0.0008; sf2: A_fwhm real 0.0039 vs scramble 0.0012; A_e real 0.0038 vs scramble 0.0007; sf3: A_fwhm real 0.0072 vs scramble 0.0016; A_e real 0.0030 vs scramble 0.0008; sf4: A_fwhm real 0.0215 vs scramble 0.0017; A_e real 0.0029 vs scramble 0.0007; sf5: A_fwhm real 0.0048 vs scramble 0.0014; A_e real 0.0024 vs scramble 0.0007. Where the
  real amplitude is at its scramble level, no spatial detection is
  claimed for that subfield/quantity despite the analytic noise
  diagnostic; the scramble comparison is the binding test. Note the
  two noise estimates disagree in scale for FWHM: the analytic floor
  (MAD-based) is larger than the scramble level in subfields 1-5,
  because the pooled fwhm spread is inflated by its magnitude
  dependence (C2 median bright-faint level difference is in the
  bundle). Where A_fwhm_sig is therefore zero (subfields 2 and 5
  medians) but the real amplitude is still about 3x its scramble
  level, we claim only a small position-tied variation of the
  observed size, not the larger analytic signal diagnostic.
- **Planted field (C4).** Slopes (recovered/injected, through origin):
  sf0: df slope 0.78, de slopes 0.88/0.92; sf1: df slope 0.79, de slopes 0.91/0.91; sf2: df slope 0.96, de slopes 0.94/0.91; sf3: df slope 0.91, de slopes 0.93/0.91; sf4: df slope 0.94, de slopes 0.93/0.92; sf5: df slope 0.93, de slopes 0.92/0.92. Slopes near 1 validate the binning
  pipeline; low slopes bound the maps in that subfield.
- **Crowded stratum (C5).** sf0: crowded A_fwhm 0.0388 / A_e 0.0071 (18 dets) vs primary 0.0383 / 0.0062; sf1: crowded A_fwhm 0.0134 / A_e 0.0035 (18 dets) vs primary 0.0122 / 0.0031; sf2: crowded A_fwhm 0.0054 / A_e 0.0034 (18 dets) vs primary 0.0039 / 0.0038; sf3: crowded A_fwhm 0.0109 / A_e 0.0036 (18 dets) vs primary 0.0072 / 0.0030; sf4: crowded A_fwhm 0.0283 / A_e 0.0031 (18 dets) vs primary 0.0215 / 0.0029; sf5: crowded A_fwhm 0.0081 / A_e 0.0028 (18 dets) vs primary 0.0048 / 0.0024. Crowded amplitudes
  are a comparison only and are not interpreted as PSF detections.
- **Outlier bins.** 19 4x4 bins pass the frozen gate
  (5-sigma analytic deviation in both df and de, exposure-half
  sign/vector agreement, bright/faint df sign agreement).
  Passing bins are listed in the bundle.

## Inferred

Within a bulge detector, the catalogue PSF shape varies across the
detector at the level of the per-subfield amplitudes above, and the
maps replicate (or not) exactly as the split-half and scramble
controls state for each subfield. Practical consequence, stated
cautiously: bulge searches that cut on catalogue fwhm or ellipticity
should use a local baseline (subfield, detector position, magnitude
mix, and neighbour-distance stratum matched), not a single per-detector
number, because crowding differs by subfield and the crowded stratum
does not give the same amplitudes as the isolated primary.

## Confidence and limits

Confidence rests on the agreeing controls reported per subfield:
exposure split-half replication, scramble collapse, and planted
recovery. Limits: catalogue columns only (no pixel re-measurement);
F146 only; 4 exposures per subfield with sequence _0001 excluded by
rule; isolated primary for headline maps (crowded comparison only,
blending not modelled); the earliest selected exposure in several
subfields has a broader median catalogue fwhm than the later three
(per-exposure diagnostics in the bundle summary), included by the
evenly-spaced rule and diluted across the four exposures;
detector-frame ellipticity is the headline
observable (sky-frame medians in rebuilt bin tables); subfield from
exposure-id digit verified by wfi01 footprint position; no
latent-image test applies because no source is claimed; known-object
checks are not applicable.
