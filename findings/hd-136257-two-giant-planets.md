---
id: hd-136257-two-giant-planets
name: "HD 136257 b and c"
short_description: "Two candidate giant planets around one Sun-like star: one of 415 days, one of roughly 18 years"
claim: "Exopost previously flagged the long-period candidate. An exploratory two-planet fit to 88 CORALIE nights (2004 to 2024), Gaia DR4 and Hipparcos positions of HD 136257 finds a candidate of at least 1.15 ± 0.08 Jupiters at 415.3 ± 0.7 days and a longer variation that fits a companion of about 4 to 8 Jupiters with a period of 15 to 23 years. The positions do not resolve the inner one. The star failed our one-planet rule, and two planets were tried afterwards."
claim_type: candidate
kind: exoplanet
uat:
  - Exoplanets
  - Exoplanet systems
  - Radial velocity
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 230.000842
  dec_deg: -8.662682
identifiers:
  - "HD 136257"
  - "HIP 75038"
  - "Gaia DR4 6321098468414040064"
summary_rows:
  - label: inner planet, period
    value: "415.3 days"
    dim: "±0.7"
  - label: inner planet, minimum mass
    value: "1.15 MJup"
    dim: "±0.08"
  - label: inner planet, distance
    value: "1.1 AU"
  - label: outer planet, period
    value: "about 18 years"
    dim: "15.4 to 22.7"
  - label: outer planet, mass
    value: "about 4.8 MJup"
    dim: "3.85 to 7.91"
  - label: distance from Earth
    value: "165 light-years"
reproduce:
  command: "cd hd823-hd24045-hd136257 && python3 recheck.py"
  files:
    - path: findings/code/hd-136257-two-giant-planets/hd136257.csv
      label: The numbers in the chart
    - path: findings/code/hd-136257-two-giant-planets/HD136257_CORALIE_nights.csv
      label: 88 CORALIE nights
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/0e74486c6fa978a0ccbb364d71adfdc67c787cca"
  data_inputs: "CORALIE reduced spectra (ESO archive, public since 6 November 2026); Gaia DR4 epoch astrometry; Hipparcos; Hipparcos-Gaia catalogue (Brandt 2021); Exopost DR4GT5 (arXiv:2611.12841)"
credit:
  observed_by: "Geneva Observatory (CORALIE, Euler telescope, La Silla); ESA Gaia and Hipparcos"
  measured_by: "Mrigank with AI models, from velocities in the public files"
  found_by: "Exopost (W. Thompson et al., arXiv:2611.12841, fits of December 2026) previously flagged the long-period candidate from a catalogue fit including astrometry and Gaia velocity variability. Velocity analysis and the inner candidate: Mrigank, with AI assistance (Claude and GPT models). Letters are working labels. The date is the date of our analysis"
