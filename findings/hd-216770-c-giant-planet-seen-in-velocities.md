---
id: hd-216770-c-giant-planet-seen-in-velocities
name: "HD 216770 c"
short_description: "Velocities from 2000 to 2024 support the proposed outer giant planet of HD 216770"
claim: "CORALIE and HARPS velocities of HD 216770 over 24 years show a slow curve beside the known planet of 116 days. With Gaia DR4 and Hipparcos positions they favor an outer companion of 4.5 Jupiters (95%: 3.4 to 6.0) and about 41 years (28 to 81). Do Ó et al. 2026 had proposed this companion from positions."
claim_type: candidate
kind: exoplanet
uat:
  - Exoplanets
  - Exoplanet systems
  - Radial velocity
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 343.975016
  dec_deg: -26.659627
identifiers:
  - "HD 216770"
  - "HIP 113238"
  - "Gaia DR4 6610107504955838336"
summary_rows:
  - label: mass
    value: "4.5 MJup"
    dim: "3.4 to 6.0"
  - label: period
    value: "about 41 years"
    dim: "28 to 81"
  - label: distance from the star
    value: "about 11.5 AU"
  - label: velocity nights
    value: "207"
  - label: inner planet, period
    value: "116.1 days"
  - label: distance from Earth
    value: "120 light-years"
reproduce:
  command: "cd outer-giants && python3 recheck.py"
  files:
    - path: findings/code/hd-216770-c-giant-planet-seen-in-velocities/hd216770.csv
      label: The numbers in the chart
    - path: findings/code/hd-216770-c-giant-planet-seen-in-velocities/HD216770_nights.csv
      label: CORALIE and HARPS, 207 nights
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/0e74486c6fa978a0ccbb364d71adfdc67c787cca"
  data_inputs: "HARPS RVBank velocities; CORALIE reduced spectra (ESO archive, public since 6 November 2026); Gaia DR4 epoch astrometry; Hipparcos; Hipparcos-Gaia catalogue (Brandt 2021); Exopost DR4GT5 (arXiv:2611.12841)"
credit:
  observed_by: "Geneva Observatory (CORALIE); ESO HARPS programmes including Mayor, Udry, Gandolfi and Trifonov via HARPS RVBank; ESA Gaia and Hipparcos"
  measured_by: "Mrigank with AI models, from public velocities and positions"
  found_by: "Do Ó et al. 2026 (arXiv:2609.37160; candidate); Exopost (arXiv:2611.12841; catalogue fit). Velocity support: Mrigank, with AI assistance (Claude and GPT models). The date is the date of our analysis"
