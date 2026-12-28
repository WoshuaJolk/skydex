---
parent: tic-231295289-eclipses-switched-on
id: three-star-model-next-eclipse-29-december
title: "A three-star model fits, and two new deep eclipses show the dips are still growing: next one 29 December, about 06:55 UTC"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "A three-star model fits the eclipses. ASAS-SN caught two new ones in November 2026, 46% and 49% deep, as the model says. The next main eclipse is on 29 December 2026 near 06:55 UTC, 3 hours earlier than the entry says."
reproduce:
  command: cd findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december && sh fetch.sh && gcc -O3 -march=native -ffast-math -shared -fPIC -o nb.so nb.c -lm && python3 chk.py && python3 as2.py && python3 fit.py 1000 60 new && python3 fit.py 2000 48 kick && python3 held.py && python3 fin.py && python3 mc.py B 1 2000 && python3 mc.py B -1 2000 && python3 post.py && python3 ctl.py && python3 see.py && python3 mk.py
  files:
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/fetch.sh
      label: "Downloads the public data"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/ep.py
      label: "Gaia DR4 visits"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/rv.py
      label: "Gaia DR4 velocities"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/quad.py
      label: "Helper for the Gaia files"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/nb.c
      label: "Gravity of three stars, step by step, and the eclipse times"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/model.py
      label: "Orbits, star sizes and eclipse depths"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/chk.py
      label: "Check of nb.c against another solver"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/fit.py
      label: "Fit to TESS and Gaia from many starts, without ASAS-SN"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/held.py
      label: "What those fits predict for the ASAS-SN nights"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/held.txt
      label: "Output of held.py"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/fin.py
      label: "Joint fit with ASAS-SN, with and without the Gaia wide orbit"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/solutions.json
      label: "All fitted solutions"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/mc.py
      label: "Sampling of the uncertainties"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/post.py
      label: "Forecast, masses and dates from the samples"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/post.txt
      label: "Output of post.py"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/as2.py
      label: "ASAS-SN visits, deep dips kept"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/visits.csv
      label: "ASAS-SN visits of the star"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/ctl.py
      label: "Neighbour stars on the same nights"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/ctl.txt
      label: "Output of ctl.py"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/see.py
      label: "Height of the star and the Sun at each site"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/see.txt
      label: "Output of see.py"
    - path: findings/followups/tic-231295289-eclipses-switched-on/code/three-star-model-next-eclipse-29-december/mk.py
      label: "Plot data"
  data_inputs: "Eclipse times and depths from the entry (TESS); ASAS-SN Sky Patrol V3; Gaia DR4 epoch velocities; Gaia DR3 orbit; 2MASS; main-sequence table of E. Mamajek"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Main eclipse depth (%)"
  series:
    - label: "Model that keeps deep eclipses (fits all)"
      color: "#257de0"
      style: line
      points:
        - [2018.5359, 0.0]
        - [2018.6296, 0.0]
        - [2018.7229, 0.0]
        - [2018.8162, 0.0]
        - [2018.9098, 0.0]
        - [2019.0033, 0.0]
        - [2019.0965, 0.0]
        - [2019.1903, 0.0]
        - [2019.2837, 0.0]
        - [2019.377, 0.0]
        - [2019.4704, 0.0]
        - [2019.564, 0.0]
        - [2019.6573, 0.0]
        - [2019.7508, 0.0]
        - [2019.8445, 0.0]
        - [2019.9377, 0.0]
        - [2020.0311, 0.0]
        - [2020.1246, 0.0]
        - [2020.2181, 0.0]
        - [2020.3113, 0.0]
        - [2020.4051, 0.0]
        - [2020.4985, 0.0]
        - [2020.5918, 0.0]
        - [2020.6853, 0.0]
        - [2020.7788, 0.0]
        - [2020.8721, 0.0]
        - [2020.9656, 0.0]
        - [2021.0593, 0.0]
        - [2021.1525, 0.0]
        - [2021.2459, 0.0]
        - [2021.3394, 0.0]
        - [2021.4329, 0.0]
        - [2021.5261, 0.0]
        - [2021.6199, 0.0]
        - [2021.7133, 0.0]
        - [2021.8065, 0.0]
        - [2021.9, 0.0]
        - [2021.9936, 0.0]
        - [2022.0868, 0.0]
        - [2022.1804, 0.0]
        - [2022.274, 0.0]
        - [2022.3672, 0.0]
        - [2022.4606, 0.0]
        - [2022.5542, 0.0]
        - [2022.6476, 0.0]
        - [2022.7409, 0.0]
        - [2022.8346, 0.0]
        - [2022.928, 0.0]
        - [2023.0212, 0.0]
        - [2023.1147, 0.0]
        - [2023.2083, 0.0]
        - [2023.3015, 0.0]
        - [2023.3951, 0.0]
        - [2023.4887, 0.0]
        - [2023.5819, 0.0]
        - [2023.6753, 0.0]
        - [2023.7688, 0.0]
        - [2023.8622, 0.0]
        - [2023.9555, 0.0]
        - [2024.0493, 0.0]
        - [2024.1426, 0.0]
        - [2024.2359, 0.0]
        - [2024.3294, 0.0]
        - [2024.4229, 0.0]
        - [2024.5161, 0.0]
        - [2024.6097, 0.0]
        - [2024.7032, 0.0]
        - [2024.7965, 0.0]
        - [2024.8899, 0.0]
        - [2024.9834, 0.0]
        - [2025.0768, 0.2]
        - [2025.1701, 0.3]
        - [2025.2638, 3.8]
        - [2025.3571, 4.7]
        - [2025.4504, 4.7]
        - [2025.5439, 7.0]
        - [2025.6374, 10.7]
        - [2025.7307, 10.4]
        - [2025.8243, 15.9]
        - [2025.9178, 20.9]
        - [2026.011, 20.2]
        - [2026.1044, 22.1]
        - [2026.198, 27.4]
        - [2026.2913, 29.3]
        - [2026.3846, 30.5]
        - [2026.4783, 40.0]
        - [2026.5716, 40.2]
        - [2026.6649, 40.3]
        - [2026.7584, 44.8]
        - [2026.8519, 49.1]
        - [2026.9451, 47.6]
        - [2027.0388, 54.3]
        - [2027.1322, 55.5]
    - label: "Model that fades (ruled out by ASAS-SN)"
      color: "#9ca3af"
      style: line
      points:
        - [2018.5352, 0.0]
        - [2018.6288, 0.0]
        - [2018.7221, 0.0]
        - [2018.8154, 0.0]
        - [2018.909, 0.0]
        - [2019.0025, 0.0]
        - [2019.0958, 0.0]
        - [2019.1895, 0.0]
        - [2019.2829, 0.0]
        - [2019.3762, 0.0]
        - [2019.4696, 0.0]
        - [2019.5633, 0.0]
        - [2019.6565, 0.0]
        - [2019.7502, 0.0]
        - [2019.8437, 0.0]
        - [2019.937, 0.0]
        - [2020.0304, 0.0]
        - [2020.1239, 0.0]
        - [2020.2175, 0.0]
        - [2020.3108, 0.0]
        - [2020.4045, 0.0]
        - [2020.4979, 0.0]
        - [2020.5912, 0.0]
        - [2020.6846, 0.0]
        - [2020.7783, 0.0]
        - [2020.8715, 0.0]
        - [2020.9652, 0.0]
        - [2021.0587, 0.0]
        - [2021.152, 0.0]
        - [2021.2453, 0.0]
        - [2021.3389, 0.0]
        - [2021.4324, 0.0]
        - [2021.5257, 0.0]
        - [2021.6195, 0.0]
        - [2021.7128, 0.0]
        - [2021.8061, 0.0]
        - [2021.8996, 0.0]
        - [2021.9932, 0.0]
        - [2022.0864, 0.0]
        - [2022.1801, 0.0]
        - [2022.2736, 0.0]
        - [2022.3669, 0.0]
        - [2022.4602, 0.0]
        - [2022.5538, 0.0]
        - [2022.6473, 0.0]
        - [2022.7406, 0.0]
        - [2022.8343, 0.0]
        - [2022.9277, 0.0]
        - [2023.021, 0.0]
        - [2023.1144, 0.0]
        - [2023.208, 0.0]
        - [2023.3013, 0.0]
        - [2023.3949, 0.0]
        - [2023.4884, 0.0]
        - [2023.5817, 0.0]
        - [2023.6751, 0.0]
        - [2023.7686, 0.0]
        - [2023.8621, 0.0]
        - [2023.9554, 0.0]
        - [2024.0491, 0.0]
        - [2024.1425, 0.0]
        - [2024.2358, 0.0]
        - [2024.3292, 0.0]
        - [2024.4228, 0.0]
        - [2024.516, 0.0]
        - [2024.6097, 0.0]
        - [2024.7032, 0.0]
        - [2024.7964, 0.0]
        - [2024.8898, 0.0]
        - [2024.9833, 0.0]
        - [2025.0768, 0.0]
        - [2025.1701, 0.0]
        - [2025.2638, 0.0]
        - [2025.3571, 0.0]
        - [2025.4504, 0.0]
        - [2025.5439, 0.0]
        - [2025.6374, 3.2]
        - [2025.7307, 10.1]
        - [2025.8243, 17.1]
        - [2025.9178, 32.0]
        - [2026.011, 35.7]
        - [2026.1044, 35.8]
        - [2026.1979, 42.5]
        - [2026.2914, 47.3]
        - [2026.3847, 47.3]
        - [2026.4783, 39.8]
        - [2026.5717, 31.2]
        - [2026.665, 31.0]
        - [2026.7584, 28.5]
        - [2026.852, 14.8]
        - [2026.9452, 7.9]
        - [2027.0388, 2.3]
        - [2027.1323, 0.0]
    - label: "No eclipse (TESS)"
      color: "#16a34a"
      style: points
      points:
        - [2018.7556, 0.51]
        - [2018.8309, 0.93]
        - [2020.7639, 0.28]
    - label: "TESS eclipses"
      color: "#f47230"
      style: points
      points:
        - [2025.7307, 10.3, 0.1]
        - [2025.7774, 11.5, 0.1]
        - [2025.8243, 16.4, 0.2]
        - [2026.4783, 39.5, 0.2]
    - label: "ASAS-SN, light lost at that moment"
      color: "#dc2626"
      style: points
      points:
        - [2026.852, 45.6, 2.5]
        - [2026.8985, 49.3, 6]
