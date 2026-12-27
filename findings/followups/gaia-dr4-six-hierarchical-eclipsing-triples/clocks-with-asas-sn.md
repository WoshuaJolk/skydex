---
parent: gaia-dr4-six-hierarchical-eclipsing-triples
id: clocks-with-asas-sn
title: "ASAS-SN extends the eclipse clocks to 2016-2026: one open orbit closes at 5.7 years; TIC 420736997 needs heavier stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry times the eclipses of six triples with TESS alone. ASAS-SN extends the clocks, for most stars from 2016 or 2017 to 2026. The third bodies are confirmed. Most cubic curves of the entry fail outside the TESS years, and real orbits fit."
reproduce:
  command: cd findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn && python3 mc.py && python3 mass.py
  files:
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/entry.py
      label: "Sector means of the entry times; first fits"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/entry.txt
      label: "Output of entry.py"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/get.py
      label: "Download of the ASAS-SN light curves"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/asn.py
      label: "Eclipse clock from ASAS-SN"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/asn.txt
      label: "Output of asn.py: every reading"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/joint.py
      label: "Curves and orbits, TESS with ASAS-SN"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/joint.txt
      label: "Output of joint.py"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/mc.py
      label: "Orbit errors and blind forecasts"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/mc.txt
      label: "Output of mc.py"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/mass.py
      label: "Masses, line-up dates, leftover scatter"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/mass.txt
      label: "Output of mass.py"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/orb.csv
      label: "Gaia DR4 orbits used"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/pts_5310112679343233792.csv
      label: "Clock readings of Gaia DR4 5310112679343233792"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/pts_5289872044643453312.csv
      label: "Clock readings of Gaia DR4 5289872044643453312"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/pts_5242718595136922368.csv
      label: "Clock readings of Gaia DR4 5242718595136922368"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/pts_5515988225810384384.csv
      label: "Clock readings of Gaia DR4 5515988225810384384"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/pts_5238115829002223744.csv
      label: "Clock readings of Gaia DR4 5238115829002223744"
    - path: findings/followups/gaia-dr4-six-hierarchical-eclipsing-triples/code/clocks-with-asas-sn/pts_569333962747278336.csv
      label: "Clock readings of Gaia DR4 569333962747278336"
  data_inputs: "Eclipse times of the entry (TESS QLP); ASAS-SN Sky Patrol V3 light curves (Shappee et al. 2014; Kochanek et al. 2017); Gaia DR4 nss_two_body_orbit"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "TIC 388404465: eclipse late by (minutes)"
  series:
    - label: "TESS (times of the entry)"
      color: "#dc2626"
      style: points
      points:
        - [2019.121, 20.47]
        - [2019.2, 19.74]
        - [2021.146, 9.07]
        - [2021.21, 8.01]
        - [2023.082, 1.43]
        - [2023.153, 2.53]
        - [2025.077, 20.54]
        - [2025.153, 20.38]
        - [2019.125, 22.07]
        - [2019.194, 22.6]
        - [2021.147, 7.3]
        - [2021.21, 8.15]
        - [2023.084, 1.81]
        - [2023.15, 1.82]
        - [2025.076, 19.34]
        - [2025.149, 19.97]
    - label: "ASAS-SN (new)"
      color: "#2563eb"
      style: points
      points:
        - [2016.223, -3.56]
        - [2016.805, -14.15]
        - [2017.056, 52.02]
        - [2017.285, 18.18]
        - [2018.167, 9.79]
        - [2018.845, 16.26]
        - [2019.106, 22.44]
        - [2019.332, 22.6]
        - [2019.852, 18.96]
        - [2020.077, 15.11]
        - [2020.824, 9.63]
        - [2021.103, 6.82]
        - [2021.361, 2.0]
        - [2021.891, -1.63]
        - [2022.106, -6.48]
        - [2022.366, -9.3]
        - [2022.839, 0.03]
        - [2023.089, 5.2]
        - [2023.293, 9.34]
        - [2023.797, 16.69]
        - [2024.106, 15.91]
        - [2024.351, 24.08]
        - [2024.858, 27.43]
        - [2025.13, 14.62]
        - [2025.315, 32.74]
        - [2025.783, 11.07]
        - [2026.038, 26.25]
        - [2026.32, 17.44]
        - [2026.9, 4.84]
    - label: "Orbit, 2,086 days"
      color: "#111827"
      style: line
      points:
        - [2016.031, -0.26]
        - [2016.141, -2.11]
        - [2016.25, -3.87]
        - [2016.36, -5.39]
        - [2016.469, -6.57]
        - [2016.579, -7.31]
        - [2016.688, -7.52]
        - [2016.798, -7.22]
        - [2016.907, -6.43]
        - [2017.017, -4.99]
        - [2017.126, -3.16]
        - [2017.236, -1.17]
        - [2017.345, 0.87]
        - [2017.455, 2.82]
        - [2017.564, 4.75]
        - [2017.674, 6.62]
        - [2017.783, 8.3]
        - [2017.893, 9.93]
        - [2018.002, 11.49]
        - [2018.112, 12.89]
        - [2018.221, 14.14]
        - [2018.331, 15.24]
        - [2018.44, 16.27]
        - [2018.55, 17.13]
        - [2018.659, 17.94]
        - [2018.769, 18.62]
        - [2018.879, 19.21]
        - [2018.988, 19.67]
        - [2019.098, 19.99]
        - [2019.207, 20.23]
        - [2019.317, 20.41]
        - [2019.426, 20.45]
        - [2019.536, 20.46]
        - [2019.645, 20.27]
        - [2019.755, 20.06]
        - [2019.864, 19.74]
        - [2019.974, 19.3]
        - [2020.083, 18.8]
        - [2020.193, 18.19]
        - [2020.302, 17.47]
        - [2020.412, 16.64]
        - [2020.521, 15.71]
        - [2020.631, 14.7]
        - [2020.74, 13.6]
        - [2020.85, 12.41]
        - [2020.959, 11.08]
        - [2021.069, 9.75]
        - [2021.178, 8.22]
        - [2021.288, 6.61]
        - [2021.397, 5.01]
        - [2021.507, 3.29]
        - [2021.616, 1.45]
        - [2021.726, -0.45]
        - [2021.835, -2.19]
        - [2021.945, -3.83]
        - [2022.054, -5.4]
        - [2022.164, -6.64]
        - [2022.273, -7.47]
        - [2022.383, -7.78]
        - [2022.492, -7.39]
        - [2022.602, -6.65]
        - [2022.711, -5.27]
        - [2022.821, -3.42]
        - [2022.931, -1.41]
        - [2023.04, 0.61]
        - [2023.15, 2.66]
        - [2023.259, 4.63]
        - [2023.369, 6.5]
        - [2023.478, 8.23]
        - [2023.588, 9.88]
        - [2023.697, 11.39]
        - [2023.807, 12.78]
        - [2023.916, 14.03]
        - [2024.026, 15.18]
        - [2024.135, 16.22]
        - [2024.245, 17.1]
        - [2024.354, 17.87]
        - [2024.464, 18.53]
        - [2024.573, 19.15]
        - [2024.683, 19.6]
        - [2024.792, 19.96]
        - [2024.902, 20.19]
        - [2025.011, 20.35]
        - [2025.121, 20.46]
        - [2025.23, 20.39]
        - [2025.34, 20.25]
        - [2025.449, 20.0]
        - [2025.559, 19.71]
        - [2025.668, 19.29]
        - [2025.778, 18.79]
        - [2025.887, 18.22]
        - [2025.997, 17.49]
        - [2026.106, 16.7]
        - [2026.216, 15.75]
        - [2026.325, 14.71]
        - [2026.435, 13.54]
        - [2026.544, 12.29]
        - [2026.654, 11.02]
        - [2026.764, 9.69]
        - [2026.873, 8.29]
        - [2026.983, 6.73]
        - [2027.092, 5.02]
        - [2027.202, 3.38]
        - [2027.311, 1.7]
        - [2027.421, -0.02]
        - [2027.53, -1.69]
        - [2027.64, -3.37]
        - [2027.749, -4.92]
        - [2027.859, -6.33]
        - [2027.968, -7.28]
        - [2028.078, -7.44]
        - [2028.187, -7.18]
        - [2028.297, -6.58]
    - label: "Cubic curve from TESS alone"
      color: "#9ca3af"
      style: line
      points:
        - [2016.031, 1.85]
        - [2016.141, 3.95]
        - [2016.25, 5.92]
        - [2016.36, 7.76]
        - [2016.469, 9.47]
        - [2016.579, 11.06]
        - [2016.688, 12.52]
        - [2016.798, 13.87]
        - [2016.907, 15.1]
        - [2017.017, 16.21]
        - [2017.126, 17.22]
        - [2017.236, 18.12]
        - [2017.345, 18.92]
        - [2017.455, 19.62]
        - [2017.564, 20.23]
        - [2017.674, 20.74]
        - [2017.783, 21.16]
        - [2017.893, 21.5]
        - [2018.002, 21.76]
        - [2018.112, 21.93]
        - [2018.221, 22.03]
        - [2018.331, 22.06]
        - [2018.44, 22.02]
        - [2018.55, 21.91]
        - [2018.659, 21.74]
        - [2018.769, 21.52]
        - [2018.879, 21.23]
        - [2018.988, 20.9]
        - [2019.098, 20.51]
        - [2019.207, 20.08]
        - [2019.317, 19.6]
        - [2019.426, 19.09]
        - [2019.536, 18.54]
        - [2019.645, 17.96]
        - [2019.755, 17.35]
        - [2019.864, 16.71]
        - [2019.974, 16.05]
        - [2020.083, 15.37]
        - [2020.193, 14.67]
        - [2020.302, 13.96]
        - [2020.412, 13.25]
        - [2020.521, 12.52]
        - [2020.631, 11.79]
        - [2020.74, 11.07]
        - [2020.85, 10.35]
        - [2020.959, 9.63]
        - [2021.069, 8.93]
        - [2021.178, 8.23]
        - [2021.288, 7.56]
        - [2021.397, 6.91]
        - [2021.507, 6.28]
        - [2021.616, 5.67]
        - [2021.726, 5.1]
        - [2021.835, 4.56]
        - [2021.945, 4.06]
        - [2022.054, 3.6]
        - [2022.164, 3.18]
        - [2022.273, 2.81]
        - [2022.383, 2.49]
        - [2022.492, 2.23]
        - [2022.602, 2.02]
        - [2022.711, 1.87]
        - [2022.821, 1.78]
        - [2022.931, 1.76]
        - [2023.04, 1.81]
        - [2023.15, 1.94]
        - [2023.259, 2.14]
        - [2023.369, 2.42]
        - [2023.478, 2.78]
        - [2023.588, 3.24]
        - [2023.697, 3.78]
        - [2023.807, 4.41]
        - [2023.916, 5.14]
        - [2024.026, 5.98]
        - [2024.135, 6.91]
        - [2024.245, 7.95]
        - [2024.354, 9.11]
        - [2024.464, 10.37]
        - [2024.573, 11.75]
        - [2024.683, 13.25]
        - [2024.792, 14.88]
        - [2024.902, 16.63]
        - [2025.011, 18.51]
        - [2025.121, 20.53]
        - [2025.23, 22.68]
        - [2025.34, 24.97]
        - [2025.449, 27.4]
        - [2025.559, 29.99]
        - [2025.668, 32.72]
        - [2025.778, 35.6]
        - [2025.887, 38.64]
