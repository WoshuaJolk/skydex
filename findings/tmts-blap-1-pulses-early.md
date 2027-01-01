---
id: tmts-blap-1-pulses-early
name: "TMTS-BLAP-1: its pulses now come early, not late"
short_description: "By September 2025 the star pulsed 11 minutes early, where the clock printed in 2022 foretold 15 minutes late."
claim: "Public ZTF images show the 18.93 minute pulses of TMTS-BLAP-1 at 10.7 ± 0.3 minutes early around 31 August 2025, where the clock of Lin et al. (2022) foretells 15.0 ± 1.0 late. Two TESS sectors agree. The steady period growth and the 1,576 day companion orbit do not hold together as printed."
claim_type: refinement
status: candidate
kind: pulsating star with a changed period trend
uat:
  - Pulsating variable stars
  - Stellar pulsations
  - Period determination
  - Timing variation methods
moving: false
discoverer: "Harvey Yorke (@yorkeccak), with help from Valyu and AI agents"
discovered_date: "2026-12-26"
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/tmts-blap-1-pulses-early/figure.webp"
  figure_caption: "Left: pulse delays against the 2022 clock carried on. Right: the drift inside each season, seen and forecast."
coords:
  ra_deg: 57.93179
  dec_deg: 58.75117
identifiers: ["TMTS-BLAP-1", "TMTS J035143.63+584504.2", "ZGP-BLAP-01"]
summary_rows:
  - label: Seen, around 31 August 2025
    value: "10.7 ± 0.3 minutes early"
    dim: "ZTF, 10 images over 24 days"
  - label: Forecast for that date
    value: "15.0 ± 1.0 minutes late"
    dim: "Lin et al. (2022), fitted again to its own times"
  - label: TESS, December 2024
    value: "7.0 ± 0.1 minutes early"
    dim: "Forecast: 7.8 ± 1.0 late"
  - label: One pulse miscounted?
    value: "ruled out"
    dim: "Even then the miss is 7 errors, and each season drifts the wrong way"
reproduce:
  command: "python3 findings/code/tmts-blap-1-pulses-early/check_blap1.py"
  files:
    - path: findings/code/tmts-blap-1-pulses-early/check_blap1.py
      label: "Prints every number on this page, offline, in under a minute (needs numpy)"
    - path: findings/code/tmts-blap-1-pulses-early/ztf_light.csv
      label: "1,148 public ZTF images, 2018 to 2025"
    - path: findings/code/tmts-blap-1-pulses-early/pulse_delays.csv
      label: "138 delays printed by Lin et al., and two from TESS"
    - path: findings/code/tmts-blap-1-pulses-early/delay_chart.csv
      label: "Every point and the forecast in the chart"
  data_inputs: "ZTF light curves from IRSA. TESS sectors 59 and 86 (MAST). Printed pulse times from Lin et al. (arXiv:2209.06617)."
credit:
  observed_by: "ZTF. NASA TESS. The printed times: Lin et al."
  measured_by: "Harvey Yorke, with AI agents"
  found_by: "The star, its period growth and the proposed orbit: Lin et al. (2022). Also listed by McWhirter and Lam (2022). The later pulses: Harvey Yorke, with AI agents."
data:
  survey: "ZTF, TESS"
  release: "ZTF public light curves to September 2025"
  usage_rules: "Public data. Cite ZTF, TESS and Lin et al. when reusing."
