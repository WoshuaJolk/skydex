---
id: jwst-transmission-l98-59d-toi1468c-toi700d
name: "L 98-59 d, TOI-1468 c, and TOI-700 d: Multi-Pipeline JWST Transmission Spectroscopy Audit"
short_description: "Three-pipeline JWST audit finds calibrated atmospheric nulls on L 98-59 d, TOI-1468 c (0.85-11 um), and TOI-700 d"
claim: "An independent three-pipeline JWST transmission spectroscopy audit of 9 usable STScI MAST visits (plus 1 excluded flux-collapsed visit) across NIRISS/SOSS, NIRSpec/G395H, and MIRI/LRS finds no planetary atmospheric detection clearing lnB >= 5.0 on L 98-59 d (-0.540, -0.875, -1.274), TOI-1468 c (+0.328, -0.802, -0.205), or TOI-700 d (+0.869, -0.130, +0.012) under BT-Settl stellar contamination, free detector offsets, and Matern-3/2 correlated noise (CALIBRATED_NULL_VERIFIED; does not establish that any planet is airless). Delivers a 3-visit repeatability audit of L 98-59 d, the first 0.85-11.0 um spectrum of TOI-1468 c corrected for planet b's overlapping eclipse (+15.98 ppm R4 median shift), and a provisional target-specific 0.85-2.52 um spectrum of TOI-700 d with HITRAN CH4 opacity-gap CLs calibration."
claim_type: null-result
kind: exoplanet-atmosphere
uat:
  - "Exoplanet atmospheres"
  - "Transmission spectroscopy"
  - "Super Earths"
  - "Mini Neptunes"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  figure: "findings/assets/jwst-transmission-l98-59d-toi1468c-toi700d/fig3_toi1468c_full_0p85_11um_and_miri_eclipse.png"
  figure_caption: "TOI-1468 c 0.85-11.0 um 3-instrument spectrum (left) and MIRI/LRS chromatic ramp plus planet-b eclipse deblending diagnostic (right)."
coords: null
identifiers:
  - "L 98-59 d"
  - "TIC 307210830"
  - "Gaia DR3 5271055243163629056"
  - "TOI-1468 c"
  - "TIC 243185500"
  - "Gaia DR3 2785466581298775680"
  - "TOI-700 d"
  - "TIC 150428135"
  - "Gaia DR3 5284517766615850752"
summary_rows:
  - label: "L 98-59 d (3 visits)"
    value: "lnB -0.540 / -0.875 / -1.274"
    dim: "Pipelines A/B/C; clear H2S+SO2 CLs < 0.05 at mu <= 18, allowed at mu = 28"
  - label: "TOI-1468 c (0.85-11 um)"
    value: "lnB +0.328 / -0.802 / -0.205"
    dim: "MIRI planet-b eclipse deblending median shift +15.98 ppm; CH4 & DMS null"
  - label: "TOI-700 d (0.85-2.52 um)"
    value: "lnB +0.869 / -0.130 / +0.012"
    dim: "CH4 fix moves mu=4.34 CLs 0.0383 -> 0.0740; highest tested excl. mu=3.24 (0.0309)"
  - label: "WASP-39 b control"
    value: "CO2 19.07s, H2O 6.65s (A)"
    dim: "Pipeline B CO2 9.5s, H2O 2.4s (caveat); R4 local CO2 11.21s, H2O 13.86s"
  - label: "Blind calibration"
    value: "0/94 nulls, 35/52 grid"
    dim: "Strong recovery 35/38 (92.1%); full requested LC grid 67.3%; 0 wrong species"
  - label: "Archive & DOI"
    value: "v1.0.0 (Zenodo 25832369)"
    dim: "Concept DOI 10.5281/zenodo.25832368; 51 calibrated 20,000-sim CLs rows"
