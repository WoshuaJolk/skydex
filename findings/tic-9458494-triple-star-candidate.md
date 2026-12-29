---
id: tic-9458494-triple-star-candidate
name: "TIC 9458494: a possible hidden third star"
short_description: "A pair of stars whose eclipses run early and late. A third star would explain it, with a test in autumn 2027"
claim: "The eclipses of the 6.045-day binary TIC 9458494 arrive about 5 min late in TESS sector 98 and 8 min early in sector 109, consistent with a third body of at least 0.8 solar masses on the 402-day orbit listed by Gaia DR4."
claim_type: new discovery
status: candidate
kind: multiple-star
uat:
  - Eclipsing binary stars
  - Trinary stars
  - Eclipsing binary minima timing method
moving: false
discoverer: "Melan Shifa (@MelanShifa), with help from Claude"
discovered_date: "2026-12-27"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 73.779993
  dec_deg: -11.282444
identifiers: ["TIC 9458494", "Gaia DR4 3181375940794005632"]
summary_rows:
  - label: Eclipse period
    value: "6.045 d"
  - label: Eclipse timing
    value: "4.9 ± 0.8 min late, then 8.1 ± 1.0 min early"
    dim: "Averages for TESS sectors 98 (Dec 2025) and 109 (Oct 2026)"
  - label: Outer orbit
    value: "402.5 ± 2.1 d"
    dim: "From Gaia DR4, not from this work"
  - label: Third body
    value: "at least 0.8 solar masses"
    dim: "Lower end of the 95% range allowed by the timing"
  - label: Test
    value: "14 to 16 min early, Aug to Oct 2027"
    dim: "On time would refute the model"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-9458494-triple-star-candidate/eclipse_timing.csv", "x": "year", "y": ["minutes_late"], "line": ["model_minutes_late"], "err": "error_min"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Minutes late (+) or early (-)"
    series:
      - label: "Measured from TESS"
        style: points
        points:
          [[2018.882, -1.62, 2.37], [2018.899, 1.51, 1.89], [2018.916, -0.46, 2.13], [2018.932, 0.27, 2.03], [2020.902, -1.46, 1.54], [2020.918, 1.64, 1.5], [2020.935, 0.28, 1.72], [2020.951, -5.74, 1.55],
           [2025.883, 4.24, 1.51], [2025.917, 5.47, 1.57], [2025.933, 3.6, 1.42], [2025.95, 7.83, 1.34], [2025.966, 2.46, 1.48], [2025.999, 5.39, 1.39], [2026.761, -10.12, 1.86], [2026.777, -9.87, 1.91],
           [2026.794, -8.53, 2], [2026.81, -5.88, 2.14], [2026.827, -5.52, 1.88], [2026.843, -2.22, 2.65], [2026.86, -2.49, 2.38], [2026.877, -3.44, 2.71], [2026.893, -1.38, 2.4]]
      - label: "Third-star model"
        style: line
        points:
          [[2018.8, 0.01], [2018.866, -0.12], [2018.899, -0.04], [2018.932, 0.3], [2018.965, 0.97], [2018.998, 2.04], [2019.031, 3.55], [2019.064, 5.36],
           [2019.098, 7.42], [2019.131, 9.4], [2019.164, 11.45], [2019.197, 13.34], [2019.23, 14.75], [2019.263, 15.78], [2019.296, 16.61], [2019.329, 16.95],
           [2019.362, 16.94], [2019.396, 16.58], [2019.429, 16.05], [2019.462, 15.13], [2019.495, 14.13], [2019.528, 12.99], [2019.561, 11.73], [2019.594, 10.42],
           [2019.627, 9.04], [2019.693, 6.09], [2019.726, 4.56], [2019.76, 3.13], [2019.793, 1.82], [2019.826, 0.59], [2019.859, -0.35], [2019.892, -1.2],
           [2019.925, -1.78], [2019.958, -2.13], [2019.991, -2.17], [2020.024, -1.83], [2020.057, -1.28], [2020.091, -0.35], [2020.124, 1.07], [2020.157, 2.77],
           [2020.19, 4.76], [2020.223, 6.91], [2020.256, 8.81], [2020.289, 10.81], [2020.322, 12.43], [2020.355, 13.52], [2020.389, 14.5], [2020.422, 14.87],
           [2020.455, 14.98], [2020.488, 14.75], [2020.521, 14.19], [2020.554, 13.39], [2020.587, 12.48], [2020.62, 11.45], [2020.653, 10.32], [2020.687, 8.93],
           [2020.72, 7.5], [2020.753, 6.03], [2020.786, 4.51], [2020.852, 1.59], [2020.885, 0.19], [2020.918, -1.09], [2020.951, -2.16], [2020.984, -3.04],
           [2021.017, -3.68], [2021.051, -4.06], [2021.084, -4.13], [2021.117, -3.98], [2021.15, -3.43], [2021.183, -2.62], [2021.216, -1.39], [2021.249, 0.21],
           [2021.282, 2.17], [2021.315, 4.26], [2021.349, 6.3], [2021.382, 8.2], [2021.415, 10.01], [2021.448, 11.27], [2021.481, 12.26], [2021.514, 12.83],
           [2021.547, 13.01], [2021.58, 12.85], [2021.613, 12.4], [2021.646, 11.73], [2021.679, 10.9], [2021.713, 9.89], [2021.746, 8.67], [2021.779, 7.33],
           [2021.812, 5.95], [2021.911, 1.38], [2021.944, -0.06], [2021.977, -1.43], [2022.011, -2.71], [2022.044, -3.82], [2022.077, -4.75], [2022.11, -5.49],
           [2022.143, -5.96], [2022.176, -6.09], [2022.209, -6], [2022.242, -5.63], [2022.275, -4.88], [2022.309, -3.76], [2022.342, -2.25], [2022.375, -0.42],
           [2022.408, 1.57], [2022.441, 3.78], [2022.474, 5.72], [2022.507, 7.53], [2022.54, 8.95], [2022.573, 10.03], [2022.606, 10.76], [2022.639, 11],
           [2022.673, 10.93], [2022.706, 10.59], [2022.739, 10.04], [2022.772, 9.23], [2022.805, 8.22], [2022.838, 7.12], [2022.871, 5.76], [2022.904, 4.31],
           [2022.937, 2.82], [2022.97, 1.37], [2023.037, -1.67], [2023.07, -3.1], [2023.103, -4.32], [2023.136, -5.41], [2023.169, -6.46], [2023.202, -7.27],
           [2023.235, -7.8], [2023.268, -8.02], [2023.302, -7.98], [2023.335, -7.69], [2023.368, -7.07], [2023.401, -6.12], [2023.434, -4.68], [2023.467, -2.97],
           [2023.5, -0.98], [2023.533, 1.12], [2023.566, 3.13], [2023.6, 4.99], [2023.633, 6.6], [2023.666, 7.85], [2023.699, 8.59], [2023.732, 8.95],
           [2023.765, 8.97], [2023.798, 8.74], [2023.831, 8.25], [2023.864, 7.57], [2023.897, 6.6], [2023.964, 4.12], [2023.997, 2.75], [2024.129, -3.26],
           [2024.195, -5.89], [2024.228, -7.1], [2024.262, -8.16], [2024.295, -8.98], [2024.328, -9.63], [2024.361, -9.95], [2024.394, -9.99], [2024.427, -9.75],
           [2024.46, -9.25], [2024.493, -8.38], [2024.526, -7.16], [2024.559, -5.44], [2024.592, -3.56], [2024.659, 0.52], [2024.692, 2.53], [2024.725, 4.2],
           [2024.758, 5.54], [2024.791, 6.38], [2024.824, 6.89], [2024.857, 7.01], [2024.89, 6.88], [2024.924, 6.5], [2024.957, 5.8], [2024.99, 4.85],
           [2025.023, 3.78], [2025.056, 2.54], [2025.089, 1.18], [2025.122, -0.26], [2025.155, -1.74], [2025.188, -3.29], [2025.222, -4.7], [2025.255, -6.01],
           [2025.288, -7.41], [2025.321, -8.73], [2025.354, -9.82], [2025.387, -10.72], [2025.42, -11.41], [2025.453, -11.84], [2025.486, -11.96], [2025.519, -11.81],
           [2025.553, -11.36], [2025.586, -10.6], [2025.619, -9.46], [2025.652, -7.98], [2025.685, -6.08], [2025.718, -4.07], [2025.751, -2.01], [2025.784, -0.05],
           [2025.817, 1.74], [2025.85, 3.13], [2025.883, 4.17], [2025.917, 4.8], [2025.95, 5.07], [2025.983, 4.99], [2026.016, 4.68], [2026.049, 4.1],
           [2026.082, 3.25], [2026.115, 2.18], [2026.148, 0.96], [2026.181, -0.38], [2026.215, -1.77], [2026.248, -3.23], [2026.281, -4.73], [2026.314, -6.15],
           [2026.347, -7.46], [2026.413, -10.34], [2026.446, -11.44], [2026.479, -12.45], [2026.512, -13.23], [2026.545, -13.71], [2026.579, -13.86], [2026.612, -13.8],
           [2026.645, -13.44], [2026.678, -12.84], [2026.711, -11.83], [2026.744, -10.37], [2026.777, -8.55], [2026.81, -6.57], [2026.843, -4.52], [2026.877, -2.56],
           [2026.91, -0.71], [2026.943, 0.8], [2026.976, 1.94], [2027.009, 2.65], [2027.042, 3.1], [2027.075, 3.21], [2027.108, 2.95], [2027.141, 2.4],
           [2027.175, 1.63], [2027.208, 0.68], [2027.241, -0.5], [2027.274, -1.84], [2027.307, -3.23], [2027.34, -4.63], [2027.373, -6.11], [2027.406, -7.52],
           [2027.439, -8.89], [2027.472, -10.34], [2027.505, -11.92], [2027.572, -14.06], [2027.605, -14.96], [2027.638, -15.5], [2027.671, -15.79], [2027.704, -15.78],
           [2027.737, -15.49], [2027.77, -14.99], [2027.803, -14.09], [2027.836, -12.75], [2027.87, -11.05], [2027.903, -9.05], [2027.936, -6.98], [2027.969, -5.07],
           [2028.002, -3.21], [2028.035, -1.61], [2028.068, -0.34], [2028.101, 0.56], [2028.134, 1.1], [2028.168, 1.32], [2028.201, 1.26], [2028.234, 0.71],
           [2028.267, 0.01], [2028.3, -0.88], [2028.333, -1.96], [2028.366, -3.21], [2028.399, -4.54], [2028.432, -5.99], [2028.465, -7.48], [2028.498, -8.86],
           [2028.532, -10.29], [2028.565, -11.82], [2028.598, -13.39], [2028.631, -14.52], [2028.664, -15.78], [2028.697, -16.74], [2028.73, -17.34], [2028.763, -17.67],
           [2028.796, -17.73], [2028.83, -17.53], [2028.863, -17.09]]
