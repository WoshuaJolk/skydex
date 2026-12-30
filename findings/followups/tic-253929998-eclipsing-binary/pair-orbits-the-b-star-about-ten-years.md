---
parent: tic-253929998-eclipsing-binary
id: pair-orbits-the-b-star-about-ten-years
title: "The eclipsing pair is bound to the bright star, on a long orbit of about ten years"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "Gaia DR4 shows that something unseen pulls the B star, and our new TESS times show the eclipse clock wobbling by minutes. One long-shaped orbit of about 10 years with a 3-sun pair fits both. The period rests on Hipparcos."
reproduce:
  command: cd findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/orbit.py
      label: "Helper: Gaia visits and orbit columns"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/eso_list.py
      label: "Lists the ESO spectra"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/gparam.py
      label: "Bend of the path in Gaia"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/gparam.txt
      label: "Its output"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/getbr.sh
      label: "Fetches the comparison stars"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/bright.py
      label: "Bend of 20 other bright stars"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/bright.txt
      label: "Its output"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/near.py
      label: "Star density of the field"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/near.txt
      label: "Its output"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/etv.py
      label: "Eclipse times from the TESS images"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/etv.txt
      label: "Its output"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/etv.json
      label: "Eclipse times"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/spd.py
      label: "Speeds of the B star"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/spd.txt
      label: "Its output"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/spd.json
      label: "Speeds, line by line"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/spd2.py
      label: "Speeds against the eclipse period"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/spd2.txt
      label: "Its output"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/joint.py
      label: "One orbit for Gaia, clock and Hipparcos"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/runs.py
      label: "Best fits and shuffled clocks"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/main.txt
      label: "Output, best fits"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/perm.txt
      label: "Output, shuffled clocks"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/scan2.py
      label: "Fit against the period"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/scan2.txt
      label: "Its output"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/scan3.py
      label: "The same without clock or Hipparcos"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/scan3_GH.txt
      label: "Output, no clock"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/scan3_GE.txt
      label: "Output, no Hipparcos"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/scan4.py
      label: "The same, larger Hipparcos errors"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/scan4.txt
      label: "Its output"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/mc.py
      label: "Ranges of the orbit"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/mc.txt
      label: "Its output"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/pred.py
      label: "Predictions"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/pred.txt
      label: "Its output"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/pts_prim.csv
      label: "Points, main eclipse"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/pts_sec.csv
      label: "Points, second eclipse"
    - path: findings/followups/tic-253929998-eclipsing-binary/code/pair-orbits-the-b-star-about-ten-years/pts_curve.csv
      label: "Curve of the plot"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive); TESScut sectors 1, 28, 68, 95, 96, 106 (MAST); Hipparcos 2007 reduction (VizieR I/311); X-shooter spectra of programme 60.A-9022 (ESO archive)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse time minus steady clock (min)"
  series:
    - label: "Main eclipse"
      color: "#2855A7"
      style: points
      points:
        - [2018.597, -3.4]
        - [2020.608, 0.31]
        - [2023.597, 5.64]
        - [2025.597, -1.53]
        - [2025.667, -1.51]
        - [2026.562, -3.58]
    - label: "Second eclipse"
      color: "#C2410C"
      style: points
      points:
        - [2018.596, -3.02]
        - [2020.607, 0.39]
        - [2023.601, 6.27]
        - [2025.599, -1.01]
        - [2025.663, -1.0]
        - [2026.567, -3.35]
    - label: "Orbit fitted to Gaia, clock and Hipparcos"
      color: "#7C7C7C"
      style: line
      points:
        - [2018.4, -3.35]
        - [2018.55, -3.32]
        - [2018.7, -3.27]
        - [2018.85, -3.19]
        - [2019.0, -3.09]
        - [2019.15, -2.96]
        - [2019.3, -2.8]
        - [2019.45, -2.6]
        - [2019.6, -2.38]
        - [2019.75, -2.11]
        - [2019.9, -1.8]
        - [2020.05, -1.46]
        - [2020.2, -1.06]
        - [2020.35, -0.61]
        - [2020.5, -0.1]
        - [2020.65, 0.48]
        - [2020.8, 1.14]
        - [2020.95, 1.89]
        - [2021.1, 2.75]
        - [2021.25, 3.73]
        - [2021.4, 4.92]
        - [2021.55, 6.32]
        - [2021.7, 8.15]
        - [2021.85, 10.77]
        - [2022.0, 12.99]
        - [2022.15, 13.04]
        - [2022.3, 12.39]
        - [2022.45, 11.58]
        - [2022.6, 10.75]
        - [2022.75, 9.94]
        - [2022.9, 9.14]
        - [2023.05, 8.37]
        - [2023.2, 7.62]
        - [2023.35, 6.89]
        - [2023.5, 6.2]
        - [2023.65, 5.53]
        - [2023.8, 4.88]
        - [2023.95, 4.25]
        - [2024.1, 3.65]
        - [2024.25, 3.06]
        - [2024.4, 2.5]
        - [2024.55, 1.95]
        - [2024.7, 1.43]
        - [2024.85, 0.93]
        - [2025.0, 0.44]
        - [2025.15, -0.02]
        - [2025.3, -0.47]
        - [2025.45, -0.91]
        - [2025.6, -1.31]
        - [2025.75, -1.71]
        - [2025.9, -2.09]
        - [2026.05, -2.45]
        - [2026.2, -2.79]
        - [2026.35, -3.11]
        - [2026.5, -3.42]
        - [2026.65, -3.71]
        - [2026.8, -3.98]
        - [2026.95, -4.23]
        - [2027.1, -4.46]
        - [2027.25, -4.68]
        - [2027.4, -4.88]
        - [2027.55, -5.06]
        - [2027.7, -5.22]
        - [2027.85, -5.36]
        - [2028.0, -5.48]
        - [2028.15, -5.58]
        - [2028.3, -5.66]
        - [2028.45, -5.72]
        - [2028.6, -5.75]
        - [2028.75, -5.76]
        - [2028.9, -5.75]
        - [2029.05, -5.71]
        - [2029.2, -5.65]
        - [2029.35, -5.55]
        - [2029.5, -5.44]
        - [2029.65, -5.29]
        - [2029.8, -5.12]
        - [2029.95, -4.9]
        - [2030.1, -4.66]
        - [2030.25, -4.37]
        - [2030.4, -4.03]
        - [2030.55, -3.66]
        - [2030.7, -3.23]
        - [2030.85, -2.74]
        - [2031.0, -2.19]