reproduce:
  command: "python3 -B -O findings/code/jwst-transmission-l98-59d-toi1468c-toi700d/verify_jwst_transmission_audit.py"
  files:
    - path: findings/code/jwst-transmission-l98-59d-toi1468c-toi700d/verify_jwst_transmission_audit.py
      label: "Pure-stdlib zero-assertion verifier of spectrum, concordance, CLs ledger, and blind rates"
    - path: findings/code/jwst-transmission-l98-59d-toi1468c-toi700d/toi1468c_3instrument_spectrum.csv
      label: "TOI-1468 c 0.85-11.0 um 3-instrument transmission spectrum (73 bins, MIRI eclipse-deblended)"
    - path: findings/code/jwst-transmission-l98-59d-toi1468c-toi700d/pipeline_concordance.csv
      label: "Three-pipeline Bayesian evidence concordance across L 98-59 d, TOI-1468 c, TOI-700 d, and WASP-39 b"
    - path: findings/code/jwst-transmission-l98-59d-toi1468c-toi700d/cls_exclusions_51rows.csv
      label: "All 51 calibrated 20,000-simulation CLs exclusion rows comparing v2 vs v3_ch4fixed opacities"
  repo: "https://github.com/waydelyle/jwst-transmission-l98-59d-toi1468c-toi700d/releases/tag/v1.0.0"
  data_inputs: "10 public STScI MAST JWST Level-3 x1dints time-series observations (GTO 1201, GTO 1224, ERS 1366, GO 3557, GO 4098, GO 6193; 9 usable + excluded jw04098-o001), official live HITRAN 296 K line strengths, ExoMolOP, NIST DMS/DMDS, and BT-Settl stellar templates."
credit:
  observed_by: "NASA/ESA/CSA JWST (GTO 1201, GTO 1224, ERS 1366, GO 3557, GO 4098, GO 6193 teams)"
  measured_by: "Wayde Lyle (@waydelyle), Independent (Isle of Man), ORCID 0009-0002-3379-4540"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "JWST (NIRISS/SOSS, NIRSpec/G395H, MIRI/LRS P750L)"
  release: "Public STScI MAST Level-3 x1dints observations (v1.0.0 archive: https://doi.org/10.5281/zenodo.25832369)"
  usage_rules: "Public STScI MAST archive data; credit observing programs, STScI/MAST, and versioned release v1.0.0."
known_check:
  date: "2026-12-31"
  sources:
    - "Haney (2026-12-29, Zenodo 10.5281/zenodo.25768930): first 0.85-5.15 um TOI-1468 c spectrum and NRS1 bad column"
    - "Meier Valdes et al. (2025, A&A 698, A68, arXiv:2503.19772) and Connors et al. (2025, arXiv:2507.02052): TOI-1468 b 15 um eclipse"
    - "Brian Jordan (2026-12-29, Skydex jwst-free-time-eclipses-toi849b-toi1075b): TOI-1468 b MIRI/LRS eclipse fit (-151.06 +/- 115.49 ppm)"
    - "Zhou et al. (2023, arXiv:2212.09526), Gressier et al. (2024, arXiv:2408.15855), Banerjee et al. (2024, arXiv:2408.15707), Cadieux et al. (2025, arXiv:2507.09343)"
    - "Pass et al. (2026, AJ 172, 175, arXiv:2604.05235) and Skydex lp-890-9-c-jwst-prism (2026-12-08): TOI-700 d photometry"
    - "Alderson et al. (2023, Nature 614, 664), Feinstein et al. (2023, Nature 614, 670), Carter et al. (2024, arXiv:2407.13893): WASP-39 b ERS 1366"
    - "Zhang et al. (2020, PLATON II, arXiv:2004.09513): Exo_Transmit opacity errors; Holmberg et al. (2026, arXiv:2607.00950): MIRI chromatic ramps"
  result: "Prior art explicitly scoped and credited. Priority narrowed to (1) public 3-visit repeatability audit of L 98-59 d, (2) first 0.85-11.0 um spectrum of TOI-1468 c and first published transmission spectrum of TOI-1468 c corrected for planet b's overlapping eclipse (distinct from Brian Jordan's 2026-12-29 planet-b eclipse fit), and (3) provisional target-specific 0.85-2.52 um spectrum of TOI-700 d (explicitly citing prior HZ Earth-size spectra of TRAPPIST-1 e/f). Search gaps disclosed: NASA ADS not queried, CDS primary returned 404, IDIA VizieR cone scans timed out."
