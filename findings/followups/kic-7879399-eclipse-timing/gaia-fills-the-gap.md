---
parent: kic-7879399-eclipse-timing
id: gaia-fills-the-gap
title: "KIC 7879399: Gaia fills the six-year gap, and a hidden star can only be a small one"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The eclipse clock was steady until 2013 and began to slip between 2014 and 2017. It is a real change, not a period error. Gaia shows which star it is, finds a companion star 3 arcseconds away, and limits a hidden third star to about 0.3 suns."
reproduce:
  command: cd findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap && sh fetch.sh; python3 clock.py; python3 sky.py; SKY=1 python3 third.py; SKY=0 python3 third.py; python3 last.py
  files:
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/ep.py
      label: "Gaia brightness per pass"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/orbit.py
      label: "Helper for the Gaia tracking data"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/lead.csv
      label: "TESS delays from the entry"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/gaia.csv
      label: "Gaia DR3 stars within 20 arcsec"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/ztf.csv
      label: "ZTF brightness"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/clock.py
      label: "Clock from Kepler, Gaia, ZTF and TESS"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/clock.txt
      label: "Its output"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/oc_all.csv
      label: "All delays used"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/sky.py
      label: "Gaia path, light-centre test, neighbour"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/sky.txt
      label: "Its output"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/third.py
      label: "Models for the clock, limits on a third star"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/third.txt
      label: "Its output, with and without the Gaia path"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/last.py
      label: "Which star, fake delays, forecast"
    - path: findings/followups/kic-7879399-eclipse-timing/code/gaia-fills-the-gap/last.txt
      label: "Its output"
  data_inputs: "Kepler EB catalogue; TESS SPOC light curves and delays from the entry; Gaia DR4 epoch photometry and astrometry; Gaia DR3; ZTF"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse delay (minutes)"
  series:
    - label: "Kepler"
      color: "#8a94a6"
      style: points
      points:
        - [2009.5, 0.36]
        - [2009.77, 0.45]
        - [2010.05, 0.7]
        - [2010.32, 1.14]
        - [2010.59, 1.19]
        - [2010.85, 1.25]
        - [2011.14, 1.11]
        - [2011.42, 1.1]
        - [2011.69, 1.2]
        - [2011.96, 0.84]
        - [2012.24, 0.99]
        - [2012.51, 0.89]
        - [2012.78, 0.81]
        - [2013.06, 0.76]
        - [2013.27, 0.05]
    - label: "Gaia (new)"
      color: "#ff9f43"
      style: points
      points:
        - [2015.05, 5.34]
        - [2016.05, 3.48]
        - [2017.02, 4.51]
        - [2017.98, 7.97]
        - [2018.94, 12.31]
        - [2019.72, 14.69]
    - label: "TESS (entry)"
      color: "#2ec27e"
      style: points
      points:
        - [2019.58, 16.07]
        - [2021.52, 20.93]
        - [2021.6, 21.37]
        - [2022.48, 24.73]
        - [2022.56, 25.1]
        - [2022.63, 25.55]
        - [2024.5, 35.68]
        - [2024.57, 36.0]
        - [2024.64, 36.25]
    - label: "Third star, median of the fits"
      color: "#3aa0ff"
      style: line
      points:
        - [2009.4, -0.1]
        - [2009.9, 0.8]
        - [2010.4, 1.2]
        - [2010.91, 1.1]
        - [2011.41, 1.0]
        - [2011.91, 0.8]
        - [2012.41, 0.8]
        - [2012.92, 0.8]
        - [2013.42, 1.0]
        - [2013.92, 1.3]
        - [2014.42, 1.8]
        - [2014.92, 2.4]
        - [2015.43, 3.2]
        - [2015.93, 4.0]
        - [2016.43, 5.0]
        - [2016.93, 6.1]
        - [2017.44, 7.4]
        - [2017.94, 8.7]
        - [2018.44, 10.1]
        - [2018.94, 11.7]
        - [2019.45, 13.3]
        - [2019.95, 15.1]
        - [2020.45, 17.0]
        - [2020.95, 18.9]
        - [2021.45, 21.0]
        - [2021.96, 23.1]
        - [2022.46, 25.3]
        - [2022.96, 27.6]
        - [2023.46, 30.1]
        - [2023.97, 32.5]
        - [2024.47, 35.1]
        - [2024.97, 37.7]
        - [2025.47, 40.4]
        - [2025.98, 43.0]
        - [2026.48, 45.7]
        - [2026.98, 48.3]
        - [2027.48, 50.8]
        - [2027.98, 52.9]
        - [2028.49, 54.8]
        - [2028.99, 56.0]
        - [2029.49, 56.8]
        - [2029.99, 57.0]
        - [2030.5, 56.9]
        - [2031.0, 56.8]
        - [2031.5, 56.7]
    - label: "Two sudden changes"
      color: "#b07cff"
      style: line
      points:
        - [2009.4, 0.9]
        - [2009.9, 0.9]
        - [2010.4, 0.9]
        - [2010.91, 0.9]
        - [2011.41, 0.9]
        - [2011.91, 0.9]
        - [2012.41, 0.8]
        - [2012.92, 0.8]
        - [2013.42, 0.8]
        - [2013.92, 0.8]
        - [2014.42, 0.8]
        - [2014.92, 0.8]
        - [2015.43, 0.8]
        - [2015.93, 2.3]
        - [2016.43, 4.0]
        - [2016.93, 5.7]
        - [2017.44, 7.4]
        - [2017.94, 9.1]
        - [2018.44, 10.8]
        - [2018.94, 12.5]
        - [2019.45, 14.2]
        - [2019.95, 16.0]
        - [2020.45, 17.7]
        - [2020.95, 19.4]
        - [2021.45, 21.1]
        - [2021.96, 22.8]
        - [2022.46, 24.6]
        - [2022.96, 27.3]
        - [2023.46, 30.0]
        - [2023.97, 32.7]
        - [2024.47, 35.4]
        - [2024.97, 38.1]
        - [2025.47, 40.8]
        - [2025.98, 43.5]
        - [2026.48, 46.2]
        - [2026.98, 48.9]
        - [2027.48, 51.6]
        - [2027.98, 54.3]
        - [2028.49, 57.0]
        - [2028.99, 59.7]
        - [2029.49, 62.4]
        - [2029.99, 65.1]
        - [2030.5, 67.8]
        - [2031.0, 70.5]
        - [2031.5, 73.2]
