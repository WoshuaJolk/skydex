---
id: tic-140309502-two-clock-dynamical-triple
name: "TIC 140309502 (TYC 7674-01413-1) Two-Clock Massive Hierarchical Triple Candidate"
short_description: "Antiphase eclipse and beta Cephei pulsation timing in massive triple TIC 140309502 challenges Gaia DR4 masses"
claim: "Ten sectors of NASA TESS photometry (Sectors 8, 9, 34, 35, 61, 62, 88, 89, 110, and 111) reveal strong two-clock timing evidence that TIC 140309502 (TYC 7674-01413-1, Gaia DR4 5522771525362039680) is a massive early-B hierarchical triple on the Gaia DR4 1299.98 d outer orbit (e_out = 0.448413, i_out = 88.546 deg). Forty-four of 47 accepted eclipses of the known 9.30175191 d inner binary show a 34.71 min peak-to-peak O-C variation driven by light-travel time (30.12 +/- 0.95 min) plus a Borkovits dynamical delay (11.91 +/- 0.76 min; Delta BIC = +171 vs linear, +84 vs LTTE-only; retrospective S110-111 holdout MAE = 1.83 vs 31.87 min linear), while the dominant 7.14 c/d beta Cephei pulsation mode drifts in antiphase (K_puls = 24.45 min, or 22.99 min with co-fitted quadratic drift; 5-epoch r = -0.922), yielding conditional dynamical masses of 12.32 + 10.00 M_sun that challenge Gaia DR4's 3.545 + 2.456 M_sun dark-secondary catalog assumption pending spectroscopic radial-velocity confirmation."
claim_type: new discovery
kind: hierarchical-triple-candidate
known_host: true
status: candidate
uat:
  - "Eclipsing binary minima timing method"
  - "Beta Cephei variable stars"
  - "Astrometric binary stars"
  - "Multiple stars"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/tic-140309502-two-clock-dynamical-triple/tic_140309502_two_clock_triple.png"
  figure_caption: "TIC 140309502 two-clock timing diagnostics across 10 TESS sectors (S8 to S111): (A) 44 accepted eclipse O-C values with LTTE + Borkovits dynamical delay fit and S110-111 retrospective holdout, (B) antiphase 7.14 c/d pulsation timing clock (5-epoch r = -0.922), (C) folded inner eclipses and out-of-eclipse Lomb-Scargle spectrum, and (D) hostile alternative chi2 tests and conditional dynamical masses compared with Gaia DR4 catalog masses."
coords:
  ra_deg: 127.722928
  dec_deg: -44.975869
  epoch_mjd: null
identifiers:
  - "TIC 140309502"
  - "TYC 7674-01413-1"
  - "Gaia DR4 5522771525362039680"
  - "Gaia DR3 5522771525362039680"
