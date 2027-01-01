---
superseded_by: ckb1301
id: decam-cosmos-kbo1
name: "DECam COSMOS KBO1"
short_description: "Archival images from DECam, CFHT and Subaru, 2013–2020"
claim: "Observations from four seasons suggest that this candidate beyond Neptune takes about 320 years to orbit the Sun."
claim_type: new discovery
kind: trans-neptunian object candidate
moving: true
discoverer: "Álvaro Menjón (@alvaromenjon)"
discovered_date: "2026-12-10"

viewer: solar-orbit
images:
  cutout: "findings/assets/decam-cosmos-kbo1/subaru_20200122_i_diff.webp"
  cutout_label: "Subaru HSC-i2 · 22 Jan 2020 · difference image · N up, E left"
  cutouts:
    - src: "findings/assets/decam-cosmos-kbo1/epoch1_20130210_z.webp"
      label: "10 Feb 2013 · DECam z · 3-frame stack"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-cosmos-kbo1/epoch2_20130211_i.webp"
      label: "11 Feb 2013 · DECam i · 4-frame stack"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-cosmos-kbo1/epoch3_20130212_r.webp"
      label: "12 Feb 2013 · DECam r · 11-frame stack"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-cosmos-kbo1/epoch4_20130213_i.webp"
      label: "13 Feb 2013 · DECam i · 4-frame stack"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-cosmos-kbo1/epoch5_null_blank.webp"
      label: "11 and 13 Feb 2013 · DECam blank-sky control"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-cosmos-kbo1/decam_201403_g_stack.webp"
      label: "1–5 Mar 2014 · DECam g · 20-frame overview · fit uses two sets of eight"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-cosmos-kbo1/cfht_20150223_g.webp"
      label: "23 Feb 2015 · CFHT MegaPrime g · 345 s (matched-filter)"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-cosmos-kbo1/vst_20190215_r_stack.webp"
      label: "15 Feb 2019 · VST OmegaCAM r · 4×360 s · supporting only"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-cosmos-kbo1/subaru_20200103_g_diff.webp"
      label: "3 Jan 2020 · Subaru HSC-g · off-date reference (grey = masked)"
      crosshair: [0.50, 0.50]
    - src: "findings/assets/decam-cosmos-kbo1/subaru_20200122_i_diff.webp"
      label: "22 Jan 2020 · Subaru HSC-i2 · coadd reference (grey = masked)"
      crosshair: [0.50, 0.50]
  fov_arcsec: 20
  scale_label: "5″"
  figure: "findings/assets/decam-cosmos-kbo1/five_opp_season_checks.webp"
  figure_caption: "Each cyan ring marks the position predicted with that season omitted. Its 0.8″ radius gives the scale. White crosses mark the original 29-position predictions. The DECam and CFHT panels use the earlier VST position. Both tests in Evidence omit VST. Each panel spans 8″, north up and east left."

coords:
  ra_deg: 149.99920
  dec_deg: 2.04576
  epoch_mjd: 56335.24435

identifiers:
  - "CKB1301 (internal)"

summary_rows:
  - label: "Observed arc"
    value: "6.97 years"
    dim: "10 Feb 2013 – 30 Jan 2020"
  - label: "Oppositions"
    value: "4"
    dim: "Possible fifth in February 2019 · VST excluded from the fit"
  - label: "Astrometric measurements"
    value: "32"
    dim: "30 individual positions + 2 DECam stacks"
  - label: "Apparent magnitude"
    value: "r = 24.54 mag"
    dim: "Mean of 11 DECam exposures in 2013 · scatter 0.16 mag"
  - label: "Orbital period"
    value: "≈ 320 years"
  - label: "Semimajor axis"
    value: "46.79585 ± 0.00550 AU"
  - label: "Perihelion"
    value: "35.26 AU"
  - label: "Aphelion"
    value: "58.33 AU"
  - label: "Eccentricity"
    value: "0.24652"
  - label: "Inclination"
    value: "29.481°"

