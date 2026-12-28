---
parent: tic-355971237-eclipse-timing
id: gaia-clock-and-masses
title: "Eclipses of TIC 355971237: Gaia sees the delay too, and the masses follow"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Gaia's own brightness data show the same eclipse delay as the ground surveys, in the years in which Gaia measured the orbit. With this the system can be weighed without assumed masses: a star of 2.5 suns and an eclipsing pair of 2.9 suns."
reproduce:
  command: cd findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses && sh fetch.sh; python3 clock.py; python3 joint.py; python3 ctl.py; python3 ahead.py; python3 points.py
  files:
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/nss.py
      label: "Gaia orbit tables"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/orb.py
      label: "Helper for the Gaia tables"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/ep.py
      label: "Gaia brightness per pass"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/rv.py
      label: "Gaia speeds per pass"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/orbit.py
      label: "Helper for the Gaia tracking data"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/clock.py
      label: "Eclipse delay from Gaia brightness alone"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/clock.txt
      label: "Its output"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/joint.py
      label: "One orbit for positions, speeds and all clocks: masses"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/joint.txt
      label: "Its output"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/ctl.py
      label: "Wrong orbits and planted delays"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/ctl.txt
      label: "Its output"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/ahead.py
      label: "Delays expected until 2030"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/ahead.txt
      label: "Its output"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/points.py
      label: "Points of the plot"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/draws_355971237.csv
      label: "Fits of resampled data"
    - path: findings/followups/tic-355971237-eclipse-timing/code/gaia-clock-and-masses/points_355971237.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch photometry, epoch astrometry, visit velocities and orbits; eclipse times of the entry (ASAS-SN and TESS)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse delay (minutes)"
  series:
    - label: "ASAS-SN (entry)"
      color: "#8a94a6"
      style: points
      points:
        - [2016.64, 5.1]
        - [2017.41, 7.2]
        - [2018.48, -14.63]
        - [2019.42, 5.8]
        - [2020.45, -2.75]
        - [2021.41, 1.23]
        - [2022.36, 1.83]
        - [2023.44, -2.5]
        - [2024.39, 7.11]
        - [2025.44, -11.0]
        - [2026.29, 4.97]
    - label: "TESS (entry)"
      color: "#2ec27e"
      style: points
      points:
        - [2019.12, 3.35]
        - [2019.27, 6.14]
        - [2021.14, -3.12]
        - [2021.22, -1.79]
        - [2023.15, -9.0]
        - [2023.22, -8.18]
        - [2025.15, -10.86]
        - [2025.23, -10.99]
    - label: "Gaia (new)"
      color: "#ff9f43"
      style: points
      points:
        - [2014.82, 8.52]
        - [2016.12, -6.05]
        - [2017.2, 11.71]
        - [2018.31, -12.18]
        - [2019.42, 8.95]
    - label: "Joint orbit"
      color: "#3aa0ff"
      style: line
      points:
        - [2012.2, 5.76]
        - [2012.31, 7.54]
        - [2012.42, 8.99]
        - [2012.53, 9.92]
        - [2012.64, 10.1]
        - [2012.74, 9.12]
        - [2012.85, 6.47]
        - [2012.96, 1.91]
        - [2013.07, -3.41]
        - [2013.18, -7.56]
        - [2013.29, -9.99]
        - [2013.4, -11.01]
        - [2013.51, -11.03]
        - [2013.62, -10.34]
        - [2013.73, -9.14]
        - [2013.84, -7.56]
        - [2013.95, -5.72]
        - [2014.06, -3.7]
        - [2014.17, -1.57]
        - [2014.28, 0.61]
        - [2014.39, 2.77]
        - [2014.5, 4.84]
        - [2014.61, 6.74]
        - [2014.72, 8.36]
        - [2014.83, 9.56]
        - [2014.93, 10.13]
        - [2015.04, 9.75]
        - [2015.15, 7.95]
        - [2015.26, 4.25]
        - [2015.37, -0.97]
        - [2015.48, -5.84]
        - [2015.59, -9.06]
        - [2015.7, -10.68]
        - [2015.81, -11.13]
        - [2015.92, -10.74]
        - [2016.03, -9.75]
        - [2016.14, -8.34]
        - [2016.25, -6.61]
        - [2016.36, -4.66]
        - [2016.47, -2.57]
        - [2016.58, -0.41]
        - [2016.69, 1.77]
        - [2016.8, 3.89]
        - [2016.91, 5.88]
        - [2017.02, 7.65]
        - [2017.13, 9.07]
        - [2017.23, 9.96]
        - [2017.34, 10.07]
        - [2017.45, 9.0]
        - [2017.56, 6.22]
        - [2017.67, 1.56]
        - [2017.78, -3.74]
        - [2017.89, -7.78]
        - [2018.0, -10.1]
        - [2018.11, -11.04]
        - [2018.22, -11.01]
        - [2018.33, -10.28]
        - [2018.44, -9.04]
        - [2018.55, -7.45]
        - [2018.66, -5.59]
        - [2018.77, -3.56]
        - [2018.88, -1.42]
        - [2018.99, 0.76]
        - [2019.1, 2.91]
        - [2019.21, 4.98]
        - [2019.32, 6.86]
        - [2019.43, 8.46]
        - [2019.53, 9.63]
        - [2019.64, 10.14]
        - [2019.75, 9.68]
        - [2019.86, 7.76]
        - [2019.97, 3.93]
        - [2020.08, -1.33]
        - [2020.19, -6.11]
        - [2020.3, -9.21]
        - [2020.41, -10.74]
        - [2020.52, -11.13]
        - [2020.63, -10.69]
        - [2020.74, -9.67]
        - [2020.85, -8.23]
        - [2020.96, -6.48]
        - [2021.07, -4.53]
        - [2021.18, -2.43]
        - [2021.29, -0.26]
        - [2021.4, 1.92]
        - [2021.51, 4.03]
        - [2021.62, 6.01]
        - [2021.72, 7.76]
        - [2021.83, 9.15]
        - [2021.94, 10.0]
        - [2022.05, 10.04]
        - [2022.16, 8.87]
        - [2022.27, 5.96]
        - [2022.38, 1.2]
        - [2022.49, -4.06]
        - [2022.6, -7.99]
        - [2022.71, -10.2]
        - [2022.82, -11.07]
        - [2022.93, -10.98]
        - [2023.04, -10.21]
        - [2023.15, -8.95]
        - [2023.26, -7.33]
        - [2023.37, -5.46]
        - [2023.48, -3.42]
        - [2023.59, -1.28]
        - [2023.7, 0.9]
        - [2023.81, 3.06]
        - [2023.92, 5.11]
        - [2024.02, 6.98]
        - [2024.13, 8.55]
        - [2024.24, 9.68]
        - [2024.35, 10.14]
        - [2024.46, 9.6]
        - [2024.57, 7.57]
        - [2024.68, 3.61]
        - [2024.79, -1.69]
        - [2024.9, -6.38]
        - [2025.01, -9.36]
        - [2025.12, -10.8]
        - [2025.23, -11.12]
        - [2025.34, -10.64]
        - [2025.45, -9.59]
        - [2025.56, -8.12]
        - [2025.67, -6.36]
        - [2025.78, -4.39]
        - [2025.89, -2.28]
        - [2026.0, -0.11]
        - [2026.11, 2.06]
        - [2026.21, 4.17]
        - [2026.32, 6.14]
        - [2026.43, 7.87]
        - [2026.54, 9.22]
        - [2026.65, 10.03]
        - [2026.76, 10.01]
        - [2026.87, 8.74]
        - [2026.98, 5.7]
        - [2027.09, 0.83]
        - [2027.2, -4.38]
        - [2027.31, -8.19]
        - [2027.42, -10.29]
        - [2027.53, -11.09]
        - [2027.64, -10.95]
        - [2027.75, -10.14]
        - [2027.86, -8.85]
        - [2027.97, -7.21]
        - [2028.08, -5.33]
        - [2028.19, -3.28]
        - [2028.3, -1.13]
