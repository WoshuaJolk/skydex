---
parent: koi-6017-third-body
id: third-star-passed-close-in-2013
title: "KOI-6017: the third star is real, passed closest in 2013 and weighs about 0.6 suns"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "We confirm the third star with speeds that the entry did not use. APOGEE saw the pair change its motion in 2013-14, just when the star swung past. One orbit fits all data: most likely about 21 years, at least 7, with a star of about 0.57 suns."
reproduce:
  command: cd findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013 && sh fetch.sh; python3 ctlrv.py; python3 ctlrv2.py; python3 fake.py; python3 joint.py; python3 blind.py; USE=ktvs DYN=1 python3 mass.py; USE=ktvs DYN=0 python3 mass.py; python3 last.py
  files:
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/plan.txt
      label: "Order of the work"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/fetch.sh
      label: "Fetches the Gaia and TESS data"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/ecl.csv
      label: "Eclipse times from the entry"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/apo.txt
      label: "25 APOGEE speeds (time, speed, error, components, signal-to-noise)"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/ctlrv.py
      label: "Fetches APOGEE speeds of other stars in the field"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/ctlrv2.py
      label: "Speed trends of those stars"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/ctl_slopes.csv
      label: "Trend per star"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/ctl.txt
      label: "Summary"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/bary.py
      label: "Clock correction for TESS cutouts"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/ecl_tess.py
      label: "TESS light curve from the pixels"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/fake.py
      label: "Own TESS eclipse times and fake eclipses"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/fake.txt
      label: "Its output"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/tess_times.csv
      label: "TESS eclipse times used"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/orbit.py
      label: "Reads the Gaia tracking data"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/joint.py
      label: "Timing, speeds and sky motion of one orbit"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/blind.py
      label: "Prediction from the eclipse times alone"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/blind.txt
      label: "Its output"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/mass.py
      label: "Joint orbit and mass of the third star"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/mass.txt
      label: "Results of all versions"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/last.py
      label: "Checks and forecast"
    - path: findings/followups/koi-6017-third-body/code/third-star-passed-close-in-2013/last.txt
      label: "Its output"
  data_inputs: "Kepler eclipse times from the entry; TESS full-frame images (9 sectors); SDSS DR17 APOGEE speeds; Gaia DR4 epoch astrometry"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse delay (minutes)"
  series:
    - label: "Kepler (entry, groups of 9)"
      color: "#8a94a6"
      style: points
      points:
        - [2009.42, -2.11]
        - [2009.58, -1.54]
        - [2009.73, -1.15]
        - [2009.86, -0.98]
        - [2010.0, -0.6]
        - [2010.15, -0.12]
        - [2010.28, -0.05]
        - [2010.42, 0.33]
        - [2010.56, 0.47]
        - [2010.72, 0.52]
        - [2010.86, 0.7]
        - [2011.03, 0.95]
        - [2011.2, 1.03]
        - [2011.34, 1.25]
        - [2011.48, 0.98]
        - [2011.61, 1.18]
        - [2011.74, 1.0]
        - [2011.87, 0.93]
        - [2012.02, 0.6]
        - [2012.16, 0.45]
        - [2012.31, 0.11]
        - [2012.45, -0.33]
        - [2012.6, -0.89]
        - [2012.74, -1.6]
        - [2012.89, -2.38]
        - [2013.07, -3.25]
        - [2013.25, -4.27]
        - [2013.34, -4.98]
    - label: "TESS (our times)"
      color: "#ff9f43"
      style: points
      points:
        - [2019.57, -19.1]
        - [2021.56, 11.5]
        - [2022.59, 12.3]
        - [2024.08, 14.7]
        - [2024.61, 23.4]
    - label: "Best joint orbit"
      color: "#3aa0ff"
      style: line
      points:
        - [2009.3, -2.4]
        - [2009.77, -1.1]
        - [2010.24, -0.1]
        - [2010.71, 0.7]
        - [2011.18, 1.1]
        - [2011.65, 1.1]
        - [2012.12, 0.4]
        - [2012.59, -0.9]
        - [2013.06, -3.2]
        - [2013.53, -6.5]
        - [2014.01, -10.3]
        - [2014.47, -13.7]
        - [2014.94, -15.8]
        - [2015.42, -16.8]
        - [2015.89, -16.9]
        - [2016.36, -16.4]
        - [2016.83, -15.4]
        - [2017.3, -14.1]
        - [2017.77, -12.5]
        - [2018.24, -10.8]
        - [2018.71, -8.8]
        - [2019.18, -6.8]
        - [2019.65, -4.6]
        - [2020.12, -2.3]
        - [2020.59, -0.0]
        - [2021.06, 2.4]
        - [2021.53, 4.8]
        - [2022.0, 7.2]
        - [2022.47, 9.7]
        - [2022.94, 12.2]
        - [2023.41, 14.6]
        - [2023.88, 17.1]
        - [2024.36, 19.6]
        - [2024.83, 22.1]
        - [2025.3, 24.6]
        - [2025.77, 27.0]
        - [2026.24, 29.4]
        - [2026.71, 31.8]
        - [2027.18, 34.2]
        - [2027.65, 36.5]
        - [2028.12, 38.8]
        - [2028.59, 41.0]
        - [2029.06, 43.1]
        - [2029.53, 45.1]
        - [2030.0, 47.1]
