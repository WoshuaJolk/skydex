---
parent: lp-768-113-b
id: gaia-orbit-holds-speeds-support-it-at-two-sigma
title: "LP 768-113 b holds up: the Gaia orbit is real, but the speeds support it at about 2 sigma, not 4.77"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We tested this cold giant with simulated stars and with 48 other red dwarfs. The Gaia signal is not noise. The CARMENES speeds agree with it, but 1 of 68 records of stars without known planets agrees as well. The mass holds, the period is less certain."
reproduce:
  command: cd findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/run.sh
      label: "Runs every test"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/get.py
      label: "Gets the CARMENES speeds of all stars"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/orbit.py
      label: "Orbit tools"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/red.py
      label: "Gaia positions, one per visit"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/gnull.py
      label: "Gaia signal against simulated stars"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/gnull.txt
      label: "Its output"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/post.py
      label: "Orbits from Gaia alone"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/odds.py
      label: "Odds from the speeds"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/odds.txt
      label: "Its output"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/peers.py
      label: "Shared code for other stars"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/peers2.py
      label: "Same test on other red dwarfs"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/peers2.txt
      label: "Its output"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/peers2.csv
      label: "All records"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/hosts.py
      label: "Splits stars with and without known planets"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/hosts.txt
      label: "Its output"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/plant.py
      label: "Planted planets"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/plant.txt
      label: "Its output"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/fore.py
      label: "Final numbers and forecast"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/fore.txt
      label: "Its output"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/p_obs.csv
      label: "Plot: speeds"
    - path: findings/followups/lp-768-113-b/code/gaia-orbit-holds-speeds-support-it-at-two-sigma/p_fore.csv
      label: "Plot: prediction"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive); CARMENES DR1 speeds (GAVO TAP, Ribas et al. 2023); NASA Exoplanet Archive"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Speed relative to autumn 2017 (m/s)"
  series:
    - label: "CARMENES speeds"
      color: "#2855A7"
      style: points
      points:
        - [2016.649, 30.2]
        - [2016.696, 10.8]
        - [2016.789, 14.4]
        - [2016.791, 2.9]
        - [2016.794, 7.9]
        - [2016.87, 12.2]
        - [2016.999, 17.4]
        - [2017.004, -5.4]
        - [2017.026, -6.4]
        - [2017.624, 2.8]
        - [2017.638, -4.1]
        - [2017.64, 0.7]
        - [2017.646, -4.5]
        - [2017.649, -1.2]
        - [2017.755, 2.3]
        - [2017.766, 3.7]
        - [2017.807, 6.5]
        - [2017.813, -4.1]
        - [2017.821, -0.9]
        - [2017.826, 1.1]
        - [2017.832, 0.8]
        - [2017.837, -0.0]
        - [2017.853, -0.5]
        - [2020.818, 15.4]
    - label: "Gaia orbit after the speeds (middle value)"
      color: "#C2410C"
      style: line
      points:
        - [2016.5, 16.99]
        - [2016.75, 12.32]
        - [2017.0, 6.32]
        - [2017.25, 2.32]
        - [2017.5, 0.15]
        - [2017.75, -0.07]
        - [2018.0, 0.91]
        - [2018.25, 2.55]
        - [2018.5, 4.61]
        - [2018.75, 6.9]
        - [2019.0, 9.34]
        - [2019.25, 11.86]
        - [2019.5, 14.19]
        - [2019.75, 15.97]
        - [2020.0, 16.96]
        - [2020.25, 16.65]
        - [2020.5, 15.03]
        - [2020.75, 12.36]
        - [2021.0, 8.42]
        - [2021.25, 4.39]
        - [2021.5, 1.37]
        - [2021.75, 0.95]
        - [2022.0, 1.75]
        - [2022.25, 3.1]
        - [2022.5, 4.82]
        - [2022.75, 6.34]
        - [2023.0, 8.43]
        - [2023.25, 10.6]
        - [2023.5, 12.49]
        - [2023.75, 14.09]
        - [2024.0, 14.45]
        - [2024.25, 13.88]
        - [2024.5, 12.45]
        - [2024.75, 10.49]
        - [2025.0, 7.73]
        - [2025.25, 5.55]
        - [2025.5, 4.1]
        - [2025.75, 3.5]
        - [2026.0, 4.14]
        - [2026.25, 5.21]
        - [2026.5, 6.74]
        - [2026.75, 8.3]
        - [2027.0, 9.76]
        - [2027.25, 10.62]
        - [2027.5, 11.61]
        - [2027.75, 12.6]
        - [2028.0, 12.56]
        - [2028.25, 12.05]
        - [2028.5, 10.5]
        - [2028.75, 9.09]
        - [2029.0, 7.65]
        - [2029.25, 5.89]
        - [2029.5, 5.1]
        - [2029.75, 4.98]
        - [2030.0, 5.35]
