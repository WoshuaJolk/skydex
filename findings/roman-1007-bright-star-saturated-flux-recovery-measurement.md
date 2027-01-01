---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1007-bright-star-saturated-flux-recovery-measurement
name: "Roman saturated-flux recovery for bright Gaia DR4 stars (G<13) in program 1007 pointings, all 8 filters"
short_description: "Gaia G<13 flux recovery vs saturation in Roman 1007 (8 filters): 231 gated outliers"
claim: "Measurement, not a candidate list. For Gaia DR4 stars with G<13 in the program-1007 pointings (17 pointings, 8 filters as on disk, Roman epoch 2026-11-14/15), the Roman L4 catalogue psf flux is compared with the flux predicted from Gaia G plus a per-filter quadratic BP-RP colour term fitted on unsaturated controls (G 16-18, same data). 266 stars with G<13 lie in the Gaia box; 119 have at least one Roman detection in the _0001 census (136 exposures, 2448 detector catalogues). Frozen gates (residual >= max(0.20, 5 sigma) mag, aper02 confirmation >= 0.15 mag, and same-sign residuals in >=2 pointings) yield 231 gated outlier rows in the G<13 bright sample (231 flux-loss, 0 flux-excess; 558 gated rows at all G<18 in the full table). Unsaturated-control false-outlier rates, a G-binned onset curve, colour scramble, split-half by pointing, displaced-position controls, planted magnitude offsets, and a capped L2 pixel/DQ vet are reported beside the real counts. Positive residual means Roman flux missing vs the Gaia prediction; single-night variability against a Gaia-mean magnitude cannot be separated for any one star without the pixel signature. No new objects are claimed: every subject is a catalogued Gaia DR4 star."
claim_type: measurement
status: candidate
kind: bright-star-saturated-flux-recovery-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-1007-bright-star-saturated-flux-recovery-measurement/fig_onset.png
    label: "Residual (Roman psf mag minus Gaia-predicted mag) vs Gaia G per filter, 1007 _0001 census. Grey: control-range stars; crimson: G<15. Dashed lines at +/-0.20 mag."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1007-bright-star-saturated-flux-recovery-measurement/fig_bright_resid.png
  figure_caption: "Bright stars only (G<13): residual vs predicted Roman mag per filter. Crimson points are gated FLUX-LOSS-OUTLIER rows; dashed lines are the 0.20 mag gate components."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1007 (WFI Bandpass Uniformity), 17 pointings, 2026-11-14/15
- Gaia DR4 (gaiadr4.gaia_source) bright sample G<13; PM-propagated to 2026.87
- Distinct from the program-1087 Kepler-tile bright-flux measurement (kepbrightflux; different program/footprint) and from the program-1043/1026 bright-flux measurements (different exposures); any Skydex-index hit is reported as REPEAT-SKYDEX
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1007 (WFI Bandpass Uniformity, Casertano), public products via STScI (L4 per-exposure catalogues; L2 cal cutouts for capped pixel vet); Gaia DR4 via ESA TAP (canary-gated, retries logged)"
reproduce:
  command: "sh findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/run_all.sh"
  files:
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/run_all.sh
    label: "Gated pipeline in order (audit, download, Gaia, match, gates, planted, pixel, figures/entry)"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >=40, never start at >=48, one worker)"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/00_audit.py
    label: "Bucket census of program 1007 (counts/filters/exposure ids only)"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/01_download.py
    label: "Slim _0001-census L4 catalogues (8 filters x 18 detectors), raw files deleted after slimming"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/02_gaia.py
    label: "Gaia DR4 canary + box query (G<18), PM propagation, vari_summary lookup"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/03_match.py
    label: "Nearest-detection matching within 2.5 arcsec, pointing assignment, displaced-position control C5"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/04_gates.py
    label: "Per-filter Gaia prediction fits on unsaturated controls, frozen categories, per-pointing splits, controls C1-C4"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/05_planted.py
    label: "Planted tests: magnitude offsets on fit-sample hosts + synthetic saturated/clean stamps through the growth code"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/06_pixel.py
    label: "Capped (<=6) L2 pixel/DQ vet of FLUX-LOSS-OUTLIER rows via range-request cutouts"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/07_figs_entry.py
    label: "Figures, tables bundle and this entry (numbers read from measured tables)"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/calcut.py
    label: "Range-request L2 cal cutout reader (copied from the sibling 1026 bright-flux code, unedited except docstring path)"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/common.py
    label: "HTTP range helpers for calcut (copied with it)"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/growthlib.py
    label: "Aperture growth-curve and DQ-count helpers (copied with calcut)"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/RULES.md
    label: "Frozen rules with dated amendments A1/A2 (written before any Gaia success or matched bright flux)"
  - path: findings/code/roman-1007-bright-star-saturated-flux-recovery-measurement/HANDOFF.md
    label: "Agent handoff log (status, TAP 503 retries, staging/validator record)"
  - path: findings/assets/roman-1007-bright-star-saturated-flux-recovery-measurement/fig_onset.png
    label: "Residual vs Gaia G per filter (saturation onset plot)"
  - path: findings/assets/roman-1007-bright-star-saturated-flux-recovery-measurement/fig_bright_resid.png
    label: "Bright-star residuals vs predicted mag with gate lines"
  - path: findings/assets/roman-1007-bright-star-saturated-flux-recovery-measurement/fig_pointings.png
    label: "Per-pointing residuals for the largest gated outliers"
  - path: findings/assets/roman-1007-bright-star-saturated-flux-recovery-measurement/fig_stamps.png
    label: "L2 stamp + DQ-saturated contact sheet for capped pixel-vet rows"
  - path: findings/assets/roman-1007-bright-star-saturated-flux-recovery-measurement/tables.txt
    label: "Summary numbers, controls JSON, planted results, pixel vet, gated outlier table, frozen rules, Gaia query log"
  data_inputs: "Public STScI bucket roman/public/1007 L4 _cat.parquet (_0001 census, 2448 detector files slimmed on the fly, raws deleted) and L2 _cal.asdf range-request cutouts for <=6 capped rows; Gaia DR4 gaiadr4.gaia_source + vari_summary via ESA TAP (canary-gated; endpoint 503 retries logged in gaia_queries.log). Frozen RULES.md dated 2026-12-13 with amendments A1/A2 before any matched bright flux. Full row-level tables (matches.parquet, star_filter.csv, bright_measurements.csv) are rebuilt by run_all.sh and kept in the project work folder, bundled here where small."
summary_rows:
- label: "Bright sample"
  value: "266 Gaia DR4 stars G<13 in box; 119 with >=1 Roman detection (_0001 census)"
  dim: "Box RA 293.55-295.30, Dec 45.80-46.90 expanded around the 17-pointing mosaic; NO-ROMAN-DETECTION rows listed in work tables"
- label: "Gated outliers"
  value: "231 bright (G<13) star-filter rows (231 flux-loss, 0 flux-excess); 558 at all G"
  dim: "Gate: |resid|>=max(0.20, 5 sigma_filter) mag, aper02 confirmation, >=2 same-sign pointings; per-filter validity gate sigma<=0.06 mag"
- label: "Per-filter fits"
  value: "see Measured section (8 filters)"
  dim: "Quadratic in BP-RP fitted on unsaturated controls (G 16-18) separately per filter"
- label: "Controls"
  value: "C1 false-outlier rates, C2 onset curve, C3 scramble, C4 split-half by pointing, C5 displaced positions in tables bundle"
  dim: "Identical frozen gate applied to controls; C5 expected ~0 bright matches at +60 arcsec Dec"
---

# Roman saturated-flux recovery for bright Gaia DR4 stars in program 1007

Measurement only. No new object is claimed: every subject is a catalogued
Gaia DR4 star. Program 1007 ("WFI Bandpass Uniformity") imaged 17 pointings
in 8 filters (F062, F087, F106, F129, F146, F158, F184, F213) on
2026-11-14/15, 4 subpixel exposures per visit, 66.41188 s (F146 60.08694 s).
The catalogue census here uses exposure _0001 of each visit (136 exposures,
2448 detector catalogues; Amendment A1 in the rules bundle: the four
subpixel exposures are near-duplicates). There is one night, so replication
is across pointings, not dates.