data:
  survey: "ESO archive, Gaia DR4, Hipparcos"
  release: "CORALIE data release of 6 November 2026; Gaia DR4"
  usage_rules: "Public data. ESO: cite the CORALIE data release, and for HARPS and NIRPS the programme IDs. Gaia and Hipparcos: credit ESA."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and exoplanet.eu"
    - "arXiv and the web"
    - "GitHub, Skydex, Sciscape"
    - "Exopost"
    - "ADS and the full text of Zenodo records were not searched; VizieR did not answer"
  result: "Exopost's automatic fit to the positions predicts a companion of 4.9 Jupiters at 7.0 AU and does not show the 415-day signal. We found no published velocity orbit and no named planet."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-136257-two-giant-planets/hd136257.csv", "x": "phase", "y": ["coralie"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of an orbit (closest approach at 0.5)"
    y_label: "Star velocity (m/s)"
    series:
      - label: "CORALIE, 88 nights, outer planet removed"
        style: points
        points:
          [[0.0397, 11.13, 8.05], [0.1041, 15.9, 7.53], [0.1211, 15.66, 8.31], [0.1425, 8.74, 9.16], [0.1593, 5.18, 12.1], [0.1679, -15.77, 11.12], [0.2901, -17.06, 8.03], [0.307, -30.21, 8.24],
           [0.3198, -33.69, 10.69], [0.3477, -36.41, 8.29], [0.3552, -38.58, 7.6], [0.3644, -35.86, 8.57], [0.3767, -38.29, 8.48], [0.4106, -46.28, 7.94], [0.417, -27.32, 21.45], [0.4222, -26.81, 7.94],
           [0.4298, -43.68, 6.07], [0.4313, -20.43, 21.23], [0.4415, -36.89, 8.42], [0.4635, -31.28, 8.15], [0.4706, -22.6, 5.86], [0.4916, -7.47, 21.25], [0.4965, -8.14, 21.3], [0.4971, -11.14, 6.09],
           [0.5109, -18.94, 21.3], [0.5143, -8.92, 7.64], [0.5312, -6.94, 7.95], [0.5598, 3.67, 8.21], [0.5648, 15.99, 7.88], [0.574, 12.82, 8.36], [0.6108, 31.05, 8.23], [0.6295, 23.8, 6.45],
           [0.6299, 19.6, 7.57], [0.637, 25.59, 7.36], [0.6396, 16.97, 7.35], [0.6537, 17.45, 7.42], [0.6564, 31.14, 7.55], [0.6632, 25.22, 7.7], [0.6639, 38.31, 8.72], [0.6756, 20.12, 7.48],
           [0.6828, 22.82, 7.47], [0.691, 38.95, 9.56], [0.6929, 27.36, 8.85], [0.6973, 31.7, 7.9], [0.7186, 33.88, 8.14], [0.7193, 33.67, 7.8], [0.7207, 37, 21.38], [0.7247, 27.76, 9.4],
           [0.7261, 23.74, 9.02], [0.7265, 31.54, 8.32], [0.7304, 28.92, 5.9], [0.7318, 12.38, 9.25], [0.7342, 24.58, 9.26], [0.7358, 28.59, 7.49], [0.7367, 34.68, 9.79], [0.7458, 23.88, 8.32],
           [0.7499, 27.42, 7.72], [0.7576, 25.63, 8.36], [0.7637, 30.26, 21.52], [0.766, 38.03, 21.5], [0.77, 25.55, 8.46], [0.7722, 22.8, 7.93], [0.7741, 28.23, 7.74], [0.7768, 13.47, 7.45],
           [0.7935, 22.42, 11.86], [0.7953, 12.73, 6.26], [0.7989, 45.8, 10.68], [0.8037, 17.24, 8.96], [0.8057, 16.68, 7.43], [0.8347, 23.83, 8.3], [0.8356, 8.01, 21.32], [0.8418, 19.24, 7.56],
           [0.847, 25.52, 8.68], [0.859, 18.07, 8.22], [0.868, -0.73, 8.12], [0.8755, -0.8, 8.27], [0.8783, 14.13, 7.54], [0.9022, 5.44, 8.01], [0.9057, -13.7, 21.45], [0.9062, -20.74, 21.68],
           [0.912, 1.97, 7.54], [0.9255, 6.7, 7.4], [0.936, 5.67, 8.7], [0.9403, 5.86, 11.4], [0.9434, 15.33, 9.64], [0.9448, 11.77, 7.64], [0.9489, 7.67, 21.97], [0.955, 4.47, 7.81]]
      - label: "Best orbit of the inner planet, 415 days"
        style: line
        points:
          [[0, 7.29], [0.0252, 5.21], [0.0504, 3.06], [0.084, 0.07], [0.1261, -3.88], [0.1597, -7.25], [0.1933, -10.83], [0.2101, -12.71],
           [0.2437, -16.65], [0.2773, -20.85], [0.2941, -23.03], [0.3445, -29.72], [0.3613, -31.85], [0.3697, -32.85], [0.3782, -33.78], [0.3866, -34.63],
           [0.395, -35.37], [0.4034, -35.95], [0.4118, -36.35], [0.4202, -36.52], [0.4286, -36.41], [0.437, -35.96], [0.4454, -35.11], [0.4538, -33.82],
           [0.4622, -32.02], [0.4706, -29.71], [0.479, -26.86], [0.4874, -23.53], [0.4958, -19.79], [0.5042, -15.72], [0.521, -7.18], [0.5294, -2.97],
           [0.5378, 1.04], [0.5462, 4.79], [0.5546, 8.2], [0.563, 11.25], [0.5714, 13.93], [0.5798, 16.27], [0.5882, 18.27], [0.5966, 19.97],
           [0.605, 21.39], [0.6134, 22.57], [0.6218, 23.52], [0.6303, 24.29], [0.6387, 24.89], [0.6471, 25.34], [0.6555, 25.66], [0.6639, 25.88],
           [0.6723, 25.99], [0.6807, 26.03], [0.6975, 25.88], [0.7143, 25.5], [0.7311, 24.95], [0.7563, 23.88], [0.7815, 22.59], [0.8067, 21.14],
           [0.8319, 19.58], [0.8655, 17.35], [0.8992, 15], [0.9244, 13.16], [0.9664, 9.96], [1, 7.29]]