reproduce:
  command: "python3 findings/code/tic-9458494-triple-star-candidate/time_eclipses.py --plot"
  files:
    - path: findings/code/tic-9458494-triple-star-candidate/eclipse_timing.csv
      label: The numbers in the chart
    - path: findings/code/tic-9458494-triple-star-candidate/time_eclipses.py
      label: "Stand-alone script: times the eclipses from public TESS images"
    - path: findings/code/tic-9458494-triple-star-candidate/predictions_2027_2028.csv
      label: "Predicted eclipse times, 2027 to 2028"
  repo: "https://doi.org/10.5281/zenodo.25739642"
  data_inputs: "TESS full-frame images, sectors 5, 32, 98, 109 and 110 (TESScut, MAST); Gaia DR4 nss_two_body_orbit"
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "Melan Shifa, with Claude"
  found_by: "Kostov et al. (2025) list the star as an unvetted eclipsing binary candidate. Gaia DR4 lists the 402-day orbit. This work times the eclipses and links the two."
data:
  survey: "TESS; Gaia"
  release: "TESS sectors 5, 32, 98, 109, 110; Gaia DR4"
  usage_rules: "Public data; credit NASA TESS, MAST and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-28"
  sources: ["Skydex", "AAVSO VSX", "ExoFOP", "arXiv", "OpenAlex", "Zenodo", "Gaia DR4", "Kostov et al. 2025"]
  result: "Known eclipsing binary candidate and known Gaia orbit. No earlier triple claim or eclipse timing study found. VSX lists only a neighbour 43 arcsec away, CSS_J045509.9-111641. SIMBAD could not be reached and was not checked."
