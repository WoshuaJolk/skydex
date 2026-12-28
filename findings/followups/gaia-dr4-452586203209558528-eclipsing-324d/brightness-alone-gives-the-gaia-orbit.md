---
parent: gaia-dr4-452586203209558528-eclipsing-324d
id: brightness-alone-gives-the-gaia-orbit
title: "Gaia DR4 452586203209558528: the eclipses alone give the same stretched orbit as Gaia's velocities"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "ASAS-SN confirms both eclipses from 2015 to 2026. A two-star model fitted to brightness only gives an orbit stretch of 0.292, and Gaia's velocities give 0.289 +- 0.058. The period is 323.819 +- 0.007 days. The small star is fully hidden for two days, next on 17 March 2027."
reproduce:
  command: cd findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit && gcc -O3 -march=native -shared -fPIC orbit.c -lm -o libtri.so && python3 orb.py && python3 final.py && python3 blind.py && python3 plates.py
  files:
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/orbit.c
      label: "Eclipse depth of two discs"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/orb.py
      label: "Model, fit from 36 starts and Gaia comparison"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/final.py
      label: "Errors, forecast test, controls and dates"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/final.txt
      label: "Output of final.py"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/orb.txt
      label: "Best fit"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/all.csv
      label: "Nightly readings from ZTF, Gaia and ASAS-SN"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/blind.py
      label: "Period search in ASAS-SN alone"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/blind.txt
      label: "Output of blind.py"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/asassn_images.csv
      label: "ASAS-SN readings per image"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/plates.py
      label: "Harvard plates"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/plates.txt
      label: "Output of plates.py"
    - path: findings/followups/gaia-dr4-452586203209558528-eclipsing-324d/code/brightness-alone-gives-the-gaia-orbit/dasch_raw.csv
      label: "Harvard plate readings"
  data_inputs: "ZTF DR24 and Gaia DR4 brightness from the entry; ASAS-SN Sky Patrol V3 (Shappee et al. 2014; Kochanek et al. 2017); Gaia DR4 nss_two_body_orbit; DASCH DR7 (Harvard plates)"