summary_rows:
  - label: "Outer orbit (Gaia DR4)"
    value: "P_out = 1299.982043 d"
    dim: "e_out = 0.448413, i_out = 88.546 deg (J2017.5); astrometric Orbital, no Gaia K1"
  - label: "Inner EB timing"
    value: "P_in = 9.30175191 d"
    dim: "44/47 accepted eclipses (10 sectors); epoch O-C range 34.71 min"
  - label: "Eclipse LTTE + dyn."
    value: "30.12 +/- 0.95 & 11.91 +/- 0.76 min"
    dim: "Delta BIC = +171 vs linear, +84 vs LTTE-only"
  - label: "Retrospective S110-111"
    value: "MAE = 1.83 vs 31.87 min"
    dim: "Held-out validation trained on S8 to S89 vs constant-period ephemeris"
  - label: "7.14 c/d pulsation clock"
    value: "K_puls = 24.45 min (r = -0.922)"
    dim: "22.99 min w/ quad. drift; chi2 = 16.84 vs 253.34 same-sign; weaker modes inconclusive"
  - label: "Conditional masses"
    value: "12.32 + 10.00 M_sun"
    dim: "Challenges Gaia DR4 3.545 + 2.456 M_sun; 2MASS/Gaia L ~ 14,500 to 15,800 L_sun"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-140309502-two-clock-dynamical-triple/two_clock_timing.csv", "x": "year", "y": ["eclipse_oc_min", "pulsation_delay_min"], "line": ["eclipse_model_min", "pulsation_model_min"], "err": "eclipse_err_min"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Timing delay O-C (min)"
    series:
      - label: "Eclipse O-C (9.30 d inner EB)"
        style: points
        points:
          [[2019.109, -28.34, 2.52], [2019.121, -24.78, 2.3], [2019.147, -23.96, 3.06], [2019.159, -23.88, 2.26], [2019.172, -25.82, 1.96], [2019.185, -22.41, 3.12], [2019.21, -21.22, 1.98], [2019.223, -23.33, 2.27],
           [2021.044, -26.68, 2.32], [2021.057, -23.32, 2.41], [2021.07, -21.46, 2.31], [2021.082, -26.14, 2.38], [2021.095, -23.6, 2.2], [2021.108, -26.24, 2.59], [2021.12, -26.88, 2.27], [2021.133, -27.87, 2.52],
           [2021.171, -25.14, 2.47], [2023.056, -8.63, 2.3], [2023.081, -10.59, 2.54], [2023.094, -7.33, 2.45], [2023.107, -5.55, 2.37], [2023.132, -9.43, 2.14], [2023.145, -9.27, 2.07], [2023.171, -7.14, 2.28],
           [2023.183, -4.18, 2.2], [2025.055, -34.15, 2.13], [2025.068, -34.75, 2.29], [2025.093, -35.62, 2.34], [2025.106, -34.6, 2.03], [2025.131, -35.99, 1.95], [2025.144, -34.3, 2.26], [2025.157, -33.63, 2.1],
           [2025.17, -38.6, 2.43], [2025.182, -36.2, 2.37], [2025.195, -38.55, 2.42], [2026.838, -2.54, 2.19], [2026.851, -3.51, 2.28], [2026.863, 0.48, 2.3], [2026.876, -1.45, 3.75], [2026.901, -2.24, 2.65],
           [2026.914, 3.53, 2.3], [2026.927, 2.16, 2.45], [2026.94, 4.35, 2.13], [2026.952, 3.24, 2.48]]
      - label: "7.14 c/d beta Cephei pulsation delay"
        style: points
        points:
          [[2019.126, 7.78], [2019.202, 5.18], [2021.076, 31.19], [2021.148, 32.16], [2023.087, 0.2], [2023.158, -3.06], [2025.084, 33.54], [2025.158, 33.48],
           [2026.871, -13.5], [2026.932, -16.48]]
      - label: "LTTE + Borkovits dynamical model"
        style: line
        points:
          [[2019.046, -27.86], [2019.113, -25.93], [2019.179, -23.84], [2019.246, -21.6], [2019.313, -19.21], [2019.38, -16.67], [2019.446, -13.97], [2019.513, -11.13],
           [2019.58, -8.15], [2019.646, -5.04], [2019.713, -1.79], [2019.78, 1.57], [2019.913, 8.41], [2019.98, 11.6], [2020.047, 14.17], [2020.113, 15.66],
           [2020.18, 15.72], [2020.247, 14.37], [2020.314, 11.9], [2020.38, 8.69], [2020.447, 5.06], [2020.581, -2.55], [2020.647, -6.27], [2020.714, -9.84],
           [2020.781, -13.22], [2020.847, -16.39], [2020.914, -19.34], [2020.981, -22.07], [2021.047, -24.57], [2021.114, -26.85], [2021.181, -28.91], [2021.248, -30.75],
           [2021.314, -32.39], [2021.381, -33.82], [2021.448, -35.04], [2021.514, -36.07], [2021.581, -36.91], [2021.648, -37.56], [2021.715, -38.03], [2021.781, -38.31],
           [2021.848, -38.42], [2021.915, -38.35], [2021.982, -38.11], [2022.048, -37.7], [2022.115, -37.12], [2022.182, -36.38], [2022.248, -35.46], [2022.315, -34.39],
           [2022.382, -33.15], [2022.449, -31.76], [2022.515, -30.2], [2022.582, -28.48], [2022.649, -26.61], [2022.716, -24.58], [2022.782, -22.39], [2022.849, -20.05],
           [2022.916, -17.56], [2022.982, -14.92], [2023.049, -12.13], [2023.116, -9.19], [2023.183, -6.12], [2023.249, -2.92], [2023.316, 0.4], [2023.449, 7.25],
           [2023.516, 10.55], [2023.583, 13.39], [2023.65, 15.3], [2023.716, 15.87], [2023.783, 14.98], [2023.85, 12.86], [2023.917, 9.86], [2023.983, 6.34],
           [2024.183, -5], [2024.25, -8.63], [2024.317, -12.08], [2024.383, -15.33], [2024.45, -18.35], [2024.517, -21.16], [2024.584, -23.74], [2024.65, -26.09],
           [2024.717, -28.23], [2024.784, -30.14], [2024.851, -31.85], [2024.917, -33.35], [2024.984, -34.64], [2025.051, -35.74], [2025.118, -36.65], [2025.184, -37.36],
           [2025.251, -37.89], [2025.318, -38.24], [2025.384, -38.4], [2025.451, -38.4], [2025.518, -38.21], [2025.584, -37.86], [2025.651, -37.34], [2025.718, -36.65],
           [2025.785, -35.8], [2025.851, -34.78], [2025.918, -33.6], [2025.985, -32.26], [2026.052, -30.75], [2026.118, -29.09], [2026.185, -27.27], [2026.252, -25.29],
           [2026.318, -23.16], [2026.385, -20.87], [2026.452, -18.43], [2026.519, -15.84], [2026.585, -13.1], [2026.652, -10.22], [2026.719, -7.19], [2026.785, -4.04],
           [2026.852, -0.75], [2026.919, 2.63], [2026.986, 6.07]]
      - label: "Antiphase outer-tertiary model"
        style: line
        points:
          [[2019.046, 13.14], [2019.113, 10.87], [2019.179, 8.52], [2019.246, 6.09], [2019.313, 3.6], [2019.513, -3.97], [2019.58, -6.41], [2019.646, -8.72],
           [2019.713, -10.8], [2019.78, -12.53], [2019.847, -13.74], [2019.913, -14.23], [2019.98, -13.82], [2020.047, -12.36], [2020.113, -9.9], [2020.18, -6.66],
           [2020.247, -2.94], [2020.38, 4.8], [2020.447, 8.49], [2020.514, 11.94], [2020.581, 15.11], [2020.647, 18], [2020.714, 20.61], [2020.781, 22.94],
           [2020.847, 25.01], [2020.914, 26.83], [2020.981, 28.4], [2021.047, 29.75], [2021.114, 30.87], [2021.181, 31.79], [2021.248, 32.5], [2021.314, 33.03],
           [2021.381, 33.37], [2021.448, 33.53], [2021.514, 33.52], [2021.581, 33.35], [2021.648, 33.01], [2021.715, 32.53], [2021.781, 31.89], [2021.848, 31.1],
           [2021.915, 30.18], [2021.982, 29.11], [2022.048, 27.91], [2022.115, 26.58], [2022.182, 25.12], [2022.248, 23.54], [2022.315, 21.84], [2022.382, 20.02],
           [2022.449, 18.08], [2022.515, 16.04], [2022.582, 13.9], [2022.649, 11.66], [2022.716, 9.33], [2022.782, 6.93], [2022.849, 4.46], [2023.049, -3.11],
           [2023.116, -5.58], [2023.183, -7.95], [2023.249, -10.12], [2023.316, -11.98], [2023.383, -13.39], [2023.449, -14.16], [2023.516, -14.07], [2023.583, -12.98],
           [2023.65, -10.85], [2023.716, -7.84], [2023.783, -4.26], [2023.917, 3.49], [2023.983, 7.24], [2024.05, 10.78], [2024.117, 14.05], [2024.183, 17.04],
           [2024.25, 19.74], [2024.317, 22.17], [2024.383, 24.33], [2024.45, 26.23], [2024.517, 27.89], [2024.584, 29.31], [2024.65, 30.51], [2024.717, 31.5],
           [2024.784, 32.28], [2024.851, 32.87], [2024.917, 33.27], [2024.984, 33.49], [2025.051, 33.54], [2025.118, 33.43], [2025.184, 33.15], [2025.251, 32.71],
           [2025.318, 32.12], [2025.384, 31.39], [2025.451, 30.51], [2025.518, 29.49], [2025.584, 28.34], [2025.651, 27.06], [2025.718, 25.64], [2025.785, 24.1],
           [2025.851, 22.44], [2025.918, 20.66], [2025.985, 18.76], [2026.052, 16.76], [2026.118, 14.65], [2026.185, 12.44], [2026.252, 10.14], [2026.318, 7.77],
           [2026.385, 5.32], [2026.652, -4.74], [2026.719, -7.15], [2026.785, -9.4], [2026.852, -11.38], [2026.919, -12.97], [2026.986, -13.98]]