evidence:
  - label: "Delay in 2016 / 2018 / late 2018 (Gaia)"
    value: "3.5 +- 1.2 / 8.0 +- 0.9 / 12.3 +- 0.8 minutes"
  - label: "Constant period"
    value: "Excluded (chi2 1745 for 30 points)"
  - label: "Eclipsing star"
    value: "Gaia DR3 2105626305482465280; the two bright neighbours are steady to 0.3%"
  - label: "Hidden third star, if it causes the slip"
    value: "0.14 to 0.27 suns, 16 to 27 years"
  - label: "Star that travels with the pair"
    value: "3.05 arcseconds away, about 1560 au"
---

KIC 7879399 is a pair of stars that eclipse each other every 9.4 hours. The entry shows that the TESS eclipses come 16 to 36 minutes later than the Kepler clock predicts. It could not say when this began, which of three stars it is, or why. It had no data between 2013 and 2019. Gaia observed the star exactly then.

## Findings

**The clock began to slip between 2014 and 2017.** We measured the delay from the brightness of the 80 Gaia passes:

| Year | Data | Delay (minutes) |
|---|---|---|
| 2009 to 2013 | Kepler | 0.1 to 1.3 |
| 2015.1 | Gaia | 5.3 +- 3.1 |
| 2016.1 | Gaia | 3.5 +- 1.2 |
| 2017.0 | Gaia | 4.5 +- 0.7 |
| 2018.0 | Gaia | 8.0 +- 0.9 |
| 2018.9 | Gaia | 12.3 +- 0.8 |
| 2019.6 | TESS | 16.1 |
| 2019.7 | Gaia | 14.7 +- 1.5 |
| 2022.5 | TESS | 25.1 |
| 2024.6 | TESS | 36.0 |