reported_to: "Published v1.0.0 on GitHub (https://github.com/waydelyle/jwst-transmission-l98-59d-toi1468c-toi700d/releases/tag/v1.0.0) and Zenodo (Version DOI 10.5281/zenodo.25832369; Concept DOI 10.5281/zenodo.25832368)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/jwst-transmission-l98-59d-toi1468c-toi700d/toi1468c_3instrument_spectrum.csv", "x": "wave_um", "y": ["depth_ppm"], "err": "err_ppm", "by": "instrument", "log": "x"}
    mode: "scatter"
    x_label: "Wavelength (um)"
    y_label: "Transit Depth (ppm)"
    x_log: true
    highlight_x: [3.15, 3.55]
    series:
      - label: "SOSS O1 (0.85-2.52 um)"
        style: points
        points:
          [[0.8948, 3270.8, 51.1], [0.9645, 3217.8, 44.3], [1.0341, 3085.9, 28.6], [1.1038, 3151.2, 31.6], [1.1734, 3101.8, 29.9], [1.243, 3083, 30.5], [1.3127, 3104.5, 32.7], [1.3823, 3121.4, 43.9],
           [1.452, 3162.6, 41.6], [1.5216, 3172, 44.4], [1.5913, 3101.5, 56], [1.6609, 3166.6, 35.8], [1.7305, 3133.1, 60], [1.8002, 3117.2, 51.2], [1.8698, 2990.7, 54.9], [1.9395, 2964.8, 61.5],
           [2.0091, 3176.5, 67.4], [2.0787, 3146.5, 65.6], [2.1484, 3113.7, 80.8], [2.218, 3246.3, 86.6], [2.2877, 2920.1, 58.7], [2.3573, 2900.5, 88.5], [2.427, 3137, 130.8], [2.4966, 3291.6, 92.6]]
      - label: "G395H NRS1"
        style: points
        points:
          [[2.9104, 3136.1, 45.7], [2.97, 3016.7, 42.1], [3.0296, 3040.3, 44.9], [3.0892, 3030.7, 53.6], [3.1488, 3076.4, 39.6], [3.2084, 3086.4, 41.3], [3.268, 3061.5, 46], [3.3276, 3097.1, 41.5],
           [3.3872, 3073, 42], [3.4468, 3023.1, 39.6], [3.5064, 3110, 39.8], [3.566, 3092.9, 40], [3.6256, 3053.8, 35], [3.6852, 3021.6, 39.9]]
      - label: "G395H NRS2"
        style: points
        points:
          [[3.8554, 3036.4, 36.7], [3.9164, 2993.2, 37.9], [3.9773, 3011.5, 39.2], [4.0382, 3008.5, 58.5], [4.0991, 2985.1, 38.8], [4.16, 3036.2, 50], [4.2209, 3056.9, 48.7], [4.2818, 3048.1, 48],
           [4.3427, 3019, 45.8], [4.4036, 3010.1, 51.2], [4.4646, 2992.8, 49.5], [4.5255, 3031, 56.3], [4.5864, 3039.1, 51.9], [4.6473, 3055.9, 68.3], [4.7082, 3027.3, 65.9], [4.7691, 3030.2, 64.3],
           [4.83, 3171.1, 57.5], [4.8909, 3095.8, 56.8], [4.9518, 2967.3, 59.9], [5.0127, 3010.6, 73.8], [5.0736, 2999.8, 70.1], [5.1345, 2993.7, 77]]
      - label: "MIRI/LRS (5-11 um, deblended)"
        style: points
        points:
          [[5.225, 2985.1, 85.7], [5.675, 3027.2, 82.6], [6.125, 2899.8, 46.7], [6.575, 2721.3, 48.7], [7.025, 2758.7, 56.5], [7.475, 2864.8, 75], [7.925, 2757.1, 90], [8.375, 2756, 94.9],
           [8.825, 2922.2, 129.2], [9.275, 2789.4, 158], [9.75, 2926, 166.5], [10.25, 2949.7, 221.5], [10.75, 2796.9, 300.9]]