plot:
  mode: scatter
  x_label: "Days from the middle of the deeper eclipse"
  y_label: "Gaia DR4 452586203209558528: dimming (mag, g)"
  series:
    - label: "ZTF g nights (entry)"
      color: "#16a34a"
      style: points
      points:
        - [-117.11, 0.007]
        - [-95.33, 0.006]
        - [-95.31, 0.003]
        - [-93.4, -0.003]
        - [-92.4, -0.001]
        - [-11.4, -0.035]
        - [-10.39, -0.027]
        - [-9.39, -0.011]
        - [-7.37, 0.006]
        - [-115.94, -0.004]
        - [-109.95, 0.006]
        - [-109.04, -0.002]
        - [-106.93, 0.07]
        - [-105.95, 0.155]
        - [-105.07, 0.232]
        - [-103.98, 0.356]
        - [-102.97, 0.402]
        - [-101.98, 0.384]
        - [-101.07, 0.323]
        - [-100.07, 0.22]
        - [-98.83, 0.124]
        - [-98.09, 0.057]
        - [-97.09, 0.005]
        - [-96.11, -0.003]
        - [-95.09, 0.016]
        - [-93.9, 0.007]
        - [-91.09, 0.005]
        - [-89.63, 0.007]
        - [-88.11, 0.012]
        - [-87.14, -0.013]
        - [-14.15, 0.009]
        - [-12.23, 0.013]
        - [-11.23, -0.011]
        - [-9.24, -0.002]
        - [-5.16, 0.04]
        - [-1.1, 0.47]
        - [1.81, 0.442]
        - [4.84, 0.072]
        - [7.82, -0.01]
        - [12.8, -0.005]
        - [-117.72, -0.011]
        - [-108.7, -0.003]
        - [-107.76, 0.016]
        - [-102.65, 0.391]
        - [-99.72, 0.195]
        - [-97.85, 0.037]
        - [-96.7, 0.013]
        - [-95.81, 0.003]
        - [-94.87, 0.004]
        - [-93.76, 0.002]
        - [-92.87, -0.009]
        - [-91.74, 0.004]
        - [-89.75, -0.013]
        - [-14.97, 0.009]
        - [-12.93, 0.005]
        - [-10.85, -0.007]
        - [-4.93, 0.077]
        - [1.01, 0.495]
        - [3.05, 0.29]
        - [5.04, 0.057]
        - [9.16, 0.008]
        - [11.02, -0.008]
        - [13.02, -0.005]
        - [15.02, -0.004]
        - [-114.53, -0.009]
        - [-111.51, -0.003]
        - [-108.51, 0.006]
        - [-103.55, 0.377]
        - [-102.55, 0.398]
        - [-99.53, 0.171]
        - [-96.5, -0.001]
        - [-95.65, -0.025]
        - [-92.51, -0.003]
        - [-89.52, -0.007]
        - [-88.53, -0.007]
        - [-15.66, -0.004]
        - [-13.74, -0.009]
        - [-11.73, 0.006]
        - [-8.69, -0.001]
        - [-6.71, -0.005]
        - [-1.7, 0.449]
        - [1.41, 0.462]
        - [-14.37, 0.003]
        - [-12.37, -0.004]
        - [-10.39, 0.0]
        - [-8.4, 0.004]
        - [-6.52, -0.005]
        - [-4.36, 0.127]
        - [-2.48, 0.371]
        - [-0.4, 0.467]
        - [1.61, 0.467]
        - [2.64, 0.344]
        - [3.5, 0.227]
        - [4.66, 0.095]
        - [6.6, 0.002]
        - [8.57, -0.007]
        - [9.54, 0.008]
        - [10.59, 0.01]
        - [15.6, 0.002]
        - [-15.15, 0.011]
        - [-12.19, 0.015]
        - [-7.12, -0.001]
        - [-5.23, 0.033]
        - [-3.16, 0.283]
        - [-1.15, 0.491]
        - [4.82, 0.08]
        - [7.8, -0.015]
        - [9.85, -0.002]
        - [13.88, 0.006]
        - [15.82, 0.016]
        - [4.02, 0.177]
        - [6.04, 0.016]
        - [13.93, -0.014]
        - [-112.09, 0.002]
        - [-107.11, 0.067]
        - [-105.03, 0.231]
        - [-103.03, 0.375]
        - [-101.11, 0.3]
        - [-90.12, -0.004]
    - label: "ASAS-SN nights (new)"
      color: "#2563eb"
      style: points
      points:
        - [-7.72, 0.052]
        - [-0.63, 0.478]
        - [2.25, 0.376]
        - [-12.46, 0.005]
        - [-8.45, 0.009]
        - [6.47, -0.01]
        - [10.45, -0.022]
        - [11.73, 0.02]
        - [12.73, 0.005]
        - [15.72, 0.009]
        - [-117.15, -0.033]
        - [-116.07, -0.001]
        - [-115.08, 0.004]
        - [-114.08, -0.004]
        - [-112.09, 0.002]
        - [-111.09, 0.003]
        - [-110.09, 0.0]
        - [-109.09, -0.007]
        - [-108.1, 0.012]
        - [-107.1, 0.054]
        - [-105.11, 0.241]
        - [-103.11, 0.37]
        - [-102.17, 0.378]
        - [-95.16, 0.005]
        - [-94.16, -0.021]
        - [-10.42, -0.048]
        - [-116.15, -0.019]
        - [-113.99, -0.008]
        - [-112.85, 0.016]
        - [-112.05, -0.03]
        - [-109.04, 0.005]
        - [-101.08, 0.291]
        - [-99.95, 0.201]
        - [-97.06, -0.001]
        - [-92.96, -0.031]
        - [-90.11, 0.016]
        - [-89.07, -0.014]
        - [-87.03, -0.036]
        - [13.8, 0.012]
        - [-117.86, -0.052]
        - [-114.66, 0.008]
        - [-111.63, 0.02]
        - [-109.61, 0.0]
        - [-99.74, 0.172]
        - [-93.8, -0.012]
        - [-91.6, -0.013]
        - [-88.77, -0.002]
        - [-87.88, 0.002]
        - [-86.67, -0.042]
        - [-10.99, -0.032]
        - [-9.96, -0.028]
        - [-8.9, 0.026]
        - [-7.0, -0.017]
        - [-2.89, 0.312]
        - [1.2, 0.454]
        - [4.14, 0.147]
        - [5.14, 0.107]
        - [6.54, 0.01]
        - [7.98, -0.048]
        - [8.05, 0.023]
        - [13.07, 0.02]
        - [-115.59, -0.037]
        - [-113.46, -0.006]
        - [-112.41, -0.018]
        - [-109.41, 0.0]
        - [-108.62, -0.061]
        - [-107.61, 0.013]
        - [-106.63, 0.021]
        - [-105.63, 0.157]
        - [-102.63, 0.357]
        - [-101.5, 0.337]
        - [-99.5, 0.167]
        - [-96.35, -0.001]
        - [-94.5, -0.006]
        - [-91.4, -0.015]
        - [-87.36, -0.013]
        - [-14.5, -0.012]
        - [-10.47, -0.032]
        - [-7.56, -0.017]
        - [-4.83, 0.079]
        - [-3.67, 0.228]
        - [0.37, 0.476]
        - [3.48, 0.236]
        - [5.4, 0.027]
        - [15.22, -0.06]
        - [-113.19, -0.002]
        - [-105.21, 0.217]
        - [-15.33, 0.011]
        - [-13.45, -0.027]
        - [-12.43, 0.031]
        - [-10.35, -0.007]
        - [-9.47, 0.052]
        - [-8.31, -0.003]
        - [-6.55, 0.006]
        - [-5.36, 0.043]
        - [-2.39, 0.364]
        - [3.64, 0.196]
        - [5.75, 0.005]
        - [7.74, 0.004]
        - [9.69, -0.003]
        - [10.61, 0.003]
        - [11.53, -0.009]
        - [12.56, 0.03]
        - [-15.15, -0.001]
        - [-6.13, -0.014]
        - [2.82, 0.335]
        - [5.96, 0.001]
        - [8.88, -0.01]
        - [10.75, 0.006]
        - [11.65, 0.001]
        - [14.77, -0.006]
        - [-9.02, -0.021]
        - [-0.89, 0.465]
        - [10.07, 0.006]
        - [12.11, -0.003]
        - [13.12, -0.011]
        - [14.92, -0.036]
        - [-114.01, 0.001]
        - [-111.08, -0.006]
        - [-108.03, 0.009]
        - [-104.08, 0.313]
        - [-103.11, 0.374]
        - [-102.1, 0.383]
        - [-94.13, -0.009]
        - [-90.15, -0.022]
        - [-116.82, 0.025]
        - [-108.76, 0.003]
        - [-106.73, 0.094]
        - [-104.79, 0.283]
        - [-103.83, 0.382]
        - [-101.8, 0.395]
        - [-100.86, 0.309]
        - [-91.83, -0.019]
        - [-89.96, 0.036]
        - [-118.19, 0.022]
        - [-115.54, 0.009]
        - [-112.51, -0.026]
        - [-110.43, 0.021]
        - [-109.6, 0.014]
        - [-106.56, 0.125]
        - [-105.46, 0.194]
        - [-104.49, 0.32]
        - [-103.48, 0.405]
        - [-101.71, 0.391]
        - [-100.67, 0.35]
        - [-97.73, 0.077]
        - [-95.52, 0.019]
        - [-93.62, -0.035]
        - [-92.5, -0.025]
        - [-90.5, 0.004]
        - [-87.65, 0.009]
    - label: "Model, shallower eclipse"
      color: "#111827"
      style: line
      points:
        - [-111.47, 0.0]
        - [-111.19, 0.0]
        - [-110.92, 0.0]
        - [-110.64, 0.0]
        - [-110.37, 0.0]
        - [-110.09, 0.0]
        - [-109.82, 0.0]
        - [-109.54, 0.0]
        - [-109.27, 0.0]
        - [-108.99, 0.0]
        - [-108.72, 0.001]
        - [-108.44, 0.0051]
        - [-108.17, 0.012]
        - [-107.89, 0.0215]
        - [-107.61, 0.0334]
        - [-107.34, 0.0476]
        - [-107.06, 0.064]
        - [-106.79, 0.0825]
        - [-106.51, 0.103]
        - [-106.24, 0.1254]
        - [-105.96, 0.1493]
        - [-105.69, 0.1752]
        - [-105.41, 0.2021]
        - [-105.14, 0.2292]
        - [-104.86, 0.2587]
        - [-104.59, 0.2862]
        - [-104.31, 0.3142]
        - [-104.04, 0.34]
        - [-103.76, 0.3616]
        - [-103.49, 0.3766]
        - [-103.21, 0.3857]
        - [-102.94, 0.3914]
        - [-102.66, 0.3936]
        - [-102.39, 0.3919]
        - [-102.11, 0.3871]
        - [-101.83, 0.3782]
        - [-101.56, 0.3653]
        - [-101.28, 0.3441]
        - [-101.01, 0.3199]
        - [-100.73, 0.2915]
        - [-100.46, 0.2634]
        - [-100.18, 0.2353]
        - [-99.91, 0.2066]
        - [-99.63, 0.1797]
        - [-99.36, 0.1539]
        - [-99.08, 0.1295]
        - [-98.81, 0.1068]
        - [-98.53, 0.0859]
        - [-98.26, 0.067]
        - [-97.98, 0.0503]
        - [-97.71, 0.0358]
        - [-97.43, 0.0234]
        - [-97.16, 0.0136]
        - [-96.88, 0.0062]
        - [-96.61, 0.0015]
        - [-96.33, 0.0]
        - [-96.06, 0.0]
        - [-95.78, 0.0]
        - [-95.5, 0.0]
        - [-95.23, 0.0]
        - [-94.95, 0.0]
        - [-94.68, 0.0]
        - [-94.4, 0.0]
        - [-94.13, 0.0]
        - [-93.85, 0.0]
    - label: "Model, deeper eclipse"
      color: "#111827"
      style: line
      points:
        - [-8.81, 0.0]
        - [-8.53, 0.0]
        - [-8.26, 0.0]
        - [-7.98, 0.0]
        - [-7.71, 0.0]
        - [-7.43, 0.0]
        - [-7.16, 0.0]
        - [-6.88, 0.0]
        - [-6.61, 0.0]
        - [-6.33, 0.0005]
        - [-6.06, 0.0057]
        - [-5.78, 0.0156]
        - [-5.5, 0.0297]
        - [-5.23, 0.0477]
        - [-4.95, 0.0694]
        - [-4.68, 0.0946]
        - [-4.4, 0.1228]
        - [-4.13, 0.1539]
        - [-3.85, 0.1871]
        - [-3.58, 0.2223]
        - [-3.3, 0.2594]
        - [-3.03, 0.2966]
        - [-2.75, 0.3338]
        - [-2.48, 0.3696]
        - [-2.2, 0.403]
        - [-1.93, 0.4323]
        - [-1.65, 0.4561]
        - [-1.38, 0.4727]
        - [-1.1, 0.4807]
        - [-0.83, 0.4811]
        - [-0.55, 0.4811]
        - [-0.28, 0.4811]
        - [0.0, 0.4811]
        - [0.28, 0.4811]
        - [0.55, 0.4811]
        - [0.83, 0.4811]
        - [1.1, 0.4804]
        - [1.38, 0.4717]
        - [1.65, 0.4546]
        - [1.93, 0.4303]
        - [2.2, 0.4006]
        - [2.48, 0.3671]
        - [2.75, 0.331]
        - [3.03, 0.2938]
        - [3.3, 0.2564]
        - [3.58, 0.2197]
        - [3.85, 0.1846]
        - [4.13, 0.1515]
        - [4.4, 0.1205]
        - [4.68, 0.0925]
        - [4.95, 0.0676]
        - [5.23, 0.0461]
        - [5.5, 0.0284]
        - [5.78, 0.0146]
        - [6.06, 0.0051]
        - [6.33, 0.0003]
        - [6.61, 0.0]
        - [6.88, 0.0]
        - [7.16, 0.0]
        - [7.43, 0.0]
        - [7.71, 0.0]
        - [7.98, 0.0]
        - [8.26, 0.0]
        - [8.53, 0.0]
        - [8.81, 0.0]