## Method (frozen 2026-12-13, before any Gaia success or matched flux)

Gaia DR4 stars with G<18 in an expanded box were matched (PM-propagated to
2026.87, nearest detection within 2.5 arcsec, no flag/sharpness cuts at
measurement stage) to the slimmed _0001 catalogues. Per filter, a quadratic
(Gaia prediction) Roman mag = G + a + b*(BP-RP) + c*(BP-RP)^2 was fitted on
unsaturated controls (G 16-18, saturated-bit fraction 0, sharpness
0.3-1.3, >=3 detections in >=2 pointings; pre-declared widening to G>=15 if
<100 fit stars). A filter's residuals are tabled only if its fit passes the
validity gate (n_fit>=100 and robust sigma <=0.06 mag). Residual = measured
median Roman psf mag - predicted mag (positive = flux missing). A
star-filter is a gated FLUX-LOSS-OUTLIER iff residual >= max(0.20, 5 sigma)
mag, the aper02 residual is >=0.15 mag, and >=2 pointings have residuals
>=+0.15 mag (flux-excess mirrored). Stars whose BP-RP lies outside the fit
range are COLOUR-EXTRAPOLATED (no residual). Full frozen text: RULES.md in
the code bundle.

## Measured

Per-filter fits (controls only):

- F062: n_fit=920 sigma=0.0150 mag valid=True widened=False
- F087: n_fit=892 sigma=0.0141 mag valid=True widened=False
- F106: n_fit=873 sigma=0.0197 mag valid=True widened=False
- F129: n_fit=886 sigma=0.0210 mag valid=True widened=False
- F146: n_fit=790 sigma=0.0227 mag valid=True widened=False
- F158: n_fit=878 sigma=0.0306 mag valid=True widened=False
- F184: n_fit=892 sigma=0.0357 mag valid=True widened=False
- F213: n_fit=883 sigma=0.0332 mag valid=True widened=False

Bright sample: 266 Gaia DR4 stars with G<13 in the box;
119 have >=1 Roman detection in the census. Category counts over
bright star-filters: {'COLOUR-EXTRAPOLATED': 140, 'FLUX-LOSS-OUTLIER': 231, 'INSUFFICIENT-EPOCHS': 331, 'INTERMEDIATE': 31, 'NO-ROMAN-DETECTION': 147, 'RECOVERED': 32}.

Match quality and the displaced control (C5, +60 arcsec in Dec):
{'n_files': 136, 'n_matches': 123577, 'n_stars': 3419, 'n_bright_stars': 119, 'sep_med': 0.005007922795884185, 'sep_p90': 0.016007314274961087, 'C5_displaced': {'n_shift_matches': 26520, 'n_shift_bright': 1132, 'n_shift_stars': 1675, 'n_shift_bright_stars': 61}}

### Gated outlier table (headline, G<13 bright sample)

231 bright rows pass every frozen gate (231 flux-loss,
0 flux-excess; Amendment A4). The full gated table at all
G<18 has 558 rows (composition by G bin in tables.txt; the non-bright gated rows
are the near-bright/mid-G onset population, also counted in controls C1/C2).

sep_med is the median Gaia-to-catalogue separation for the row (arcsec). For
unsaturated matches it is ~0.005 arcsec; for bright-star matches the median over
all bright matches is ~0.45 arcsec — saturated cores displace catalogue
centroids. Rows flagged EXTREME-CATALOGUE-FAILURE (resid_psf > +3 mag) have
matched-row fluxes that are not measurements of the star; the pixel vet below
shows the bright star present in the aperture with flux still recovering
beyond R30.

