---
parent: tic-83624200-eclipse-timing
id: gaia-clock-and-masses
title: "Eclipses of TIC 83624200: Gaia sees the delay too, and the masses follow"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Gaia's own brightness data show the same eclipse delay as the ground surveys, in the years in which Gaia measured the orbit. With this the system can be weighed without assumed masses: a star of 1.0 suns and an eclipsing pair of 1.5 suns."
reproduce:
  command: cd findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses && sh fetch.sh; python3 clock.py; python3 joint.py; python3 ctl.py; python3 ahead.py; python3 points.py
  files:
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/nss.py
      label: "Gaia orbit tables"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/orb.py
      label: "Helper for the Gaia tables"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/ep.py
      label: "Gaia brightness per pass"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/rv.py
      label: "Gaia speeds per pass"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/orbit.py
      label: "Helper for the Gaia tracking data"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/clock.py
      label: "Eclipse delay from Gaia brightness alone"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/clock.txt
      label: "Its output"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/joint.py
      label: "One orbit for positions, speeds and all clocks: masses"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/joint.txt
      label: "Its output"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/ctl.py
      label: "Wrong orbits and planted delays"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/ctl.txt
      label: "Its output"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/ahead.py
      label: "Delays expected until 2030"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/ahead.txt
      label: "Its output"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/points.py
      label: "Points of the plot"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/draws_83624200.csv
      label: "Fits of resampled data"
    - path: findings/followups/tic-83624200-eclipse-timing/code/gaia-clock-and-masses/points_83624200.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch photometry, epoch astrometry, visit velocities and orbits; eclipse times of the entry (ASAS-SN and ZTF)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse delay (minutes)"
  series:
    - label: "ASAS-SN (entry)"
      color: "#8a94a6"
      style: points
      points:
        - [2015.6, -16.89]
        - [2016.63, -12.29]
        - [2017.67, 3.67]
        - [2018.72, -7.44]
        - [2019.57, -11.53]
        - [2020.61, -3.34]
        - [2021.59, 8.86]
        - [2022.61, -7.88]
        - [2023.65, -4.95]
        - [2024.62, 0.61]
        - [2025.69, -6.7]
        - [2026.57, -19.34]
    - label: "ZTF (entry)"
      color: "#b07cff"
      style: points
      points:
        - [2018.64, -9.92]
        - [2019.63, -12.12]
        - [2020.61, -2.09]
        - [2021.54, 7.94]
        - [2022.69, -12.44]
        - [2023.61, -9.97]
        - [2024.67, 2.32]
        - [2025.4, 2.04]
    - label: "Gaia (new)"
      color: "#ff9f43"
      style: points
      points:
        - [2015.18, -10.33]
        - [2016.18, -12.45]
        - [2017.35, 2.86]
        - [2018.41, -2.59]
        - [2019.51, -14.1]
    - label: "Joint orbit"
      color: "#3aa0ff"
      style: line
      points:
        - [2012.2, -13.67]
        - [2012.31, -13.41]
        - [2012.42, -12.95]
        - [2012.53, -12.3]
        - [2012.64, -11.48]
        - [2012.74, -10.5]
        - [2012.85, -9.37]
        - [2012.96, -8.11]
        - [2013.07, -6.71]
        - [2013.18, -5.21]
        - [2013.29, -3.61]
        - [2013.4, -1.94]
        - [2013.51, -0.23]
        - [2013.62, 1.49]
        - [2013.73, 3.16]
        - [2013.84, 4.71]
        - [2013.95, 6.02]
        - [2014.06, 6.95]
        - [2014.17, 7.3]
        - [2014.28, 6.87]
        - [2014.39, 5.57]
        - [2014.5, 3.5]
        - [2014.61, 0.98]
        - [2014.72, -1.66]
        - [2014.83, -4.18]
        - [2014.93, -6.43]
        - [2015.04, -8.37]
        - [2015.15, -9.99]
        - [2015.26, -11.29]
        - [2015.37, -12.3]
        - [2015.48, -13.03]
        - [2015.59, -13.49]
        - [2015.7, -13.71]
        - [2015.81, -13.7]
        - [2015.92, -13.48]
        - [2016.03, -13.06]
        - [2016.14, -12.45]
        - [2016.25, -11.67]
        - [2016.36, -10.72]
        - [2016.47, -9.62]
        - [2016.58, -8.38]
        - [2016.69, -7.01]
        - [2016.8, -5.53]
        - [2016.91, -3.95]
        - [2017.02, -2.29]
        - [2017.13, -0.58]
        - [2017.23, 1.14]
        - [2017.34, 2.82]
        - [2017.45, 4.4]
        - [2017.56, 5.77]
        - [2017.67, 6.8]
        - [2017.78, 7.28]
        - [2017.89, 7.03]
        - [2018.0, 5.91]
        - [2018.11, 3.98]
        - [2018.22, 1.52]
        - [2018.33, -1.12]
        - [2018.44, -3.67]
        - [2018.55, -5.99]
        - [2018.66, -8.0]
        - [2018.77, -9.68]
        - [2018.88, -11.05]
        - [2018.99, -12.12]
        - [2019.1, -12.9]
        - [2019.21, -13.41]
        - [2019.32, -13.68]
        - [2019.43, -13.72]
        - [2019.53, -13.54]
        - [2019.64, -13.16]
        - [2019.75, -12.59]
        - [2019.86, -11.84]
        - [2019.97, -10.93]
        - [2020.08, -9.86]
        - [2020.19, -8.65]
        - [2020.3, -7.3]
        - [2020.41, -5.84]
        - [2020.52, -4.28]
        - [2020.63, -2.64]
        - [2020.74, -0.94]
        - [2020.85, 0.78]
        - [2020.96, 2.48]
        - [2021.07, 4.09]
        - [2021.18, 5.51]
        - [2021.29, 6.62]
        - [2021.4, 7.24]
        - [2021.51, 7.15]
        - [2021.62, 6.21]
        - [2021.72, 4.43]
        - [2021.83, 2.05]
        - [2021.94, -0.58]
        - [2022.05, -3.16]
        - [2022.16, -5.53]
        - [2022.27, -7.61]
        - [2022.38, -9.36]
        - [2022.49, -10.79]
        - [2022.6, -11.92]
        - [2022.71, -12.76]
        - [2022.82, -13.33]
        - [2022.93, -13.65]
        - [2023.04, -13.73]
        - [2023.15, -13.59]
        - [2023.26, -13.25]
        - [2023.37, -12.72]
        - [2023.48, -12.01]
        - [2023.59, -11.13]
        - [2023.7, -10.09]
        - [2023.81, -8.91]
        - [2023.92, -7.59]
        - [2024.02, -6.15]
        - [2024.13, -4.61]
        - [2024.24, -2.98]
        - [2024.35, -1.29]
        - [2024.46, 0.43]
        - [2024.57, 2.14]
        - [2024.68, 3.77]
        - [2024.79, 5.24]
        - [2024.9, 6.43]
        - [2025.01, 7.16]
        - [2025.12, 7.24]
        - [2025.23, 6.48]
        - [2025.34, 4.86]
        - [2025.45, 2.58]
        - [2025.56, -0.03]
        - [2025.67, -2.64]
        - [2025.78, -5.07]
        - [2025.89, -7.2]
        - [2026.0, -9.02]
        - [2026.11, -10.52]
        - [2026.21, -11.71]
        - [2026.32, -12.61]
        - [2026.43, -13.23]
        - [2026.54, -13.6]
        - [2026.65, -13.73]
        - [2026.76, -13.64]
        - [2026.87, -13.34]
        - [2026.98, -12.85]
        - [2027.09, -12.17]
        - [2027.2, -11.33]
        - [2027.31, -10.32]
        - [2027.42, -9.16]
        - [2027.53, -7.87]
        - [2027.64, -6.46]
        - [2027.75, -4.94]
        - [2027.86, -3.33]
        - [2027.97, -1.65]
        - [2028.08, 0.07]
        - [2028.19, 1.79]
        - [2028.3, 3.44]
