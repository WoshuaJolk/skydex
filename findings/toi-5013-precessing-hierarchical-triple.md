---
id: toi-5013-precessing-hierarchical-triple
name: "TOI-5013: 1.54x Eclipse Depth Growth and Dynamical Precession in a Hierarchical Triple"
short_description: "Eclipsing binary TOI-5013 shows 1.54x fixed-aperture depth growth and precession in a 1,383-day triple"
claim: "TOI-5013 (TIC 287494667 / Gaia DR4 5221224688997865344), listed on ExoFOP as a planet candidate, is a dynamically precessing hierarchical triple A + (Ba + Bb) whose 8.989 d eclipses deepen by 1.54x in fixed 1.5-px TPF photometry across TESS Years 5-8 (raw 5,570 +/- 241 to 8,590 +/- 295 ppm, 7.63 sigma; dilution-corrected 7,540 +/- 472 to 11,853 +/- 433 ppm) with db/dt = -0.0287 +/- 0.0032 yr^-1 and 7-year light-travel-time variations matched to its 1,383 d Gaia DR4 outer orbit (Star-B attribution conditional on Gaia RV outlier treatment pending ground spectroscopy)."
claim_type: new discovery
kind: multiple-star
uat:
  - "Trinary stars"
  - "Eclipsing binary stars"
  - "Eclipsing binary minima timing method"
  - "Astrometric binary stars"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/toi-5013-precessing-hierarchical-triple/fig1_toi5013_triple_synthesis.png"
  figure_caption: "TOI-5013 7-year TESS eclipse timing (52 epochs S6-S98), Gaia DR4 epoch RVs, raw and dilution-corrected fixed 1.5-px depth growth (1.54x), and joint precession posterior."
coords:
  ra_deg: 123.632840
  dec_deg: -72.245003
  epoch_mjd: null
identifiers:
  - "TOI-5013"
  - "TOI-5013.01"
  - "TIC 287494667"
  - "Gaia DR4 5221224688997865344"
  - "Gaia DR3 5221224688997865344"
summary_rows:
  - label: "raw 1.5-px depth"
    value: "5,570 -> 8,590 ppm"
    dim: "1.54x growth (7.63 sigma, Y5-Y8)"
  - label: "dil-corr 1.5-px"
    value: "7,540 -> 11,853 ppm"
    dim: "1.369x neighbor RP factor (11.34\")"
  - label: "precession db/dt"
    value: "-0.0287 +/- 0.0032 yr^-1"
    dim: "joint MCMC -0.0279 (+0.0049/-0.0070)"
  - label: "fixed-orbit chi2"
    value: "38.2 vs 126.4 (lin)"
    dim: "Star A pub 429.6; joint dBIC 92.0 / 133.6"
  - label: "outer orbit"
    value: "P = 1,382.8 +/- 19.7 d"
    dim: "Gaia DR4 e=0.084, i=95.4 deg"
  - label: "mutual inclination"
    value: "23-24 deg or 67-69 deg"
    dim: "23-24 deg quiescent; 67-69 deg ZLK"
reproduce:
  command: "python3 findings/code/toi-5013-precessing-hierarchical-triple/verify_toi5013.py"
  files:
    - path: findings/code/toi-5013-precessing-hierarchical-triple/verify_toi5013.py
      label: "Pure-stdlib verification of timing chi2, wrong-orbit null, and raw/dil-corr depths"
    - path: findings/code/toi-5013-precessing-hierarchical-triple/toi5013_timing_oc.csv
      label: "52 canonical TESS eclipse midtimes and O-C residuals (Sectors 6-98)"
    - path: findings/code/toi-5013-precessing-hierarchical-triple/toi5013_depth_duration.csv
      label: "Raw and dilution-corrected fixed-aperture, QLP, and PRF depth/duration measurements"
    - path: findings/code/toi-5013-precessing-hierarchical-triple/toi5013_ephemeris_2027.csv
      label: "40 future 2027 ground-based eclipse predictions (TESS unobservable)"
  repo: "https://github.com/waydelyle/toi5013-tic13344668-gaia-tess-ephemeris/tree/85c30a365010938241e69294336715d008f618a1"
  data_inputs: "TESS SPOC 120-s light curves and 11x11 TPFs (Sectors 62-98, max_sector = 98, zero S104-S111 photometry); TESS QLP FFI light curves (Sectors 2-98); ESA Gaia DR4 nss_two_body_orbit, rvs_two_body_orbit, nss_masses, and 37 valid epoch RVs for source 5221224688997865344."
credit:
  observed_by: "NASA TESS (SPOC / QLP); ESA Gaia (DR4)"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "TESS / Gaia DR4"
  release: "TESS Sectors 2-98 (strictly <= S98); ESA Gaia DR4"
  usage_rules: "Public MAST TESS and ESA Gaia DR4 archive data; zero S104-S111 photometry used."