evidence:
  - label: "Path of the B star in 51 Gaia visits"
    value: "chi2 1289 straight, 59 with a bend of 0.95 mas/yr²"
  - label: "Eclipse clock, main eclipse"
    value: "−3.4, +0.3, +5.6, −1.5, −1.5, −3.6 minutes (2018 to 2026)"
  - label: "One orbit for Gaia, clock and Hipparcos"
    value: "chi2 57 for 67 numbers; period 10.4 yr, eccentricity 0.88"
  - label: "Mass of the eclipsing pair"
    value: "3.0 (2.5 to 3.5) suns if the B star has 4"
  - label: "Shuffled clocks that also fit"
    value: "12 of 119; 5 with a pair of about 3 suns"
  - label: "B star speed in step with the eclipses"
    value: "2 ± 6 km/s"
  - label: "Chance of an unrelated star at that place"
    value: "3 in 10,000"
---

## Findings

**The eclipsing pair is real, and it is almost surely bound to the bright star.** The entry could not tell if the faint eclipsing pair orbits the bright B star or only lies behind it. We tested this with public data that the entry did not use.

**1. The bright star is pulled by something unseen.** Gaia DR4 gives 51 usable visits from 2014 to 2019. The star does not move in a straight line.

| Path of the bright star | chi2 (51 visits) |
|---|---|
| Straight line | 1289 |
| Line that bends steadily | 59 |

The bend is 0.95 mas per year, each year. At the star's distance this is 0.37 au per year, each year. Hipparcos agrees: in 1991 the star moved east by 9.3 ± 0.6 mas a year, and in 2017 by 3.2.

**2. The eclipse clock wobbles.** We made our own light curves from the TESS images and timed both eclipses. The times below are against the period of the entry.