reproduce:
  command: "python3 findings/code/tic-140309502-two-clock-dynamical-triple/verify_tic140309502_timing.py"
  files:
    - path: findings/code/tic-140309502-two-clock-dynamical-triple/verify_tic140309502_timing.py
      label: "Standalone Python 3 verifier for eclipse LTTE+dynamical timing, holdout MAE, 7.14 c/d antiphase clock, and conditional masses"
    - path: findings/code/tic-140309502-two-clock-dynamical-triple/eclipse_times.csv
      label: "44 accepted eclipse mid-times across 10 TESS sectors with linear and LTTE+dynamical O-C residuals"
    - path: findings/code/tic-140309502-two-clock-dynamical-triple/pulsation_phases.csv
      label: "10-sector phase, amplitude, and timing delay measurements for the 7.140125 c/d beta Cephei pulsation mode"
    - path: findings/code/tic-140309502-two-clock-dynamical-triple/two_clock_timing.csv
      label: "Two-clock timing series and model curves backing the interactive viewer chart"
    - path: findings/code/tic-140309502-two-clock-dynamical-triple/gaia_dr4_and_model_summary.json
      label: "Raw Gaia DR4 orbital/catalog parameters, model comparisons, hostile alternative chi2 tests, and luminosity bounds"
  repo: null
  data_inputs: "Public NASA TESS SPOC and FFI photometry (Sectors 8, 9, 34, 35, 61, 62, 88, 89, 110, and 111) from MAST; ESA Gaia DR4 (gaia_source, nss_two_body_orbit, nss_masses, ap_hot); 2MASS photometry."
