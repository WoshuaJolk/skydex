---
parent: tic-66955501-eclipse-timing
id: gaia-clock-and-masses
title: "Eclipses of TIC 66955501: Gaia sees the delay too, and the masses follow"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Gaia's own brightness data show the same eclipse delay as the ground surveys, in the years in which Gaia measured the orbit. With this the system can be weighed without assumed masses: a star of 3.0 suns and an eclipsing pair of 3.5 suns."
reproduce:
  command: cd findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses && sh fetch.sh; python3 clock.py; python3 joint.py; python3 ctl.py; python3 ahead.py; python3 points.py
  files:
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/nss.py
      label: "Gaia orbit tables"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/orb.py
      label: "Helper for the Gaia tables"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/ep.py
      label: "Gaia brightness per pass"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/rv.py
      label: "Gaia speeds per pass"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/orbit.py
      label: "Helper for the Gaia tracking data"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/clock.py
      label: "Eclipse delay from Gaia brightness alone"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/clock.txt
      label: "Its output"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/joint.py
      label: "One orbit for positions, speeds and all clocks: masses"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/joint.txt
      label: "Its output"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/ctl.py
      label: "Wrong orbits and planted delays"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/ctl.txt
      label: "Its output"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/ahead.py
      label: "Delays expected until 2030"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/ahead.txt
      label: "Its output"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/points.py
      label: "Points of the plot"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/draws_66955501.csv
      label: "Fits of resampled data"
    - path: findings/followups/tic-66955501-eclipse-timing/code/gaia-clock-and-masses/points_66955501.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch photometry, epoch astrometry, visit velocities and orbits; eclipse times of the entry (ASAS-SN, ZTF and TESS)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse delay (minutes)"
  series:
    - label: "ASAS-SN (entry)"
      color: "#8a94a6"
      style: points
      points:
        - [2014.72, -14.81]
        - [2015.53, 0.95]
        - [2016.4, -10.33]
        - [2017.61, -11.46]
        - [2018.59, -0.24]
        - [2019.68, -17.76]
        - [2020.68, -1.06]
        - [2021.5, 5.73]
        - [2022.33, -13.97]
        - [2023.68, -2.17]
        - [2024.73, -5.36]
        - [2025.77, -20.63]
        - [2026.44, -9.52]
    - label: "ZTF (entry)"
      color: "#b07cff"
      style: points
      points:
        - [2018.73, 7.45]
        - [2019.68, -19.31]
        - [2020.27, -14.91]
        - [2021.18, 0.19]
        - [2024.51, 3.98]
        - [2025.35, -21.8]
    - label: "TESS (entry)"
      color: "#2ec27e"
      style: points
      points:
        - [2022.94, -18.98]
        - [2023.97, 7.14]
        - [2024.93, -10.39]
    - label: "Gaia (new)"
      color: "#ff9f43"
      style: points
      points:
        - [2015.21, -1.88]
        - [2016.22, 4.24]
        - [2017.24, -18.2]
        - [2017.96, -6.23]
        - [2019.48, -14.14]
    - label: "Joint orbit"
      color: "#3aa0ff"
      style: line
      points:
        - [2012.2, -7.59]
        - [2012.31, -3.71]
        - [2012.42, 0.54]
        - [2012.53, 4.66]
        - [2012.64, 7.74]
        - [2012.74, 8.89]
        - [2012.85, 8.05]
        - [2012.96, 5.85]
        - [2013.07, 2.96]
        - [2013.18, -0.17]
        - [2013.29, -3.3]
        - [2013.4, -6.29]
        - [2013.51, -9.05]
        - [2013.62, -11.54]
        - [2013.73, -13.71]
        - [2013.84, -15.55]
        - [2013.95, -17.03]
        - [2014.06, -18.13]
        - [2014.17, -18.84]
        - [2014.28, -19.14]
        - [2014.39, -19.0]
        - [2014.5, -18.39]
        - [2014.61, -17.3]
        - [2014.72, -15.68]
        - [2014.83, -13.51]
        - [2014.93, -10.74]
        - [2015.04, -7.39]
        - [2015.15, -3.48]
        - [2015.26, 0.77]
        - [2015.37, 4.87]
        - [2015.48, 7.86]
        - [2015.59, 8.89]
        - [2015.7, 7.95]
        - [2015.81, 5.7]
        - [2015.92, 2.8]
        - [2016.03, -0.34]
        - [2016.14, -3.47]
        - [2016.25, -6.45]
        - [2016.36, -9.2]
        - [2016.47, -11.67]
        - [2016.58, -13.82]
        - [2016.69, -15.64]
        - [2016.8, -17.1]
        - [2016.91, -18.18]
        - [2017.02, -18.87]
        - [2017.13, -19.14]
        - [2017.23, -18.98]
        - [2017.34, -18.35]
        - [2017.45, -17.22]
        - [2017.56, -15.58]
        - [2017.67, -13.37]
        - [2017.78, -10.58]
        - [2017.89, -7.19]
        - [2018.0, -3.25]
        - [2018.11, 1.01]
        - [2018.22, 5.07]
        - [2018.33, 7.97]
        - [2018.44, 8.89]
        - [2018.55, 7.86]
        - [2018.66, 5.56]
        - [2018.77, 2.63]
        - [2018.88, -0.52]
        - [2018.99, -3.64]
        - [2019.1, -6.61]
        - [2019.21, -9.34]
        - [2019.32, -11.79]
        - [2019.43, -13.93]
        - [2019.53, -15.73]
        - [2019.64, -17.17]
        - [2019.75, -18.23]
        - [2019.86, -18.9]
        - [2019.97, -19.15]
        - [2020.08, -18.95]
        - [2020.19, -18.3]
        - [2020.3, -17.15]
        - [2020.41, -15.47]
        - [2020.52, -13.23]
        - [2020.63, -10.4]
        - [2020.74, -6.98]
        - [2020.85, -3.02]
        - [2020.96, 1.24]
        - [2021.07, 5.27]
        - [2021.18, 8.08]
        - [2021.29, 8.88]
        - [2021.4, 7.76]
        - [2021.51, 5.41]
        - [2021.62, 2.46]
        - [2021.72, -0.69]
        - [2021.83, -3.81]
        - [2021.94, -6.76]
        - [2022.05, -9.48]
        - [2022.16, -11.92]
        - [2022.27, -14.04]
        - [2022.38, -15.82]
        - [2022.49, -17.24]
        - [2022.6, -18.28]
        - [2022.71, -18.92]
        - [2022.82, -19.15]
        - [2022.93, -18.93]
        - [2023.04, -18.25]
        - [2023.15, -17.07]
        - [2023.26, -15.36]
        - [2023.37, -13.09]
        - [2023.48, -10.23]
        - [2023.59, -6.78]
        - [2023.7, -2.8]
        - [2023.81, 1.48]
        - [2023.92, 5.46]
        - [2024.02, 8.18]
        - [2024.13, 8.86]
        - [2024.24, 7.65]
        - [2024.35, 5.26]
        - [2024.46, 2.29]
        - [2024.57, -0.86]
        - [2024.68, -3.97]
        - [2024.79, -6.92]
        - [2024.9, -9.63]
        - [2025.01, -12.04]
        - [2025.12, -14.15]
        - [2025.23, -15.91]
        - [2025.34, -17.3]
        - [2025.45, -18.32]
        - [2025.56, -18.94]
        - [2025.67, -19.15]
        - [2025.78, -18.91]
        - [2025.89, -18.2]
        - [2026.0, -16.99]
        - [2026.11, -15.25]
        - [2026.21, -12.95]
        - [2026.32, -10.06]
        - [2026.43, -6.57]
        - [2026.54, -2.57]
        - [2026.65, 1.71]
        - [2026.76, 5.65]
        - [2026.87, 8.27]
        - [2026.98, 8.84]
        - [2027.09, 7.55]
        - [2027.2, 5.1]
        - [2027.31, 2.12]
        - [2027.42, -1.04]
        - [2027.53, -4.14]
        - [2027.64, -7.08]
        - [2027.75, -9.77]
        - [2027.86, -12.17]
        - [2027.97, -14.25]
        - [2028.08, -15.99]
        - [2028.19, -17.37]
        - [2028.3, -18.37]