| Date | Sector | Main eclipse (min) | Second eclipse (min) |
|---|---|---|---|
| 2018.6 | 1 | −3.4 ± 0.2 | −3.0 ± 0.4 |
| 2020.6 | 28 | +0.3 ± 0.2 | +0.4 ± 0.4 |
| 2023.6 | 68 | +5.6 ± 0.1 | +6.3 ± 0.5 |
| 2025.6 | 95 | −1.5 ± 0.1 | −1.0 ± 0.4 |
| 2025.7 | 96 | −1.5 ± 0.1 | −1.0 ± 0.4 |
| 2026.6 | 106 | −3.6 ± 0.2 | −3.3 ± 0.4 |

Both eclipses shift together. This is what we expect when the whole pair moves nearer to us and farther away.

**3. One orbit explains both.** We fitted a single orbit to the Gaia visits, the clock and Hipparcos. It fits all 67 numbers with chi2 57. A straight path and a steady clock give 3400. We assumed 4.0 ± 0.6 suns for the B star.

| Orbit of the pair around the B star | Value (68% range) |
|---|---|
| Period | 10.4 years (see Limits) |
| Shape (eccentricity) | 0.88 (0.86 to 0.90) |
| Closest approach | late 2021 or early 2022, at about 1.1 au |
| Mass of the pair | 3.0 suns (2.5 to 3.5) |
| Tilt from face-on | 16 degrees (14 to 18) |

A mass of about 3 suns is normal for two stars that together give a few per cent of the light.

**4. The bright star does not take part in the 1.147-day orbit.** Nine X-shooter exposures from 2010 to 2013 show its narrow lines. Its speed in step with the eclipses is 2 ± 6 km/s. A partner of one tenth of its mass would give about 30.

## An interesting shape

We see the wide orbit almost from above, but the pair almost from the side, because it eclipses. So the two orbits cross at a steep angle, very likely more than 40 degrees. Such systems can swing between round and long orbits. This may be the reason for the very long shape of the wide orbit, but we did not test it.

## How we did it

**Eclipses.** We fitted each eclipse alone with a smooth shape, and corrected the clock for the star's own place in the sky (up to 19 s). Our times agree with the entry to about 0.8 minutes.

**Gaia.** We used the single visits, not the catalogue solution. We added 0.13 mas to each error, because the star is very bright. So the chi2 of 59 is not a test by itself. The large gap to 1289 is.

**Speeds.** We used lines of the Earth's air in the same exposure as the zero point.

## Controls

**Is the bend a fault of Gaia with bright stars?** We ran the 20 brightest other stars in the same field. For 17 of them the bend is 0.26 mas per year² or less, and the middle value is 0.03. The other three do bend (0.5, 0.9 and 6.5), and a straight line fits them badly too, as for real double stars. The star nearest in brightness (magnitude 7.1 against 6.7) shows 0.03.

**Would any clock fit?** We shuffled the clock values between the five dates in all 119 other ways and fitted again. The true order gives the best fit of all. But 12 wrong orders also reach a chi2 below 67, and five of these give a pair of about 3 suns. So the clock agrees with the orbit, but it is not strong proof alone.

**Could the pair be a chance neighbour?** The pair must give at least 0.6% of the light, so it is brighter than about magnitude 12.3. The entry puts it within 5.4 arcsec. The chance to find such a star there is 3 in 10,000.

## Limits

- **The period depends on Hipparcos.** Without it, periods from 7 to 60 years fit the Gaia visits and the clock almost equally well, though the longest need a pair that is far too heavy. If the Hipparcos errors are three times larger than stated, 10 to 13 years is possible. The small ranges in our table do not include this.
- We did not see the pair itself. The link is the bend, the clock and the position together.
- The mass of the B star is assumed. The masses in the table move with it.
- **The B star's speed changes, and we cannot explain it.** It moved by about 15 km/s in two days in September 2010. The wide orbit is too slow for that. It may be pulsation, spots or one more close companion. With five separate nights we cannot find a period.
- The chance number uses the star density of this field for stars brighter than magnitude 12.5.

## Next steps

- **Eclipse times.** Our orbit gives −4.3 minutes at the start of 2027, −5.5 in 2028, −5.7 in 2029 and −2.2 in 2031, against the clock of the entry.
- **A picture.** The pair should now be about 42 mas from the B star. This is too close for normal cameras, but a telescope array such as the VLTI could split them.
- A series of spectra over two weeks would show why the B star's speed changes.
