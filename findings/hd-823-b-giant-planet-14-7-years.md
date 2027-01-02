---
id: hd-823-b-giant-planet-14-7-years
name: "HD 823 b"
short_description: "A planet of 2.1 Jupiters on a 14.7-year orbit, from 23 years of velocities plus star positions"
claim: "Exopost previously flagged the long-period candidate. The combined CORALIE and astrometric fit supports a companion of 2.13 +0.17/−0.16 Jupiter masses with a period of 5,360 +170/−120 days. HARPS reproduces the predicted decline."
claim_type: confirmation
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - Astrometric exoplanet detection
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 3.136624
  dec_deg: -30.860937
identifiers:
  - "HD 823"
  - "HIP 1003"
  - "Gaia DR4 2319816363189763456"
summary_rows:
  - label: mass
    value: "2.13 MJup"
    dim: "+0.17/−0.16"
  - label: period
    value: "5,360 days"
    dim: "+170/−120"
  - label: distance from the star
    value: "5.7 AU"
  - label: eccentricity
    value: "0.47"
    dim: "±0.03"
  - label: velocity semi-amplitude K
    value: "27.8 m/s"
    dim: "±1.2"
  - label: distance from Earth
    value: "156 light-years"
reproduce:
  command: "cd hd823-hd24045-hd136257 && python3 recheck.py"
  files:
    - path: findings/code/hd-823-b-giant-planet-14-7-years/hd823.csv
      label: The numbers in the chart
    - path: findings/code/hd-823-b-giant-planet-14-7-years/HD823_CORALIE_nights.csv
      label: 126 CORALIE nights
    - path: findings/code/hd-823-b-giant-planet-14-7-years/HD823_HARPS_nights.csv
      label: 48 HARPS nights
    - path: findings/code/hd-823-b-giant-planet-14-7-years/HD823_NIRPS_nights.csv
      label: 43 NIRPS nights
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/0e74486c6fa978a0ccbb364d71adfdc67c787cca"
  data_inputs: "CORALIE reduced spectra (ESO archive, public since 6 November 2026); Gaia DR4 epoch astrometry; Hipparcos; Hipparcos-Gaia catalogue (Brandt 2021); Exopost DR4GT5 (arXiv:2611.12841); HARPS and NIRPS spectra (ESO archive)"
credit:
  observed_by: "Geneva Observatory (CORALIE, Euler telescope, La Silla); ESA Gaia and Hipparcos; ESO La Silla (HARPS, NIRPS) programmes 108.22KV and 112.25YG"
  measured_by: "Mrigank with AI models, from velocities in the public files"
  found_by: "Exopost (W. Thompson et al., arXiv:2611.12841, fits of December 2026) previously flagged this long-period candidate from a catalogue fit including astrometry and Gaia velocity variability. Velocity analysis: Mrigank, with AI assistance (Claude and GPT models). The letter is a working label. The date is the date of our analysis"