evidence:
  - label: "Next main eclipse"
    value: "29 Dec 2026 06:55 UTC, +-30 min; about 50% deep, 5 hours long"
  - label: "New eclipses"
    value: "8 Nov 2026 (46% down) and 25 Nov 2026 (49% down), ASAS-SN"
  - label: "Neighbour stars on those nights"
    value: "within 6% of normal"
  - label: "Third star"
    value: "about 0.24 Suns, 222-day orbit, tilted 9 degrees to the pair"
  - label: "Eclipses began (model)"
    value: "about March 2025"
  - label: "Best seen from"
    value: "Chile, Easter Island and Hawaii"
---

I built the model that the entry was missing: three stars that pull on each other. I also looked for eclipses after June 2026 in the ASAS-SN sky survey.

## Findings

**1. Two new deep eclipses.** ASAS-SN saw the star on two nights when it was very faint.

| Time (UTC) | Light lost | Frames | Model, before it saw these nights |
|---|---|---|---|
| 8 Nov 2026 04:32 | 46 +- 2% | 3, no warning flags | 45% |
| 25 Nov 2026 04:38 | 49 +- 6% | 3, no warning flags | 44 to 45% |

They are 17.00 days apart. The entry's own clock puts the middle of these eclipses 0.8 and 2.2 hours later. In June the depth was 39.5%, so the eclipses kept growing.