viewer_data:
  export_pill: "CKB1301 · 4 oppositions · 32 measurements"
  el:
    a: 47.0103489052
    e: 0.2497410130
    i: 29.4790029498
    node: 167.9635623372
    peri: 348.8830078700
    M0: 355.3202525318
    n: 0.0030578337
    epoch: 2456335.4512088262
  obs_jd:
    - 2456333.7152971
    - 2456333.7324457
    - 2456334.5909891
    - 2456334.5982587
    - 2456334.6154972
    - 2456334.8565533
    - 2456335.6198747
    - 2456335.6271487
    - 2456335.6344271
    - 2456335.6417216
    - 2456335.6489935
    - 2456335.6562713
    - 2456335.8324368
    - 2456335.8397096
    - 2456335.8469863
    - 2456335.8542739
    - 2456335.8615562
    - 2456336.5828286
    - 2456336.5973727
    - 2456336.8412192
    - 2456336.8484836
    - 2456718.1527650
    - 2456721.1248158
    - 2457076.8578019
    - 2458822.0446039
    - 2458850.0076315
    - 2458851.0697674
    - 2458852.0023241
    - 2458868.9517682
    - 2458870.9601662
    - 2458874.8925204
    - 2458879.0134716
  nights:
    - [2456333.7152971, 0, "W84"]
    - [2456333.7324457, 0, "W84"]
    - [2456334.5909891, 1, "W84"]
    - [2456334.5982587, 1, "W84"]
    - [2456334.6154972, 1, "W84"]
    - [2456334.8565533, 1, "W84"]
    - [2456335.6198747, 2, "W84"]
    - [2456335.6271487, 2, "W84"]
    - [2456335.6344271, 2, "W84"]
    - [2456335.6417216, 2, "W84"]
    - [2456335.6489935, 2, "W84"]
    - [2456335.6562713, 2, "W84"]
    - [2456335.8324368, 2, "W84"]
    - [2456335.8397096, 2, "W84"]
    - [2456335.8469863, 2, "W84"]
    - [2456335.8542739, 2, "W84"]
    - [2456335.8615562, 2, "W84"]
    - [2456336.5828286, 3, "W84"]
    - [2456336.5973727, 3, "W84"]
    - [2456336.8412192, 3, "W84"]
    - [2456336.8484836, 3, "W84"]
    - [2456718.1527650, 4, "W84"]
    - [2456721.1248158, 5, "W84"]
    - [2457076.8578019, 6, "568"]
    - [2458822.0446039, 7, "T09"]
    - [2458850.0076315, 8, "T09"]
    - [2458851.0697674, 9, "T09"]
    - [2458852.0023241, 10, "T09"]
    - [2458868.9517682, 11, "T09"]
    - [2458870.9601662, 12, "T09"]
    - [2458874.8925204, 13, "T09"]
    - [2458879.0134716, 14, "T09"]