credit:
  observed_by: "NASA TESS mission (Sectors 8, 9, 34, 35, 61, 62, 88, 89, 110, and 111); ESA Gaia (DR4); 2MASS"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "NASA TESS; ESA Gaia"
  release: "TESS Sectors 8, 9, 34, 35, 61, 62, 88, 89, 110, and 111 (MAST); ESA Gaia DR4 (Dec 2026)"
  usage_rules: "Public NASA MAST, ESA Gaia, and 2MASS archive data."
known_check:
  date: "2026-12-29"
  sources:
    - "Prior literature for inner EB + beta Cephei star: Labadie-Bartz et al. (2020), Eze & Handler (2024, arXiv:2404.11178), and IJspeert et al. (2024, VizieR J/A+A/691/A242)"
    - "Skydex existing findings, follow-ups, and attached CSV tables"
    - "VizieR mirrors, arXiv, Zenodo, and GitHub searches"
    - "Attempted lookups (not fully completed): SIMBAD (unavailable), OpenAlex (rate-limited), and ADS (returned application shell)"
  result: "Inner eclipsing binary plus beta Cephei pulsator is previously known (Labadie-Bartz 2020; Eze & Handler 2024, arXiv:2404.11178; IJspeert et al. 2024, J/A+A/691/A242). No prior hierarchical-triple or two-clock timing claim was found across Skydex (where Gaia DR4 5522771525362039680 appears only in an unrelated comparison CSV), VizieR mirrors, arXiv, Zenodo, and GitHub. Priority is stated provisionally because SIMBAD was unavailable, OpenAlex was rate-limited, and ADS returned an application shell during lookup."
reported_to: "not yet"
---

## Plain-language summary
Eight years of NASA TESS photometry show that the early-B eclipsing binary TIC 140309502 drifts by 34.7 minutes in eclipse arrival time along a 1,300-day outer orbit measured by Gaia DR4, while its dominant beta Cephei pulsation drifts in the opposite direction. These opposing clocks provide strong timing evidence for a pulsating massive outer tertiary orbiting the eclipsing pair and challenge Gaia DR4's lower catalog masses pending radial-velocity spectroscopy.

## Introduction
TIC 140309502 (TYC 7674-01413-1, Gaia DR4 5522771525362039680; G = 9.597, Teff = 24,017 K, d ~ 1,428 pc after parallax zero-point correction) is a previously known 9.30 d eclipsing binary with beta Cephei pulsations (Labadie-Bartz et al. 2020; Eze & Handler 2024, arXiv:2404.11178; IJspeert et al. 2024, J/A+A/691/A242). Raw ESA Gaia DR4 (J2017.5 epoch) supplies an astrometric `Orbital` solution (P_out = 1299.982043 d, e_out = 0.448413, i_out = 88.546 deg) with `nss_masses` of 3.545 + 2.456 M_sun under a dark-secondary assumption and no orbital K1. Ten TESS sectors test this outer orbit and mass scale via two independent clocks.