evidence:
  - label: "Period"
    value: "323.819 +- 0.007 days (Gaia: 323.8 +- 1.7)"
  - label: "Eccentricity"
    value: "0.2920 +- 0.0004 from brightness; 0.289 +- 0.058 from Gaia velocities"
  - label: "Direction of the closest point"
    value: "177.6 +- 1.4 degrees from brightness; 199 +- 13 from Gaia"
  - label: "Forecast test in ASAS-SN"
    value: "Depth 0.985 +- 0.011 times the forecast of a fit without ASAS-SN"
  - label: "Star sizes"
    value: "0.0802 and 0.0498 of the mean distance between the stars"
  - label: "Next total eclipse"
    value: "2027 March 17, 21:20 UTC, +- 0.05 days"
---

The entry finds two eclipses per orbit in ZTF for a star with a known Gaia velocity orbit of 323.8 days. I tested it in two ways. First, I looked for the eclipses in ASAS-SN, a survey the entry does not use. Then I fitted a model of two stars to the brightness only, and compared its orbit with Gaia's.

In this report, A is the deeper eclipse and B is the shallower one.

## Findings

**ASAS-SN sees both eclipses, from 2015 to December 2026.** A period search in ASAS-SN alone, from 60 to 1,500 days, finds 323.83 days as the best one. All 23 nights within 2.5 days of a predicted middle show the dimming. I then fitted the model without ASAS-SN and predicted the 151 ASAS-SN nights near eclipses. The measured depth is 0.985 +- 0.011 times the forecast. The misfit falls from 8,000 (no eclipses) to 147.