---

## Plain-language summary
HD 136257 is a star estimated to be slightly more massive than the Sun, 165 light-years away. Its speed shows two swings at once. A slow one of very roughly 18 years comes with a shift of the star on the sky, so a heavy planet far out is likely. A quick one repeats every 415 days and suggests a second giant planet, a little farther out than Earth is from the Sun.

## Introduction
Systems with one giant planet near one AU and a heavier one farther out help to test how planets move after they form.

## Methods
In December 2026 Exopost fitted 84,802 stars automatically, using Gaia DR4 and Hipparcos positions and Gaia velocity variability. We asked whether old CORALIE velocities follow the orbits it predicts. The rule was written first and kept on our computer, so its date cannot be checked from outside. We revised its second part before opening any test star, because known systems failed it. All five calibration systems then passed, but they shaped the rule, so they do not validate it independently. We screened 26 stars, then 34 usable stars from a second list of 38. The first part of the rule compared peaks of circular orbits with 200 copies shuffled within each instrument era (the written plan said eccentric orbits). The second part used an unnormalized score and compared period, phase and size with 20,000 simulated unrelated orbits. HD 24045 alone passed. HD 823 narrowly missed the second part. No star of the second list passed. We excluded two 2024 windows with apparent common velocity shifts of roughly 100 to 200 m/s (MJD 60490.4-60492.9 and 60605.0-60605.9).

HD 136257 failed this rule, which allows only one planet. We then saw two clear signals and fitted two planets. That makes this result exploratory. One further night was clipped at 5 sigma, and four nights received barycentric corrections.

## Results
In a simple fit to the 88 nights, penalized chi-squared falls from 431 with one planet to 93 with two.

| Starting period | Chi-squared with two planets |
|---|---|
| **415 days** | **93** |
| 837 days | 218 |
| 207 days | 229 |
| 334 days | 255 |

The local fits end at 415.4, 832.7, 207.3 and 327.4 days. The last three are alternative periods, including near-double and near-half periods. After subtracting a fitted long orbit, the two halves of the data peak near 417 and 413 days. We see no compelling 415-day peak in line width, bisector or contrast. A later search of the residuals missed its own gain threshold (13.9, needed 20). The chart shows the signal with the outer planet removed.

The outer summary uses constrained offsets. The quoted outer ranges are 95% model intervals. With constrained instrument offsets the outer orbit has a median of 19.1 years and 5.6 Jupiters (95%: 17.0 to 22.2 years, 4.35 to 7.32). With free offsets it is 17.7 years and 4.82 Jupiters (95%: 15.4 to 22.7 years, 3.85 to 7.91). One blind fit extended to 13 Jupiters.

Gaia DR4 lists the star in nss_acceleration_astro (JerkColour, catalogue significance 9.9), so it moves along a curved path. We found no Gaia orbital solution.

## Discussion
The inner planet rests on velocities from one telescope alone, and its tilt is unknown, so its mass is a minimum. It keeps its period and size when line width, bisector and contrast are fitted in each era (415.7 days, 30.4 m/s). The outer one does not: its swing then nearly doubles. The 20.3-year baseline spans roughly one nominal outer cycle, with uneven coverage.

With constrained offsets, the inner part of the velocity alone is lowest around 4 August 2027 (roughly 23 July to 18 August, 95%). Weekly nights from March to September could test the turn. A second AI model recovered similar signals from the same observations, with appreciable uncertainty in the outer orbit, so this is not independent confirmation. No astronomer has reviewed this yet.
