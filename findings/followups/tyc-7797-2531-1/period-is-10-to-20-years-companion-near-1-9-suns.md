---
parent: tyc-7797-2531-1
id: period-is-10-to-20-years-companion-near-1-9-suns
title: "The orbit takes 10 to 20 years and the companion has about 1.9 suns if dark"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We fitted the raw Gaia data again and added a position from 1998. The entry holds. The period is 13 years (95%: 9.6 to 19.7) and a dark companion has 1.86 suns (1.60 to 2.17). A pair of ordinary stars still fits."
reproduce:
  command: cd findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/run.sh
      label: "Runs every test"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/quad.py
      label: "Helper"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/lit.py
      label: "Helper: companions that shine"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/cal.py
      label: "UCAC5 against Gaia for stars around this one"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/cal.txt
      label: "Its output"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/fit1.py
      label: "First fit, Gaia only"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/fit1.txt
      label: "Its output"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/walk.py
      label: "All orbits that fit, with the 1998 position"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/old.py
      label: "Period scan with and without the 1998 position"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/old.txt
      label: "Its output"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/check.py
      label: "Star masses, long periods, planted orbits, speeds to come"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/check.txt
      label: "Its output"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/curve.csv
      label: "Curve of the plot"
    - path: findings/followups/tyc-7797-2531-1/code/period-is-10-to-20-years-companion-near-1-9-suns/speeds.csv
      label: "Speeds of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds and source table; UCAC5; Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Speed (km/s)"
  series:
    - label: "Gaia speeds"
      color: "#2855A7"
      style: points
      points:
        - [2014.659, 14.08]
        - [2015.003, 9.87]
        - [2015.063, 12.61]
        - [2015.143, 11.71]
        - [2015.487, 12.39]
        - [2015.487, 11.32]
        - [2015.638, 13.35]
        - [2016.03, 12.42]
        - [2016.172, 15.34]
        - [2016.517, 13.02]
        - [2016.938, 16.86]
        - [2016.939, 16.21]
        - [2016.939, 17.73]
        - [2016.939, 16.42]
        - [2016.94, 18.72]
        - [2016.94, 18.41]
        - [2016.941, 16.56]
        - [2016.942, 17.06]
        - [2017.199, 19.27]
        - [2017.548, 20.99]
        - [2017.548, 22.38]
        - [2017.642, 20.69]
        - [2018.186, 27.76]
        - [2018.187, 27.32]
        - [2018.435, 28.69]
        - [2018.435, 29.25]
        - [2018.436, 30.44]
        - [2018.436, 29.69]
        - [2018.578, 32.82]
        - [2018.977, 34.93]
        - [2019.114, 35.04]
        - [2019.459, 33.97]
        - [2019.517, 33.42]
        - [2019.623, 34.92]
        - [2019.964, 32.5]
    - label: "Middle of the orbits that fit"
      color: "#C2410C"
      style: line
      points:
        - [2014.4, 11.28]
        - [2014.6, 11.32]
        - [2014.8, 11.4]
        - [2015.0, 11.54]
        - [2015.2, 11.74]
        - [2015.4, 12.01]
        - [2015.6, 12.34]
        - [2015.8, 12.75]
        - [2016.0, 13.24]
        - [2016.2, 13.83]
        - [2016.4, 14.53]
        - [2016.6, 15.36]
        - [2016.8, 16.33]
        - [2017.0, 17.45]
        - [2017.2, 18.75]
        - [2017.4, 20.22]
        - [2017.6, 21.87]
        - [2017.8, 23.66]
        - [2018.0, 25.57]
        - [2018.2, 27.55]
        - [2018.4, 29.47]
        - [2018.6, 31.23]
        - [2018.8, 32.72]
        - [2019.0, 33.79]
        - [2019.2, 34.41]
        - [2019.4, 34.58]
        - [2019.6, 34.34]
        - [2019.8, 33.75]
        - [2020.0, 32.91]
        - [2020.2, 31.9]
        - [2020.4, 30.81]
        - [2020.6, 29.7]
        - [2020.8, 28.57]
        - [2021.0, 27.45]
        - [2021.2, 26.36]
        - [2021.4, 25.33]
        - [2021.6, 24.33]
        - [2021.8, 23.38]
        - [2022.0, 22.48]
        - [2022.2, 21.62]
        - [2022.4, 20.8]
        - [2022.6, 20.05]
        - [2022.8, 19.34]
        - [2023.0, 18.65]
        - [2023.2, 18.01]
        - [2023.4, 17.4]
        - [2023.6, 16.83]
        - [2023.8, 16.29]
        - [2024.0, 15.78]
        - [2024.2, 15.29]
        - [2024.4, 14.83]
        - [2024.6, 14.39]
        - [2024.8, 14.0]
        - [2025.0, 13.64]
        - [2025.2, 13.29]
        - [2025.4, 13.0]
        - [2025.6, 12.78]
        - [2025.8, 12.63]
        - [2026.0, 12.48]
        - [2026.2, 12.34]
        - [2026.4, 12.3]
        - [2026.6, 12.31]
        - [2026.8, 12.39]
        - [2027.0, 12.45]
        - [2027.2, 12.46]
        - [2027.4, 12.44]
        - [2027.6, 12.45]
        - [2027.8, 12.48]
        - [2028.0, 12.51]
        - [2028.2, 12.58]
        - [2028.4, 12.69]
        - [2028.6, 12.88]
        - [2028.8, 13.0]
        - [2029.0, 13.24]
        - [2029.2, 13.48]
        - [2029.4, 13.78]
        - [2029.6, 14.25]
        - [2029.8, 14.82]
        - [2030.0, 15.68]
        - [2030.2, 16.71]
        - [2030.4, 17.89]
        - [2030.6, 19.26]
        - [2030.8, 20.64]
        - [2031.0, 21.49]
        - [2031.2, 22.35]
        - [2031.4, 23.82]
        - [2031.6, 24.09]
        - [2031.8, 24.68]
        - [2032.0, 24.54]
        - [2032.2, 24.68]
        - [2032.4, 24.29]
        - [2032.6, 23.92]
        - [2032.8, 23.19]
        - [2033.0, 22.78]
    - label: "Low edge (68%)"
      color: "#9CA3AF"
      style: line
      points:
        - [2014.4, 11.09]
        - [2014.6, 11.13]
        - [2014.8, 11.22]
        - [2015.0, 11.37]
        - [2015.2, 11.56]
        - [2015.4, 11.83]
        - [2015.6, 12.18]
        - [2015.8, 12.59]
        - [2016.0, 13.09]
        - [2016.2, 13.69]
        - [2016.4, 14.37]
        - [2016.6, 15.18]
        - [2016.8, 16.12]
        - [2017.0, 17.24]
        - [2017.2, 18.5]
        - [2017.4, 19.97]
        - [2017.6, 21.65]
        - [2017.8, 23.48]
        - [2018.0, 25.43]
        - [2018.2, 27.37]
        - [2018.4, 29.25]
        - [2018.6, 30.97]
        - [2018.8, 32.44]
        - [2019.0, 33.53]
        - [2019.2, 34.18]
        - [2019.4, 34.35]
        - [2019.6, 34.09]
        - [2019.8, 33.46]
        - [2020.0, 32.51]
        - [2020.2, 31.38]
        - [2020.4, 30.05]
        - [2020.6, 28.63]
        - [2020.8, 27.2]
        - [2021.0, 25.78]
        - [2021.2, 24.42]
        - [2021.4, 23.12]
        - [2021.6, 21.88]
        - [2021.8, 20.73]
        - [2022.0, 19.66]
        - [2022.2, 18.67]
        - [2022.4, 17.77]
        - [2022.6, 16.96]
        - [2022.8, 16.2]
        - [2023.0, 15.47]
        - [2023.2, 14.8]
        - [2023.4, 14.21]
        - [2023.6, 13.69]
        - [2023.8, 13.21]
        - [2024.0, 12.79]
        - [2024.2, 12.41]
        - [2024.4, 12.08]
        - [2024.6, 11.81]
        - [2024.8, 11.64]
        - [2025.0, 11.55]
        - [2025.2, 11.53]
        - [2025.4, 11.48]
        - [2025.6, 11.46]
        - [2025.8, 11.49]
        - [2026.0, 11.5]
        - [2026.2, 11.5]
        - [2026.4, 11.49]
        - [2026.6, 11.44]
        - [2026.8, 11.39]
        - [2027.0, 11.35]
        - [2027.2, 11.33]
        - [2027.4, 11.33]
        - [2027.6, 11.31]
        - [2027.8, 11.32]
        - [2028.0, 11.32]
        - [2028.2, 11.36]
        - [2028.4, 11.4]
        - [2028.6, 11.45]
        - [2028.8, 11.47]
        - [2029.0, 11.5]
        - [2029.2, 11.53]
        - [2029.4, 11.58]
        - [2029.6, 11.59]
        - [2029.8, 11.57]
        - [2030.0, 11.61]
        - [2030.2, 11.63]
        - [2030.4, 11.66]
        - [2030.6, 11.71]
        - [2030.8, 11.75]
        - [2031.0, 11.76]
        - [2031.2, 11.83]
        - [2031.4, 11.87]
        - [2031.6, 11.96]
        - [2031.8, 12.1]
        - [2032.0, 12.26]
        - [2032.2, 12.53]
        - [2032.4, 12.79]
        - [2032.6, 12.86]
        - [2032.8, 12.85]
        - [2033.0, 12.67]
    - label: "High edge (68%)"
      color: "#9CA3AF"
      style: line
      points:
        - [2014.4, 11.44]
        - [2014.6, 11.48]
        - [2014.8, 11.57]
        - [2015.0, 11.72]
        - [2015.2, 11.91]
        - [2015.4, 12.17]
        - [2015.6, 12.49]
        - [2015.8, 12.89]
        - [2016.0, 13.4]
        - [2016.2, 14.0]
        - [2016.4, 14.73]
        - [2016.6, 15.58]
        - [2016.8, 16.58]
        - [2017.0, 17.72]
        - [2017.2, 19.02]
        - [2017.4, 20.47]
        - [2017.6, 22.08]
        - [2017.8, 23.84]
        - [2018.0, 25.73]
        - [2018.2, 27.7]
        - [2018.4, 29.69]
        - [2018.6, 31.49]
        - [2018.8, 32.97]
        - [2019.0, 34.02]
        - [2019.2, 34.64]
        - [2019.4, 34.83]
        - [2019.6, 34.61]
        - [2019.8, 34.08]
        - [2020.0, 33.35]
        - [2020.2, 32.47]
        - [2020.4, 31.54]
        - [2020.6, 30.58]
        - [2020.8, 29.65]
        - [2021.0, 28.71]
        - [2021.2, 27.81]
        - [2021.4, 26.92]
        - [2021.6, 26.1]
        - [2021.8, 25.32]
        - [2022.0, 24.57]
        - [2022.2, 23.89]
        - [2022.4, 23.21]
        - [2022.6, 22.57]
        - [2022.8, 21.96]
        - [2023.0, 21.38]
        - [2023.2, 20.82]
        - [2023.4, 20.28]
        - [2023.6, 19.78]
        - [2023.8, 19.28]
        - [2024.0, 18.82]
        - [2024.2, 18.37]
        - [2024.4, 17.94]
        - [2024.6, 17.53]
        - [2024.8, 17.15]
        - [2025.0, 16.77]
        - [2025.2, 16.41]
        - [2025.4, 16.07]
        - [2025.6, 15.73]
        - [2025.8, 15.41]
        - [2026.0, 15.22]
        - [2026.2, 15.08]
        - [2026.4, 15.07]
        - [2026.6, 15.02]
        - [2026.8, 14.97]
        - [2027.0, 14.94]
        - [2027.2, 15.19]
        - [2027.4, 15.34]
        - [2027.6, 15.66]
        - [2027.8, 16.46]
        - [2028.0, 17.41]
        - [2028.2, 18.65]
        - [2028.4, 20.06]
        - [2028.6, 21.62]
        - [2028.8, 23.32]
        - [2029.0, 25.14]
        - [2029.2, 27.03]
        - [2029.4, 28.91]
        - [2029.6, 30.5]
        - [2029.8, 31.3]
        - [2030.0, 31.82]
        - [2030.2, 32.52]
        - [2030.4, 32.91]
        - [2030.6, 32.85]
        - [2030.8, 32.94]
        - [2031.0, 32.71]
        - [2031.2, 32.44]
        - [2031.4, 32.36]
        - [2031.6, 32.77]
        - [2031.8, 32.95]
        - [2032.0, 33.2]
        - [2032.2, 33.35]
        - [2032.4, 33.63]
        - [2032.6, 33.37]
        - [2032.8, 33.4]
        - [2033.0, 33.26]