reported_to: "Preprint on Zenodo, 28 December 2026, doi:10.5281/zenodo.25739642"
---

## Plain-language summary

Two stars pass in front of each other every six days, like a clock. This clock runs early and late, and a hidden third star pulling the pair around could be the reason.

## Introduction

Gaia DR4 lists long orbits around many known close pairs, but an orbit in a catalogue does not say what the companion is. Eclipse timing tests it separately. The method is not new; the result for this star is.

## Methods

We timed 23 eclipses in five TESS sectors from 2018 to 2026 and compared them with a constant period. A contact binary 43 arcsec away varies every 0.353 days and leaks into the measurement, so it was modelled and removed, and also cancelled pixel by pixel. Five comparison binaries were timed the same way. Claude, an AI system, did most of the analysis and wrote the code. Melan Shifa directed the work and re-ran the main timing check on his own computer with the attached script.

## Results

A constant period does not fit. The eclipses are 4.9 ± 0.8 min late in sector 98 and 8.1 ± 1.0 min early in sector 109. The shift remains when the neighbour is cancelled, and the comparison binaries stay on time. The pattern is consistent with Gaia's 402-day orbit. A joint model gives a third body of at least 0.8 solar masses.

## Discussion

This is a candidate. There are only five visits, no spectrum exists, and no astronomer has reviewed the work. The attached script uses a simpler method and gives 5.1 min late and 6.2 min early for the same two sectors. The model predicts eclipses 14 to 16 min early from August to October 2027. Eclipses on time would refute it. The eclipse is 1.5% deep and lasts 3.5 hours, so timing it to about 3 min needs an experienced observer. A spectrum could show the third star directly. Full paper: https://doi.org/10.5281/zenodo.25739642
