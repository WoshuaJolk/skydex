---
parent: three-more-triples-gaia-dr4-outer-orbit-timing
id: tic-101816646-forecast-passes-tess-s110-s111
title: "TIC 101816646: the eclipse-timing forecast published before TESS Sector 111 passes"
kind: follow-up
author: Dimitrios Kapsoulis (@jimkaps)
date: 2026-12-28
summary: "The third-star timing forecast for TIC 101816646 (doi:10.5281/zenodo.25445862, 20 Dec 2026) matches 33 new TESS eclipses in Sectors 110-111 to 1.2 and 2.6 min (forecast 1 sigma 2.5 min); a constant period misses by 11 min."
repo: "https://doi.org/10.5281/zenodo.25722423"
reproduce:
  command: "cd findings/followups/three-more-triples-gaia-dr4-outer-orbit-timing/code/tic-101816646-forecast-passes-tess-s110-s111 && python3 compare.py fit.json times_101816646_new.csv 2.5 out.csv out.json"
  files:
    - path: findings/followups/three-more-triples-gaia-dr4-outer-orbit-timing/code/tic-101816646-forecast-passes-tess-s110-s111/times_101816646_new.csv
      label: "Eclipse times in TESS Sectors 90, 99 (calibration) and 110, 111 (new), with forecast residuals"
    - path: findings/followups/three-more-triples-gaia-dr4-outer-orbit-timing/code/tic-101816646-forecast-passes-tess-s110-s111/meas.py
      label: "Times each primary eclipse in TESScut cutouts (Gaussian dip + line)"
    - path: findings/followups/three-more-triples-gaia-dr4-outer-orbit-timing/code/tic-101816646-forecast-passes-tess-s110-s111/compare.py
      label: "Compares the new times with the sealed light-travel-time forecast"
    - path: findings/followups/three-more-triples-gaia-dr4-outer-orbit-timing/code/tic-101816646-forecast-passes-tess-s110-s111/fit.json
      label: "The forecast model as published on 20 Dec 2026"
    - path: findings/followups/three-more-triples-gaia-dr4-outer-orbit-timing/code/tic-101816646-forecast-passes-tess-s110-s111/eclipse_times_used_in_fit.csv
      label: "The 87 earlier eclipse times the forecast was fitted to"
    - path: findings/followups/three-more-triples-gaia-dr4-outer-orbit-timing/code/tic-101816646-forecast-passes-tess-s110-s111/result_101816646.json
      label: "Per-sector summary"
  data_inputs: "TESS full-frame images (MAST TESScut, SPOC); Gaia DR4"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse O-C vs a constant period (minutes)"
  series:
    - label: "Eclipse times used in the forecast fit"
      style: points
      points: [[2019.1696, 2.06], [2019.1732, 2.93], [2019.1768, 3.22], [2019.1805, 1.49], [2019.1841, 1.49], [2019.1914, 2.65], [2019.2023, 3.81], [2019.2059, 4.39], [2019.2095, 2.38], [2019.2132, 2.09], [2019.2168, 2.37], [2019.2204, 3.23], [2019.2277, 0.93], [2019.2386, 2.09], [2019.2422, 3.25], [2019.2459, 3.25], [2019.2495, 3.25], [2019.2531, 2.10], [2019.2568, 2.11], [2019.2640, 2.98], [2019.2822, 2.13], [2019.2858, 2.13], [2019.2895, 2.71], [2019.2931, 0.40], [2019.2967, 3.00], [2019.3004, 0.70], [2021.1867, -4.47], [2021.1904, -3.89], [2021.1940, -3.33], [2021.1976, -3.04], [2021.2013, -2.46], [2021.2049, -5.05], [2021.2085, -4.76], [2021.2231, -3.02], [2021.2267, -2.15], [2021.2340, -1.57], [2021.2376, -4.16], [2021.2412, -3.29], [2021.2449, -3.00], [2023.1921, -4.11], [2023.1957, -5.55], [2023.1994, -5.83], [2023.2030, -5.25], [2023.2066, -4.10], [2023.2103, -4.96], [2023.2139, -4.09], [2023.2175, -3.80], [2023.2212, -2.94], [2023.2284, -4.66], [2023.2321, -4.66], [2023.2357, -4.37], [2023.2393, -6.38], [2023.2466, -4.94], [2023.2502, -5.22], [2023.2539, -4.64], [2025.1947, 3.46], [2025.1984, 2.03], [2025.2020, 2.89], [2025.2056, 3.47], [2025.2093, 2.90], [2025.2129, 4.05], [2025.2165, 4.63], [2025.2202, 5.21], [2025.2238, 2.91], [2025.2274, 2.91], [2025.2347, 1.76], [2025.2383, 4.36], [2025.2420, 2.06], [2025.2456, 2.35], [2025.2492, 2.64], [2025.2529, 3.50], [2025.2565, 1.78], [2025.2601, 1.49], [2025.2638, 1.78], [2025.2674, 1.50], [2026.0158, -1.22], [2026.0194, -0.64], [2026.0230, -0.35], [2026.0267, 0.52], [2026.0303, 0.52], [2026.0340, 1.10], [2026.0376, -0.05], [2026.0594, -0.32], [2026.0630, 0.26], [2026.0666, 0.55], [2026.0739, 1.70], [2026.0775, 2.28]]
    - label: "TESS Sectors 110-111 (new)"
      style: points
      points: [[2026.8332, 9.48], [2026.8368, 10.57], [2026.8405, 10.90], [2026.8441, 10.98], [2026.8477, 9.97], [2026.8514, 11.84], [2026.8550, 10.52], [2026.8586, 11.27], [2026.8623, 11.13], [2026.8659, 10.33], [2026.8695, 11.29], [2026.8732, 8.24], [2026.8768, 11.35], [2026.8804, 10.93], [2026.8841, 9.68], [2026.8877, 11.78], [2026.8913, 11.18], [2026.8950, 11.86], [2026.8986, 11.39], [2026.9059, 10.22], [2026.9095, 10.90], [2026.9131, 10.49], [2026.9168, 11.01], [2026.9204, 11.17], [2026.9240, 10.65], [2026.9277, 11.00], [2026.9313, 10.37], [2026.9349, 10.67], [2026.9386, 8.64], [2026.9422, 10.12], [2026.9458, 10.18], [2026.9495, 11.42], [2026.9531, 10.55]]
    - label: "Third-star forecast (published 20 Dec 2026)"
      style: line
      points: [[2019.1696, 2.15], [2019.2604, 2.54], [2019.3512, 2.36], [2019.4420, 1.66], [2019.5329, 0.58], [2019.6237, -0.73], [2019.7145, -2.13], [2019.8053, -3.51], [2019.8961, -4.82], [2019.9870, -5.99], [2020.0776, -7.00], [2020.1681, -7.84], [2020.2587, -8.48], [2020.3493, -8.93], [2020.4399, -9.18], [2020.5304, -9.22], [2020.6210, -9.06], [2020.7116, -8.70], [2020.8022, -8.13], [2020.8927, -7.36], [2020.9833, -6.40], [2021.0741, -5.25], [2021.1649, -3.93], [2021.2558, -2.45], [2021.3466, -0.85], [2021.4374, 0.82], [2021.5282, 2.50], [2021.6191, 4.08], [2021.7099, 5.42], [2021.8007, 6.39], [2021.8915, 6.83], [2021.9824, 6.69], [2022.0732, 6.04], [2022.1640, 4.98], [2022.2548, 3.69], [2022.3456, 2.30], [2022.4365, 0.91], [2022.5273, -0.40], [2022.6181, -1.59], [2022.7089, -2.62], [2022.7997, -3.47], [2022.8906, -4.14], [2022.9814, -4.60], [2023.0722, -4.87], [2023.1630, -4.93], [2023.2539, -4.79], [2023.3447, -4.44], [2023.4355, -3.89], [2023.5263, -3.14], [2023.6172, -2.20], [2023.7080, -1.07], [2023.7988, 0.24], [2023.8896, 1.70], [2023.9805, 3.29], [2024.0711, 4.96], [2024.1617, 6.64], [2024.2522, 8.24], [2024.3428, 9.61], [2024.4334, 10.61], [2024.5240, 11.11], [2024.6146, 11.03], [2024.7051, 10.41], [2024.7957, 9.39], [2024.8863, 8.11], [2024.9768, 6.72], [2025.0676, 5.33], [2025.1584, 4.01], [2025.2492, 2.81], [2025.3401, 1.76], [2025.4309, 0.89], [2025.5217, 0.21], [2025.6125, -0.27], [2025.7034, -0.56], [2025.7942, -0.64], [2025.8850, -0.51], [2025.9758, -0.18], [2026.0666, 0.35], [2026.1575, 1.08], [2026.2483, 2.01], [2026.3391, 3.12], [2026.4299, 4.41], [2026.5208, 5.86], [2026.6116, 7.44], [2026.7024, 9.10], [2026.7933, 10.79], [2026.8841, 12.40], [2026.9749, 13.80], [2027.0657, 14.84]]