data:
  survey: "ESO archive, Gaia DR4, Hipparcos"
  release: "CORALIE data release of 6 November 2026; Gaia DR4"
  usage_rules: "Public data. ESO: cite the CORALIE data release, and for HARPS and NIRPS the programme IDs. Gaia and Hipparcos: credit ESA."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and exoplanet.eu"
    - "arXiv and the web"
    - "GitHub, Skydex, Sciscape"
    - "Exopost"
    - "ADS and the full text of Zenodo records were not searched; VizieR did not answer"
  result: "Exopost's automatic fit to the positions predicts a companion of 2.4 Jupiters at 5.1 AU. We found no published velocity orbit and no named planet. The Geneva team probably knows this planet already: HD 823 was observed in its HARPS programme 108.22KV, which took 26 systems from a sample chosen for having an outer giant planet (Delisle et al. 2025, arXiv:2509.26232). We claim no priority over them."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-823-b-giant-planet-14-7-years/hd823.csv", "x": "year", "y": ["coralie", "harps"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Star velocity (m/s)"
    series:
      - label: "CORALIE, 126 nights"
        style: points
        points:
          [[2001.77, -49.36, 16.45], [2001.86, -36.58, 16.47], [2001.86, -33.22, 16.18], [2003.7, 5.54, 16.76], [2003.8, 23.81, 16.89], [2003.97, 4.31, 16.95], [2003.99, 10.59, 16.94], [2003.99, 20.72, 16.85],
           [2004.57, 35.76, 17.5], [2004.65, 9.56, 16.46], [2004.66, 3.43, 16.67], [2004.69, 14.33, 18.5], [2004.7, 40.28, 16.84], [2004.71, 26.54, 16.43], [2004.71, 40.66, 16.73], [2004.77, 37.44, 16.77],
           [2004.78, 41.24, 16.95], [2004.78, 29.45, 17.6], [2004.79, 14.17, 17.65], [2004.8, 19.15, 16.45], [2004.86, 25.33, 16.43], [2004.94, 86.4, 16.8], [2004.98, 78.04, 16.83], [2004.98, 29.09, 17.77],
           [2005.63, 18.02, 19.62], [2005.71, 32.65, 16.31], [2005.95, 48.4, 18.08], [2006.5, 18.18, 17.44], [2006.64, 18.56, 19.04], [2006.83, 17.23, 17.54], [2006.88, 22.54, 16.84], [2006.9, 17.02, 17.13],
           [2007.5, -1.18, 9.36], [2007.68, 6.14, 9.56], [2008, 4.21, 9.51], [2008.69, -11.32, 9.24], [2008.72, -8.16, 9.48], [2008.94, -5.77, 9.74], [2009.41, 5.04, 10.11], [2009.67, 3.47, 9.74],
           [2009.72, -7.02, 9.38], [2009.98, -10.68, 9.22], [2010.49, 1.4, 9.54], [2010.66, -1.24, 9.32], [2011.03, 6.23, 9.72], [2011.04, -4.93, 9.54], [2011.7, -8.31, 9.41], [2011.7, -13.61, 9.39],
           [2011.77, -2.38, 9.42], [2013.49, -5.78, 9.99], [2013.63, -14.64, 9.39], [2013.73, -19.69, 9.57], [2013.78, -2.38, 9.6], [2013.92, -25.4, 9.83], [2013.95, -10.63, 9.33], [2014.39, -6.55, 11.07],
           [2014.49, -12.05, 10.39], [2014.53, 0.08, 9.59], [2014.54, -16.59, 9.82], [2014.61, -5.2, 9.5], [2014.76, -7.1, 9.85], [2014.78, -11.2, 9.34], [2015.47, -30.33, 7.42], [2015.51, -15.76, 8.75],
           [2015.55, -33.76, 9.89], [2015.67, -23.4, 5.66], [2016.04, -27.06, 5.22], [2016.66, -30.92, 4.85], [2016.68, -26.89, 4.97], [2016.73, -27.3, 4.92], [2016.85, -27.17, 5.08], [2016.91, -19.57, 5],
           [2016.93, -21.55, 5.24], [2017.88, 9.3, 5.13], [2018.52, 17.66, 5.68], [2018.52, 19.79, 5.49], [2018.59, 21.39, 4.84], [2018.61, 25.01, 5.67], [2018.69, 28.46, 5.9], [2018.75, 19.13, 5.49],
           [2018.89, 28.79, 5.54], [2018.93, 20.27, 8.06], [2018.96, 27.28, 5.48], [2019.47, 24.34, 5.54], [2019.66, 45.74, 5.85], [2019.67, 27.37, 5.56], [2019.75, 31.15, 8.19], [2019.82, 26.44, 5.34],
           [2019.91, 28.86, 5.86], [2019.92, 35.7, 5.57], [2020.03, 27.55, 5.99], [2020.9, 19.22, 5.87], [2020.93, 33.65, 5.59], [2021.02, 23.49, 6.18], [2021.37, 38.4, 17.59], [2021.43, 18.91, 6.02],
           [2021.55, 25.81, 5.84], [2021.55, 7.07, 5.32], [2021.58, 20.81, 5.79], [2021.59, 22.92, 4.95], [2021.61, 22.11, 4.97], [2021.67, 18.33, 5.45], [2021.78, 10.24, 6.2], [2021.84, 6.81, 6.09],
           [2021.9, 22.8, 6.75], [2021.96, 11.04, 5.15], [2022.01, 14.69, 5.32], [2022.51, 11.05, 6.29], [2022.7, 12.52, 5.52], [2022.77, 16.81, 5.26], [2022.85, -0.67, 5], [2023.49, 9.27, 5.07],
           [2023.5, 7.11, 5.37], [2023.63, 4.6, 5.07], [2023.73, 1.13, 5.35], [2024.02, 3.68, 5.42], [2024.54, 0.97, 2.83], [2024.62, 1.76, 3.72], [2024.67, 0.34, 3.15], [2024.71, 2.04, 5.3],
           [2024.76, 3.91, 3.18], [2024.8, -0.74, 2.77], [2024.84, -7.6, 3.59], [2024.86, -0.63, 3.34], [2024.95, 2.07, 5.2], [2024.99, 0.85, 3.38]]
      - label: "HARPS, 48 nights"
        style: points
        points:
          [[2023.72, 8.09], [2023.73, 8.31], [2023.73, 7.11], [2023.73, 5.45], [2023.74, -0.17], [2023.74, 2.9], [2023.75, 5.71], [2023.78, 1.69],
           [2023.78, 6.01], [2023.82, 0.04], [2023.83, 4.99], [2023.84, 4.24], [2023.87, -1.61], [2023.91, 13.75], [2023.93, 6.3], [2023.94, 4.71],
           [2023.95, 3.46], [2024.36, 5.67], [2024.42, 1.67], [2024.42, 2.18], [2024.43, 0.9], [2024.48, 3.37], [2024.48, -0.32], [2024.56, 7.78],
           [2024.57, 0.64], [2024.57, 1.42], [2024.64, -5.34], [2024.67, 2.78], [2024.7, 1.12], [2024.81, -6.63], [2024.81, -2.29], [2024.82, -1.13],
           [2024.83, 2.33], [2024.84, -1.47], [2024.84, 0.16], [2024.89, -3.11], [2024.9, -1.7], [2024.97, -3.58], [2024.99, -3.89], [2025.03, -6.92],
           [2025.43, -2.33], [2025.47, 0.62], [2025.48, -4.47], [2025.53, -2.31], [2025.54, -7.17], [2025.65, -1.61], [2025.69, 0.04], [2025.69, 0.55]]
      - label: "Best orbit, 14.7 years"
        style: line
        points:
          [[2001.25, -23.55], [2001.44, -23.87], [2001.54, -23.96], [2001.63, -23.99], [2001.73, -23.96], [2001.83, -23.86], [2001.93, -23.68], [2002.02, -23.39],
           [2002.12, -22.99], [2002.22, -22.46], [2002.32, -21.77], [2002.41, -20.91], [2002.51, -19.85], [2002.61, -18.56], [2002.7, -17.02], [2002.8, -15.21],
           [2002.9, -13.11], [2003, -10.7], [2003.09, -7.99], [2003.19, -4.99], [2003.29, -1.76], [2003.39, 1.66], [2003.58, 8.71], [2003.68, 12.13],
           [2003.77, 15.36], [2003.87, 18.32], [2003.97, 20.95], [2004.07, 23.21], [2004.16, 25.09], [2004.26, 26.61], [2004.36, 27.79], [2004.45, 28.66],
           [2004.55, 29.26], [2004.65, 29.63], [2004.75, 29.8], [2004.84, 29.8], [2004.94, 29.66], [2005.04, 29.41], [2005.14, 29.06], [2005.23, 28.64],
           [2005.43, 27.64], [2005.72, 25.87], [2006.69, 19.37], [2006.98, 17.47], [2007.37, 15.03], [2007.76, 12.69], [2008.25, 9.91], [2008.83, 6.76],
           [2009.41, 3.78], [2010, 0.93], [2010.78, -2.72], [2011.75, -7.11], [2013.4, -14.36], [2014.28, -18.09], [2014.86, -20.44], [2015.25, -21.87],
           [2015.44, -22.5], [2015.64, -23.06], [2015.74, -23.31], [2015.93, -23.71], [2016.13, -23.95], [2016.22, -23.99], [2016.32, -23.97], [2016.42, -23.88],
           [2016.51, -23.71], [2016.61, -23.44], [2016.71, -23.06], [2016.81, -22.55], [2016.9, -21.88], [2017, -21.05], [2017.1, -20.02], [2017.19, -18.77],
           [2017.29, -17.27], [2017.39, -15.5], [2017.49, -13.44], [2017.58, -11.08], [2017.68, -8.41], [2017.78, -5.46], [2017.88, -2.25], [2017.97, 1.15],
           [2018.17, 8.19], [2018.26, 11.63], [2018.36, 14.9], [2018.46, 17.9], [2018.56, 20.58], [2018.65, 22.89], [2018.75, 24.83], [2018.85, 26.41],
           [2018.95, 27.64], [2019.04, 28.55], [2019.14, 29.19], [2019.24, 29.59], [2019.33, 29.78], [2019.43, 29.81], [2019.53, 29.69], [2019.63, 29.45],
           [2019.72, 29.12], [2019.82, 28.71], [2019.92, 28.24], [2020.11, 27.16], [2020.31, 25.96], [2020.5, 24.69], [2021.18, 20.11], [2021.47, 18.19],
           [2021.86, 15.72], [2022.25, 13.35], [2022.45, 12.21], [2023.03, 8.92], [2023.32, 7.35], [2023.81, 4.83], [2024.29, 2.41], [2024.68, 0.53],
           [2025.46, -3.1], [2026.43, -7.47]]
