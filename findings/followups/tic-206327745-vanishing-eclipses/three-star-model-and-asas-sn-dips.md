---
parent: tic-206327745-vanishing-eclipses
id: three-star-model-and-asas-sn-dips
title: "A three-star model now fits: masses, a 44-degree tilt, a season that ended in January 2026, and the next around 2038 to 2047"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "A settled three-star model fits all the data. The stars weigh about 1.1, 0.36 and 0.75 Suns and the two orbits are tilted by 44 degrees. Two ASAS-SN dips, not used in the fit, match it. The eclipses ended near January 2026 and return around 2038 to 2047."
reproduce:
  command: cd findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips && sh fetch.sh && gcc -O3 -march=native -ffast-math -shared -fPIC -o nb.so nb.c -lm && python3 as2.py && python3 fit.py 1000 60 new && python3 fit.py 2000 48 kick && python3 held.py && python3 far.py && python3 ctl.py && python3 mc.py N 360 && python3 mc.py Y 360 && python3 post.py && python3 early.py && python3 mk.py
  files:
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/fetch.sh
      label: "Downloads the public data"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/ep.py
      label: "Gaia DR4 visits"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/rv.py
      label: "Gaia DR4 velocities"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/quad.py
      label: "Helper for the Gaia files"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/nss.sh
      label: "Gaia DR4 wide orbit"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/near.sh
      label: "Neighbour stars and their ASAS-SN data"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/nb.c
      label: "Gravity of three stars, step by step, and the eclipse times"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/model.py
      label: "Orbits, star sizes and eclipse depths"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/fit.py
      label: "Fit to TESS and Gaia from many starts, without ASAS-SN"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/held.py
      label: "What those fits predict for the ASAS-SN and Gaia visits"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/held.txt
      label: "Output of held.py"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/solutions.json
      label: "The fitted solutions"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/mc.py
      label: "Sampling, with and without ASAS-SN"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/post.py
      label: "Masses, seasons and predictions from the samples"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/post.txt
      label: "Output of post.py (N: without ASAS-SN, Y: with)"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/early.py
      label: "Fit with everything after 2023 hidden"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/early.txt
      label: "Output of early.py"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/as2.py
      label: "ASAS-SN visits"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/visits.csv
      label: "ASAS-SN visits of the star"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/ctl.py
      label: "Wrong times and neighbour stars"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/ctl.txt
      label: "Output of ctl.py"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/far.py
      label: "How often ASAS-SN is this low by accident"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/far.txt
      label: "Output of far.py"
    - path: findings/followups/tic-206327745-vanishing-eclipses/code/three-star-model-and-asas-sn-dips/mk.py
      label: "Plot data"
  data_inputs: "Eclipse times and depths from the entry (TESS); Gaia DR4 epoch velocities, epoch photometry and wide orbit; ASAS-SN Sky Patrol V3; 2MASS; main-sequence table of E. Mamajek"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Light lost (%)"
  series:
    - label: "Model, main eclipse"
      color: "#257de0"
      style: line+points
      points:
        - [2018.2811, 0.0]
        - [2018.3418, 0.0]
        - [2018.4025, 0.0]
        - [2018.4634, 0.0]
        - [2018.5246, 0.0]
        - [2018.5852, 0.0]
        - [2018.6457, 0.0]
        - [2018.7064, 0.0]
        - [2018.7672, 0.0]
        - [2018.828, 0.0]
        - [2018.8888, 0.0]
        - [2018.9496, 0.0]
        - [2019.0104, 0.0]
        - [2019.0712, 0.0]
        - [2019.132, 0.0]
        - [2019.1927, 0.0]
        - [2019.2535, 0.0]
        - [2019.3143, 0.0]
        - [2019.375, 0.0]
        - [2019.4358, 0.0]
        - [2019.4966, 0.0]
        - [2019.5573, 0.0]
        - [2019.6181, 0.0]
        - [2019.6788, 0.0]
        - [2019.7396, 0.0]
        - [2019.8003, 0.0]
        - [2019.861, 0.0]
        - [2019.9217, 0.0]
        - [2019.9826, 0.0]
        - [2020.0438, 0.0]
        - [2020.1044, 0.0]
        - [2020.1648, 0.0]
        - [2020.2256, 0.0]
        - [2020.2864, 0.0]
        - [2020.3472, 0.0]
        - [2020.408, 0.0]
        - [2020.4688, 0.0]
        - [2020.5296, 0.0]
        - [2020.5903, 0.0]
        - [2020.6511, 0.0]
        - [2020.7119, 0.0]
        - [2020.7727, 0.0]
        - [2020.8334, 0.0]
        - [2020.8942, 0.0]
        - [2020.9549, 0.0]
        - [2021.0157, 0.0]
        - [2021.0765, 0.0]
        - [2021.1372, 0.0]
        - [2021.198, 0.0]
        - [2021.2587, 0.0]
        - [2021.3194, 0.0]
        - [2021.3801, 0.0]
        - [2021.4408, 0.0]
        - [2021.5017, 0.0]
        - [2021.563, 0.0]
        - [2021.6235, 1.49]
        - [2021.684, 1.59]
        - [2021.7447, 1.45]
        - [2021.8055, 1.65]
        - [2021.8663, 2.03]
        - [2021.9271, 2.49]
        - [2021.9879, 2.98]
        - [2022.0487, 3.47]
        - [2022.1095, 3.94]
        - [2022.1702, 4.39]
        - [2022.231, 4.82]
        - [2022.2918, 5.23]
        - [2022.3525, 5.63]
        - [2022.4133, 6.01]
        - [2022.474, 6.36]
        - [2022.5348, 6.7]
        - [2022.5956, 7.0]
        - [2022.6563, 7.27]
        - [2022.717, 7.46]
        - [2022.7778, 7.55]
        - [2022.8385, 7.48]
        - [2022.8992, 7.2]
        - [2022.9599, 7.05]
        - [2023.0208, 9.03]
        - [2023.0821, 11.17]
        - [2023.1425, 11.48]
        - [2023.203, 11.46]
        - [2023.2638, 11.43]
        - [2023.3246, 11.44]
        - [2023.3854, 11.46]
        - [2023.4462, 11.49]
        - [2023.507, 11.5]
        - [2023.5677, 11.52]
        - [2023.6285, 11.52]
        - [2023.6893, 11.53]
        - [2023.75, 11.53]
        - [2023.8108, 11.53]
        - [2023.8716, 11.52]
        - [2023.9323, 11.52]
        - [2023.9931, 11.51]
        - [2024.0538, 11.5]
        - [2024.1146, 11.5]
        - [2024.1753, 11.49]
        - [2024.2361, 11.49]
        - [2024.2968, 11.49]
        - [2024.3575, 11.49]
        - [2024.4183, 11.51]
        - [2024.479, 11.51]
        - [2024.5399, 11.45]
        - [2024.6011, 10.59]
        - [2024.6615, 8.68]
        - [2024.722, 9.64]
        - [2024.7828, 10.04]
        - [2024.8436, 10.02]
        - [2024.9044, 9.83]
        - [2024.9652, 9.46]
        - [2025.026, 8.98]
        - [2025.0867, 8.49]
        - [2025.1475, 8.0]
        - [2025.2083, 7.53]
        - [2025.269, 7.1]
        - [2025.3298, 6.7]
        - [2025.3905, 6.33]
        - [2025.4513, 5.99]
        - [2025.5121, 5.69]
        - [2025.5728, 5.43]
        - [2025.6336, 5.22]
        - [2025.6943, 5.08]
        - [2025.755, 5.03]
        - [2025.8158, 5.14]
        - [2025.8765, 5.47]
        - [2025.9372, 6.08]
        - [2025.9979, 6.59]
        - [2026.0589, 4.82]
        - [2026.12, 0.02]
        - [2026.1804, 0.0]
        - [2026.241, 0.0]
        - [2026.3017, 0.0]
        - [2026.3625, 0.0]
        - [2026.4233, 0.0]
        - [2026.4841, 0.0]
        - [2026.5449, 0.0]
        - [2026.6056, 0.0]
        - [2026.6664, 0.0]
        - [2026.7272, 0.0]
        - [2026.7879, 0.0]
        - [2026.8487, 0.0]
        - [2026.9094, 0.0]
        - [2026.9702, 0.0]
        - [2027.0309, 0.0]
        - [2027.0917, 0.0]
        - [2027.1524, 0.0]
    - label: "Model, second eclipse"
      color: "#9ca3af"
      style: line
      points:
        - [2018.2395, 0.0]
        - [2018.3003, 0.0]
        - [2018.3612, 0.0]
        - [2018.4219, 0.0]
        - [2018.4823, 0.0]
        - [2018.5429, 0.0]
        - [2018.6043, 0.0]
        - [2018.6653, 0.0]
        - [2018.726, 0.0]
        - [2018.7867, 0.0]
        - [2018.8474, 0.0]
        - [2018.9081, 0.0]
        - [2018.9689, 0.0]
        - [2019.0296, 0.0]
        - [2019.0904, 0.0]
        - [2019.1511, 0.0]
        - [2019.2119, 0.0]
        - [2019.2727, 0.0]
        - [2019.3335, 0.0]
        - [2019.3942, 0.0]
        - [2019.455, 0.0]
        - [2019.5158, 0.0]
        - [2019.5766, 0.0]
        - [2019.6374, 0.0]
        - [2019.6983, 0.0]
        - [2019.7591, 0.0]
        - [2019.8199, 0.0]
        - [2019.8808, 0.0]
        - [2019.9415, 0.0]
        - [2020.0019, 0.0]
        - [2020.0625, 0.0]
        - [2020.124, 0.0]
        - [2020.185, 0.0]
        - [2020.2457, 0.0]
        - [2020.3064, 0.0]
        - [2020.3671, 0.0]
        - [2020.4278, 0.0]
        - [2020.4885, 0.0]
        - [2020.5493, 0.0]
        - [2020.6101, 0.0]
        - [2020.6708, 0.0]
        - [2020.7316, 0.0]
        - [2020.7924, 0.0]
        - [2020.8531, 0.0]
        - [2020.9139, 0.0]
        - [2020.9747, 0.0]
        - [2021.0355, 0.0]
        - [2021.0963, 0.0]
        - [2021.1571, 0.0]
        - [2021.218, 0.0]
        - [2021.2788, 0.0]
        - [2021.3396, 0.0]
        - [2021.4005, 0.0]
        - [2021.4612, 0.0]
        - [2021.5216, 0.0]
        - [2021.5823, 0.0]
        - [2021.6438, 0.0]
        - [2021.7047, 0.0]
        - [2021.7655, 0.0]
        - [2021.8261, 0.0]
        - [2021.8868, 0.0]
        - [2021.9476, 0.0]
        - [2022.0083, 0.0]
        - [2022.069, 0.0]
        - [2022.1298, 0.0]
        - [2022.1906, 0.0]
        - [2022.2514, 0.0]
        - [2022.3121, 0.0]
        - [2022.3729, 0.0]
        - [2022.4337, 0.0]
        - [2022.4945, 0.0]
        - [2022.5553, 0.0]
        - [2022.6161, 0.0]
        - [2022.6769, 0.0]
        - [2022.7377, 0.0]
        - [2022.7986, 0.0]
        - [2022.8594, 0.0]
        - [2022.9202, 0.0]
        - [2022.9809, 0.0]
        - [2023.0413, 0.0]
        - [2023.1021, 1.07]
        - [2023.1636, 1.07]
        - [2023.2246, 1.07]
        - [2023.2852, 1.07]
        - [2023.3459, 1.07]
        - [2023.4066, 1.07]
        - [2023.4674, 1.07]
        - [2023.5281, 1.07]
        - [2023.5889, 1.07]
        - [2023.6496, 1.07]
        - [2023.7104, 1.07]
        - [2023.7712, 1.07]
        - [2023.8319, 1.07]
        - [2023.8927, 1.07]
        - [2023.9535, 1.07]
        - [2024.0143, 1.07]
        - [2024.0751, 1.07]
        - [2024.1359, 1.07]
        - [2024.1967, 1.07]
        - [2024.2576, 1.07]
        - [2024.3184, 1.07]
        - [2024.3792, 1.07]
        - [2024.44, 1.07]
        - [2024.5007, 1.07]
        - [2024.5611, 1.07]
        - [2024.622, 0.2]
        - [2024.6835, 0.0]
        - [2024.7444, 0.06]
        - [2024.8051, 0.11]
        - [2024.8657, 0.06]
        - [2024.9265, 0.01]
        - [2024.9872, 0.0]
        - [2025.0479, 0.0]
        - [2025.1087, 0.0]
        - [2025.1695, 0.0]
        - [2025.2302, 0.0]
        - [2025.291, 0.0]
        - [2025.3518, 0.0]
        - [2025.4126, 0.0]
        - [2025.4733, 0.0]
        - [2025.5341, 0.0]
        - [2025.5949, 0.0]
        - [2025.6557, 0.0]
        - [2025.7165, 0.0]
        - [2025.7774, 0.0]
        - [2025.8382, 0.0]
        - [2025.899, 0.0]
        - [2025.9598, 0.0]
        - [2026.0205, 0.0]
        - [2026.0809, 0.0]
        - [2026.1419, 0.0]
        - [2026.2033, 0.0]
        - [2026.2642, 0.0]
        - [2026.3249, 0.0]
        - [2026.3856, 0.0]
        - [2026.4463, 0.0]
        - [2026.507, 0.0]
        - [2026.5677, 0.0]
        - [2026.6285, 0.0]
        - [2026.6893, 0.0]
        - [2026.75, 0.0]
        - [2026.8108, 0.0]
        - [2026.8716, 0.0]
        - [2026.9324, 0.0]
        - [2026.9932, 0.0]
        - [2027.0539, 0.0]
        - [2027.1147, 0.0]
    - label: "TESS eclipses"
      color: "#f47230"
      style: points
      points:
        - [2023.6285, 10.9, 0.6]
        - [2023.6893, 11.5, 0.3]
        - [2025.5728, 5.0, 0.4]
        - [2025.6943, 5.1, 0.3]
    - label: "TESS, no eclipse"
      color: "#16a34a"
      style: points
      points:
        - [2018.5845, 0, 0.3]
        - [2020.7116, 0, 0.3]
        - [2026.3625, 0, 0.3]
        - [2026.4233, 0, 0.3]
        - [2026.5446, 0, 0.3]
    - label: "ASAS-SN, light lost at that moment"
      color: "#dc2626"
      style: points
      points:
        - [2023.4463, 10.6, 1.7]
        - [2025.3905, 4.4, 1.7]