evidence:
  - label: "Speed trend of the pair in 2013-14 (APOGEE)"
    value: "+1.77 +- 0.16 km/s per year"
  - label: "Trend expected from a simple parabola"
    value: "-1.33 km/s per year (chi2 393 against 30)"
  - label: "Closest passage"
    value: "Late 2013 (2013.6 to 2014.0)"
  - label: "Outer period"
    value: "About 21 years (68%: 18 to 28); shorter than 7 years is excluded"
  - label: "Mass of the third star"
    value: "0.57 suns (68%: 0.51 to 0.66)"
  - label: "Eclipse delay expected in 2028"
    value: "37 minutes (31 to 41)"
---

KOI-6017 is a pair of stars that eclipse each other every 5.26 days. The entry finds that the eclipses come early and late over the years, and says that a hidden third star pulls on the pair. It could only give rough limits for that star. We tested the claim with two more data sets and then measured the orbit.

## Findings

**The third star is confirmed.** The entry sets the 25 APOGEE speeds aside because they cover only 263 days. But they show a clear trend. After removing the 5.26-day motion, the pair's speed rose from -26.7 km/s in September 2013 to -25.4 km/s in June 2014. That is **+1.77 +- 0.16 km/s per year**.

**It passed closest in late 2013.** The Kepler eclipses of 2009 to 2013 give an average trend of -1.33 km/s per year. A few months later the trend had the opposite sign. So the pair turned around in 2013, about when the main Kepler data end. A steady change of the eclipse period cannot do this.

**One orbit explains everything.** The same orbit fits the Kepler and TESS eclipses, the APOGEE speeds and the Gaia star tracking:

| Quantity | Middle value | 68% range | 95% range |
|---|---|---|---|
| Outer period | 21 years | 18 to 28 | 16 to 97 |
| Stretch of the orbit (eccentricity) | 0.58 | 0.54 to 0.65 | 0.50 to 0.82 |
| Closest passage | 2013.9 | 2013.8 to 2013.9 | 2013.6 to 2014.0 |
| Closest distance | 4.3 au | 4.2 to 4.6 | 4.0 to 5.1 |
| Mass of the third star | 0.57 suns | 0.51 to 0.66 | 0.45 to 0.95 |

The entry gave 0.1 to 1 suns and about 10 years as an order of magnitude. The mass range holds. The period is probably about twice as long.

The third star is most likely an ordinary K or M dwarf, which would add less than about 1% of the light. A white dwarf of this mass fits as well.

**The TESS part holds and is now sharper.** We measured the eclipses again from the TESS images:

| Season | Entry | Our delay (minutes) |
|---|---|---|
| 2019 | -17 +- 23 | -19 +- 17 |
| 2021 | +4 +- 19 (with 2022) | +12 +- 6 |
| 2022 | | +12 +- 6 |
| Early 2024 | +18 +- 20 (with mid 2024) | +15 +- 5 |
| Mid 2024 | | +23 +- 3 |

Continuing the Kepler curve would give about -200 minutes in 2024.

## How we did it

- **Speeds.** We fitted the 23 good APOGEE speeds with the 5.26-day motion and a straight trend. The fit is good only with the trend (chi2 30 instead of 148).
- **Eclipses.** We used the 245 Kepler times from the entry. For TESS we made our own light curves from nine sectors and fitted one time per sector.
- **Gaia.** We used the 85 usable passes of the DR4 epoch astrometry.
- **Orbit.** The pair moves around the common centre. This delays the eclipses by light travel time, changes the speed and shifts the pair on the sky. We fitted all three at once. We used 1.43 suns for the bright star (Kepler catalogue) and 0.41 for its partner (from its APOGEE speed), with 8% freedom.
- We also included the small direct pull of the third star on the inner clock, for a flat system.

## Controls

- **Other stars.** 100 steady stars in the same field were seen on the same nights. Their typical trend is 0.2 km/s per year. Only 4 reach 1.5, and those are probably real wide binaries.
- **Prediction.** The eclipse times alone predict a rising speed in 2013-14 for every orbit that fits them. The predicted trends run from +1.4 to +3.5 km/s per year. The measured +1.77 lies inside, towards the lower end.
- **Gaia agrees.** With the shared orbit the Gaia passes fit well (chi2 65 for 85 passes). A straight path fails (chi2 401). The free curved path of the entry gets 63 to 68.
- **Leaving one part out:**

The versions without Gaia and without TESS leave out the direct pull.

| Data left out | Period (years, 68%) | Mass (suns, 68%) |
|---|---|---|
| Nothing | 18 to 28 | 0.51 to 0.66 |
| Gaia | 19 to 66 | 0.39 to 0.71 |
| TESS | 11 to 17 | 0.32 to 0.49 |
| APOGEE | 13 to 19 | 0.37 to 0.50 |

- **Fake eclipses.** We added eclipses with known times to the TESS data, 38 per sector. The error bars above are at least as large as the misses we saw.

## Limits

- The data cover about 15 years, less than one full orbit. The period has a long tail towards higher values.
- Without the direct pull, an orbit of about 8 years also fits, but less well (6% share). The other results change little: 20 years and 0.52 suns.
- The versions with one part left out differ by up to about two error bars. So the mass is safer as "0.4 to 0.7 suns".
- The trend rests on five APOGEE visits in 2013 and 18 in 2014. The visits of 2014 alone also rise (3.1 +- 0.9).
- The Gaia speeds of single passes have errors of 10 km/s or more, too large to help.
- We did not remeasure the Kepler eclipses.

## Next steps

- **New eclipse times.** We expect delays of about 27 minutes in 2026 and 37 minutes (31 to 41) in 2028, counted on the entry's clock. A half-metre telescope can time the 2.2% dips to a few minutes.
- **A few new speeds.** The pair's average speed has moved on since 2014. One season of spectra gives a third point on the outer orbit.
- **Gaia DR5** covers more of the orbit and should fix the period.
