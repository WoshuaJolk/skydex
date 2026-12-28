---
parent: hd-221202-eclipses-returning
id: own-three-star-fit-and-old-light
title: "HD 221202: my own three-star fit agrees, and old images from 2001 to 2009 show the last cycle"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "I fitted the eclipse times and depths with my own three-star code. It gives the same third star, the same 67.4 days and the same forecast for 2027. Single ASAS images from 2001 to 2009 fit the earlier fade well. The bright star with a Gaia orbit is not the eclipsing one."
reproduce:
  command: cd findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light && sh run.sh
  files:
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/run.sh
      label: "Runs everything"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/orbit.c
      label: "Three-body motion and star discs"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/tri.py
      label: "Python side of orbit.c"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/fit.py
      label: "Model and residuals"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/lm.py
      label: "Least squares"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/gscan.py
      label: "Scan for starting points"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/starts.txt
      label: "Best starting points of the scan"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/var.py
      label: "Fits under different assumptions"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/var.txt
      label: "Output of var.py"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/var.json
      label: "Solutions of var.py"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/var2.py
      label: "Blind fits, Gaia swing, refits with noise"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/var2.txt
      label: "Output of var2.py"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/var2.json
      label: "Solutions of var2.py"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/a3.py
      label: "Reads ASAS-3 files"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/a3test.py
      label: "ASAS-3 test"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/a3test.txt
      label: "Output of a3test.py"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/hiptest.py
      label: "Hipparcos test and ASAS image list"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/hiptest.txt
      label: "Output of hiptest.py"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/hip2.py
      label: "Hipparcos against every solution"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/hip2.txt
      label: "Output of hip2.py"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/geo.py
      label: "Orbit sizes, dates, the visual pair"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/geo.txt
      label: "Output of geo.py"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/plotdata.py
      label: "Plot data"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/asas_dips.csv
      label: "ASAS images near eclipses"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/asas3.txt
      label: "ASAS-3 readings"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/hipparcos.txt
      label: "Hipparcos readings"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/gaia_dr4.csv
      label: "Gaia DR4 values of both stars"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/eclipse_times.csv
      label: "84 eclipse times of the entry"
    - path: findings/followups/hd-221202-eclipses-returning/code/own-three-star-fit-and-old-light/tess_depths.csv
      label: "TESS depths of the entry"
  data_inputs: "Eclipse times and TESS depths from the entry; ASAS-3 V light (Pojmanski 2002); Hipparcos epoch photometry of HIP 116066; Gaia DR4 and DR3 source tables; Gaia DR4 two-body orbits"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Main eclipse depth (% of all light)"
  series:
    - label: "Own three-star fit (TESS only)"
      color: "#2563eb"
      style: line
      points:
        - [1999.35, 6.45]
        - [1999.7, 6.45]
        - [2000.05, 6.43]
        - [2000.4, 6.39]
        - [2000.75, 6.29]
        - [2001.1, 6.05]
        - [2001.45, 5.4]
        - [2001.8, 4.57]
        - [2002.15, 3.7]
        - [2002.5, 2.91]
        - [2002.85, 2.21]
        - [2003.2, 1.65]
        - [2003.55, 1.24]
        - [2003.9, 0.96]
        - [2004.25, 0.82]
        - [2004.6, 0.8]
        - [2004.95, 0.9]
        - [2005.3, 1.11]
        - [2005.65, 1.46]
        - [2006.0, 1.96]
        - [2006.35, 2.6]
        - [2006.7, 3.38]
        - [2007.05, 4.23]
        - [2007.4, 5.07]
        - [2007.75, 5.82]
        - [2008.1, 6.22]
        - [2008.45, 6.36]
        - [2008.8, 6.42]
        - [2009.15, 6.45]
        - [2009.5, 6.45]
        - [2009.85, 6.45]
        - [2010.2, 6.45]
        - [2010.55, 6.43]
        - [2010.9, 6.37]
        - [2011.25, 6.25]
        - [2011.6, 5.9]
        - [2011.95, 5.18]
        - [2012.3, 4.33]
        - [2012.65, 3.51]
        - [2013.0, 2.72]
        - [2013.35, 2.06]
        - [2013.7, 1.54]
        - [2014.05, 1.15]
        - [2014.4, 0.92]
        - [2014.75, 0.82]
        - [2015.1, 0.84]
        - [2015.45, 0.95]
        - [2015.8, 1.2]
        - [2016.15, 1.59]
        - [2016.5, 2.13]
        - [2016.85, 2.83]
        - [2017.2, 3.62]
        - [2017.55, 4.47]
        - [2017.9, 5.3]
        - [2018.25, 5.97]
        - [2018.6, 6.27]
        - [2018.95, 6.38]
        - [2019.3, 6.43]
        - [2019.65, 6.45]
        - [2020.0, 6.45]
        - [2020.35, 6.45]
        - [2020.7, 6.44]
        - [2021.05, 6.42]
        - [2021.4, 6.35]
        - [2021.75, 6.19]
        - [2022.1, 5.71]
        - [2022.45, 4.93]
        - [2022.8, 4.09]
        - [2023.15, 3.26]
        - [2023.5, 2.48]
        - [2023.85, 1.86]
        - [2024.2, 1.37]
        - [2024.55, 1.05]
        - [2024.9, 0.86]
        - [2025.25, 0.79]
        - [2025.6, 0.82]
        - [2025.95, 0.97]
        - [2026.3, 1.26]
        - [2026.65, 1.7]
        - [2027.0, 2.3]
        - [2027.35, 3.01]
        - [2027.7, 3.82]
        - [2028.05, 4.68]
        - [2028.4, 5.49]
        - [2028.75, 6.1]
        - [2029.1, 6.32]
        - [2029.45, 6.4]
        - [2029.8, 6.44]
        - [2030.15, 6.45]
        - [2030.5, 6.45]
    - label: "TESS (entry)"
      color: "#f59e0b"
      style: points
      points:
        - [2018.604, 6.3001, 0.0142]
        - [2019.505, 6.4177, 0.014]
        - [2020.543, 6.41, 0.0103]
        - [2020.614, 6.4815, 0.0091]
        - [2023.534, 2.4207, 0.0083]
        - [2023.61, 2.2963, 0.0068]
        - [2025.527, 0.811, 0.0071]
        - [2025.598, 0.8135, 0.0084]
        - [2026.268, 1.2535, 0.0121]
        - [2026.338, 1.2866, 0.0085]
    - label: "ASAS single images, not used in the fit"
      color: "#6b7280"
      style: points
      points:
        - [2001.6, 4.77, 0.84]
        - [2003.9, 0.84, 0.58]
        - [2008.0, 4.84, 0.45]