**2. A third star explains the change.** The model uses only gravity. It fits the times of all eight TESS eclipses to within 4 minutes, their depths to within 1 point, the missing eclipses in 2018 and 2020, and the Gaia velocities.

| | Value (95% range) |
|---|---|
| Star that is hidden in the main eclipse | 0.79 (0.77 to 0.80) Suns |
| Its partner | 0.53 (0.48 to 0.59) Suns |
| Third star | 0.24 (0.22 to 0.26) Suns |
| Orbit of the third star | 222.1 (220.8 to 223.1) days |
| Tilt between the two orbits | 9 (7.5 to 11) degrees |

**3. The next main eclipse is about 3 hours earlier than the entry says.**

| Main eclipse, middle | This model (UTC) | Entry (UTC) |
|---|---|---|
| 29 Dec 2026 | **06:55**, +- 30 min | 09:54, +- 9 h |
| 15 Jan 2027 | 09:55, +- 30 min | 11:25 |
| 1 Feb 2027 | 12:05, +- 30 min | 12:57 |

The star should lose about 50% of its light on 29 December (46 to 53%). The eclipse takes about 5 hours, from 04:25 to 09:25 UTC.

**4. This changes who can see it.** The entry names Australia and New Zealand. At 06:55 UTC it is still day there.