evidence:
  - label: "Companion, if dark"
    value: "1.86 suns (68%: 1.60 to 2.17) for a giant of 1.23 +- 0.35"
  - label: "Period"
    value: "13.1 years (95%: 9.6 to 19.7); no upper limit in the entry"
  - label: "Orbit of 30 years"
    value: "chi2 worse by 10.5"
  - label: "Motion since 1998 (UCAC5)"
    value: "agrees with the orbit, does not choose the period"
  - label: "Two equal normal stars against dark"
    value: "chi2 better by 0.8, no difference"
---

## Findings

The entry holds, and the orbit can be pinned down better than it says. We fitted the raw Gaia passes and speeds again with our own code. We also added a position from 1998, sixteen years before Gaia started.

| | This audit | Entry |
|---|---|---|
| Period (years) | 13.1 (10.9 to 16.0) | best 10.8, no upper limit |
| 95% range of the period | 9.6 to 19.7 | longer than 7.2 |
| Companion, if dark (suns) | 1.86 (1.60 to 2.17) | at least 1.2; best about 1.7 |
| 95% range of the companion | 1.38 to 2.44 | |
| Tilt (degrees) | 98 | 98.6 |

**Very long orbits are ruled out by simple physics.** The entry leaves the long end open, because it lets the sky orbit and the speed orbit have any size. But the light we see cannot move further than the giant itself. With that rule, long orbits fit badly:

| Period (years) | Cost with the rule (chi2) | Cost without it |
|---|---|---|
| 10 | 0 | 0 |
| 13.4 | +0.7 | +0.7 |
| 20 | +5.0 | +3.9 |
| 30 | +11.6 | +6.9 |
| 60 | +21.5 | +10.1 |

The entry used the rule for its mass floor of 1.54 suns, but not for the period.

**The companion is heavier than the giant, whatever the giant weighs.** This rules out one normal star: it would have become a giant first.

| Giant (suns) | 0.6 | 0.8 | 1.0 | 1.23 | 1.5 | 1.9 | 2.6 |
|---|---|---|---|---|---|---|---|
| Companion (suns) | 1.40 | 1.56 | 1.71 | 1.87 | 2.05 | 2.29 | 2.66 |

At 1.3 to 1.4 suns or more, a single white dwarf only fits if the giant is very light. These still fit as well as one dark object:

| Companion | chi2 against dark |
|---|---|
| Two equal normal stars | −0.8 |
| White dwarf of 0.6 suns with a normal star | −1.3 |
| White dwarf of 1.0 suns with a normal star | −0.3 |

So nothing here asks for a neutron star. The entry says the same.

## How we did it

**Orbit.** We used 54 Gaia passes and 35 Gaia speeds. For the giant we took 1.23 ± 0.35 suns, the middle of the entry's six estimates. The ranges above include this uncertainty.