evidence:
  - label: "Size of the delay, Gaia alone"
    value: "14.2 +- 1.6 minutes, opposite to the bright star"
  - label: "Gain in chi2 over no delay (Gaia alone)"
    value: "80"
  - label: "Bright star / eclipsing pair"
    value: "2.5 +- 0.3 / 2.9 +- 0.2 suns"
  - label: "Light of the pair"
    value: "8 +- 1%"
  - label: "Distance between star and pair"
    value: "3.1 au"
  - label: "Result for the entry"
    value: "Confirmed"
---

TIC 355971237 shows eclipses every 1.1255 days. Gaia also found a wide orbit of about 858.5 days. The entry shows that the eclipses come early and late with that orbit, as expected if the eclipsing pair circles a third star. It left the masses open and called the link a candidate. We tested it with data that the entry did not use for timing: the brightness that Gaia itself measured.

## Findings

**Gaia sees the delay too.** We fitted the Gaia brightness with a free eclipse shape, a free inner period and a free size of the delay. Only the shape of the wide orbit came from the Gaia catalogue. The delay has a half-size of 14.2 +- 1.6 minutes. The sign is right as well: the pair moves opposite to the bright star. A clock without delay fits worse by 80 in chi2.

**This allows us to weigh the system.** The Gaia speeds give the size of the bright star's path. The delays give the size of the pair's path. Together with the Gaia positions they give both masses, with no assumed mass ratio:

| Quantity | Value |
|---|---|
| Bright star | 2.5 +- 0.3 suns |
| Eclipsing pair, both stars together | 2.9 +- 0.2 suns |
| Distance between them (mean) | 3.1 au |
| Outer period | 858.5 +- 1.3 days |
| Half-size of the delay, all data | 11.8 minutes |
| Share of the light that comes from the pair | 8 +- 1% |

The Gaia catalogue lists 2.14 and 2.71 suns, with a warning flag. Our values are a little higher, but agree within about 1.3 errors.

**The light fits as well.** The dips take 2.6 to 3.2% of all light. The pair gives only 8%, so it loses about 35 to 40% of its own light in each eclipse. That is possible for two stars that partly cover each other.

**One orbit fits all data.** Positions, speeds, the Gaia clock and the clocks of ASAS-SN and TESS all agree within their errors. The entry took the size of the delay from catalogue masses that carry a warning flag (10.7 minutes). Our fit does not use them and gives 11.8.

**Three stars, one result.** We did the same for the three entries of this kind:

| TIC | Eclipse delay from Gaia alone (minutes) | Bright star (suns) | Eclipsing pair (suns) | Light of the pair |
|---|---|---|---|---|
| 355971237 | 14.2 +- 1.6 | 2.5 +- 0.3 | 2.9 +- 0.2 | 8 +- 1% |
| 66955501 | 14.0 +- 2.3 | 3.0 +- 0.2 | 3.5 +- 0.2 | 7 +- 2% |
| 83624200 | 10.8 +- 0.3 | 1.0 +- 0.2 | 1.5 +- 0.4 | 13 +- 6% |

## How we did it

- We used every Gaia pass with a brightness, corrected the times to the TESS time scale and removed single outliers.
- For the masses we fitted the outer orbit to all data at once. Each survey has its own mean clock, as in the entry.
- The errors come from 100 fits to resampled data (68% range).

## Controls

- **Wrong dates.** We started the same orbit at 19 wrong dates. The fit is as good only if the date is wrong by a tenth of the period or less. For dates near the opposite side of the orbit the gain is zero.
- **Orbits of other stars.** The orbit of TIC 66955501 also fits these Gaia passes quite well (gain 69 against 80). So for this star the Gaia clock alone is not unique. The ground surveys and TESS settle it.
- **Planted delays.** We put delays of 0, 8 and 16 minutes into shuffled Gaia data. They came back right to 1 minute on average, with a scatter of 1 to 3 minutes.
- **Two separate clocks.** We repeated the mass fit with the Gaia clock only and with the other surveys only. The masses differ by 1.4 and 0.7 suns, which is within the errors of the weaker Gaia clock.

## Limits

- The Gaia clock alone gives a slightly larger delay (14.2 +- 1.6) than the ground surveys and TESS. With the Gaia clock alone the masses would be 3.7 and 3.5 suns.
- We treated the delay as pure light travel time. The third star also pulls directly on the pair. For these periods that effect should be seconds, not minutes, but we did not fit it.
- The light share assumes that Gaia's speeds belong to the bright star alone.
- The errors do not include a possible error of the ground survey reductions, which we took from the entry.

## Next steps

- **Time an eclipse in August 2027.** The delay should swing from +10 minutes in September 2026 to -11 minutes in August 2027. 
- **Look for the lines of the pair.** With 8% of the light they are within reach of a good spectrum. Their speeds would give the two masses inside the pair.