data:
  survey: "CORALIE, HARPS, Gaia DR4, Hipparcos"
  release: "HARPS RVBank; CORALIE data release of 6 November 2026; Gaia DR4"
  usage_rules: "Public data. ESO: cite the CORALIE data release, and for HARPS and NIRPS the programme IDs. Gaia and Hipparcos: credit ESA."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and exoplanet.eu"
    - "arXiv and the full text in OpenAlex"
    - "GitHub, Skydex, Sciscape"
    - "Exopost"
    - "ADS was not searched; VizieR did not answer"
  result: "exoplanet.eu lists HD 216770 c as a candidate (4.6 +33.3/-2.6 Jupiters at 13.4 AU, no period) after Do Ó et al. 2026, who used 16 CORALIE measurements at 15 epochs for a sensitivity estimate. Li et al. 2026 (arXiv:2611.31419) reported acceleration and 116.09 days for planet b."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-216770-c-giant-planet-seen-in-velocities/hd216770.csv", "x": "year", "y": ["coralie", "harps"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Star velocity, inner planet removed (m/s)"
    series:
      - label: "CORALIE, 144 nights"
        style: points
        points:
          [[2000.69, 24.15, 5.87], [2000.78, 29.43, 5.06], [2001.47, 13.37, 4.19], [2001.76, 5.19, 3.31], [2001.87, 9.23, 4.45], [2002.47, 23.48, 4.18], [2002.47, 16.15, 4.65], [2002.52, 34.42, 4.7],
           [2002.75, 8.36, 4.27], [2002.86, 41.42, 4.21], [2002.95, 26.56, 3.61], [2002.95, 22.96, 3.86], [2003.58, -2.36, 6.07], [2003.65, 19.5, 5.59], [2003.67, -8.86, 5.73], [2006.71, 6.26, 4.96],
           [2006.74, 20.61, 5.51], [2007.7, 6.78, 3.49], [2008.96, -0.76, 3.27], [2009.48, -5.14, 3.83], [2009.66, -11.63, 3.45], [2009.72, -11.96, 2.48], [2011.63, 5.24, 3.72], [2011.75, -6.03, 3.04],
           [2012.74, -24.72, 1.68], [2012.98, -17.59, 4.76], [2013.65, -17.2, 5.08], [2013.8, -10.24, 2.49], [2013.95, -21.64, 1.8], [2014.34, -15.58, 2.73], [2014.35, -12.31, 2.18], [2014.35, -14.12, 1.92],
           [2014.35, -17.01, 1.93], [2014.35, -0.39, 2.72], [2014.36, -12.37, 2.87], [2014.36, -14.08, 1.99], [2014.37, -17.33, 1.87], [2014.37, -17.27, 1.78], [2014.37, -21.99, 2.45], [2014.37, -12.17, 1.83],
           [2014.38, -18.4, 2.1], [2014.38, -2.66, 2.45], [2014.48, -16.32, 1.96], [2014.62, -9.19, 3.09], [2014.63, -14.01, 3.59], [2014.63, -22.44, 3.63], [2014.63, -19.01, 3.76], [2014.64, -14.68, 3.64],
           [2014.7, -6.4, 3.33], [2014.74, -13.17, 1.93], [2014.74, -10.05, 2.79], [2014.75, -16.36, 2.83], [2014.76, -13.95, 2.8], [2014.77, -22.44, 2.38], [2014.81, -19.08, 2.02], [2015.46, -31.88, 3.65],
           [2015.66, -16.6, 4.83], [2015.67, -17.54, 3.98], [2015.69, 3.75, 6.49], [2015.69, -21.63, 18.42], [2015.7, -25.47, 6.85], [2016.62, -8, 2.12], [2016.62, -12.37, 1.97], [2016.63, -18.68, 3.07],
           [2016.63, -7.63, 4.15], [2016.64, -9.22, 3.11], [2016.64, -13.46, 2.74], [2016.64, -10.76, 2.48], [2016.69, -16.35, 1.51], [2016.71, -10.02, 1.6], [2016.72, -3.68, 2.5], [2016.72, -9.83, 1.69],
           [2016.74, -14.99, 1.83], [2016.75, -11.54, 1.5], [2016.76, -11.52, 1.55], [2016.89, -16.29, 3.03], [2016.89, -14.53, 2.58], [2017.37, -13.34, 2.36], [2017.49, -7.97, 2.03], [2017.55, -8.11, 2.93],
           [2017.55, -14.47, 2.45], [2017.58, 3.03, 7.84], [2017.59, -9.74, 2.01], [2017.63, -17.55, 1.94], [2017.63, -17.41, 1.97], [2017.66, -25.96, 2.08], [2017.68, -17.43, 3.8], [2017.73, -22.83, 3.65],
           [2017.74, -12.35, 3.05], [2017.77, -9.24, 10.74], [2017.78, -11.55, 3.83], [2017.86, -13.4, 1.69], [2017.93, -14.52, 2.4], [2018, -4.91, 3.29], [2018.46, -11.87, 4.56], [2018.61, -20.89, 3.21],
           [2018.66, -18.85, 1.99], [2018.66, -18.55, 2.56], [2018.73, -23.11, 7.47], [2018.74, -7.52, 5.99], [2018.76, -13.89, 2.39], [2018.81, -8.37, 2.47], [2018.89, -11.69, 2.42], [2018.9, -8.62, 2.26],
           [2019.32, -13.5, 3.44], [2019.33, -14.92, 2.4], [2019.57, -9.6, 2.3], [2019.59, -6.9, 4.15], [2019.59, -7.44, 4.69], [2019.65, -6.82, 2.1], [2019.66, -11.18, 1.93], [2019.74, -11.47, 4.39],
           [2019.75, -4.06, 4.7], [2019.83, -5.47, 4.99], [2019.89, -9.64, 2.54], [2019.94, -14.84, 2.35], [2020.91, -8.74, 3.28], [2021.41, -14.01, 4.37], [2021.43, -18.69, 3.69], [2021.55, 0.97, 4.83],
           [2021.59, -13.65, 2.39], [2021.61, -8.95, 2.15], [2021.74, -11.46, 2.29], [2021.81, -9.1, 2.21], [2022.34, -14.24, 3.53], [2022.4, -3.47, 2.03], [2022.65, -11.38, 2.88], [2022.79, -10.7, 2.49],
           [2023.44, -4.12, 2.07], [2023.58, -1, 2.94], [2023.64, -4.5, 1.85], [2023.7, -1.15, 2.29], [2024.46, -2, 3.18], [2024.47, -9.17, 3.71], [2024.51, -18.34, 3.28], [2024.56, 0.64, 6.48],
           [2024.62, -3.8, 3.17], [2024.67, 1.76, 3.73], [2024.72, 1.17, 5.55], [2024.76, 11.65, 3.4], [2024.8, -0.43, 3.74], [2024.84, -10.05, 3.66], [2024.89, 12.16, 5.75], [2024.96, 5.96, 4.17]]
      - label: "HARPS, 63 nights"
        style: points
        points:
          [[2003.82, 19.06], [2004.71, 14.43], [2004.71, 14.78], [2004.71, 15.13], [2004.72, 15.49], [2004.72, 13.99], [2004.72, 16.24], [2004.73, 18.29],
           [2004.73, 20.3], [2009.73, -8.8], [2009.75, -8.92], [2009.76, -3.48], [2009.77, -2.33], [2009.78, -8.03], [2009.79, -9.12], [2009.81, -6.11],
           [2009.83, -6.25], [2009.84, -4.55], [2009.84, -4.25], [2009.88, -8.94], [2009.88, -10.37], [2009.89, -10.19], [2009.9, -8.19], [2009.9, -6.74],
           [2009.91, -9.23], [2009.91, -8.44], [2009.92, -6.81], [2009.92, -7.16], [2012.46, -13.51], [2013.91, -12.06], [2016.47, -17.15], [2016.47, -16.82],
           [2016.47, -16.68], [2016.6, -14.74], [2016.61, -14.25], [2016.81, -11.91], [2016.82, -12.41], [2017.63, -15.04], [2017.64, -17.66], [2017.68, -12.62],
           [2017.69, -12.6], [2017.9, -10.82], [2017.91, -8.91], [2018.29, -12.93], [2018.34, -20.95], [2018.36, -16.88], [2018.54, -23.76], [2018.55, -17.08],
           [2018.56, -13.98], [2018.57, -15], [2018.73, -13.36], [2018.73, -14.79], [2018.73, -11.44], [2018.87, -17.69], [2018.91, -9.44], [2018.92, -11.85],
           [2018.98, -11.85], [2018.99, -12.95], [2019.51, -6.81], [2019.53, -4.98], [2019.58, -5.27], [2019.66, -6.36], [2019.68, -8.44]]
      - label: "Best orbit"
        style: line
        points:
          [[2000.14, 17.8], [2000.36, 18.38], [2000.59, 18.92], [2000.92, 19.64], [2001.15, 20.06], [2001.37, 20.42], [2001.59, 20.72], [2001.82, 20.95],
           [2002.04, 21.11], [2002.26, 21.19], [2002.49, 21.18], [2002.71, 21.09], [2002.94, 20.91], [2003.05, 20.79], [2003.27, 20.47], [2003.49, 20.06],
           [2003.72, 19.56], [2003.94, 18.97], [2004.05, 18.64], [2004.28, 17.92], [2004.39, 17.53], [2004.61, 16.7], [2004.84, 15.79], [2005.06, 14.83],
           [2005.4, 13.28], [2005.73, 11.64], [2005.96, 10.51], [2007.07, 4.69], [2007.41, 2.98], [2007.86, 0.79], [2008.19, -0.78], [2008.42, -1.78],
           [2008.86, -3.67], [2009.2, -4.98], [2009.54, -6.2], [2009.76, -6.96], [2009.98, -7.68], [2010.21, -8.36], [2010.43, -9], [2010.65, -9.6],
           [2010.99, -10.43], [2011.21, -10.93], [2011.44, -11.4], [2011.77, -12.04], [2012, -12.42], [2012.33, -12.94], [2012.67, -13.38], [2012.89, -13.64],
           [2013.23, -13.98], [2013.45, -14.17], [2014.01, -14.53], [2014.35, -14.68], [2014.9, -14.81], [2015.24, -14.82], [2015.58, -14.79], [2015.91, -14.72],
           [2016.25, -14.6], [2016.58, -14.44], [2017.03, -14.18], [2017.37, -13.94], [2017.81, -13.56], [2018.48, -12.88], [2018.93, -12.35], [2019.49, -11.62],
           [2019.83, -11.14], [2020.27, -10.45], [2020.83, -9.51], [2021.17, -8.91], [2021.84, -7.62], [2022.62, -5.97], [2023.07, -4.95], [2023.52, -3.89],
           [2023.74, -3.34], [2024.41, -1.61], [2025.2, 0.55], [2025.64, 1.85], [2025.98, 2.86], [2026.31, 3.88], [2026.87, 5.65]]