**Position of 1998.** The UCAC5 catalogue combines a ground position from 1998.5 with Gaia's first position of 2015.0. The mean motion between the two dates depends on the orbit, because the giant swings by about 2 mas per year.

| Motion 1998.5 to 2015 (mas per year) | East | North |
|---|---|---|
| Seen by UCAC5 | −15.1 ± 0.55 | +1.4 ± 0.45 |
| Expected from the 13-year orbit | −14.5 | +1.7 |

The two agree. But this check is weak: orbits of 10 to 200 years all predict almost the same motion, within 0.7 mas per year. The old position therefore supports the orbit without choosing the period. Without it we get 14.5 years and 1.91 suns.

## Controls

- UCAC5 against Gaia for 169 stars of similar brightness around this one: no offset (−0.04 and 0.00 mas per year) and a scatter of 0.51 and 0.42. We used these scatters, not the listed errors of 1.0.
- Planted orbits, 54 for each period:

| Planted period | Found (68%) | 30 years fits as badly as in the real data |
|---|---|---|
| 10.0 | 9.1 to 11.2 | 98% |
| 13.4 | 11.4 to 15.8 | 39% |
| 30.0 | 20.4 to 44.9 | 0% |

  If the orbit were really 30 years long, we would not see what we see.
- Our first run gave a range for the companion that was too narrow (1.72 to 2.00), because the search started with almost the same giant mass everywhere. We started it again with the full spread of giant masses.

## Limits

- Gaia saw less than half of the orbit. The period rests on the bend in the last third of the data, as the entry also found.
- The mass of the giant is the largest uncertainty. Gaia's own estimates are 1.73 and 1.91 suns, higher than the 1.23 we took over from the entry. They would give a companion of about 2.2 to 2.3 suns.
- We found no older speeds of this star in RAVE or GALAH.

## Next steps

1. **One speed in 2028 or 2029 would tell a short orbit from a long one.** In early 2027 the difference is still small: about 17 km/s if the period is below 11 years and 14 km/s if it is above 16 years (all orbits, 68%: 11 to 15). In early 2029 we expect about 33 km/s if the period is below 11 years, and about 12 km/s if it is above 16 years.
2. A sharp spectrum with good signal in the blue, to look for the lines of one or two normal stars.