evidence:
  - label: "Third star, own fit"
    value: "Mean period 67.43 days, 0.24 of the pair's mass, tilt about 3 degrees"
  - label: "Tilt cycle"
    value: "10.4 years (entry: 10.6)"
  - label: "Main eclipse, early January 2027"
    value: "2.3 +- 0.1% (entry: 2.3 to 2.4%)"
  - label: "Main eclipse, mid-2027"
    value: "3.35 +- 0.15% (entry: 3.0 to 3.5%)"
  - label: "ASAS 2001 to 2009, size of the forecast dips"
    value: "0.84 +- 0.07; moved clocks scatter by 0.10 around zero"
  - label: "Swing from Gaia's 1562-day orbit in the eclipse times"
    value: "-0.03 +- 0.03 of the expected size: absent"
  - label: "Hipparcos 1989 to 1993"
    value: "Mild conflict stays; it comes from one image"
---

The entry says that an unseen third star tips the orbit of this eclipsing pair, so the eclipses fade and return. This rests on one three-star model. I wrote my own model and fitted it to the entry's 84 eclipse times and 20 depths. Then I tested it on old light that was not in the fit.

## Findings

**My own fit finds the same system.** It uses separate code: the motion of three stars, step by step, and star discs with dark edges.

| | Own fit | Entry |
|---|---|---|
| Mean period of the third star | 67.43 days | 67.4 days |
| Mass of the third star | 0.27 to 0.38 Msun, for pairs of 1.1 to 1.55 Msun | 0.27 to 0.43 Msun |
| Tilt between the orbits | 2.8 to 3.1 degrees | about 2.7 degrees |
| Cycle of the depth | 10.4 years | 10.6 years |
| Main eclipse, early January 2027 | 2.3 +- 0.1% | 2.3 to 2.4% |
| Main eclipse, mid-2027 | 3.35 +- 0.15% | 3.0 to 3.5% |

The scatter about the best fit is chi2 136 for 84 times, with 0.2 minutes added to each error. So the fit is good, but not perfect.

**The old ASAS images show the cycle before.** I computed the light for each of 1,033 good ASAS images from 2001 to 2009. The fit uses only data from 2018 on. The dips are there, at the right moments, with 0.84 +- 0.07 of the forecast size. I repeated this with the clock moved by 300 random amounts. The forecast improves chi2 by 62; the best of the 300 moved clocks reaches 7.