- F062 Gaia DR4 2128132556891272320: G=12.666, BP-RP=0.447, resid_psf=+0.218 mag, resid_aper02=+8.439, sep_med=0.041 arcsec, n_det=4, n_pointings=4, n_pt_loss=2, n_pt_excess=0, sat_frac=0.75, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F062 Gaia DR4 2080088223783772416: G=12.352, BP-RP=1.836, resid_psf=+0.220 mag, resid_aper02=+8.455, sep_med=0.137 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=1, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F062 Gaia DR4 2128172650403721344: G=12.927, BP-RP=0.797, resid_psf=+1.258 mag, resid_aper02=+9.284, sep_med=0.125 arcsec, n_det=7, n_pointings=7, n_pt_loss=6, n_pt_excess=0, sat_frac=0.57, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F062 Gaia DR4 2128141593502619264: G=11.861, BP-RP=0.512, resid_psf=+1.434 mag, resid_aper02=+5.508, sep_med=0.230 arcsec, n_det=9, n_pointings=9, n_pt_loss=8, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F062 Gaia DR4 2080095237469506816: G=12.243, BP-RP=0.865, resid_psf=+1.985 mag, resid_aper02=+7.017, sep_med=0.197 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F062 Gaia DR4 2080091801498714368: G=12.894, BP-RP=1.226, resid_psf=+2.058 mag, resid_aper02=+8.942, sep_med=0.500 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=0.33, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F062 Gaia DR4 2080091079944085632: G=12.759, BP-RP=0.694, resid_psf=+2.752 mag, resid_aper02=+6.963, sep_med=0.173 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=0.71, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F062 Gaia DR4 2080095237472650496: G=12.337, BP-RP=0.829, resid_psf=+4.381 mag, resid_aper02=+5.034, sep_med=0.347 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128142418131506176: G=12.398, BP-RP=0.680, resid_psf=+4.398 mag, resid_aper02=+5.679, sep_med=0.598 arcsec, n_det=6, n_pointings=6, n_pt_loss=5, n_pt_excess=1, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128182099331770496: G=12.104, BP-RP=0.821, resid_psf=+5.193 mag, resid_aper02=+6.277, sep_med=0.661 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2080097814452909952: G=12.642, BP-RP=0.774, resid_psf=+5.264 mag, resid_aper02=+8.551, sep_med=0.939 arcsec, n_det=4, n_pointings=4, n_pt_loss=3, n_pt_excess=0, sat_frac=0.50, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128174097814836736: G=11.137, BP-RP=1.179, resid_psf=+5.910 mag, resid_aper02=+6.412, sep_med=0.662 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128132900488689664: G=12.702, BP-RP=1.132, resid_psf=+6.242 mag, resid_aper02=+8.230, sep_med=0.787 arcsec, n_det=10, n_pointings=10, n_pt_loss=7, n_pt_excess=1, sat_frac=0.40, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128141318624681088: G=10.533, BP-RP=1.469, resid_psf=+6.402 mag, resid_aper02=+6.988, sep_med=0.826 arcsec, n_det=5, n_pointings=5, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2080091011220721792: G=10.904, BP-RP=0.836, resid_psf=+6.924 mag, resid_aper02=+6.186, sep_med=0.834 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128121080738613888: G=11.062, BP-RP=1.150, resid_psf=+7.473 mag, resid_aper02=+7.034, sep_med=1.087 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128177563847880960: G=10.949, BP-RP=1.194, resid_psf=+7.592 mag, resid_aper02=+7.123, sep_med=1.287 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128169386228577152: G=10.539, BP-RP=0.688, resid_psf=+7.801 mag, resid_aper02=+7.020, sep_med=1.163 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128121802293106048: G=10.986, BP-RP=1.126, resid_psf=+8.144 mag, resid_aper02=+7.296, sep_med=1.110 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128139153963797632: G=10.546, BP-RP=0.707, resid_psf=+8.238 mag, resid_aper02=+7.674, sep_med=1.419 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128120359184082944: G=10.808, BP-RP=0.524, resid_psf=+8.440 mag, resid_aper02=+7.717, sep_med=1.199 arcsec, n_det=13, n_pointings=13, n_pt_loss=13, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2080094962594691072: G=9.358, BP-RP=1.772, resid_psf=+8.695 mag, resid_aper02=+8.013, sep_med=1.301 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128146610024316672: G=9.430, BP-RP=1.794, resid_psf=+8.760 mag, resid_aper02=+8.488, sep_med=1.387 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F062 Gaia DR4 2128178594640028800: G=8.690, BP-RP=1.661, resid_psf=+9.524 mag, resid_aper02=+9.301, sep_med=1.814 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128132591251003008: G=12.667, BP-RP=0.518, resid_psf=+0.251 mag, resid_aper02=+7.982, sep_med=0.034 arcsec, n_det=11, n_pointings=11, n_pt_loss=7, n_pt_excess=0, sat_frac=0.73, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F087 Gaia DR4 2128142418131506176: G=12.398, BP-RP=0.680, resid_psf=+0.294 mag, resid_aper02=+5.243, sep_med=0.537 arcsec, n_det=6, n_pointings=6, n_pt_loss=4, n_pt_excess=2, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F087 Gaia DR4 2128130529666798336: G=12.506, BP-RP=0.669, resid_psf=+0.690 mag, resid_aper02=+6.719, sep_med=0.066 arcsec, n_det=8, n_pointings=8, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F087 Gaia DR4 2080095237469506816: G=12.243, BP-RP=0.865, resid_psf=+0.918 mag, resid_aper02=+5.438, sep_med=1.781 arcsec, n_det=4, n_pointings=4, n_pt_loss=2, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F087 Gaia DR4 2128108883031497856: G=12.267, BP-RP=0.480, resid_psf=+1.006 mag, resid_aper02=+8.824, sep_med=0.162 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F087 Gaia DR4 2128141593502619264: G=11.861, BP-RP=0.512, resid_psf=+1.249 mag, resid_aper02=+6.232, sep_med=0.191 arcsec, n_det=9, n_pointings=9, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F087 Gaia DR4 2128132900488689664: G=12.702, BP-RP=1.132, resid_psf=+1.498 mag, resid_aper02=+8.181, sep_med=0.102 arcsec, n_det=4, n_pointings=4, n_pt_loss=2, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F087 Gaia DR4 2128119878147696256: G=12.700, BP-RP=0.524, resid_psf=+1.519 mag, resid_aper02=+9.065, sep_med=0.113 arcsec, n_det=8, n_pointings=8, n_pt_loss=4, n_pt_excess=0, sat_frac=0.62, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F087 Gaia DR4 2080091079944085632: G=12.759, BP-RP=0.694, resid_psf=+1.951 mag, resid_aper02=+7.946, sep_med=0.672 arcsec, n_det=7, n_pointings=7, n_pt_loss=6, n_pt_excess=0, sat_frac=0.43, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F087 Gaia DR4 2128113246718154368: G=12.894, BP-RP=1.396, resid_psf=+2.852 mag, resid_aper02=+9.172, sep_med=0.194 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=0, sat_frac=0.67, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F087 Gaia DR4 2128132556891272320: G=12.666, BP-RP=0.447, resid_psf=+4.117 mag, resid_aper02=+8.711, sep_med=0.700 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=0.50, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2080095512350543744: G=12.465, BP-RP=1.304, resid_psf=+5.625 mag, resid_aper02=+6.205, sep_med=2.223 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=0.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2080091011220721792: G=10.904, BP-RP=0.836, resid_psf=+6.171 mag, resid_aper02=+6.017, sep_med=0.518 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128177563847880960: G=10.949, BP-RP=1.194, resid_psf=+6.315 mag, resid_aper02=+5.758, sep_med=0.986 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128172650403721344: G=12.927, BP-RP=0.797, resid_psf=+6.472 mag, resid_aper02=+7.659, sep_med=1.195 arcsec, n_det=9, n_pointings=9, n_pt_loss=8, n_pt_excess=0, sat_frac=0.33, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128139153963797632: G=10.546, BP-RP=0.707, resid_psf=+6.793 mag, resid_aper02=+7.122, sep_med=0.835 arcsec, n_det=8, n_pointings=8, n_pt_loss=8, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2080095782926208256: G=11.453, BP-RP=2.003, resid_psf=+6.831 mag, resid_aper02=+7.244, sep_med=1.075 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128120359184082944: G=10.808, BP-RP=0.524, resid_psf=+7.173 mag, resid_aper02=+6.854, sep_med=1.075 arcsec, n_det=12, n_pointings=12, n_pt_loss=12, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128115716317256448: G=12.151, BP-RP=1.584, resid_psf=+7.181 mag, resid_aper02=+6.441, sep_med=0.869 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128141318624681088: G=10.533, BP-RP=1.469, resid_psf=+7.280 mag, resid_aper02=+6.757, sep_med=1.413 arcsec, n_det=9, n_pointings=9, n_pt_loss=9, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128121080738613888: G=11.062, BP-RP=1.150, resid_psf=+7.890 mag, resid_aper02=+7.402, sep_med=1.177 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128174097814836736: G=11.137, BP-RP=1.179, resid_psf=+7.992 mag, resid_aper02=+7.238, sep_med=1.263 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128121802293106048: G=10.986, BP-RP=1.126, resid_psf=+8.078 mag, resid_aper02=+7.341, sep_med=1.255 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128146610024316672: G=9.430, BP-RP=1.794, resid_psf=+8.232 mag, resid_aper02=+7.672, sep_med=1.336 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128169386228577152: G=10.539, BP-RP=0.688, resid_psf=+8.398 mag, resid_aper02=+7.735, sep_med=1.471 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128178594640028800: G=8.690, BP-RP=1.661, resid_psf=+8.626 mag, resid_aper02=+8.178, sep_med=1.805 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2080094962594691072: G=9.358, BP-RP=1.772, resid_psf=+8.675 mag, resid_aper02=+7.827, sep_med=1.412 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2128121454395157760: G=12.288, BP-RP=0.769, resid_psf=+9.056 mag, resid_aper02=+9.381, sep_med=1.593 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=0, sat_frac=0.33, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F087 Gaia DR4 2080098123690631552: G=12.700, BP-RP=1.487, resid_psf=+10.062 mag, resid_aper02=+9.604, sep_med=2.372 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=0, sat_frac=0.33, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128144823317868288: G=12.205, BP-RP=0.458, resid_psf=+0.232 mag, resid_aper02=+9.294, sep_med=0.049 arcsec, n_det=5, n_pointings=5, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F106 Gaia DR4 2128108883031497856: G=12.267, BP-RP=0.480, resid_psf=+0.734 mag, resid_aper02=+9.074, sep_med=0.130 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F106 Gaia DR4 2128132556891272320: G=12.666, BP-RP=0.447, resid_psf=+2.224 mag, resid_aper02=+6.000, sep_med=0.124 arcsec, n_det=10, n_pointings=10, n_pt_loss=8, n_pt_excess=1, sat_frac=0.90, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F106 Gaia DR4 2128132385092596352: G=12.353, BP-RP=0.439, resid_psf=+2.893 mag, resid_aper02=+7.674, sep_med=0.239 arcsec, n_det=11, n_pointings=11, n_pt_loss=7, n_pt_excess=0, sat_frac=0.55, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F106 Gaia DR4 2128141593502619264: G=11.861, BP-RP=0.512, resid_psf=+3.306 mag, resid_aper02=+5.755, sep_med=0.302 arcsec, n_det=9, n_pointings=9, n_pt_loss=6, n_pt_excess=1, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2080095237469506816: G=12.243, BP-RP=0.865, resid_psf=+4.183 mag, resid_aper02=+5.806, sep_med=1.198 arcsec, n_det=4, n_pointings=4, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2080095237472650496: G=12.337, BP-RP=0.829, resid_psf=+4.531 mag, resid_aper02=+4.954, sep_med=0.350 arcsec, n_det=4, n_pointings=4, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128142418131506176: G=12.398, BP-RP=0.680, resid_psf=+5.343 mag, resid_aper02=+5.548, sep_med=0.747 arcsec, n_det=5, n_pointings=5, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128182099331770496: G=12.104, BP-RP=0.821, resid_psf=+5.572 mag, resid_aper02=+5.585, sep_med=0.628 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=0.67, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128139153963797632: G=10.546, BP-RP=0.707, resid_psf=+5.592 mag, resid_aper02=+5.565, sep_med=0.687 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2080098536007525120: G=10.702, BP-RP=1.159, resid_psf=+5.756 mag, resid_aper02=+6.240, sep_med=0.665 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128115716317256448: G=12.151, BP-RP=1.584, resid_psf=+6.124 mag, resid_aper02=+5.652, sep_med=0.749 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128172650403721344: G=12.927, BP-RP=0.797, resid_psf=+6.183 mag, resid_aper02=+7.430, sep_med=1.442 arcsec, n_det=5, n_pointings=5, n_pt_loss=3, n_pt_excess=0, sat_frac=0.40, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128174097814836736: G=11.137, BP-RP=1.179, resid_psf=+6.332 mag, resid_aper02=+6.654, sep_med=1.035 arcsec, n_det=5, n_pointings=5, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2080474740782744832: G=12.809, BP-RP=0.616, resid_psf=+6.610 mag, resid_aper02=+6.800, sep_med=0.708 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=0, sat_frac=0.33, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2080095782926208256: G=11.453, BP-RP=2.003, resid_psf=+6.751 mag, resid_aper02=+6.138, sep_med=1.110 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2080091011220721792: G=10.904, BP-RP=0.836, resid_psf=+6.831 mag, resid_aper02=+6.788, sep_med=0.892 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128169386228577152: G=10.539, BP-RP=0.688, resid_psf=+6.902 mag, resid_aper02=+6.438, sep_med=1.125 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128120359184082944: G=10.808, BP-RP=0.524, resid_psf=+6.952 mag, resid_aper02=+6.695, sep_med=0.980 arcsec, n_det=12, n_pointings=12, n_pt_loss=12, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128141318624681088: G=10.533, BP-RP=1.469, resid_psf=+7.610 mag, resid_aper02=+7.447, sep_med=1.346 arcsec, n_det=9, n_pointings=9, n_pt_loss=9, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128121802293106048: G=10.986, BP-RP=1.126, resid_psf=+7.731 mag, resid_aper02=+7.316, sep_med=1.328 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128121080738613888: G=11.062, BP-RP=1.150, resid_psf=+7.805 mag, resid_aper02=+7.319, sep_med=1.310 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128146610024316672: G=9.430, BP-RP=1.794, resid_psf=+7.806 mag, resid_aper02=+7.229, sep_med=1.323 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2080094962594691072: G=9.358, BP-RP=1.772, resid_psf=+7.991 mag, resid_aper02=+7.414, sep_med=1.344 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128177563847880960: G=10.949, BP-RP=1.194, resid_psf=+8.001 mag, resid_aper02=+7.556, sep_med=1.466 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F106 Gaia DR4 2128178594640028800: G=8.690, BP-RP=1.661, resid_psf=+8.244 mag, resid_aper02=+7.658, sep_med=1.844 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128132591251003008: G=12.667, BP-RP=0.518, resid_psf=+1.448 mag, resid_aper02=+6.808, sep_med=0.112 arcsec, n_det=9, n_pointings=9, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F129 Gaia DR4 2080474740782744832: G=12.809, BP-RP=0.616, resid_psf=+1.554 mag, resid_aper02=+7.479, sep_med=0.131 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F129 Gaia DR4 2080091079944085632: G=12.759, BP-RP=0.694, resid_psf=+2.008 mag, resid_aper02=+5.127, sep_med=0.206 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=0.86, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F129 Gaia DR4 2128119878147696256: G=12.700, BP-RP=0.524, resid_psf=+2.097 mag, resid_aper02=+5.497, sep_med=0.137 arcsec, n_det=4, n_pointings=4, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F129 Gaia DR4 2128154409685007488: G=12.838, BP-RP=0.675, resid_psf=+2.100 mag, resid_aper02=+7.086, sep_med=0.145 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=0, sat_frac=0.67, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F129 Gaia DR4 2128132385092596352: G=12.353, BP-RP=0.439, resid_psf=+2.118 mag, resid_aper02=+7.643, sep_med=0.149 arcsec, n_det=5, n_pointings=5, n_pt_loss=5, n_pt_excess=0, sat_frac=0.80, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F129 Gaia DR4 2128130529666798336: G=12.506, BP-RP=0.669, resid_psf=+2.121 mag, resid_aper02=+7.937, sep_med=0.146 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=0.75, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F129 Gaia DR4 2128172650403721344: G=12.927, BP-RP=0.797, resid_psf=+4.011 mag, resid_aper02=+6.266, sep_med=0.785 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=0.50, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128141593502619264: G=11.861, BP-RP=0.512, resid_psf=+4.069 mag, resid_aper02=+5.410, sep_med=0.397 arcsec, n_det=8, n_pointings=8, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128108883031497856: G=12.267, BP-RP=0.480, resid_psf=+4.943 mag, resid_aper02=+7.383, sep_med=0.828 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=0.33, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2080095237472650496: G=12.337, BP-RP=0.829, resid_psf=+5.021 mag, resid_aper02=+4.801, sep_med=0.481 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2080095512350543744: G=12.465, BP-RP=1.304, resid_psf=+5.378 mag, resid_aper02=+5.747, sep_med=2.229 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=0.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2080098536007525120: G=10.702, BP-RP=1.159, resid_psf=+5.684 mag, resid_aper02=+5.476, sep_med=0.537 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2080091011220721792: G=10.904, BP-RP=0.836, resid_psf=+5.946 mag, resid_aper02=+6.284, sep_med=0.756 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=0.75, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128115716317256448: G=12.151, BP-RP=1.584, resid_psf=+6.224 mag, resid_aper02=+5.599, sep_med=0.869 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128120359184082944: G=10.808, BP-RP=0.524, resid_psf=+6.368 mag, resid_aper02=+5.951, sep_med=0.979 arcsec, n_det=12, n_pointings=12, n_pt_loss=12, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128174097814836736: G=11.137, BP-RP=1.179, resid_psf=+6.498 mag, resid_aper02=+6.643, sep_med=1.077 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128121802293106048: G=10.986, BP-RP=1.126, resid_psf=+6.618 mag, resid_aper02=+6.860, sep_med=0.973 arcsec, n_det=8, n_pointings=8, n_pt_loss=8, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128182099331770496: G=12.104, BP-RP=0.821, resid_psf=+6.901 mag, resid_aper02=+6.570, sep_med=1.069 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=0.67, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128169386228577152: G=10.539, BP-RP=0.688, resid_psf=+6.925 mag, resid_aper02=+6.732, sep_med=1.234 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2080095782926208256: G=11.453, BP-RP=2.003, resid_psf=+6.978 mag, resid_aper02=+6.467, sep_med=1.264 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128174024794840576: G=12.066, BP-RP=1.267, resid_psf=+7.044 mag, resid_aper02=+6.763, sep_med=1.110 arcsec, n_det=5, n_pointings=5, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128139153963797632: G=10.546, BP-RP=0.707, resid_psf=+7.278 mag, resid_aper02=+6.829, sep_med=1.244 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128121080738613888: G=11.062, BP-RP=1.150, resid_psf=+7.287 mag, resid_aper02=+6.977, sep_med=1.155 arcsec, n_det=9, n_pointings=9, n_pt_loss=9, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2080094962594691072: G=9.358, BP-RP=1.772, resid_psf=+7.393 mag, resid_aper02=+7.095, sep_med=1.472 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128141318624681088: G=10.533, BP-RP=1.469, resid_psf=+7.439 mag, resid_aper02=+6.891, sep_med=1.119 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128146610024316672: G=9.430, BP-RP=1.794, resid_psf=+7.486 mag, resid_aper02=+7.038, sep_med=1.443 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128144823317868288: G=12.205, BP-RP=0.458, resid_psf=+7.613 mag, resid_aper02=+7.770, sep_med=1.448 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=0.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2080098840942920704: G=12.690, BP-RP=0.777, resid_psf=+7.615 mag, resid_aper02=+7.586, sep_med=1.407 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=0, sat_frac=0.33, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128177563847880960: G=10.949, BP-RP=1.194, resid_psf=+7.731 mag, resid_aper02=+7.368, sep_med=1.474 arcsec, n_det=5, n_pointings=5, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F129 Gaia DR4 2128178594640028800: G=8.690, BP-RP=1.661, resid_psf=+7.951 mag, resid_aper02=+7.500, sep_med=1.911 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2080091079944085632: G=12.759, BP-RP=0.694, resid_psf=+2.002 mag, resid_aper02=+7.360, sep_med=0.159 arcsec, n_det=4, n_pointings=4, n_pt_loss=3, n_pt_excess=1, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F146 Gaia DR4 2128132385092596352: G=12.353, BP-RP=0.439, resid_psf=+3.055 mag, resid_aper02=+8.244, sep_med=0.309 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2080095237472650496: G=12.337, BP-RP=0.829, resid_psf=+5.261 mag, resid_aper02=+5.186, sep_med=0.579 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128119878147696256: G=12.700, BP-RP=0.524, resid_psf=+5.262 mag, resid_aper02=+5.580, sep_med=0.606 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=0.67, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128141593502619264: G=11.861, BP-RP=0.512, resid_psf=+5.645 mag, resid_aper02=+5.422, sep_med=0.665 arcsec, n_det=9, n_pointings=9, n_pt_loss=9, n_pt_excess=0, sat_frac=0.89, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128153653770761472: G=12.915, BP-RP=1.342, resid_psf=+5.656 mag, resid_aper02=+5.410, sep_med=0.808 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128142418131506176: G=12.398, BP-RP=0.680, resid_psf=+5.927 mag, resid_aper02=+5.662, sep_med=1.185 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2080095237469506816: G=12.243, BP-RP=0.865, resid_psf=+6.149 mag, resid_aper02=+5.861, sep_med=0.794 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128108883031497856: G=12.267, BP-RP=0.480, resid_psf=+6.300 mag, resid_aper02=+5.980, sep_med=0.898 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128121454395157760: G=12.288, BP-RP=0.769, resid_psf=+6.367 mag, resid_aper02=+6.432, sep_med=1.012 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128132556891272320: G=12.666, BP-RP=0.447, resid_psf=+6.758 mag, resid_aper02=+7.405, sep_med=1.076 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=0.71, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2080091011220721792: G=10.904, BP-RP=0.836, resid_psf=+7.032 mag, resid_aper02=+6.513, sep_med=1.042 arcsec, n_det=5, n_pointings=5, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2080088223783772416: G=12.352, BP-RP=1.836, resid_psf=+7.217 mag, resid_aper02=+7.244, sep_med=1.338 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128132213293950720: G=12.259, BP-RP=1.068, resid_psf=+7.548 mag, resid_aper02=+6.935, sep_med=1.098 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128108294615372544: G=12.212, BP-RP=0.839, resid_psf=+7.570 mag, resid_aper02=+7.539, sep_med=1.274 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128113246718154368: G=12.894, BP-RP=1.396, resid_psf=+7.589 mag, resid_aper02=+7.375, sep_med=1.398 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128146610024316672: G=9.430, BP-RP=1.794, resid_psf=+7.591 mag, resid_aper02=+7.197, sep_med=1.635 arcsec, n_det=8, n_pointings=8, n_pt_loss=8, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128132900488689664: G=12.702, BP-RP=1.132, resid_psf=+7.710 mag, resid_aper02=+7.398, sep_med=1.481 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2080471201728838784: G=11.025, BP-RP=0.812, resid_psf=+7.711 mag, resid_aper02=+7.199, sep_med=1.374 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128146472585333888: G=12.925, BP-RP=1.453, resid_psf=+7.725 mag, resid_aper02=+7.416, sep_med=1.440 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128174024794840576: G=12.066, BP-RP=1.267, resid_psf=+7.890 mag, resid_aper02=+7.411, sep_med=1.409 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128174097814836736: G=11.137, BP-RP=1.179, resid_psf=+7.968 mag, resid_aper02=+7.744, sep_med=1.609 arcsec, n_det=12, n_pointings=12, n_pt_loss=12, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2080475183158818560: G=11.949, BP-RP=1.250, resid_psf=+8.004 mag, resid_aper02=+7.326, sep_med=1.378 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128182206713524096: G=12.364, BP-RP=1.643, resid_psf=+8.043 mag, resid_aper02=+7.660, sep_med=1.618 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2080090083511715072: G=12.089, BP-RP=1.339, resid_psf=+8.062 mag, resid_aper02=+7.605, sep_med=1.711 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128141318624681088: G=10.533, BP-RP=1.469, resid_psf=+8.123 mag, resid_aper02=+7.773, sep_med=1.791 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2080098536007525120: G=10.702, BP-RP=1.159, resid_psf=+8.135 mag, resid_aper02=+7.927, sep_med=1.585 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128169386228577152: G=10.539, BP-RP=0.688, resid_psf=+8.141 mag, resid_aper02=+7.915, sep_med=1.638 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128120359184082944: G=10.808, BP-RP=0.524, resid_psf=+8.183 mag, resid_aper02=+7.815, sep_med=1.811 arcsec, n_det=14, n_pointings=14, n_pt_loss=14, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2080095782926208256: G=11.453, BP-RP=2.003, resid_psf=+8.240 mag, resid_aper02=+8.013, sep_med=1.825 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128121802293106048: G=10.986, BP-RP=1.126, resid_psf=+8.341 mag, resid_aper02=+7.931, sep_med=1.861 arcsec, n_det=13, n_pointings=13, n_pt_loss=13, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128154134807134720: G=10.777, BP-RP=0.782, resid_psf=+8.374 mag, resid_aper02=+7.926, sep_med=1.724 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128139153963797632: G=10.546, BP-RP=0.707, resid_psf=+8.417 mag, resid_aper02=+7.982, sep_med=1.537 arcsec, n_det=8, n_pointings=8, n_pt_loss=8, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128177563847880960: G=10.949, BP-RP=1.194, resid_psf=+8.464 mag, resid_aper02=+7.855, sep_med=1.929 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128121080738613888: G=11.062, BP-RP=1.150, resid_psf=+8.574 mag, resid_aper02=+7.964, sep_med=1.717 arcsec, n_det=14, n_pointings=14, n_pt_loss=14, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F146 Gaia DR4 2128115716317256448: G=12.151, BP-RP=1.584, resid_psf=+8.646 mag, resid_aper02=+8.127, sep_med=1.731 arcsec, n_det=8, n_pointings=8, n_pt_loss=8, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128130529666798336: G=12.506, BP-RP=0.669, resid_psf=+0.251 mag, resid_aper02=+4.793, sep_med=0.022 arcsec, n_det=8, n_pointings=8, n_pt_loss=4, n_pt_excess=0, sat_frac=0.88, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2128132385092596352: G=12.353, BP-RP=0.439, resid_psf=+0.618 mag, resid_aper02=+6.798, sep_med=0.074 arcsec, n_det=10, n_pointings=10, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2128108883031497856: G=12.267, BP-RP=0.480, resid_psf=+0.638 mag, resid_aper02=+5.169, sep_med=0.088 arcsec, n_det=6, n_pointings=6, n_pt_loss=3, n_pt_excess=0, sat_frac=0.83, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2128154409685007488: G=12.838, BP-RP=0.675, resid_psf=+1.156 mag, resid_aper02=+4.397, sep_med=0.138 arcsec, n_det=4, n_pointings=4, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2128119878147696256: G=12.700, BP-RP=0.524, resid_psf=+1.359 mag, resid_aper02=+4.627, sep_med=0.155 arcsec, n_det=8, n_pointings=8, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2128172650403721344: G=12.927, BP-RP=0.797, resid_psf=+1.392 mag, resid_aper02=+7.771, sep_med=0.164 arcsec, n_det=9, n_pointings=9, n_pt_loss=5, n_pt_excess=0, sat_frac=0.56, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2080474740782744832: G=12.809, BP-RP=0.616, resid_psf=+1.435 mag, resid_aper02=+9.179, sep_med=0.153 arcsec, n_det=4, n_pointings=4, n_pt_loss=3, n_pt_excess=0, sat_frac=0.75, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2128144823317868288: G=12.205, BP-RP=0.458, resid_psf=+1.554 mag, resid_aper02=+7.365, sep_med=0.186 arcsec, n_det=8, n_pointings=8, n_pt_loss=8, n_pt_excess=0, sat_frac=0.62, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2080091079944085632: G=12.759, BP-RP=0.694, resid_psf=+1.645 mag, resid_aper02=+4.067, sep_med=0.146 arcsec, n_det=7, n_pointings=7, n_pt_loss=5, n_pt_excess=1, sat_frac=0.86, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2080097814452909952: G=12.642, BP-RP=0.774, resid_psf=+1.719 mag, resid_aper02=+7.746, sep_med=0.175 arcsec, n_det=5, n_pointings=5, n_pt_loss=5, n_pt_excess=0, sat_frac=0.60, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2128142418131506176: G=12.398, BP-RP=0.680, resid_psf=+1.909 mag, resid_aper02=+4.463, sep_med=0.434 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F158 Gaia DR4 2128141593502619264: G=11.861, BP-RP=0.512, resid_psf=+4.489 mag, resid_aper02=+4.663, sep_med=0.468 arcsec, n_det=9, n_pointings=9, n_pt_loss=9, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2080095237472650496: G=12.337, BP-RP=0.829, resid_psf=+4.620 mag, resid_aper02=+4.732, sep_med=0.454 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2080095237469506816: G=12.243, BP-RP=0.865, resid_psf=+4.650 mag, resid_aper02=+4.863, sep_med=0.450 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128174024794840576: G=12.066, BP-RP=1.267, resid_psf=+5.738 mag, resid_aper02=+6.045, sep_med=0.665 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128182206713524096: G=12.364, BP-RP=1.643, resid_psf=+5.739 mag, resid_aper02=+5.452, sep_med=0.937 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128169386228577152: G=10.539, BP-RP=0.688, resid_psf=+5.871 mag, resid_aper02=+6.947, sep_med=1.236 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128115716317256448: G=12.151, BP-RP=1.584, resid_psf=+6.134 mag, resid_aper02=+5.629, sep_med=0.924 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128121080738613888: G=11.062, BP-RP=1.150, resid_psf=+6.201 mag, resid_aper02=+6.723, sep_med=1.014 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128120359184082944: G=10.808, BP-RP=0.524, resid_psf=+6.378 mag, resid_aper02=+6.564, sep_med=0.951 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2080095782926208256: G=11.453, BP-RP=2.003, resid_psf=+6.928 mag, resid_aper02=+6.547, sep_med=1.185 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2080091011220721792: G=10.904, BP-RP=0.836, resid_psf=+6.987 mag, resid_aper02=+5.928, sep_med=0.891 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128174097814836736: G=11.137, BP-RP=1.179, resid_psf=+6.999 mag, resid_aper02=+6.958, sep_med=1.266 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128177563847880960: G=10.949, BP-RP=1.194, resid_psf=+7.125 mag, resid_aper02=+7.004, sep_med=1.427 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128141318624681088: G=10.533, BP-RP=1.469, resid_psf=+7.130 mag, resid_aper02=+6.852, sep_med=1.138 arcsec, n_det=12, n_pointings=12, n_pt_loss=12, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2080094962594691072: G=9.358, BP-RP=1.772, resid_psf=+7.156 mag, resid_aper02=+6.893, sep_med=1.610 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128121802293106048: G=10.986, BP-RP=1.126, resid_psf=+7.361 mag, resid_aper02=+7.019, sep_med=1.166 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128139153963797632: G=10.546, BP-RP=0.707, resid_psf=+7.376 mag, resid_aper02=+7.058, sep_med=1.375 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=0.75, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128146610024316672: G=9.430, BP-RP=1.794, resid_psf=+7.440 mag, resid_aper02=+7.086, sep_med=1.611 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F158 Gaia DR4 2128178594640028800: G=8.690, BP-RP=1.661, resid_psf=+7.519 mag, resid_aper02=+7.203, sep_med=1.934 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2080089666892781440: G=11.748, BP-RP=0.471, resid_psf=+0.217 mag, resid_aper02=+3.706, sep_med=0.079 arcsec, n_det=4, n_pointings=4, n_pt_loss=2, n_pt_excess=2, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2128132900488689664: G=12.702, BP-RP=1.132, resid_psf=+0.257 mag, resid_aper02=+5.574, sep_med=0.106 arcsec, n_det=13, n_pointings=13, n_pt_loss=8, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2080098840942920704: G=12.690, BP-RP=0.777, resid_psf=+0.368 mag, resid_aper02=+4.462, sep_med=0.075 arcsec, n_det=4, n_pointings=4, n_pt_loss=2, n_pt_excess=0, sat_frac=0.75, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2128142418131506176: G=12.398, BP-RP=0.680, resid_psf=+0.770 mag, resid_aper02=+2.120, sep_med=0.403 arcsec, n_det=6, n_pointings=6, n_pt_loss=5, n_pt_excess=1, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2128121454395157760: G=12.288, BP-RP=0.769, resid_psf=+0.915 mag, resid_aper02=+5.933, sep_med=0.151 arcsec, n_det=12, n_pointings=12, n_pt_loss=7, n_pt_excess=0, sat_frac=0.83, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2128132213293950720: G=12.259, BP-RP=1.068, resid_psf=+1.024 mag, resid_aper02=+6.673, sep_med=0.068 arcsec, n_det=11, n_pointings=11, n_pt_loss=8, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2128108294615372544: G=12.212, BP-RP=0.839, resid_psf=+1.032 mag, resid_aper02=+5.020, sep_med=0.051 arcsec, n_det=5, n_pointings=5, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2080091079944085632: G=12.759, BP-RP=0.694, resid_psf=+1.284 mag, resid_aper02=+2.414, sep_med=0.190 arcsec, n_det=7, n_pointings=7, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2128113246718154368: G=12.894, BP-RP=1.396, resid_psf=+1.553 mag, resid_aper02=+4.548, sep_med=0.121 arcsec, n_det=5, n_pointings=5, n_pt_loss=3, n_pt_excess=0, sat_frac=0.80, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2080095512350543744: G=12.465, BP-RP=1.304, resid_psf=+2.083 mag, resid_aper02=+4.308, sep_med=0.091 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=0, sat_frac=0.67, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2080095237472650496: G=12.337, BP-RP=0.829, resid_psf=+2.104 mag, resid_aper02=+2.999, sep_med=0.209 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2128146472585333888: G=12.925, BP-RP=1.453, resid_psf=+2.904 mag, resid_aper02=+4.361, sep_med=0.276 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F184 Gaia DR4 2128139153963797632: G=10.546, BP-RP=0.707, resid_psf=+4.459 mag, resid_aper02=+4.445, sep_med=0.788 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128174024794840576: G=12.066, BP-RP=1.267, resid_psf=+4.460 mag, resid_aper02=+5.764, sep_med=0.491 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=0.75, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128115716317256448: G=12.151, BP-RP=1.584, resid_psf=+4.623 mag, resid_aper02=+4.775, sep_med=0.624 arcsec, n_det=5, n_pointings=5, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128120359184082944: G=10.808, BP-RP=0.524, resid_psf=+4.730 mag, resid_aper02=+5.580, sep_med=0.645 arcsec, n_det=10, n_pointings=10, n_pt_loss=9, n_pt_excess=0, sat_frac=0.90, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128141593502619264: G=11.861, BP-RP=0.512, resid_psf=+4.990 mag, resid_aper02=+4.771, sep_med=0.535 arcsec, n_det=9, n_pointings=9, n_pt_loss=7, n_pt_excess=2, sat_frac=0.56, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128121080738613888: G=11.062, BP-RP=1.150, resid_psf=+4.995 mag, resid_aper02=+5.781, sep_med=0.777 arcsec, n_det=12, n_pointings=12, n_pt_loss=12, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2080091011220721792: G=10.904, BP-RP=0.836, resid_psf=+5.205 mag, resid_aper02=+5.661, sep_med=0.710 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=0.75, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128169386228577152: G=10.539, BP-RP=0.688, resid_psf=+5.264 mag, resid_aper02=+5.901, sep_med=0.838 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128174097814836736: G=11.137, BP-RP=1.179, resid_psf=+5.365 mag, resid_aper02=+5.587, sep_med=0.792 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128182206713524096: G=12.364, BP-RP=1.643, resid_psf=+5.457 mag, resid_aper02=+5.767, sep_med=0.921 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128121802293106048: G=10.986, BP-RP=1.126, resid_psf=+5.750 mag, resid_aper02=+5.868, sep_med=0.916 arcsec, n_det=10, n_pointings=10, n_pt_loss=10, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2080098536007525120: G=10.702, BP-RP=1.159, resid_psf=+5.960 mag, resid_aper02=+6.176, sep_med=0.957 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128141318624681088: G=10.533, BP-RP=1.469, resid_psf=+5.981 mag, resid_aper02=+6.024, sep_med=1.116 arcsec, n_det=12, n_pointings=12, n_pt_loss=12, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128177563847880960: G=10.949, BP-RP=1.194, resid_psf=+5.993 mag, resid_aper02=+5.748, sep_med=0.936 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2080095782926208256: G=11.453, BP-RP=2.003, resid_psf=+6.057 mag, resid_aper02=+6.015, sep_med=1.213 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128146610024316672: G=9.430, BP-RP=1.794, resid_psf=+6.571 mag, resid_aper02=+6.460, sep_med=1.411 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2080094962594691072: G=9.358, BP-RP=1.772, resid_psf=+6.616 mag, resid_aper02=+6.769, sep_med=1.468 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F184 Gaia DR4 2128178594640028800: G=8.690, BP-RP=1.661, resid_psf=+7.074 mag, resid_aper02=+6.867, sep_med=1.843 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128142418131506176: G=12.398, BP-RP=0.680, resid_psf=+0.598 mag, resid_aper02=+1.383, sep_med=0.399 arcsec, n_det=6, n_pointings=6, n_pt_loss=3, n_pt_excess=1, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F213 Gaia DR4 2128182099331770496: G=12.104, BP-RP=0.821, resid_psf=+0.636 mag, resid_aper02=+4.086, sep_med=0.117 arcsec, n_det=4, n_pointings=4, n_pt_loss=2, n_pt_excess=0, sat_frac=0.75, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F213 Gaia DR4 2128146472585333888: G=12.925, BP-RP=1.453, resid_psf=+0.803 mag, resid_aper02=+5.362, sep_med=0.141 arcsec, n_det=10, n_pointings=10, n_pt_loss=7, n_pt_excess=2, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F213 Gaia DR4 2128136229082643072: G=12.436, BP-RP=1.455, resid_psf=+0.954 mag, resid_aper02=+3.702, sep_med=0.194 arcsec, n_det=4, n_pointings=4, n_pt_loss=3, n_pt_excess=1, sat_frac=0.75, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F213 Gaia DR4 2080092729211597568: G=12.955, BP-RP=1.391, resid_psf=+1.413 mag, resid_aper02=+4.652, sep_med=0.122 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F213 Gaia DR4 2080095237472650496: G=12.337, BP-RP=0.829, resid_psf=+1.435 mag, resid_aper02=+2.763, sep_med=0.177 arcsec, n_det=4, n_pointings=4, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER
- F213 Gaia DR4 2128120359184082944: G=10.808, BP-RP=0.524, resid_psf=+1.731 mag, resid_aper02=+3.907, sep_med=0.305 arcsec, n_det=11, n_pointings=11, n_pt_loss=10, n_pt_excess=1, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F213 Gaia DR4 2080098840942920704: G=12.690, BP-RP=0.777, resid_psf=+2.794 mag, resid_aper02=+4.063, sep_med=0.449 arcsec, n_det=4, n_pointings=4, n_pt_loss=2, n_pt_excess=0, sat_frac=0.50, vari_summary=True, category=FLUX-LOSS-OUTLIER
- F213 Gaia DR4 2128169386228577152: G=10.539, BP-RP=0.688, resid_psf=+3.255 mag, resid_aper02=+4.691, sep_med=0.327 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2080091011220721792: G=10.904, BP-RP=0.836, resid_psf=+3.532 mag, resid_aper02=+4.400, sep_med=0.397 arcsec, n_det=6, n_pointings=6, n_pt_loss=5, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128139153963797632: G=10.546, BP-RP=0.707, resid_psf=+3.594 mag, resid_aper02=+4.438, sep_med=0.580 arcsec, n_det=5, n_pointings=5, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128141593502619264: G=11.861, BP-RP=0.512, resid_psf=+3.702 mag, resid_aper02=+3.900, sep_med=0.664 arcsec, n_det=8, n_pointings=8, n_pt_loss=7, n_pt_excess=0, sat_frac=0.75, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128177563847880960: G=10.949, BP-RP=1.194, resid_psf=+4.794 mag, resid_aper02=+5.763, sep_med=0.625 arcsec, n_det=6, n_pointings=6, n_pt_loss=6, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128115716317256448: G=12.151, BP-RP=1.584, resid_psf=+5.117 mag, resid_aper02=+4.563, sep_med=0.722 arcsec, n_det=7, n_pointings=7, n_pt_loss=7, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128174097814836736: G=11.137, BP-RP=1.179, resid_psf=+5.255 mag, resid_aper02=+5.329, sep_med=0.875 arcsec, n_det=9, n_pointings=9, n_pt_loss=9, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2080098536007525120: G=10.702, BP-RP=1.159, resid_psf=+5.362 mag, resid_aper02=+6.587, sep_med=0.961 arcsec, n_det=3, n_pointings=3, n_pt_loss=3, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128121802293106048: G=10.986, BP-RP=1.126, resid_psf=+5.393 mag, resid_aper02=+5.877, sep_med=0.681 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=0.91, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2080095782926208256: G=11.453, BP-RP=2.003, resid_psf=+5.412 mag, resid_aper02=+5.733, sep_med=1.040 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128121080738613888: G=11.062, BP-RP=1.150, resid_psf=+5.496 mag, resid_aper02=+5.609, sep_med=0.862 arcsec, n_det=12, n_pointings=12, n_pt_loss=12, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2080471201728842496: G=10.078, BP-RP=0.525, resid_psf=+5.620 mag, resid_aper02=+5.907, sep_med=1.080 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=0.50, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128141318624681088: G=10.533, BP-RP=1.469, resid_psf=+5.821 mag, resid_aper02=+6.137, sep_med=1.105 arcsec, n_det=12, n_pointings=12, n_pt_loss=12, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2080094962594691072: G=9.358, BP-RP=1.772, resid_psf=+6.296 mag, resid_aper02=+6.103, sep_med=1.329 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128146610024316672: G=9.430, BP-RP=1.794, resid_psf=+6.384 mag, resid_aper02=+6.382, sep_med=1.394 arcsec, n_det=11, n_pointings=11, n_pt_loss=11, n_pt_excess=0, sat_frac=1.00, vari_summary=True, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2080091801498714368: G=12.894, BP-RP=1.226, resid_psf=+6.783 mag, resid_aper02=+6.652, sep_med=1.395 arcsec, n_det=3, n_pointings=3, n_pt_loss=2, n_pt_excess=0, sat_frac=0.33, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE
- F213 Gaia DR4 2128178594640028800: G=8.690, BP-RP=1.661, resid_psf=+6.879 mag, resid_aper02=+6.780, sep_med=1.918 arcsec, n_det=4, n_pointings=4, n_pt_loss=4, n_pt_excess=0, sat_frac=1.00, vari_summary=False, category=FLUX-LOSS-OUTLIER EXTREME-CATALOGUE-FAILURE