reproduce:
  command: "python3 findings/code/decam-cosmos-kbo1/verify_5opp_orbit.py"
  files:
    - path: findings/code/decam-cosmos-kbo1/README.md
      label: "Start here · methods and limitations"
    - path: findings/code/decam-cosmos-kbo1/results_5opp_orbit.json
      label: "Reference orbit and sensitivity fits"
    - path: findings/code/decam-cosmos-kbo1/catalogue_checks.md
      label: "Known-object checks and coverage"
    - path: findings/code/decam-cosmos-kbo1/astrometry.psv
      label: "DECam · 21 positions"
    - path: findings/code/decam-cosmos-kbo1/astrometry_568_cfht_2015.psv
      label: "CFHT · 1 position"
    - path: findings/code/decam-cosmos-kbo1/astrometry_T09_subaru_2019_2020.psv
      label: "Subaru · 8 positions"
    - path: findings/code/decam-cosmos-kbo1/multi_opp_observations.json
      label: "Stack measurements and frame times"
    - path: findings/code/decam-cosmos-kbo1/verify_5opp_orbit.py
      label: "Orbit and omitted-season tests"
    - path: findings/code/decam-cosmos-kbo1/requirements.txt
      label: "Python dependencies"
    - path: findings/code/decam-cosmos-kbo1/orbit_de440_8planet.py
      label: "DE440s orbit calculations"
    - path: findings/code/decam-cosmos-kbo1/rubin_april2026_visits.csv
      label: "Possible visits · verifier input only"
    - path: findings/code/decam-cosmos-kbo1/hsc_feb2020_candidates.csv
      label: "Additional · February 2020 Subaru search (12 of 16 visits selected)"
    - path: findings/code/decam-cosmos-kbo1/verify_7yr_recovery.py
      label: "Additional · Two-opposition baseline verifier"
    - path: findings/code/decam-cosmos-kbo1/results_7yr_recovery.json
      label: "Additional · Two-opposition baseline report"
    - path: findings/code/decam-cosmos-kbo1/hsc_observations.csv
      label: "Additional · Subaru sources and image checks"
    - path: findings/code/decam-cosmos-kbo1/verify_hsc_images.py
      label: "Additional · Subaru image verification"
    - path: findings/code/decam-cosmos-kbo1/measurements.csv
      label: "Additional · DECam 2013 measurements"
    - path: findings/code/decam-cosmos-kbo1/exposure_manifest.csv
      label: "Additional · DECam 2013 selection"
    - path: findings/code/decam-cosmos-kbo1/extract_candidate.py
      label: "Additional · DECam 2013 extraction and controls"
    - path: findings/code/decam-cosmos-kbo1/results.json
      label: "Additional · Original DECam results"
    - path: findings/code/decam-cosmos-kbo1/verify_orbit.py
      label: "Additional · Four-night analysis"
    - path: findings/code/decam-cosmos-kbo1/astrometry_mpc80.txt
      label: "Additional · Original 80-column export"
    - path: findings/code/decam-cosmos-kbo1/astrometric_residuals.csv
      label: "Additional · Four-night residuals"
    - path: findings/code/decam-cosmos-kbo1/orbit_clones.csv
      label: "Additional · Four-night orbit samples"
  repo: null
  data_inputs: "Three astrometry files, multi_opp_observations.json and rubin_april2026_visits.csv. The visit list supplies times for predictions only. The fit uses JPL DE440s."

credit:
  observed_by: "CTIO Blanco/DECam (2013A-0351, A. Dey and 2014A-0608, F. Förster), CFHT/MegaPrime (15AP08, P.-A. Duc), Subaru/HSC (o19426, S. Miyazaki) and ESO VST/OmegaCAM (177.A-3016(T), KiDS). Additional searches used DECam (2012B-0003, J. Frieman) and UltraVISTA (179.A-2005, J. Dunlop)."
  measured_by: "Álvaro Menjón (@alvaromenjon)"
  found_by: "Álvaro Menjón (@alvaromenjon)"

data:
  survey: "COSMOS / HiTS / KiDS / HSC-SSP"
  release: "NOIRLab DECam InstCal, CADC CFHT MegaPrime, ESO VST/KiDS, Subaru HSC-SSP PDR3 Wide and Gaia DR3"
  usage_rules: "Public archival observations. See the verification guide for program credits and access limits."

known_check:
  date: "2026-12-12"
  sources:
    - "MPC Distant, Unusual, MPChecker and Isolated Tracklet File"
    - "Asteroid Institute public Rubin X05 MPC export"
    - "JPL, IMCCE SkyBoT, Gaia and SkyDex"
  result: "No other object matched the predicted track in the public records checked. The SkyDex position check covered 81 of 87 relevant entries. Some batch orbits lack time-tagged positions. These checks cannot rule out private submissions or establish discovery priority. See catalogue_checks.md."

reported_to: "not yet"
---

## Evidence