---

## Plain-language summary
HD 823 is a star estimated to be a little less massive than the Sun, 156 light-years away. For 23 years a telescope in Chile recorded how fast it moves toward us or away from us. The speed rises and falls once every 14.7 years. A planet of about two Jupiters, slightly farther out than Jupiter is from the Sun, explains it. The star's tiny shift on the sky, seen by two satellites, fits the same planet.

## Introduction
Planets this far out take more than a decade per orbit. Velocities alone give a minimum mass. Positions add the tilt.

## Methods
Exopost fitted 84,802 stars automatically in December 2026. We asked whether old CORALIE velocities follow the orbits it predicts, with a rule written first (kept on our computer, so its date cannot be checked from outside). We screened 26 stars and then 34 more. The repository lists every departure from the written plan. Two 2024 windows with velocity shifts common to many stars were left out.

The final fit uses velocities and positions together. Before fitting or plotting the HARPS and NIRPS velocities, we wrote down what the CORALIE orbit predicts for them. We saw two HARPS and four NIRPS values during header checks before recording the prediction. One further CORALIE night was clipped at 5 sigma.

## Results

| Data used | Period (days) | Mass (Jupiters) |
|---|---|---|
| Positions only | 2,585 to 11,450 | 1.4 to 4.4 |
| CORALIE velocities only | 5,335 | at least 2.0 |
| CORALIE and astrometry | 5,142 to 5,704 | 1.84 to 2.47 |