Per-pointing residuals for the largest outliers are in fig_pointings.png;
the full per-pointing table for bright stars is rebuilt by run_all.sh
(pointing_table.csv in the work folder).

### Controls (same gate, no exemption)

filters fitted: ['f062', 'f087', 'f106', 'f129', 'f146', 'f158', 'f184', 'f213']
f062: n_fit=920 sigma=0.0150 valid=True widened=False
f087: n_fit=892 sigma=0.0141 valid=True widened=False
f106: n_fit=873 sigma=0.0197 valid=True widened=False
f129: n_fit=886 sigma=0.0210 valid=True widened=False
f146: n_fit=790 sigma=0.0227 valid=True widened=False
f158: n_fit=878 sigma=0.0306 valid=True widened=False
f184: n_fit=892 sigma=0.0357 valid=True widened=False
f213: n_fit=883 sigma=0.0332 valid=True widened=False
bright stars in box G<13: 266; with >=1 detection: 266
outlier rows (headline): 558
filt  category           
f062  FLUX-EXCESS-OUTLIER      4
      FLUX-LOSS-OUTLIER       48
f087  FLUX-EXCESS-OUTLIER      2
      FLUX-LOSS-OUTLIER       47
f106  FLUX-EXCESS-OUTLIER      5
      FLUX-LOSS-OUTLIER       59