---

## Plain-language summary
HD 216770 is an orange star 120 light-years away with one known planet. In 2026 another team proposed a second, heavier planet far out, because the star moves along a slightly curved path on the sky. We looked at 24 years of velocities. They show the slow curve that such a planet should cause.

## Introduction
The earlier estimate of the mass ran from 2 to 38 Jupiters, so it could also have been a brown dwarf. Velocities can narrow this down.

## Methods
Exopost fitted a planet-mass companion far from the known orbit in this system. Its catalogue uses astrometry and Gaia velocity variability. We selected such systems to look for support in archival velocities. The rule was written first and kept on our computer, so its date cannot be checked from outside. It asks for (A) a clear gain in the velocities, above 100 shuffled copies, (B) agreement with the positions and (C) no link to the shape of the spectral lines. We ran fewer copies than planned (52 here). The final fit uses velocities and positions together, with both planets. Single-companion checks recovered periods close to published values for HD 217107 c and HD 68475 b. HARPS got new fibres in 2015 and its spectra of this star were then reduced with another line mask, so we allowed a broad offset across the upgrade.

## Results
The outer orbit improves the ln likelihood by 67. The best shuffled copy reached 13. The fitted extra noise of HARPS before 2015 falls from 11.2 to 1.9 m/s. In a simple fit penalized chi-squared falls from 581 to 183 for 207 nights.

Positions and velocities together give 3.4 to 6.0 Jupiters (95%), favoring a planetary mass under this model.

We recover the 116.1 days of Li et al. for the known planet, not the 118.45 that the NASA archive lists. One CORALIE night was clipped, and two windows with apparent common CORALIE shifts were left out (MJD 60490.4-60492.9 and 60605.0-60605.9).

## Discussion
Part C of our rule is not met. In the early HARPS spectra the line width and the contrast follow the slow curve (r = −0.69 and 0.77, where the limit is 0.5). The later HARPS width still exceeds the cutoff (r = 0.54, opposite sign), and so does the CORALIE contrast of 2007 to 2014 (−0.60). The gain stays at 68 when line width and bisector are fitted too. Activity of the star is not excluded.

The data cover only part of one orbit. Against a simple parabola the closed orbit gains only 8 in ln likelihood, so the curve is clear but the period is not. The velocities alone give at least 1.8 Jupiters; the higher mass comes from the positions. With the inner signal removed, the velocity should rise by about 10 (4 to 23) m/s from mid-2027 to mid-2031. A second AI model fitted overlapping data without seeing our numbers and found 3.7 (2.5 to 5.2) Jupiters. This is a consistency check, not independent confirmation. No astronomer has reviewed this yet.