evidence:
  - label: "TIC 388404465"
    value: "Outer orbit 2,086 days (5.5 to 6.0 years); the entry left it open"
  - label: "TIC 371679353"
    value: "About 2,620 days (6.1 to 10.4 years), still loose"
  - label: "Blind forecast, TIC 388404465"
    value: "Last four readings: chi2 13 for the orbit, 947 for the cubic"
  - label: "TIC 420736997, swing of the pair"
    value: "432 +- 37 s; the masses in the entry need 294 s"
  - label: "TIC 420736997, masses"
    value: "Pair 3.4 +- 0.9 and third star 2.7 +- 0.6 suns (entry: 2.46 and 1.33)"
  - label: "TIC 385160546, line-up"
    value: "5 February 2028 +- 45 days (entry: 28 November 2028 +- 135)"
---

The entry finds six eclipsing pairs with a third star. It times their eclipses in TESS data from 2018 to 2025. Two of the outer orbits are known from Gaia. For the other four, Gaia only sees a bend in the path, and the entry describes the clock with a parabola or a cubic curve. I added the ASAS-SN telescopes, which watched all six stars until December 2026, and most of them well before TESS.

## Findings

**The third bodies are real.** In the TESS years, ASAS-SN alone shows the same delays as TESS. The delays go on outside these years.