f129  FLUX-EXCESS-OUTLIER      8
      FLUX-LOSS-OUTLIER       75
f146  FLUX-EXCESS-OUTLIER      4
      FLUX-LOSS-OUTLIER      112
f158  FLUX-EXCESS-OUTLIER      8
      FLUX-LOSS-OUTLIER       72
f184  FLUX-EXCESS-OUTLIER     14
      FLUX-LOSS-OUTLIER       47
f213  FLUX-EXCESS-OUTLIER     14
      FLUX-LOSS-OUTLIER       39
pointing-outlier rows (bright): 43
f062 C1a fit out 0/920  C1b nearbright 18/381  C1c mid 3/494  C3 scramble frac 0.0065
f087 C1a fit out 0/892  C1b nearbright 15/374  C1c mid 0/495  C3 scramble frac 0.1222
f106 C1a fit out 0/873  C1b nearbright 22/375  C1c mid 6/493  C3 scramble frac 0.2096
f129 C1a fit out 1/886  C1b nearbright 31/368  C1c mid 6/493  C3 scramble frac 0.3081
f146 C1a fit out 1/790  C1b nearbright 47/306  C1c mid 13/493  C3 scramble frac 0.3127
f158 C1a fit out 2/878  C1b nearbright 33/369  C1c mid 4/494  C3 scramble frac 0.4226
f184 C1a fit out 3/892  C1b nearbright 11/381  C1c mid 3/494  C3 scramble frac 0.4697
f213 C1a fit out 4/883  C1b nearbright 7/388  C1c mid 3/495  C3 scramble frac 0.4813