---

## Plain-language summary
We audited public JWST transit spectra of L 98-59 d, TOI-1468 c, and TOI-700 d across three independent pipelines modeling stellar spots, detector offsets, and correlated noise. None shows a statistically significant atmospheric detection, and repairing a standard-library methane opacity gap removes one apparent exclusion on habitable-zone planet TOI-700 d; these cautious nulls narrow light-atmosphere scenarios without claiming any world is airless.

## Introduction
M-dwarf transmission spectra sit near JWST's noise floor, where stellar contamination, overlapping companion events, chromatic ramps, and opacity defects can distort weak bands. For L 98-59 d, single-visit G395H sulfur hints (Gressier et al. 2024; Banerjee et al. 2024) followed HST/WFC3 non-detections (Zhou et al. 2023, `arXiv:2212.09526`), while Cadieux et al. (2025, `arXiv:2507.09343`) published GTO 1201 and GO 4098 transit times (their printed SOSS epoch `2459941.79320` needs `+0.5 d` to match `jw01201-o311`). For TOI-1468 c, Haney (2026-12-29, Zenodo `10.5281/zenodo.25768930`) published the first `0.85-5.15 um` spectrum and flagged the `3.018 um` NRS1 bad channel, whereas Meier Valdes et al. (2025, `arXiv:2503.19772`), Connors et al. (2025, `arXiv:2507.02052`), and Brian Jordan's Skydex `jwst-free-time-eclipses-toi849b-toi1075b` (2026-12-29, `-151.06 +/- 115.49 ppm` MIRI/LRS fit, `3 sigma` limit `328.02 ppm`) targeted inner planet TOI-1468 b's eclipse without extracting planet c's transmission spectrum. For TOI-700 d, Pass et al. (2026, `arXiv:2604.05235`) and Skydex `lp-890-9-c-jwst-prism` (2026-12-08, `542.8 +/- 31.2 ppm`) reported photometry without a spectrum; prior habitable-zone Earth-size JWST spectra cover TRAPPIST-1 e and f (Espinoza et al. 2025; Glidden et al. 2025; Lim et al. 2026).

## Methods
Ten public STScI MAST Level-3 `x1dints` visits (9 usable across NIRISS/SOSS, NIRSpec/G395H, and MIRI/LRS P750L; `jw04098-o001` excluded for an `88.5x` retained-channel / `137.5x` full-order `SUBSTRIP96` flux collapse) were reduced through three independent pipelines: Pipeline A (common-mode + converged multi-seed nested sampling with analytical offset marginalization), Pipeline B (independent reduction + Laplace/importance retrieval + 20,000-simulation `CLs` exclusions), and Pipeline C (zero-shared-code clean-room audit). All retrievals include BT-Settl TLSE, free detector offsets, and bounded Matern-3/2 GP noise against a pre-registered `lnB >= 5.0` gate. Extending PLATON II (Zhang et al. 2020, `arXiv:2004.09513`), we audited `Exo_Transmit` against live HITRAN 296 K line sums and Voigt-repaired 265 fully-zero CH4 rows (`1.59198-2.07189 um`) in our `<= 1e6 Pa` subset (`v3_ch4fixed`). Controls comprise WASP-39 b ERS 1366 SOSS+G395H (benchmarked against Alderson et al. 2023, `10.1038/s41586-022-05591-3`, CO2 `28.5 sigma`, H2O `21.5 sigma`, SO2 `~4.8 sigma`; Feinstein et al. 2023, `10.1038/s41586-022-05674-1`; Carter et al. 2024, `arXiv:2407.13893`), five synthetic negative controls (`5/5` pass), and 40 spectral plus 179 light-curve blind trials.