evidence:
  - label: "Gaia signal in simulated stars without a planet"
    value: "0 of 60,000 as good"
  - label: "ln odds from 24 speeds"
    value: "4.6 for the planet, 6.4 for the node of the entry"
  - label: "Other red dwarfs without a known planet that agree as well"
    value: "1 of 68 records (22 stars)"
  - label: "Planted planets that agree as well"
    value: "44%"
  - label: "Mass"
    value: "0.27 (0.21 to 0.36) Jupiter masses; entry 0.287"
  - label: "Forecast for late 2027"
    value: "12 (3 to 19) m/s above autumn 2017"
---

## Findings

**LP 768-113 b passes our test: the Gaia orbit is real, and the CARMENES speeds agree with it. But the agreement of the speeds is worth about 1 to 2% chance, not 4.77 sigma.**

**1. The Gaia signal is not noise.** We searched circular orbits from 700 to 4000 days in the 60 Gaia visits, and did the same with simulated stars without a planet.

| Simulated star | Gain of the best orbit in chi-square, highest of 20,000 | LP 768-113 |
|---|---|---|
| Moves in a straight line | 30.5 | 90.1 |
| Bends slowly | 23.7 | 37.9 |
| Bends, and the bend changes | 17.7 | 18.4 |

None of the 60,000 simulated stars does as well. The best period is 1371 days (chi-square 54 for 60 visits). This uses 0.035 mas of extra noise per visit, the value that the orbit fit itself asks for. The simulations use the same noise.

**2. The speeds agree with the Gaia orbit.** We took 12,000 orbits that fit the Gaia data alone. Each one predicts the speeds, with nothing to adjust but the zero point and the extra noise. Gaia alone cannot tell the two ends of the orbit apart (the node), so half of the orbits predict the opposite speeds.

| Noise in the speeds | ln odds, planet against no planet | ln odds, node of the entry against the opposite node |
|---|---|---|
| Independent | 4.6 | 6.4 |
| Half of it lasts about 10 days | 2.6 | 5.4 |
| Nearly all of it lasts about 10 days | 0.9 | 3.7 |
| Independent, with bisector slope | 6.1 | 6.8 |
| Independent, with H-alpha slope | 3.3 | 5.9 |
| Independent, without the 2020 speed | 4.3 | 6.2 |

All versions prefer the planet and the node of the entry. The size depends on the noise. The star turns in 5 to 8 days and is active, so noise that lasts for days is likely.

**3. How often does another star agree by accident?** 22 of the 24 speeds are from two seasons, 2016–17 and 2017. The signal is mostly one step: the mean speed is 7.3 m/s in the first season and −1.9 m/s in the second. Spots can also make a step. So we tested the same orbits on other red dwarfs of the CARMENES survey, with the same code. We moved each record in time to match the dates, and scaled its scatter to 8.7 m/s.

| Group | Records | Planet and node odds both as high as LP 768-113 |
|---|---|---|
| 22 stars without a known planet | 68 | 1 (1.5%) |
| 26 stars with a known planet | 78 | 4 |
| Planet of the Gaia kind added to the first group | 110 | 44% |

This is the real strength of the speeds: a planet gives such a result in 44% of cases, other red dwarfs in about 1.5%. The one accidental case is HD 36395 (GJ 205). The four records in the second group come from three stars, GJ 849, TYC 2187-512-1 and GJ 9773. All three have a giant planet with a period of 690 to 2970 days, so the test finds real cold planets.

A chance of 1.5% is about 2.2 sigma. The 4.77 sigma of the entry holds only if each speed has independent noise.

## The planet after our test

| Quantity | Ours (95% range) | Entry, circular |
|---|---|---|
| Mass (Jupiter masses) | 0.27 (0.21 to 0.36) | 0.287 ± 0.036 |
| Period (days) | 1505 (1257 to 2464) | 1380 ± 138 |
| Eccentricity | 0.29 (0.02 to 0.65) | 0 |
| Inclination (degrees) | 120 (103 to 146) | 116 ± 7 |

The mass agrees. The period is less certain than the entry says, with a long tail to higher values, because we leave the shape of the orbit free. With noise that lasts for days the period reaches 3018 days.

## Limits

- The 68 records are not independent: they come from 22 stars, with up to three time shifts each and a mirror image of each record. By stars, the count is 1 of 22.
- Few stars are as active as LP 768-113. Only 5 stars in the test have strong H-alpha (0 of 14 records reach its odds). For such stars the chance could be higher or lower.
- Some stars in the first group may have planets that nobody has found. This would make the true accident rate lower.
- Four of the 28 speeds have no drift correction. We left them out, as the entry did.
- Our first comparison used only stars seen on the same dates. It had eight stars with similar scatter, too few to say anything. This is why we moved the records in time.

## Next steps

- New speeds decide. Compared with autumn 2017, the speed should be higher by 12 (3 to 19) m/s from late 2027 to early 2028. Ten nights spread over two months would average out the spots.
- Quote the speed support as about 2 sigma until then. The case for the planet rests on Gaia.
- The same peer test would suit other entries that lock a Gaia orbit with few speeds of an active star.