evidence:
  - label: "Size of the delay, Gaia alone"
    value: "14.0 +- 2.3 minutes, opposite to the bright star"
  - label: "Gain in chi2 over no delay (Gaia alone)"
    value: "30"
  - label: "Bright star / eclipsing pair"
    value: "3.0 +- 0.2 / 3.5 +- 0.2 suns"
  - label: "Light of the pair"
    value: "7 +- 2%"
  - label: "Distance between star and pair"
    value: "3.7 au"
  - label: "Result for the entry"
    value: "Confirmed"
---

TIC 66955501 shows eclipses every 0.6543 days. Gaia also found a wide orbit of about 1038 days. The entry shows that the eclipses come early and late with that orbit, as expected if the eclipsing pair circles a third star. It left the masses open and called the link a candidate. We tested it with data that the entry did not use for timing: the brightness that Gaia itself measured.

## Findings

**Gaia sees the delay too.** We fitted the Gaia brightness with a free eclipse shape, a free inner period and a free size of the delay. Only the shape of the wide orbit came from the Gaia catalogue. The delay has a half-size of 14.0 +- 2.3 minutes. The sign is right as well: the pair moves opposite to the bright star. A clock without delay fits worse by 30 in chi2.

**This allows us to weigh the system.** The Gaia speeds give the size of the bright star's path. The delays give the size of the pair's path. Together with the Gaia positions they give both masses, with no assumed mass ratio:

| Quantity | Value |
|---|---|
| Bright star | 3.0 +- 0.2 suns |
| Eclipsing pair, both stars together | 3.5 +- 0.2 suns |
| Distance between them (mean) | 3.7 au |
| Outer period | 1038 +- 4 days |
| Half-size of the delay, all data | 14.2 minutes |
| Share of the light that comes from the pair | 7 +- 2% |

The entry left the masses open, so there is nothing to compare with.

**The light fits as well.** The dips take roughly 2% of all light. The pair gives only 7%, so it loses about 30% of its own light in an eclipse. That is possible for two stars that partly cover each other.

**One orbit fits all data.** Positions, speeds, the Gaia clock and the clocks of ASAS-SN, ZTF and TESS all agree within their errors. The entry took the size of the delay from three TESS sectors (15.8 minutes). Our fit of all data gives 14.2.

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
- **Orbits of other stars.** The orbits of the other two stars fit much worse (gain 8 and 5 against 30).
- **Planted delays.** We put delays of 0, 8 and 16 minutes into shuffled Gaia data. They came back right to 1 minute on average, with a scatter of 1 to 3 minutes.
- **Two separate clocks.** We repeated the mass fit with the Gaia clock only and with the other surveys only. The masses agree within 0.1 suns.

## Limits

- The Gaia clock is weaker here than for the other two stars, because the star has only 75 passes.
- We treated the delay as pure light travel time. The third star also pulls directly on the pair. For these periods that effect should be seconds, not minutes, but we did not fit it.
- The light share assumes that Gaia's speeds belong to the bright star alone.
- The errors do not include a possible error of the ground survey reductions, which we took from the entry.

## Next steps

- **Time an eclipse in 2027.** The delay is near its latest point now (+9 minutes in December 2026). The next change should be towards earlier eclipses.
- **Report the eclipse of December 12, 2026.** The entry gave a forecast for that night. We found no published result.
- **Look for the lines of the pair.** With 7% of the light they are within reach of a good spectrum. Their speeds would give the two masses inside the pair.