| Place, 29 Dec | Start 04:25 | Middle 06:55 | End 09:25 |
|---|---|---|---|
| Chile | dark, star 45 degrees up | dark, 21 degrees | star sets |
| Easter Island | dark, 67 | dark, 48 | dark, 24 |
| Hawaii | dusk, 14 | dark, 21 | dark, 13 |
| New Zealand | day | day | dusk, 84 |

New Zealand and eastern Australia are better for 15 January and 1 February.

**5. When it began.** In the model, main eclipses deeper than 1% started in March 2025. They stay deep through 2027 and get weaker after that. By about 2031 they may be gone.

## Controls

- **A real prediction.** I fitted the model to TESS and Gaia first. Two kinds of solution came out. One says the eclipses fade by early 2027 (chi-square 102). The other says they stay deep (116 and 119). TESS and Gaia slightly prefer the fading one. For the two November visits it gives 15% and 5% light lost, but ASAS-SN saw 46% and 49%. So the fading one is wrong. Only then did I add ASAS-SN to the fit.
- **Neighbour stars.** Three stars of similar brightness were within 6% of normal on the same two nights.
- **Rare.** The star has 2,239 ASAS-SN visits since 2014. Only these two, among visits with two or more frames, are more than 40% down.
- **Same night.** On 25 November the star was at normal light 3.3 hours before the deep frames. The model also says so.
- **Wide orbit left out.** I fitted again without the Gaia DR3 orbit. The period of the third star is again 222.2 days and the next eclipse moves by only 6 minutes. This was not a blind search: I tried periods from 212 to 230 days.
- **Other solver.** A different integration method gives the same star positions to 0.000006 of the Earth-Sun distance.

## Limits

- **The model does not agree with all of the Gaia DR3 orbit.** Period and tilt agree, and the size roughly (2 sigma). But the model wants a rounder orbit (0.13, Gaia says 0.44 +- 0.13). The direction of its long axis and the date of closest approach are 5 to 6 sigma off. I do not know which is right. The forecast hardly depends on it.
- The masses rest on a table of normal stars and on the total light. The model makes the brightest star about 18% smaller than the table says, so the masses can be off by more than the ranges above.
- The +- 30 minutes is my margin. The sampled 95% range is +- 17 minutes, but the TESS times fit a little worse than their errors.
- The forecast after 2027 is uncertain. A few samples keep some eclipses for much longer.
- ASAS-SN caught only one moment of each eclipse. The full depth in November can be a little larger.
- Many starting points did not reach a good fit. A very different solution could have been missed.

## Next steps

- **Watch on 29 December 2026 from about 04:00 to 09:30 UTC.** The star falls from magnitude 14.0 to about 14.8. A small telescope is enough. The middle time will test the third star directly.
- The second eclipse is due on 4 January 2027 at 07:50 UTC (+- 30 minutes), about 13% deep.
- Spectra at the two velocity extremes would show the partner's lines and give real masses.
- The Gaia DR4 positions could settle the shape of the wide orbit.