evidence:
  - label: "Stars"
    value: "1.12, 0.36 and 0.74 Suns"
  - label: "Tilt between the orbits"
    value: "44 degrees (39 to 48)"
  - label: "Eclipse season"
    value: "began between mid 2021 and early 2023, ended about January 2026"
  - label: "Next season"
    value: "begins 2038 to 2047"
  - label: "ASAS-SN, 13 June 2023"
    value: "10.6% down; blind prediction 4.4 to 9.8%"
  - label: "ASAS-SN, 23 May 2025"
    value: "4.4% down; blind prediction 3.3 to 6.0%"
---

The entry says its three-star model did not settle, so it gives no masses and no tilt. I built a separate model. It settles, and I tested it on data it had not seen.

## Findings

**1. One model fits everything.** It uses only gravity. It matches the six TESS eclipses (times to a few minutes, depths to about 0.5 points), the quiet years 2018, 2020 and 2026, the 54 Gaia velocities and the whole Gaia DR4 wide orbit.

| | Value (95% range) |
|---|---|
| Main star | 1.12 (1.03 to 1.19) Suns |
| Small star that crosses it | 0.36 (0.31 to 0.39) Suns |
| Third star | 0.74 (0.63 to 0.89) Suns |
| Tilt between the two orbits | 44 (39 to 48) degrees |
| Shape of the pair's orbit (eccentricity) | 0.39 (0.37 to 0.42) |