Full control JSON (C1 rates, C2 onset bins per filter, C3 scramble, C4
split-half by pointing) is in tables.txt.

### Planted tests

### planted_magoffset.csv
test,filt,delta,n_hosts,frac_flux_loss
mag_offset,f062,0.0,920,0.0
mag_offset,f062,0.15,920,0.0010869565217391304
mag_offset,f062,0.3,920,1.0
mag_offset,f062,0.6,920,1.0
mag_offset,f087,0.0,892,0.0
mag_offset,f087,0.15,892,0.002242152466367713
mag_offset,f087,0.3,892,1.0
mag_offset,f087,0.6,892,1.0
mag_offset,f106,0.0,873,0.0
mag_offset,f106,0.15,873,0.002290950744558992
mag_offset,f106,0.3,873,0.997709049255441
mag_offset,f106,0.6,873,1.0
mag_offset,f129,0.0,886,0.001128668171557562
mag_offset,f129,0.15,886,0.003386004514672686
mag_offset,f129,0.3,886,0.9954853273137697
mag_offset,f129,0.6,886,1.0
mag_offset,f146,0.0,790,0.0
mag_offset,f146,0.15,790,0.020253164556962026
mag_offset,f146,0.3,790,0.9974683544303797
mag_offset,f146,0.6,790,1.0
mag_offset,f158,0.0,878,0.0
mag_offset,f158,0.15,878,0.06036446469248292
mag_offset,f158,0.3,878,0.9908883826879271
mag_offset,f158,0.6,878,1.0
mag_offset,f184,0.0,892,0.0011210762331838565
mag_offset,f184,0.15,892,0.08856502242152467
mag_offset,f184,0.3,892,0.9876681614349776
mag_offset,f184,0.6,892,0.9988789237668162
mag_offset,f213,0.0,883,0.0
mag_offset,f213,0.15,883,0.072480181200453
mag_offset,f213,0.3,883,0.986409966024915
mag_offset,f213,0.6,883,0.9977349943374858