| Years | Seen depth, as a share of the 2020 depth | Forecast |
|---|---|---|
| 2001 to mid-2002 | 0.74 +- 0.13 | 0.68 |
| Mid-2002 to 2005 | 0.13 +- 0.09 | 0.31 |
| 2006 to 2009 | 0.75 +- 0.07 | 0.83 |

If the eclipses had always been as deep as in 2020, six images would show a mean dip of 4.0% where my forecast has less than 2%. Their median is only 0.45%. This is stronger support than the seasonal depths in the entry.

**The bright star with a Gaia orbit is not the eclipsing star.** Gaia DR4 splits the known visual pair into two stars 0.69 arcsec apart. The entry gives the id of the fainter one but the position of the brighter one.

| Gaia DR4 id | G | What Gaia says |
|---|---|---|
| 6378204658526634624 | 8.06 | Orbit of 1562 +- 29 days; speed steady to a few km/s |
| 6378204662819276416 | 9.71 | Speed error 8.8 km/s from 4 visits |

- If the bright star were in the eclipsing pair, its speed would swing by about 47 km/s to each side. DR3 has 12 visits, with an error of 0.47 km/s on the mean.
- Its 1562-day orbit would move the eclipses by about 2 minutes to each side. With this swing left free in the fit, its size is -0.03 +- 0.03 of the expected one. With the swing forced in, chi2 rises from 144 to 885.

So the eclipsing pair is the fainter star, as the entry's id says. The Gaia orbit is not the entry's third star, and nobody should use it to test the entry.

**The two Gaia stars move together.** From 1991 (Hipparcos) to 2017 (Gaia), the fainter star moved by 14 mas per year relative to the bright one. The Gaia proper motions give the same. At 84 pc this is 5.7 km/s, below the escape speed of about 9 km/s for 2.8 Msun. So this is probably a bound system of at least four stars.

**Dates to watch.** Middle of the main eclipse in January 2027, in BJD (TDB):

| Date and time | BJD | Depth |
|---|---|---|
| 3 January, 22:09 | 2461409.423 | 2.3% |
| 9 January, 13:43 | 2461415.071 | 2.3% |
| 15 January, 05:18 | 2461420.721 | 2.4% |

## Controls

- **Fit without 2025 and 2026.** Fitted to 2018 to 2023 only, three starts give 0.80 to 0.86% for 2025 (seen: 0.81%) and 1.31 to 1.38% for spring 2026 (seen: 1.25 to 1.29%). These starts came from fits to all data, so the test is not fully blind. They put early January 2027 at 2.45 to 2.54%, a little deeper than the full fit.
- **Refits with noise.** Forty refits with noise as large as the real scatter give 2.34 +- 0.07% for early January 2027 and 3.39 +- 0.12% for mid-2027.
- **Other masses.** Pairs of 0.7+0.4, 0.85+0.47 and 1.0+0.55 Msun fit about equally well. They all give 2.3% and 3.4%.
- **Other ASAS apertures.** Two other apertures, and grade A images alone, give sizes of 0.79 to 0.88.

## Limits

- **Hipparcos still disagrees a little.** The 122 images from 1989 to 1993 prefer no dips (chi2 106 against 115). Most of this comes from one image of July 1991. My fit has a 2.6% dip there, and Hipparcos saw none, with an error of 1.4%. Only the light pair described below removes this.
- **The masses are assumed.** The times alone fit equally well with a pair of 0.30 and 0.57 Msun. Then the forecast is 2.2% in early January and 3.1% in mid-2027. I reject this solution for two reasons. A star of 0.3 Msun would need a radius of 0.87 Rsun. And when this solution is fitted to 2018 to 2023 only, it misses the eclipse times of 2025 and 2026 (chi2 143 for 30 times, against 59 and 68 for the normal pairs).
- I searched many starting points, but not all. A better solution may exist.
- The eclipse times and the TESS depths are the entry's own. I did not measure them again.
- ASAS cannot separate the two stars, and the star is near its bright limit. This may be why the dips are a little small.

## Next steps

- Measure the main eclipse in January 2027. The entry's test stands: 2.3 to 2.4%.
- Take a few spectra of the fainter star. The pair should swing by about 12 km/s to each side in 67.4 days, on top of its own 5.65-day motion. This would show the third star directly.
- Correct the position in the entry to the fainter star, and name both Gaia ids.