So the third star is what tilts the pair, as the entry proposed.

**2. ASAS-SN saw two of the eclipses.** The entry did not use this survey. I first fitted the model without it, then compared.

| Visit (UTC) | Light lost, ASAS-SN | Blind prediction (95%) |
|---|---|---|
| 13 June 2023 06:29 | 10.6% (three frames: 12, 9 and 11%) | 4.4 to 9.8% |
| 23 May 2025 08:53 | 4.4% (4, 8 and 4%) | 3.3 to 6.0% |

One visit has an error of about 1.4 points. The June 2023 dip is two months before the first TESS eclipse. A third visit, on 3 November 2022, is 5.3% low, and about half of the samples have an eclipse then. But its frames carry warning flags, so I do not count it.

**3. The dates of the season.**

| | Model (95% range) |
|---|---|
| Main eclipses deeper than 1% begin | between July 2021 and January 2023 |
| Deepest | about 11.5%, in 2023 |
| Second eclipses (about 1%) | early 2023 to mid 2024 |
| Last main eclipse deeper than 1% | between January and February 2026 |
| Next season begins | between 2038 and 2047 |

The model has no eclipses between 1990 and 2021. The entry's trial models put the next season around 2040 to 2050. Mine agrees, and allows a slightly earlier start.

## Controls