| Eclipse | ASAS-SN nights | Measured (mag) | Forecast (mag) |
|---|---|---|---|
| September 2015 (A), before ZTF | 2 | 0.420 +- 0.010 | 0.426 |
| December 2018 (B) | 4 | 0.263 +- 0.010 | 0.268 |
| January 2026 (B) | 5 | 0.284 +- 0.011 | 0.270 |
| December 2026 (B), after the entry's data | 6 | 0.268 +- 0.010 | 0.246 |

These are means over the nights, not depths at the middle.

**Brightness and velocities give the same orbit.** The time between the eclipses and their lengths fix the shape of the orbit. My fit uses no velocities. Gaia's orbit uses no eclipses.

| | From brightness | From Gaia velocities |
|---|---|---|
| Period (days) | 323.819 +- 0.007 | 323.8 +- 1.7 |
| Eccentricity | 0.2920 +- 0.0004 | 0.289 +- 0.058 |
| Direction of the closest point (degrees) | 177.6 +- 1.4 | 199 +- 13 |

Gaia's orbit also gives the times of the eclipses. It misses eclipse B by 1.8 days and A by 2.9 days, with an error of about 8 days. With the two stars swapped it would miss by more than 100 days. So the star that Gaia measured is the one hidden in eclipse B.

**The two stars.** Gaia's star is the larger, cooler and brighter one.

