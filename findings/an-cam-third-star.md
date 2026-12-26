---
id: an-cam-third-star
name: "AN Cam: an unseen third star is moving the clock"
short_description: "This pair of stars will not keep time. A hidden third star would explain it, with a test on 17 January 2027"
claim: "TESS eclipse times of the 21-day eccentric eclipsing binary AN Cam (HD 24906) miss even the best steady ephemeris by up to about 12 min, many times their errors. A candidate third star of 0.56-0.72 Msun on a 14-22 yr orbit fits them, matches a 5 km/s change in the pair's systemic velocity since about 1980, and predicted an unused late-2024 primary eclipse to about 20 s."
claim_type: new discovery
status: candidate
kind: candidate triple star from eclipse timing
uat:
  - Eclipsing binary stars
  - Trinary stars
  - Eclipsing binary minima timing method
moving: false
discoverer: "Harvey Yorke (@yorkeccak), with help from Valyu and AI agents"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 180
  survey: auto
  figure: "findings/assets/an-cam-third-star/figure.webp"
  figure_caption: "Eclipse times against a steady clock, five best three-star orbits, and the 17 January 2027 test."
coords:
  ra_deg: 61.49032
  dec_deg: 76.88665
identifiers: ["AN Cam", "HD 24906", "TIC 103098373", "Gaia DR4 551506893532348544"]
summary_rows:
  - label: Off any steady clock
    value: "by up to about 12 min"
    dim: "Each eclipse type against its own best steady clock, TESS 2019 to 2024; timing errors under a minute"
  - label: Third star
    value: "0.56 to 0.72 Msun, 14 to 22 yr"
    dim: "Twelve tilted orbits fit; an ordinary dwarf or a white dwarf would do"
  - label: Blind prediction
    value: "1,084 s late predicted, 1,066 s seen"
    dim: "Late 2024 main eclipse; a steady clock said 213 s"
  - label: Test, 17 Jan 2027
    value: "17:11 UTC, or 17:28 without a third star"
    dim: "Middle of the second eclipse; V = 9.7, a small telescope will do"
viewer_data:
  export_pill: "AN Cam: an unseen third star is moving the clock"
  plot:
    mode: timeseries
    title: "How late each eclipse arrives"
    x_label: "Year"
    y_label: "Minutes late against a steady clock"
    x_min: 2019.6
    x_max: 2027.6
    y_min: -26
    y_max: 56
    legend_pos: top-left
    highlight_x: 2027.046
    series:
      - label: "Second eclipse, best orbit"
        color: "#7db4f0"
        style: line
        points: [[2019.918, 1.788], [2020.09, 1.238], [2020.263, 0.393], [2020.435, -0.832], [2020.607, -2.513], [2020.78, -4.679], [2020.952, -7.262], [2021.125, -10.043], [2021.297, -12.606], [2021.47, -14.376], [2021.642, -14.746], [2021.815, -13.305], [2021.987, -10.028], [2022.16, -5.305], [2022.332, 0.209], [2022.505, 5.835], [2022.677, 11.054], [2022.85, 15.568], [2023.022, 19.276], [2023.195, 22.208], [2023.367, 24.459], [2023.539, 26.15], [2023.712, 27.397], [2023.884, 28.302], [2024.057, 28.948], [2024.229, 29.399], [2024.402, 29.706], [2024.574, 29.906], [2024.747, 30.025], [2024.919, 30.086], [2025.092, 30.101], [2025.264, 30.082], [2025.437, 30.036], [2025.609, 29.969], [2025.782, 29.884], [2025.954, 29.783], [2026.127, 29.669], [2026.299, 29.543], [2026.471, 29.404], [2026.644, 29.255], [2026.816, 29.094], [2026.989, 28.922], [2027.161, 28.739], [2027.334, 28.546], [2027.506, 28.342]]
      - label: "Main eclipse, best orbit"
        color: "#f6b08a"
        style: line
        points: [[2019.873, -1.099], [2020.045, -0.742], [2020.218, -0.179], [2020.39, 0.559], [2020.563, 1.406], [2020.735, 2.243], [2020.908, 2.89], [2021.08, 3.124], [2021.253, 2.721], [2021.425, 1.545], [2021.597, -0.349], [2021.77, -2.664], [2021.942, -4.915], [2022.115, -6.599], [2022.287, -7.366], [2022.46, -7.114], [2022.632, -5.957], [2022.805, -4.128], [2022.977, -1.886], [2023.15, 0.544], [2023.322, 2.995], [2023.495, 5.356], [2023.667, 7.561], [2023.84, 9.579], [2024.012, 11.397], [2024.185, 13.018], [2024.357, 14.451], [2024.53, 15.707], [2024.702, 16.802], [2024.874, 17.749], [2025.047, 18.561], [2025.219, 19.25], [2025.392, 19.827], [2025.564, 20.302], [2025.737, 20.683], [2025.909, 20.978], [2026.082, 21.193], [2026.254, 21.335], [2026.427, 21.407], [2026.599, 21.415], [2026.772, 21.362], [2026.944, 21.252], [2027.117, 21.088], [2027.289, 20.873], [2027.462, 20.609]]
      - label: "Second eclipse, TESS"
        color: "#257de0"
        style: points
        points: [[2019.918, 1.832, 0.25], [2019.975, 1.812, 0.5], [2020.378, -0.382, 0.25], [2020.435, -0.846, 0.25], [2020.492, -1.396, 0.25], [2022.39, 2.04, 0.25], [2022.505, 5.794, 0.25], [2022.907, 17.05, 0.5], [2022.965, 18.179, 0.25], [2023.942, 28.481, 0.5], [2023.999, 28.67, 0.25], [2024.402, 29.859, 0.25], [2024.459, 29.837, 0.5], [2024.919, 30.386, 0.417]]
      - label: "Main eclipse, TESS"
        color: "#f47230"
        style: points
        points: [[2019.93, -0.995, 0.25], [2020.39, 0.567, 0.25], [2020.448, 0.762, 0.25], [2020.505, 1.152, 0.25], [2022.402, -7.357, 0.25], [2022.46, -7.142, 0.25], [2022.92, -2.601, 0.25], [2023.955, 10.863, 0.25], [2024.415, 15.165, 0.5], [2024.932, 17.77, 0.667]]
      - label: "17 Jan 2027 if there is a third star"
        color: "#1baf7a"
        style: points
        points: [[2027.046, 28.968, 2.267]]
      - label: "17 Jan 2027 if there is not"
        color: "#8a8f98"
        style: points
        points: [[2027.046, 45.684]]