## Methods
We analyzed 10 TESS sectors (S8, 9, 34, 35, 61, 62, 88, 89, 110, 111), prewhitening pulsations to time 44 accepted eclipses out of 47 candidates (24 even, 4.19% deep; 20 odd, 4.43% deep) and fitting linear, light-travel time (LTTE), and LTTE plus Borkovits dynamical delay models on the fixed Gaia DR4 outer orbit. Out-of-sample skill was tested via retrospective held-out validation (trained on S8 to S89, evaluated on S110 and S111). For the dominant 7.14 c/d mode, we scanned cycle-count frequency aliases under 2-minute sector uncertainties against same-sign orbital modulation, constant frequency, quadratic drift, and joint phase-plus-amplitude close-mode beating, alongside pixel-level centroid vetting and an independent 2MASS/Gaia luminosity check.

## Results
| Quantity | Value | Notes |
|---|---|---|
| Raw Gaia DR4 orbit (J2017.5) | P_out = 1299.982043 d, e_out = 0.448413 | i_out = 88.546 deg; catalog 3.545 + 2.456 M_sun; no Gaia K1 |
| Inner EB (10 TESS sectors) | P_in = 9.30175191 d; O-C range 34.71 min | 44/47 eclipses; SPOC centroid 0.138 pix (2.89 arcsec) |
| Eclipse LTTE + dynamical delay | 30.12 +/- 0.95 & 11.91 +/- 0.76 min | Delta BIC = +171 vs linear, +84 vs LTTE-only |
| Retrospective S110-111 holdout | MAE = 1.83 vs 31.87 min (linear) | Trained on S8 to S89, evaluated on S110 and S111 |
| 7.14 c/d pulsation clock | K_puls = 24.45 min (22.99 w/ quad drift) | Model-free 5-epoch r = -0.922; weaker modes do not confirm |
| Hostile 7.14 c/d tests (2-min sigma) | chi2 = 16.84 vs 253.34 (same-sign) | Const. freq. 609.90; quad 151.97; beating 78.45 vs 20.63 |
| Conditional dynamical masses | 12.32 + 10.00 M_sun (a_out ~ 6.56 AU) | 2MASS/Gaia L ~ 14,500 to 15,800 L_sun rules out 3.55 + 2.46 |

Primary and secondary eclipses shift together across 34.71 min, requiring both eclipse LTTE (30.12 +/- 0.95 min) and a Borkovits dynamical delay (11.91 +/- 0.76 min; Delta BIC = +171 vs linear, +84 vs LTTE-only) on target (0.138 pix SPOC offset; 0.96 arcsec median 10-sector FFI offset). In retrospective held-out validation on S110 and S111, the model achieves MAE = 1.83 min vs 31.87 min for a constant period. The 7.14 c/d mode drifts in antiphase (K_puls = 24.45 min, or 22.99 min with co-fitted quadratic drift; 5-epoch r = -0.922) at stable amplitude (~3,210 to 3,430 ppm), beating same-sign (chi2 = 253.34), constant frequency (609.90), quadratic drift alone (151.97), and close-mode beating (78.45 vs 20.63). On the fixed Gaia DR4 outer orbit, these amplitudes yield conditional dynamical masses of 12.32 + 10.00 M_sun, matching the independent 2MASS/Gaia luminosity (~14,500 to 15,800 L_sun) and challenging Gaia DR4's 3.545 + 2.456 M_sun dark-secondary assumption without claiming Gaia classified the secondary as a compact object.

![TIC 140309502 two-clock dynamical triple timing diagnostics](findings/assets/tic-140309502-two-clock-dynamical-triple/tic_140309502_two_clock_triple.png)

## Discussion
The antiphase timing rests solely on the single 7.14 c/d mode: weaker modes (3.853 and 9.774 c/d) did not confirm the antiphase signal once frequency aliases were scanned, and co-fitted quadratic drift lowers K_puls to 22.99 min, so definitive confirmation of the pulsating outer tertiary assignment awaits radial-velocity spectroscopy or additional coherent modes. Dynamical masses remain conditional on the fixed Gaia DR4 outer geometry (Gaia DR4 reports no orbital K1 and only a noisy 15.85 +/- 10.10 km/s mean RV), and priority is provisional because SIMBAD was unavailable, OpenAlex rate-limited, and ADS returned an app shell during lookup. Multi-epoch optical spectra tracking the predicted ~28 to 34 km/s outer velocities and inner 9.30 d binary lines will decisively settle the masses and tertiary assignment.