**It is a real change.** The entry warned that a small error in the period could cause much of the slope. A constant period cannot fit all the data (chi2 1745 for 30 points). The clock was steady for four years and now loses about 4 to 5 minutes per year.

**We know which star it is.** Gaia separates the three stars that TESS and Kepler blend together. Only Gaia DR3 2105626305482465280 varies. Its light drops by about half in an eclipse. The other two are steady to 0.3%.

**The pair has a wide companion.** The star 3.05 arcseconds away (Gaia DR3 2105626309783226880) has the same distance, 510 parsecs. The two drift apart by only 1.1 km/s, slow enough to be bound. At about 1560 au it is much too far away to change the clock like this.

**A closer hidden star is possible, but only a small one.** The clock alone would allow a third star of 0.2 to more than 3 suns. But a heavy star would also pull the pair across the sky, and Gaia sees a straight path (chi2 76 for 76 passes). With both:

| Third star that fits the clock and the Gaia path | Middle value | 95% range |
|---|---|---|
| Mass (suns) | 0.19 | 0.14 to 0.27 |
| Outer period (years) | 19 | 16 to 27 |
| Tilt of the orbit (90 = edge-on) | 85 | 73 to 90 |

**The cause is still open.** These models describe the clock:

| Model | chi2 (30 points) |
|---|---|
| Constant period | 1745 |
| One sudden change (2016.5) | 120 |
| Steadily changing period | 82 |
| Third star | 61 |
| Two sudden changes (2015.5 and 2022.4) | 33 |

The sudden changes fit best. But they only describe the curve and do not explain it. Magnetic activity or gas flow between the stars could do this. The small third star is not excluded.

## How we did it

- We made one light curve shape from TESS sector 54 and slid it in time to match each data set. For Kepler we smeared it to 29-minute exposures.
- All delays are counted against the Kepler clock of the entry. Gaia times were corrected by 19.5 seconds for their different time scale.
- For the third star we fitted the light travel time and the Gaia path together, with 1.5 +- 0.3 suns for the pair.

## Controls

- **Same answer as the entry.** Our TESS delays agree with the entry within 0.6 minutes in three sectors.
- **Three colours.** The blue and red Gaia light gives the same delays as the total light, within the errors.
- **Fake delays.** We gave the Gaia data known delays of 0 to 35 minutes, 25 times per year. They came back with errors of 0.6 to 1.9 minutes and no bias above 0.3.
- **A second survey.** ZTF gives 17.5 +- 1.2 minutes in 2020 and 20.7 +- 1.5 in 2021, in line with TESS.
- **No bright hidden star.** When the pair dims, its light centre stays in place (0.07 +- 0.04 mas). In the pair V2363 Cyg the same test showed a shift of 17 mas.

## Limits

- The Gaia point of 2015 rests on 8 passes only. The start of the slip could lie anywhere between 2014 and 2017.
- We gave the Kepler and TESS delays errors of 0.4 minutes. Spots can shift them by about that much. With other errors the chi2 values change, but the order of the models is likely to stay.
- The mass limit holds if the third star causes the whole slip. Without that, a third star is not needed at all.
- The Gaia speeds of the pair are too rough to help, because its lines are very broad.

## Next steps

- **Time a few eclipses from 2028 on.** The models then split:

| Year | Third star | Two sudden changes | Steady change |
|---|---|---|---|
| 2027 | 46 to 49 | 49 | 50 |
| 2030 | 47 to 66 | 65 | 71 |
| 2033 | 50 to 71 | 81 | 95 |

- The dips are about 50% deep at 12.6 mag, so a small telescope is enough. It must separate the neighbour 3 arcseconds away, or accept shallower dips.