known_check:
  date: "2027-01-01"
  sources: ["Skydex", "GitHub", "arXiv and the web through a search service", "26 papers that cite Lin et al. (OpenAlex)", "DataCite"]
  result: "No later timing of this star found. Borowicz et al. (arXiv:2510.20823) still quote the 1,576 day orbit. NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/tmts-blap-1-pulses-early/delay_chart.csv", "x": "year", "y": ["printed_2022_min", "ztf_later_min", "tess_min"], "line": ["forecast_min"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Minutes late (+) or early (-)"
    series:
      - label: "Printed by Lin et al."
        style: points
        points:
          [[2015.826, 0], [2015.881, -0.14], [2015.997, -1.31], [2016.072, -1.26], [2016.109, -2.72], [2016.179, -2.73], [2016.575, -4.06], [2016.757, -3.73],
           [2016.79, -2.43], [2016.834, -3.4], [2016.872, -3.78], [2016.987, -4.06], [2017.041, -3.67], [2017.085, -3.56], [2017.123, -3.85], [2017.227, -3.91],
           [2017.699, -3.76], [2017.759, -3.55], [2017.811, -3.03], [2017.866, -3.44], [2017.935, -2.16], [2017.978, -2.84], [2018.03, -2.35], [2018.082, -2.85],
           [2018.128, -2.62], [2018.636, -4.09], [2018.687, -3.91], [2018.69, -4.39], [2018.69, -5.58], [2018.737, -5.1], [2018.743, -4.68], [2018.743, -4.93],
           [2018.797, -4.87], [2018.852, -5.45], [2018.853, -5.16], [2018.854, -5.45], [2018.86, -5.83], [2018.908, -4.95], [2018.909, -5.81], [2018.958, -6.05],
           [2018.964, -5.47], [2018.965, -5.13], [2019.015, -5.64], [2019.018, -5.7], [2019.07, -5.74], [2019.133, -5.86], [2019.182, -5.81], [2019.237, -5.98],
           [2019.566, -5.61], [2019.626, -7.11], [2019.659, -6.37], [2019.679, -6.24], [2019.733, -5.8], [2019.785, -6.19], [2019.786, -6.43], [2019.786, -6.45],
           [2019.834, -6.71], [2019.838, -6.89], [2019.843, -6.85], [2019.856, -7.15], [2019.886, -6.82], [2019.891, -6.54], [2019.892, -6.67], [2019.911, -7.13],
           [2019.946, -7.16], [2019.949, -6.65], [2019.952, -7.15], [2020.054, -7.79], [2020.062, -7.79], [2020.064, -7.61], [2020.064, -8.14], [2020.105, -8.06],
           [2020.111, -8.15], [2020.111, -8.2], [2020.168, -8.49], [2020.513, -8.42], [2020.547, -8.68], [2020.602, -8.6], [2020.618, -8.78], [2020.651, -8.84],
           [2020.659, -8.82], [2020.66, -8.31], [2020.662, -8.8], [2020.713, -8.21], [2020.714, -8.14], [2020.716, -9.26], [2020.72, -8.5], [2020.768, -8.55],
           [2020.769, -8.67], [2020.769, -8.46], [2020.809, -8.61], [2020.822, -8.49], [2020.822, -7.87], [2020.823, -7.61], [2020.88, -6.16], [2020.884, -7.52],
           [2020.932, -7.16], [2020.933, -7.6], [2020.933, -7.76], [2020.943, -8.32], [2020.965, -8.04], [2020.982, -7.54], [2020.984, -7.64], [2020.986, -7.18],
           [2020.995, -7.49], [2021.03, -7.01], [2021.033, -6.93], [2021.033, -7.4], [2021.08, -6.79], [2021.107, -6.87], [2021.15, -6.53], [2021.15, -6.44],
           [2021.151, -6.65], [2021.197, -5.28], [2021.518, -4.11], [2021.641, -2.99], [2021.696, -3.19], [2021.7, -2.91], [2021.7, -2.87], [2021.702, -2.66],
           [2021.705, -3.02], [2021.708, -3.16], [2021.759, -2.41], [2021.793, -2.31], [2021.795, -1.99], [2021.808, -2.15], [2021.863, -2.13], [2021.863, -1.71],
           [2021.866, -2.28], [2021.918, -2.03], [2021.97, -2], [2022.038, -0.98], [2022.086, -1.17], [2022.098, -0.9], [2022.136, -1.25], [2022.158, -1.12],
           [2022.194, -1.34], [2022.281, -0.65]]
      - label: "ZTF, later"
        style: points
        points:
          [[2022.521, -0.04], [2022.632, -0.06], [2022.704, 0.27], [2022.782, 0.07], [2022.866, 0.16], [2022.942, 0.86], [2023.101, 0.74], [2023.523, -0.85],
           [2023.617, -1.17], [2023.681, -1.41], [2023.765, -1.53], [2023.839, -2.07], [2024.021, -3.05], [2024.107, -3.64], [2024.498, -5.09], [2024.668, -6.04],
           [2024.758, -6.21], [2024.831, -6.66], [2024.916, -6.96], [2025.003, -7.61], [2025.156, -7.59], [2025.491, -9.86], [2025.662, -10.67]]
      - label: "TESS"
        style: points
        points:
          [[2022.944, 0.21], [2024.929, -7.02]]
      - label: "Forecast from the 2022 model"
        style: line
        points:
          [[2015.826, -0.05], [2015.997, -1.26], [2016.109, -2.02], [2016.179, -2.47], [2016.575, -4.03], [2016.757, -3.87], [2016.872, -3.63], [2016.987, -3.42],
           [2017.085, -3.28], [2017.227, -3.15], [2017.699, -3.21], [2017.759, -3.25], [2017.935, -3.42], [2018.128, -3.66], [2018.636, -4.49], [2018.86, -4.92],
           [2019.237, -5.72], [2019.626, -6.59], [2019.946, -7.34], [2020.168, -7.84], [2020.513, -8.45], [2020.547, -8.49], [2020.618, -8.53], [2020.662, -8.53],
           [2020.716, -8.49], [2020.769, -8.4], [2020.822, -8.26], [2020.88, -8.03], [2020.933, -7.76], [2020.995, -7.38], [2021.08, -6.8], [2021.15, -6.29],
           [2021.197, -5.97], [2021.518, -3.94], [2021.641, -3.27], [2021.808, -2.44], [2021.97, -1.71], [2022.158, -0.92], [2022.281, -0.44], [2022.521, 0.44],
           [2022.782, 1.33], [2022.944, 1.85], [2023.101, 2.33], [2023.523, 3.57], [2024.498, 6.24], [2024.668, 6.75], [2024.758, 7.06], [2024.831, 7.33],
           [2024.929, 7.77], [2025.003, 8.17], [2025.156, 9.31], [2025.491, 13.04], [2025.662, 15.03]]
---

## Plain-language summary

TMTS-BLAP-1 is a small hot star that swells and shrinks every 18.93 minutes. In 2022 its discoverers worked out how that rhythm was changing. Newer public images show that it has since gone the other way: by September 2025 the pulses came about 11 minutes early, not 15 minutes late.

## Introduction

Lin and others found the star, timed it over more than six years and printed every time, which made this check possible. They fitted a pulse growing steadily longer, by 2.23 parts in a million a year, plus the light delay of a 1,576 day orbit round an unseen companion. They also warned that the growth rate "may not be a constant". A 2025 paper on many such stars (Borowicz and others, arXiv:2510.20823) still quotes the orbit.

## Methods

We fitted their model again to their own 138 times, and got the same answer: growth of 2.21 ± 0.11 and an orbit of 1573 ± 22 days. Then we timed 394 later ZTF images, using the pulse shape from the older ones, and added two TESS sectors.

## Results

| Date | Seen, minutes | Forecast, minutes |
|---|---|---|
| December 2022 (TESS) | +0.2 ± 0.1 | +1.8 ± 0.5 |
| December 2024 (TESS) | −7.0 ± 0.1 | +7.8 ± 1.0 |
| Around 31 August 2025 (ZTF) | −10.7 ± 0.3 | +15.0 ± 1.0 |

Plus means late.

**Could we have lost count of a pulse?** No. One pulse more or fewer across any gap between seasons needs a drift of at least 11 minutes in 100 days, and the count used never needs more than 1.9. Adding a pulse to the last point gives +8.3, still 7 errors off. Within single seasons, where that count does not matter, the pulses drift early by 1.2 ± 0.1 minutes per 100 days in 2023 and 1.1 ± 0.2 in 2024. The forecast was late by 0.7 and 1.1.

![Pulse delays against the forecast, and the drift inside each season](findings/assets/tmts-blap-1-pulses-early/figure.webp)

## Discussion

The discovery and the printed times stand, and the fit describes those years well. What fails is carrying it on.

A companion is not excluded. With everything free, a different and much longer orbit fits, but only if the pulse is shrinking, and its length is poorly known. With growth held at 2.23, no orbit we tried fits: the printed times then scatter by 1.7 minutes instead of 0.5. The same growth could still be true as a long average, if the rhythm also wanders.

We do not know the cause. The later times rest on one survey and two TESS points, and mid 2025 has only 31 images. New timing in 2027 would show whether the pulses keep coming earlier.