known_check:
  date: "2026-12-30"
  sources:
    - "ExoFOP-TESS, NASA Exoplanet Archive, SIMBAD, NED, VizieR"
    - "Gaia DR4 NSS/RVS, Bayesian Exoplanets tess_ebs.csv (2026-11-19), AutoTTV (Zenodo 21082325)"
    - "Zenodo 10.5281/zenodo.25730884 (Semedo 2026-12-28), Zenodo 10.5281/zenodo.25640079, Skydex PR #3765"
    - "munimtechnologies/gaia-orbit-transits (2026-12-15), arXiv, Zenodo changing-depth releases"
  result: "ExoFOP lists TOI 5013.01 as PC. Prior records include the Gaia DR4 1,382.8 d outer orbit (also tabulated in Zenodo 25640079 / Skydex PR #3765), Bayesian Exoplanets EB flag (P_binary=0.981, 2026-11-19), an unverified 8.99-d Gaia RV fit in munimtechnologies/gaia-orbit-transits, and an unpromoted timing fit in Diogo Semedo's Zenodo 25730884 bundle (16 chunks, 5 seasons, obs_s=-1.2076 +/- 0.2497, dchi2_lin=1301.0, dchi2_quad=103.2, is_true_det_quad=false, wrong-orbit p=0.08262, same Star-B sign). Zero prior reports of the 1.54x depth growth, duration broadening, db/dt, nodal precession, or promoted dynamical triple architecture."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-5013-precessing-hierarchical-triple/toi5013_timing_oc.csv", "x": "year", "y": ["oc_linear_min"], "err": "sigma_min", "by": "source"}
    mode: "scatter"
    x_label: "Year (UTC)"
    y_label: "Eclipse O-C vs Linear (min)"
    series:
      - label: "QLP"
        style: points
        points:
          [[2018.973, -14.96, 11.78], [2020.671, 7.9, 10.51], [2020.696, -0.26, 9.2], [2020.72, -6.99, 9.78], [2020.769, 7.24, 8.56], [2020.794, -0.04, 9.07], [2020.892, 23.99, 11.31], [2020.917, 21.47, 10.06],
           [2020.966, 10.18, 9.06], [2020.991, 8.91, 12.19], [2021.139, 13.25, 13.85], [2021.163, 3.6, 13.35], [2021.237, 5.73, 11.65], [2021.335, 11.92, 11.16], [2021.385, 23.94, 14.63], [2021.434, 13.67, 11.97]]
      - label: "SPOC"
        style: points
        points:
          [[2023.132, -7.81, 5.82], [2023.181, -16.82, 4.93], [2023.206, -5.23, 7.7], [2023.23, -9.17, 4.9], [2023.255, -14.65, 5.37], [2023.28, 1.08, 8.27], [2023.304, -5.65, 5.57], [2023.329, -14.96, 7.08],
           [2023.354, -5.54, 8.72], [2023.403, -12.24, 9.34], [2023.427, -1.78, 6.29], [2023.477, -5.95, 4.55], [2023.674, -11.25, 6.97], [2023.698, 1.85, 6.3], [2024.978, 5.62, 3.96], [2025.027, 8.35, 4.56],
           [2025.052, 10.09, 5.55], [2025.076, 2.22, 5.36], [2025.101, 8.12, 5.02], [2025.126, 13.58, 4.16], [2025.15, 8.11, 4.66], [2025.199, 10.98, 4.57], [2025.224, 3.42, 4.22], [2025.249, 7.61, 3.88],
           [2025.446, 8.32, 4.49], [2025.47, 10.31, 3.76], [2025.716, 0.37, 3.92], [2025.741, -7.1, 4.18], [2025.765, -3.09, 5.36], [2025.79, -8.94, 5.03], [2025.815, -2.75, 4.08], [2025.839, -5.18, 4.62],
           [2025.889, -6.59, 4.58], [2025.913, -6.49, 4.69], [2025.962, -10.23, 4.25], [2026.012, -9.44, 4.39]]
---

## Plain-language summary
TOI-5013, previously catalogued as a TESS planet candidate, is actually a tilted triple-star system whose eclipses have grown 1.54 times deeper over 2.6 years as the outer star twists the inner binary's orbital plane into better alignment with Earth. Seven years of TESS eclipse timings also oscillate in sync with the 1,383-day outer orbit measured by Gaia DR4.

## Introduction
Hierarchical triple stars with grazing eclipsing inner pairs provide direct laboratories for three-body dynamical precession when Gaia DR4 supplies the outer astrometric orbit. Although Gaia DR4 already revealed a 1,382.8-day outer companion around TOI-5013 (also listed in Zenodo `10.5281/zenodo.25640079` and Skydex PR `#3765`) and Bayesian Exoplanets flagged the 8.989-day eclipses as a binary (2026-11-19), ExoFOP still classifies TOI-5013.01 as a planet candidate with no reported depth evolution or precession analysis.