Observations by DECam, CFHT and Subaru over nearly seven years are consistent with a single orbit. In each of two [retrospective tests](https://github.com/macrogrants/skydex/blob/010a105bbf3c5d1619caa47c2e66ad0eed6a4723/findings/code/decam-cosmos-kbo1/README.md#cross-season-prediction-tests), measurements from three observing seasons were used to predict the candidate’s position in the fourth.

The resulting offsets were 0.18″ for the February 2015 CFHT exposure and 0.31″ and 0.07″ for the two March 2014 DECam stacks.

## Measured

- **DECam, 10–13 February 2013** · 21 positions spanning 4.52′.
- **DECam, 1–2 and 4–5 March 2014** · Two g-band stacks of eight exposures each.
- **CFHT, 23 February 2015** · Exposure `1786706p` at 08:35:14.086 UTC places the source at RA 153.6820868°, Dec +2.6783205°.
- **Subaru, 4 December 2019 – 30 January 2020** · 8 positions spanning 27.03′.

Adopted uncertainties per axis are 0.18″ per stack and 0.10″ for CFHT.

## Inferred

All 32 measurements fit one orbit beyond Neptune (χ² = 63.65 for 58 degrees of freedom). The model includes individual exposure times and gravity from the Sun and eight planets (JPL DE440s).

The summary gives barycentric elements (JD 2456335.451209 TDB, J2000 ecliptic). The viewer uses heliocentric elements and weighted stack dates. The semimajor axis uncertainty is one standard deviation (1σ) from the fit. Systematic errors could increase it.

## Confidence

Agreement across three telescopes gives strong qualitative support for the four-opposition link. One CFHT exposure cannot establish motion. The 2014 outlier threshold was set after inspection. Six Subaru images share noise with their reference frames.

A weak VST signal on 15 February 2019 suggests a fifth opposition. Relative to local noise, the signal scores +3.70 for predicted motion and +2.34 for a stationary source. The search-wide false-alarm probability is unknown. Adding VST shifts the semimajor axis by 0.00049 AU.

## Left out

Five weak UltraVISTA stacks guided the search only. A nearby galaxy affected four early Subaru exposures on 2 January 2020. Some Subaru selection logs are incomplete.

A stellar halo affected April 2019 imaging. February 2020 DECam and February 2023 VST images were too shallow. The 2023 stack reached r ≈ 23.7–23.8 at 5σ, about one magnitude short of the expected r ≈ 24.8.

## Open questions

Can later images confirm the motion? Of [five possible Rubin visits](https://github.com/macrogrants/skydex/blob/010a105bbf3c5d1619caa47c2e66ad0eed6a4723/findings/code/decam-cosmos-kbo1/rubin_april2026_visits.csv), two on 14 April 2026 could show a 1.99″ shift northwest in 39 minutes. Detector coverage and depth remain unverified.

For Rubin (X05) on **15 March 2027 at 06:00 UTC**, the four-opposition fit predicts **RA 176.737944°, Dec +5.685578°** with formal 1σ ellipse semiaxes of 1.00″ × 0.08″.

## Reproduce

From the repository root, run `python3 findings/code/decam-cosmos-kbo1/verify_5opp_orbit.py`. The [verifier](https://github.com/macrogrants/skydex/blob/010a105bbf3c5d1619caa47c2e66ad0eed6a4723/findings/code/decam-cosmos-kbo1/verify_5opp_orbit.py) refits published measurements without repeating the image search.

## Acknowledgments

Álvaro Menjón directed the search with AI assistance for programming, image analysis, orbit fitting, verification and writing.

## Corrections

- 2026-12-11 · [Original four-night DECam finding and revision history](https://github.com/macrogrants/skydex/blob/0e9c01cccb31d515916e52d12ef4ce767df9b4af/findings/decam-cosmos-kbo1.md#corrections).
- 2026-12-12 · Eight Subaru positions extended the arc to two oppositions (6.97 years), superseding the four-night distance estimate.
- 2026-12-12 · New DECam and CFHT measurements support two further oppositions. The revised orbit also predicts the previously uncertain February 2019 VST feature. The VST stack remains a separate sensitivity check. The guide documents the revised 2014 calibration, CFHT shutter timing, VST exposure lengths and 2023 depth estimate.
- 2026-12-12 · The summary, viewer and 2027 prediction now use the four-opposition fit. The five-opposition fit remains available for comparison. No measurements changed.