**Most cubic curves do not hold.** I fitted each curve to the TESS times only, and then compared it with ASAS-SN readings from before and after.

| Star | New readings | Cubic from TESS, chi2 on the new readings | Cubic refitted to all data, chi2 | One orbit for all data, chi2 (degrees of freedom) |
|---|---|---|---|---|
| TIC 385160546 | 10 | 3,140 | 1,219 | 50 (39) |
| TIC 388404465 | 10 | 1,004 | 899 | 74 (37) |
| TIC 371679353 | 9 | 1,059 | 682 | 47 (32) |
| TIC 399770041 | 16 | 365 | 46 | 34 (27) |
| TIC 410452697 | 3 | 12 | 185 | 83 (51) |

The first chi2 does not count the error of the forecast itself, so the refit is the fairer test. In it the cubic fails for the first three stars and is worse than an orbit for TIC 410452697. For TIC 399770041 a new cubic fits almost as well as an orbit; only the old one fails.

This is no surprise: a cubic only describes a part of an orbit. But its numbers (such as +365 s per year cubed for TIC 371679353) should not be used for forecasts.

**One open orbit closes, and one nearly does.**

| Star | Outer period | 95% range | Size of the pair's orbit (light seconds) |
|---|---|---|---|
| TIC 388404465 | 2,086 days | 2,003 to 2,178 | 858 (794 to 934) |
| TIC 371679353 | 2,616 days | 2,240 to 3,807 | 1,059 (994 to 1,221) |
| TIC 410452697 | about 4,200 days | 3,131 and up | open |
| TIC 399770041 | about 4,800 days | 3,045 and up | open |