### planted synthetic-stamp results
{
 "clean": {
  "F30_over_input": 1.0,
  "F65_F12": 1.0000000000000233,
  "bkg": 10.0,
  "fluxes": {
   "2.0": 595035.7919964613,
   "4.0": 968324.7610053587,
   "7.33": 999996.733908803,
   "12.0": 999999.9999999767,
   "20.0": 1000000.0000000001,
   "30.0": 1000000.0,
   "45.0": 1000000.0,
   "65.0": 1000000.0,
   "85.0": 1000000.0000000002
  }
 },
 "saturated": {
  "F30_over_input": 0.38780183128105633,
  "F65_F12": 1.438868703651982,
  "bkg": 10.0,
  "fluxes": {
   "2.0": 66026.83602849484,
   "4.0": 219016.2493706136,
   "7.33": 278429.77769428515,
   "12.0": 308765.99356527533,
   "20.0": 350936.73959484114,
   "30.0": 387801.83128105634,
   "45.0": 421620.99587957555,
   "65.0": 444273.72489308397,
   "85.0": 452410.5720854107
  }
 }
}
clean within 2%: True; saturated gate fires: True


Magnitude-offset planting adds delta mag to fit-sample hosts (psf and
aper02, and every pointing residual) and re-runs the identical gate; the
synthetic-stamp test runs a clean and a plateau+bleed synthetic through the
same aperture-growth code used for pixel vetting. Results are in
tables.txt and must pass before the outlier table above is read as gated
(no gate in this entry was moved after seeing bright residuals).