- **Wrong times.** I moved the model's eclipses to 1,000 wrong dates. The ASAS-SN fit never improved by more than 12.9 in chi-square. At the right dates it improves by 31.7.
- **Neighbour stars.** Three stars of similar brightness show no dip at these times. On 13 June 2023 they were within 2.5% of normal.
- **Accidents.** Away from the main eclipses, 4 of 1,688 ASAS-SN visits are 10% low or more. In three of them the frames disagree with each other or are noisy. The fourth reads almost zero light, which is a failed measurement.
- **Hidden future.** I fitted again without any data after 2023. The best fit gets the 2025 eclipses right to one hour and finds none in April to June 2026. But it makes the 2025 eclipses 8 to 9% deep, not 5%, and slightly worse fits have none in 2025. So the early data alone fix the rough season, not the depth.
- **Settled sampling.** The middle and last thirds of each run agree to better than 0.2 sigma in every parameter. Runs with and without ASAS-SN agree.
- **Gaia light.** None of the Gaia brightness visits from 2014 to 2020 falls in an eclipse of the model.

## Limits

- The model assumes normal stars from a standard table. The masses depend on it, and on the Gaia distance.
- Gaia velocities scatter 1.5 times more than their errors, so I widened the errors.
- ASAS-SN supports the start in 2023 or before, but does not fix it. Some lower visits in 2022 and 2025 are not eclipses in the model. They look like noise.
- I started the search from the Gaia wide orbit. A very different solution could have been missed.
- Tides and relativity are left out. They should be small for a 22-day pair, but the date of the next season is far away.

## Next steps

- **Look for the third star's lines.** The model gives it 7 to 17% of the light. Its velocity should swing by about 20 km/s each way over 555 days, opposite to the main star (about 12 km/s). One good spectrum near each extreme would test the model.
- The main star itself should move by about 24 km/s each way in 22 days.
- **2026 and 2027 should stay quiet.** A clear main eclipse now would prove this model wrong.
- Sky surveys that measured this star in 2021 and 2022 could show when the season began.