reproduce:
  command: "python3 findings/code/an-cam-third-star/verify.py"
  files:
    - path: findings/code/an-cam-third-star/verify.py
      label: "Best steady clock for each eclipse type, and how far it misses"
    - path: findings/code/an-cam-third-star/eclipse_times.csv
      label: "24 TESS eclipse times"
    - path: findings/code/an-cam-third-star/orbit_curves.csv
      label: "Five best three-star orbits, as eclipse timing curves"
    - path: findings/code/an-cam-third-star/forecast_2027.csv
      label: "Forecast for January and February 2027"
  data_inputs: "TESS light curves and full-frame images, sectors 19 to 86 (MAST); Gaia DR4 epoch radial velocities; Imbert 1987 radial velocities"
credit:
  observed_by: "NASA TESS; ESA Gaia; M. Imbert (1987, velocities)"
  measured_by: "Harvey Yorke, with AI agents; literature search with Valyu"
  found_by: "Old eclipse times do not fit: J. Southworth 2021. Third star: Harvey Yorke"
data:
  survey: "TESS; Gaia"
  release: "TESS sectors 19, 25, 26, 52, 53, 59, 73, 79, 86; Gaia DR4"
  usage_rules: "Public data; credit NASA TESS, MAST and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-26"
  sources: ["arXiv", "Valyu", "Zenodo", "OpenAlex", "GitHub", "Gaia DR4", "Skydex"]
  result: "Known eclipsing binary. Southworth 2021 (arXiv:2103.03644) found that older eclipse times do not fit a constant period; Yucel & Bakis 2022 (arXiv:2208.06196) studied one TESS sector. No earlier third-star claim found. Not every paper citing Southworth was checked, and SIMBAD was offline."
reported_to: "not yet"
---

## Plain-language summary

Two Sun-like stars eclipse each other every 21 days, but not on time: the eclipses come up to twelve minutes early or late. A third star that nobody has seen, tugging on the pair, would explain it, and an eclipse on 17 January 2027 will show whether it is there.

## Introduction

Southworth (2021) measured this pair precisely and noticed that older eclipse times would not fit a steady clock. TESS has now watched for five years, long enough to see the clock itself change.

## Methods

We timed 22 eclipses in eight TESS sectors, fitted three-body orbits, and wrote down a forecast before opening sector 86. A second analysis with separate code re-timed the eclipses and tested clock faults, starspots, a wrong period and a steadily turning orbit.

## Results

No steady clock fits either type of eclipse, and the gap between them changes. The best three-star orbits said the late 2024 main eclipse would come 1,084 s late, against 213 s for a steady clock; it came 1,066 s late. The late 2024 second eclipse fits both ideas about equally well, so it does not decide. The pair's own velocity went from -38.0 km/s around 1980 to -43.1 km/s in Gaia DR4, as an outer orbit would do.

![AN Cam: how late each eclipse arrives, and the test on 17 January 2027](findings/assets/an-cam-third-star/figure.webp)

## Discussion

The third star's mass and orbit come from a single set of fits, and four-star arrangements were not tested. A 32-second time correction was applied to sector 86 after a first look; the uncorrected time also beat the steady clock. **The decisive test is the second eclipse on 17 January 2027:** its middle should fall at 17:11 UTC (17:10 to 17:14) with a third star, or 17:28 without. The 7 February eclipse gives a second chance, 17:10 against 17:27. The star is up from northern Europe, where the end of the eclipse falls after dark.

## Corrections