The ranges are 95%. None of 200 shuffled copies of the velocities matched the peak of the circular scan.

Gaia DR4 lists the star in nss_acceleration_astro (JerkColour, catalogue significance 5.6), so it moves along a curved path. We found no Gaia orbital solution.

The main HARPS prediction was −5.15 m/s per year (95%: −6.13 to −4.16), and HARPS measured −4.60 ± 0.74. The simple recheck gives −4.9 predicted and −4.6 ± 0.8 measured. Straight-line, parabola and cubic fits all predict a rise instead. NIRPS measured −1.9 ± 2.9, which is inconclusive.

## Discussion
The second part of our rule was a near miss. 1.06% of simulated unrelated orbits matched or exceeded our score, above the 1% cutoff.

The CORALIE line width after 2014 follows the velocity (r = 0.63), with the opposite sign in HARPS (−0.53). Both exceed the 0.5 limit in the third part of our rule, which our script missed because it pooled the instrument eras. With line width, bisector and contrast terms in each era the orbit stays (5,294 days, 27.0 m/s).

The orbit survives leaving out the ten most helpful nights, one by one or together. Leaving out any one season keeps the period between 5,211 and 5,334 days, except late 2003 (5,796 days). It needs both peaks: without all data before 2007, the period is no longer fixed.

**The star has its own activity cycle, and it is not the planet.** We measured calcium and hydrogen lines in all 149 CORALIE spectra. The core of the hydrogen line swings with a period near 7.2 years (gain 31.9, best of 60 shuffled copies 15.4). At the planet's period it is weak (gain 5.0). A cycle of this shape adds about 2.7 ± 0.9 m/s, against 28 m/s for the planet. Adding calcium and hydrogen terms changes K from 27.9 to 26.4 m/s. By the rule we wrote before measuring the lines, the cycle is not the cause. The 7.2-year search came afterwards. This period is near half of the planet's, so the eccentricity may be slightly off.

**More attempts to break the result.** We asked two AI models (GPT-6.3 Astra and Gemini 4 Neon) to break this claim before posting, and it survived both. An independent joint fit that allows an extra trend in 2007–14 finds +4.4 m/s per year and shifts the period from 5,319 to 5,219 days and the mass from 2.22 to 2.37 Jupiters. The cycle explains only part of this trend, and HARPS favors the fit without it. Our errors assume constant offsets within each era. We have no calibrated false-positive probability for the full search, including follow-up choices.

The velocity should drop by about 4.5 m/s from mid-2027 to mid-2028, turn in late 2030 and rise by roughly 56 m/s to early 2034. Models refitting the same data are not independent confirmation. No astronomer has reviewed this yet.