| | Larger star (Gaia's) | Smaller star |
|---|---|---|
| Radius / mean distance | 0.0802 +- 0.0006 | 0.0498 +- 0.0006 |
| Share of the g light | 64% | 36% |
| Share of the r light | 67% | 33% |
| Hidden in | B (0.39 mag in g) | A (0.48 mag in g) |

The smaller star is brighter per area (1.44 times in g, 1.29 times in r), so it is hotter. The orbit is seen at 88.6 +- 0.1 degrees. If the two stars have about 2 suns together, the mean distance is about 250 solar radii, and the stars have about 20 and 12 solar radii. Both are giants, as the entry says.

**The smaller star vanishes completely for two days.** Eclipse A lasts 12.8 days, and it is total for 2.1 +- 0.2 days in the middle. In that time only the larger star is visible. A spectrum then shows it alone, and spectra at other times can be split into the two stars.

| Eclipse | Middle (UTC) | Error |
|---|---|---|
| A (total) | 2027 March 17, 21:20 | 0.05 days |
| B | 2027 October 25, 01:40 | 0.06 days |
| A (total) | 2028 February 4, 17:00 | 0.05 days |
| B | 2028 September 12, 21:20 | 0.07 days |

**Gaia's velocity is probably too small.** Two giants should have nearly equal masses. For equal masses and 2 suns together, the larger star should move at 20.4 km/s. Gaia gives 17.4 +- 0.9 km/s. The second star gives a third of the light and moves the other way, so its lines can pull the measured value down. This supports the entry's warning not to derive masses from the Gaia orbit.

## Controls

- **Wrong times.** With the forecast shifted by 13 to 160 days, every shift fits ASAS-SN worse than no eclipses, by 1,988 or more. The right time is better by 7,852.
- **Shuffled data.** The search signal is 70.6. Five shuffled copies reach at most 39.1.
- **Shorter periods.** At half the period, 29 of the 52 nights close to a predicted middle show no dimming. Other shorter fractions fail in the same way. An automatic table quoted in the entry lists half and one third of the period.
- **Other solutions.** I started the fit from 36 points, with different sizes, tilts and light ratios. The best starts all give the same solution.

## Limits

- The ZTF and Gaia brightness values are the entry's. I did not measure the images again.
- The model has two round stars without spots, and fixed values for the darkening at the edge of the stars. The quoted errors do not include this. The radii and the length of the total part may be off by more than their errors.
- The masses are not measured. The radii in suns depend on the assumed 2 suns.
- Harvard plates (1897 to 1989) do not help. Only two usable plates fall in an eclipse, and with a small change of the period no signal is clearly above that of shuffled data.

## Next steps

- Take a high-resolution spectrum on 17 March 2027, during the total part, and several more along the orbit. Both velocity curves then give both masses and radii directly.
- Add the 2015 eclipse, the period and the eccentricity to the entry.