For TIC 388404465, ASAS-SN covers almost two full orbits, from 2016.2 to 2026.9. The eclipses were early in 2016, late in 2019, early in 2022 and late in 2025. The last reading, in November 2026, shows them moving early again. The entry says that the periods of all four are above 6 to 7 years. This one is 5.7 years. The orbit is stretched (eccentricity about 0.45, 0.3 to 0.8).

**The masses of TIC 420736997 do not fit its clock.** The entry says that the clock agrees with Gaia's orbit of 255 light seconds, and quotes Gaia's masses of 2.46 suns for the pair and 1.33 for the third star. But 255 s is the orbit of the light, not of the pair. The entry's own times give the pair's orbit:

| | Light seconds |
|---|---|
| Pair, from the eclipse times | 432 +- 37 |
| Pair, if Gaia's masses are right | 294 |
| Star that makes the spectral lines, from Gaia's velocity (29.4 +- 3.6 km/s) | 545 +- 65 |

The pair and the lines move in opposite directions. So the lines belong to the third star. The two orbits give masses without any other assumption: 2.7 +- 0.6 suns for the third star and 3.4 +- 0.9 for the pair together. The place of Gaia's light between them means that the third star gives about 70% of the light. The eclipses of the pair are then about three times as deep as they look.

**A better date for TIC 385160546.** The entry expects the pair and the third star to line up on 28 November 2028, give or take 135 days. With ASAS-SN and Gaia's orbit shape together, the pair passes in front of the third star on 5 February 2028, +- 45 days. It passes behind it on 18 March 2030, +- 57 days. The tilt (92.4 +- 0.8 degrees) makes an eclipse possible, but not sure.

## Controls

- **Blind forecast.** I fitted the orbits without the ASAS-SN readings after the summer of 2025 and then predicted them. For TIC 388404465 the four readings give chi2 13 (cubic: 947). For TIC 385160546 they give 7 (cubic: 548). For TIC 371679353 they give 7 (cubic: 9), so there the test decides nothing.
- **Known orbit.** For TIC 385160546 Gaia knows the period (1,365 +- 41 days). The clock alone, without Gaia, gives 1,257 +- 26 days. That is close, but 2.2 standard errors shorter. The line-up dates use both, with 1,282 days as the middle.
- **Clock against velocity.** For TIC 420736997 a free wave through the entry's times finds 409 days by itself. The two Gaia solutions give 404 and 409.
- **Orbit shape.** With the shape of Gaia's velocity orbit the pair's swing is 437 +- 36 s, and with the shape of its sky orbit 377 +- 34 s. Both are above 294.
- **Wrong TESS times.** Some QLP sectors have wrong clocks (14, 15, 80, 99 to 104; see my follow-up on TIC 158631654). The entry uses none of these.

## Limits

- ASAS-SN readings have errors of 2 to 5 minutes, and TESS of about half a minute. The new part rests on the long time, not on precision.
- For TIC 388404465 the ASAS-SN readings scatter more than their errors (chi2 65 for 29). The range of the period includes this.
- My first cut of the ASAS-SN data into fixed 120-day pieces mixed two seasons and hid the early eclipses of 2016. The pieces now end at the gaps between seasons.
- I assumed one third body per star. A fourth one could bend the clocks too.
- The masses of TIC 420736997 use Gaia's velocity orbit, which fits poorly (goodness of fit 4.9), and the light of three stars is blended in its lines. The pair's 432 s does not depend on this.
- I took the TESS times from the entry and did not measure them again. ASAS-SN sees too few eclipses of TIC 420736997 to help.

## Next steps

- Correct the masses of TIC 420736997 in the entry, and give the pair's swing instead of 255 s.
- Time a few eclipses of TIC 388404465 in 2027 and 2028. They should come earlier and earlier until about February 2028.
- Watch TIC 385160546 from December 2027 to April 2028 for an extra eclipse.