## Results
All three lead targets classify as **`CALIBRATED_NULL_VERIFIED`** (`lnB < 5.0` in Pipelines A, B, and C), with `0/94` blind null triggers (`35/52 = 67.3%` full LC grid; `35/38 = 92.1%` strong recovery; `0` wrong species).

| Target | Visits | A `lnB` | B `lnB` | C `lnB` | Key Verified Finding |
|---|---|---:|---:|---:|---|
| **L 98-59 d** | `o311`, `o001`, `o002` | `-0.540` | `-0.875` | `-1.274` | No `>= 3 sigma` sulfur (`H2S` `-0.986` A, `+0.189` B, `-0.995` C); clear `1% H2S+SO2` excluded at `mu <= 18` (`CLs = 0.0054`), allowed at `mu = 28` (`0.168`). |
| **TOI-1468 c** | `o007`, `o008`, `o009` | `+0.328` | `-0.802` | `-0.205` | First `0.85-11.0 um` spectrum corrected for planet b's overlapping MIRI eclipse (`+15.98 ppm` R4 median shift); CH4 (`-0.018` A) and DMS (`-0.342` A) null. |
| **TOI-700 d** | `jw06193-o001` | `+0.869` | `-0.130` | `+0.012` | Provisional first spectrum of TOI-700 d specifically; CH4 repair moves `mu = 4.34` `CLs` `0.0383 -> 0.0740` (not excl.); highest tested excluded `mu = 3.24` (`0.0309`). |
| **WASP-39 b** | `o001`, `o003` (Ctrl) | `+194.367` | `+61.994` | `+9.494` | A: `CO2 19.07s`, `H2O 6.65s` (base `20965.6 ppm`); B: `CO2 9.5s`, `H2O 2.4s` (fail); C local: `CO2 11.21s`, `H2O 13.86s`. |

On TOI-1468 c (`jw03557-o009`), per-bin exponential ramps confirm MIRI chromatic ramp behavior (Holmberg et al. 2026, `arXiv:2607.00950`; reducing `2082.6-3668.9 ppm` drift to `2721.3-3027.2 ppm`) while deblending planet b's `24.80 min` overlapping eclipse (Pipeline B free eclipse `181.5 +/- 33.8 ppm`, within `0.9 sigma` of Meier Valdes et al. 2025's `1024 +/- 78 K` dayside and `2.8 sigma` from Brian Jordan's Skydex fit).

## Discussion
Key caveats: (1) Pass-1 unconverged Pipeline A L 98-59 d (`lnB = -9.114`, `H2S = +5.209`) was withdrawn and resolved by 3-seed analytical-offset sampling (`-0.540 +/- 0.276`, `H2S = -0.986`); (2) Pass-1 G395H-only WASP-39 b H2O failed (`3.22s` A, `0.00s` B) before adding SOSS, and Pipeline B still fails combined H2O (`2.4s`), showing conservative GP+TLSE signal attenuation relative to Alderson et al. (2023); (3) TOI-700 d's `mu = 4.34` crossing is Pipeline B's full-nuisance result, with `mu = 3.24` (`0.0309`; `mu = 3.82` borderline `0.0507`) as the highest tested excluded point; and (4) shared Stage-3 `x1dints` leave high-`mu` atmospheres (`mu >= 28` on L 98-59 d) open to multi-transit follow-up and 2D `calints` re-extraction of `jw04098-o001`. Full archive: [GitHub v1.0.0](https://github.com/waydelyle/jwst-transmission-l98-59d-toi1468c-toi700d/releases/tag/v1.0.0), Zenodo [Version DOI `10.5281/zenodo.25832369`](https://doi.org/10.5281/zenodo.25832369) and [Concept DOI `10.5281/zenodo.25832368`](https://doi.org/10.5281/zenodo.25832368).