### Pixel vet (capped, confirmatory)

- f087 sid 2080098123690631552: PASS-SATURATED-CORE (DQ sat 3x3=7, 7x7=40, F65/F12=1.267870296715172, pixel R30 mag=14.06 vs catalogue resid +10.06 mag)
- f062 sid 2128178594640028800: FAIL-NO-SATURATED-CORE (DQ sat 3x3=0, 7x7=2, F65/F12=4.541965071394053, pixel R30 mag=11.83 vs catalogue resid +9.52 mag)
- f087 sid 2128121454395157760: PASS-SATURATED-CORE (DQ sat 3x3=9, 7x7=37, F65/F12=1.538246210618624, pixel R30 mag=14.19 vs catalogue resid +9.06 mag)
- f062 sid 2128146610024316672: PASS-SATURATED-CORE (DQ sat 3x3=7, 7x7=39, F65/F12=1.559333378019976, pixel R30 mag=12.20 vs catalogue resid +8.76 mag)
- f062 sid 2080094962594691072: FAIL-NO-SATURATED-CORE (DQ sat 3x3=0, 7x7=13, F65/F12=2.737622397519756, pixel R30 mag=12.19 vs catalogue resid +8.70 mag)
- f087 sid 2080094962594691072: PASS-SATURATED-CORE (DQ sat 3x3=2, 7x7=21, F65/F12=3.4432742814413544, pixel R30 mag=11.35 vs catalogue resid +8.68 mag)

Every stamp was viewed (fig_stamps.png: log flux and DQ-saturated mask).
PASS-SATURATED-CORE means >=1 DQ-saturated pixel in the 3x3 core.
Pixel verdicts confirm or question the saturation reading; they do not move
rows into or out of the outlier table.

## Not checked / limitations

- kepbrightflux (program 1087 tile): its folders/object list are not on
  this host, so dedup is by program (1007 only) plus the Skydex position
  index; a star in the 1007/1087 overlap could appear in both entries as a
  repeat measurement (see Identifiers).
- Single night: a deficit vs a Gaia-mean prediction can also be intrinsic
  variability at the Roman epoch. The vari_summary flag is tabled per star;
  only rows with a saturated core at pixel level carry the physical
  saturation signature directly.
- Gaia BP-RP for very bright stars can be unreliable or absent
  (COLOUR-EXTRAPOLATED rows carry measured mags but no residual).
- _0001-only census (Amendment A1): fewer detections per star-filter than
  the full 544-exposure release; stars covered by <2 pointings in a filter
  are INSUFFICIENT-EPOCHS, not failures.
- SIMBAD per-star identity cones not run (every subject is already a
  catalogued DR4 source; recorded as not checked). Skydex index cones are
  the dedup check (results in HANDOFF.md / tables bundle).
- Pixel vet capped at 6 FLUX-LOSS rows (ranked resid descending).