## Methods
We analyzed all public TESS SPOC 120-s light curves and 11x11 Target Pixel Files (Sectors 62-98) alongside pre-SPOC QLP light curves (Sectors 6-39; strictly `max_sector = 98`, zero Sectors 104-111 photometry), paired with Gaia DR4 `nss_two_body_orbit`, `rvs_two_body_orbit`, `nss_masses`, and 37 valid Gaia epoch RVs. To eliminate aperture and crowding artifacts (`CROWDSAP` decreased from 0.78-0.80 in Y5 to 0.71-0.73 in Y8, which would dilute an unprecessing signal), we extracted fixed 1.5-px circular TPF apertures centered on the proper-motion-propagated Gaia WCS position and report raw and neighbor-dilution-corrected (`1.369x` for the 11.34" Gaia neighbor) depths separately. Timing models were validated with fixed-orbit fits, joint astrometry + Student-t3 RV + timing MCMC, leave-one-sector-out checks, a 10,000-trial wrong-orbit null test (`P in [400, 3000] d`), and 20,000-year REBOUND 3-body integrations.

## Results
Fixed 1.5-px TPF raw eclipse depth increases monotonically by **1.54x** (`7.63 sigma`) from `5,570 +/- 241 ppm` (Y5) to `7,845 +/- 258 ppm` (Y7) and `8,590 +/- 295 ppm` (Y8), with raw `T14` broadening from `2.39 +/- 0.10 h` to `2.62 +/- 0.13 h`. Dilution-corrected 1.5-px depths rise from `7,540 +/- 472` to `10,591 +/- 310` and `11,853 +/- 433 ppm` (`T14 = 2.47 -> 2.76 h`), ruling out constant geometry (`chi2 = 769.7` vs `253.4` over 274 bins) and yielding `db/dt = -0.0287 +/- 0.0032 yr^-1` (joint MCMC `-0.0279 +0.0049/-0.0070 yr^-1`, `m_B = 1.42 +0.36/-0.30 M_sun`). Across 52 eclipse epochs, fixed-Gaia-orbit timing gives `chi2 = 38.2` (Star B) vs `126.4` (Linear) and `429.6` (published-node Star A), with wrong-orbit null `p = 0.0064` vs linear (`p = 0.0230` vs quadratic); joint MCMC yields `Delta BIC = 92.0` (`Delta ln Z = 45.2`) vs Linear and `Delta BIC = 133.6` (`Delta ln Z = 69.3`) vs Star A (where Star A incurs timing `chi2 = 74.5` plus astrometry `chi2 = 94.2`, vs Star B timing `33.9` and astrometry `0.07`).

| Season | Raw 1.5-px Depth (ppm) | Dil-Corr 1.5-px Depth (ppm) | PDCSAP (ppm) | Raw `T14` (h) |
| :--- | :---: | :---: | :---: | :---: |
| Y5 (S62-S69) | `5,570 +/- 241` | `7,540 +/- 472` | `7,272` | `2.39 +/- 0.10` |
| Y7 (S87-S93) | `7,845 +/- 258` | `10,591 +/- 310` | `10,183` | `2.55 +/- 0.11` |
| Y8 (S97-S98) | `8,590 +/- 295` | `11,853 +/- 433` | `12,089` | `2.62 +/- 0.13` |

## Discussion
Diogo Semedo (2026-12-28, DOI `10.5281/zenodo.25730884`) included an unpromoted 16-chunk, 5-season fit for `5013.01` (`obs_s = -1.2076 +/- 0.2497`, `dchi2_lin = 1301.0`, `dchi2_quad = 103.2`, `is_true_det_quad = false`, `p = 0.08262`); our 52 individual epochs over 7 years tighten the wrong-orbit null to `p = 0.0064` (linear) and `p = 0.0230` (quadratic), independently reinforced by the `7.63 sigma` eclipse deepening. Two caveats remain: (1) Star-B host attribution vs 180-deg-flipped Star A (`Delta BIC = 21.1` under Student-t3 RVs) weakens under unclipped Gaussian+jitter likelihood because of a `-146.78 +/- 9.57 km/s` Gaia RV outlier and an `8.989 d` RV term (`K = 13.1 km/s`, also noted unverified in `munimtechnologies/gaia-orbit-transits`); and (2) while REBOUND 20,000-yr runs match `db/dt` at both `i_mut ~ 23-24 deg` (quiescent, `e_in,max = 0.002`) and `67-69 deg`, the high-inclination branch enters Newtonian von Zeipel-Lidov-Kozai cycles (`e_in,max = 0.85` without GR/tides). Because TOI-5013 falls outside TESS cameras in 2026-2027, ground-based photometry of the 40 predicted 2027 eclipses (starting `2027-01-08 07:14 UTC`) and quadrature spectroscopy resolving `Ba` (`K_Ba = 35 +12/-13 km/s`) provide the decisive test.