evidence:
  - label: "Size of the delay, Gaia alone"
    value: "10.8 +- 0.3 minutes, opposite to the bright star"
  - label: "Gain in chi2 over no delay (Gaia alone)"
    value: "960"
  - label: "Bright star / eclipsing pair"
    value: "1.0 +- 0.2 / 1.5 +- 0.4 suns"
  - label: "Light of the pair"
    value: "13 +- 6%"
  - label: "Distance between star and pair"
    value: "3.2 au"
  - label: "Result for the entry"
    value: "Confirmed"
---

TIC 83624200 shows eclipses every 0.2604 days. Gaia also found a wide orbit of about 1326 days. The entry shows that the eclipses come early and late with that orbit, as expected if the eclipsing pair circles a third star. It left the masses open and called the link a candidate. We tested it with data that the entry did not use for timing: the brightness that Gaia itself measured.

## Findings

**Gaia sees the delay too.** We fitted the Gaia brightness with a free eclipse shape, a free inner period and a free size of the delay. Only the shape of the wide orbit came from the Gaia catalogue. The delay has a half-size of 10.8 +- 0.3 minutes. The sign is right as well: the pair moves opposite to the bright star. A clock without delay fits worse by 960 in chi2.

**This allows us to weigh the system.** The Gaia speeds give the size of the bright star's path. The delays give the size of the pair's path. Together with the Gaia positions they give both masses, with no assumed mass ratio:

| Quantity | Value |
|---|---|
| Bright star | 1.0 +- 0.2 suns |
| Eclipsing pair, both stars together | 1.5 +- 0.4 suns |
| Distance between them (mean) | 3.2 au |
| Outer period | 1326 +- 9 days |
| Half-size of the delay, all data | 10.8 minutes |
| Share of the light that comes from the pair | 13 +- 6% |

The Gaia catalogue lists 1.11 and 1.57 suns, with a warning flag. We get the same within the errors.

**The light fits as well.** The dips take 5 to 6% of all light, and the pair gives 13 +- 6%. So the pair loses roughly 40% of its own light, with a wide error. That is possible for two stars that partly cover each other.

**One orbit fits all data.** Positions, speeds, the Gaia clock and the clocks of ASAS-SN and ZTF all agree within their errors. The entry took the size of the delay from catalogue masses that carry a warning flag (11.0 minutes). Gaia measures 10.8 +- 0.3 without them.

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
- **Orbits of other stars.** The orbits of the other two stars do not fit (gain 0 and 21 against 960).
- **Planted delays.** We put delays of 0, 8 and 16 minutes into shuffled Gaia data. They came back with errors of 0.3 minutes or less.
- **Two separate clocks.** We repeated the mass fit with the Gaia clock only and with the other surveys only. The masses agree within 0.1 suns.

## Limits

- The Gaia speeds of this star are rough (5 to 10 km/s each). They limit the masses, not the clock. We dropped speeds that are far off and added 3 km/s of noise to the rest.
- We treated the delay as pure light travel time. The third star also pulls directly on the pair. For these periods that effect should be seconds, not minutes, but we did not fit it.
- The light share assumes that Gaia's speeds belong to the bright star alone.
- The errors do not include a possible error of the ground survey reductions, which we took from the entry.

## Next steps

- **Time an eclipse in the summer of 2028.** The delay should move from -14 minutes in August 2026 to +7 minutes in July 2028.
- **Better speeds.** A few spectra with 1 km/s precision would make the masses much sharper.
- **Look for the lines of the pair.** With 13% of the light they are within reach of a good spectrum. Their speeds would give the two masses inside the pair.