coords:
  ra_deg: 152.8891
  dec_deg: -47.8499
evidence:
  - label: "Forecast"
    value: "doi:10.5281/zenodo.25445862 (2026-12-20): Sector 111 reference eclipse BJD 2461384.07886 +/- 2.6 min; no third star 13.3 min earlier"
  - label: "Sector 110 (19 eclipses)"
    value: "-1.2 +/- 0.2 min from forecast; +10.9 min from constant period"
  - label: "Sector 111 (14 eclipses)"
    value: "-2.6 +/- 0.2 min from forecast; +10.5 min from constant period"
  - label: "Blindness"
    value: "Sector 111 FFIs processed 23-24 Dec, after the forecast; Sector 110 (2 Dec) public but not used in the fit"
---

## Findings
- 33 primary eclipses timed in TESS Sectors 110 and 111 land 1.2 and 2.6 minutes before the third-star light-travel-time forecast (1 sigma 2.5 min, already inflated by 1.5x) and about 11 minutes after a constant-period ephemeris, which is ruled out.
- The reference eclipse listed in the forecast (cycle 2140) came at BJD 2461384.0756: 4.6 min before the forecast (1.7 sigma), 8.6 min after the constant-period time (7 sigma).
- The timing method gives times 2.75 +/- 0.23 and 2.22 +/- 0.35 min later than the archived times in Sectors 90 and 99; 2.5 min was subtracted. Without it the new sectors sit at +1.3 and -0.1 min from the forecast, so the conclusion does not depend on it.
- Same note also reports TIC 317701811 in Sector 111 (+4.2 +/- 1.6 min, inside our forecast range; not a blind test). Sectors 112-113 will test TIC 101816646 again.
