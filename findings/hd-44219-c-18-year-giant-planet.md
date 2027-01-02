---
id: hd-44219-c-18-year-giant-planet
name: "HD 44219 c"
short_description: "A candidate outer giant near 18 years around HD 44219"
claim: "The drift of HD 44219 reported by Naef et al. 2010 seems to turn around in HARPS velocities up to 2021. The 17.4-year baseline covers nearly one nominal cycle. A joint fit with Gaia DR4 and Hipparcos favors 18.0 years (95%: 16.8 to 28) and 4.8 Jupiter masses (4.0 to 6.1)."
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
  ra_deg: 95.060038
  dec_deg: -10.725089
identifiers:
  - "HD 44219"
  - "HIP 30114"
  - "Gaia DR4 3001428566419966592"
summary_rows:
  - label: mass
    value: "4.8 MJup"
    dim: "4.0 to 6.1"
  - label: period
    value: "18.0 years"
    dim: "16.8 to 28"
  - label: distance from the star
    value: "7.1 AU"
  - label: velocity semi-amplitude K
    value: "36 m/s"
  - label: velocity nights
    value: "64"
  - label: distance from Earth
    value: "173 light-years"
reproduce:
  command: "cd outer-giants && python3 recheck.py"
  files:
    - path: findings/code/hd-44219-c-18-year-giant-planet/hd44219.csv
      label: The numbers in the chart
    - path: findings/code/hd-44219-c-18-year-giant-planet/HD44219_nights.csv
      label: 64 HARPS nights
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/0e74486c6fa978a0ccbb364d71adfdc67c787cca"
  data_inputs: "HARPS RVBank velocities; Gaia DR4 epoch astrometry; Hipparcos; Hipparcos-Gaia catalogue (Brandt 2021); Exopost DR4GT5 (arXiv:2611.12841)"
credit:
  observed_by: "ESO HARPS programmes 072.C-0488, 183.C-0972, 090.C-0421, 099.C-0458, 0100.C-0097, 0101.C-0379 and 106.21R4.001 via HARPS RVBank; ESA Gaia and Hipparcos"
  measured_by: "Mrigank with AI models, from public velocities and positions"
  found_by: "Naef et al. 2010 (arXiv:1008.4600; drift and companion suggestion); Exopost (arXiv:2611.12841; catalogue fit). Orbital fit: Mrigank, with AI assistance (Claude and GPT models). The letter is a working label. The date is the date of our analysis"
data:
  survey: "HARPS, Gaia DR4, Hipparcos"
  release: "HARPS RVBank; Gaia DR4; Hipparcos"
  usage_rules: "Public data. Credit ESO HARPS programmes and the HARPS RVBank, ESA Gaia and Hipparcos."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and exoplanet.eu"
    - "arXiv and the full text in OpenAlex"
    - "GitHub, Skydex, Sciscape"
    - "Exopost"
    - "ADS was not searched; VizieR did not answer"
  result: "Naef et al. 2010 fitted planet b with a quadratic drift and suggested a longer-period companion. Philipot et al. 2023 (arXiv:2308.05417) used nearly the same HARPS nights and reported only b. We found no published orbit for the outer companion."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-44219-c-18-year-giant-planet/hd44219.csv", "x": "year", "y": ["harps"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Star velocity, inner planet removed (m/s)"
    series:
      - label: "HARPS, 64 nights"
        style: points
        points:
          [[2003.833, 13.82, 2.37], [2003.956, 12.93, 1.79], [2003.988, 18.65, 2.87], [2004.002, 17, 1.65], [2004.859, 20.7, 1.88], [2006.271, 28.35, 1.97], [2007.106, 28.24, 1.42], [2007.199, 22.87, 1.85],
           [2007.775, 24.94, 2.26], [2007.778, 26.25, 2.17], [2007.789, 20.74, 2.79], [2007.792, 29.55, 1.93], [2007.802, 24.38, 2.21], [2007.871, 24.55, 1.33], [2007.887, 24.21, 3.13], [2007.901, 27.64, 1.86],
           [2007.923, 27.9, 1.43], [2007.956, 25.3, 1.81], [2007.958, 31.21, 1.41], [2008.032, 22.94, 1.62], [2008.056, 22.3, 2.12], [2008.147, 26.07, 1.8], [2008.16, 30.46, 1.76], [2008.166, 29.95, 1.56],
           [2008.177, 30.61, 2.21], [2008.242, 31.55, 1.9], [2008.248, 29.74, 2.27], [2008.267, 24.59, 1.24], [2008.27, 23.65, 1.23], [2008.278, 23.42, 1.3], [2008.39, 24.25, 2.04], [2008.393, 24.97, 1.28],
           [2008.695, 28.57, 1.57], [2008.698, 24.56, 2.17], [2008.728, 26.79, 1.47], [2008.731, 26.17, 1.71], [2008.761, 23.94, 1.17], [2008.796, 20.38, 2], [2008.843, 26.18, 1.31], [2008.947, 26.65, 2.09],
           [2009.023, 22.78, 1.62], [2009.048, 25.23, 1.55], [2009.108, 22.65, 1.94], [2009.111, 25.09, 1.81], [2009.245, 23.94, 1.56], [2009.272, 25.78, 1.55], [2009.708, 23.11, 3.56], [2009.749, 22.24, 1.84],
           [2009.757, 21.71, 1.53], [2009.834, 16.53, 3.16], [2009.837, 16.26, 4.51], [2009.998, 22.99, 1.79], [2010.055, 21.02, 1.3], [2010.058, 23.1, 0.93], [2010.11, 22.32, 0.78], [2010.17, 25.38, 1.8],
           [2013.162, -9.83, 1.04], [2015.663, -48.21, 0.94], [2017.258, -34.41, 1.05], [2017.867, -24.05, 1.51], [2018.743, -12.11, 1.54], [2020.941, 13.97, 1.95], [2020.993, 8.68, 1.78], [2021.225, 10.66, 2.29]]
      - label: "Best orbit, 18 years"
        style: line
        points:
          [[2003.285, 13.06], [2003.451, 14.13], [2003.7, 15.63], [2003.95, 17.03], [2004.116, 17.9], [2004.531, 19.9], [2004.781, 20.97], [2005.03, 21.95],
           [2005.279, 22.84], [2005.528, 23.65], [2005.944, 24.8], [2006.359, 25.72], [2006.608, 26.16], [2006.858, 26.51], [2007.107, 26.78], [2007.356, 26.96],
           [2007.772, 27.05], [2008.187, 26.88], [2008.436, 26.65], [2008.602, 26.43], [2008.852, 26.01], [2009.018, 25.66], [2009.267, 25.04], [2009.433, 24.55],
           [2009.766, 23.39], [2010.015, 22.34], [2010.181, 21.55], [2010.43, 20.22], [2010.763, 18.15], [2011.012, 16.35], [2011.261, 14.33], [2011.51, 12.06],
           [2011.677, 10.4], [2011.926, 7.68], [2012.175, 4.66], [2012.424, 1.33], [2012.59, -1.07], [2012.84, -4.94], [2013.089, -9.13], [2013.255, -12.09],
           [2013.504, -16.75], [2013.754, -21.6], [2014.169, -29.84], [2014.418, -34.61], [2014.501, -36.13], [2014.668, -39.02], [2014.834, -41.65], [2014.917, -42.85],
           [2015, -43.96], [2015.083, -44.98], [2015.166, -45.89], [2015.249, -46.7], [2015.332, -47.4], [2015.415, -47.99], [2015.498, -48.46], [2015.581, -48.81],
           [2015.665, -49.05], [2015.747, -49.16], [2015.831, -49.16], [2015.914, -49.05], [2015.997, -48.83], [2016.08, -48.5], [2016.163, -48.07], [2016.246, -47.54],
           [2016.329, -46.93], [2016.412, -46.23], [2016.495, -45.45], [2016.578, -44.61], [2016.745, -42.73], [2016.911, -40.65], [2017.16, -37.24], [2017.326, -34.85],
           [2017.825, -27.42], [2018.24, -21.32], [2018.489, -17.8], [2018.822, -13.33], [2019.154, -9.14], [2019.486, -5.25], [2019.819, -1.64], [2020.151, 1.68],
           [2020.483, 4.73], [2020.816, 7.53], [2021.148, 10.1], [2021.563, 12.99], [2021.729, 14.06], [2021.979, 15.57], [2022.311, 17.41], [2022.726, 19.47],
           [2023.142, 21.26]]
---

## Plain-language summary
HD 44219 is a Sun-like star 173 light-years away with one known giant planet. Its discoverers noticed in 2010 that the star also drifts slowly. With nights up to 2021 the drift seems to turn around, as an orbit of about 18 years would. A planet of about five Jupiters can explain it.

## Introduction
Outer giant planets shape the systems they live in, but one orbit takes decades. Old velocities and precise star positions can show them without that wait.

## Methods
Exopost fitted a planet-mass companion far from the known orbit in this system. Its catalogue uses astrometry and Gaia velocity variability. We selected such systems to look for support in archival velocities. The rule was written first and kept on our computer, so its date cannot be checked from outside. It asks for (A) a clear gain in the velocities, above 100 shuffled copies, (B) agreement with the positions and (C) no link to the shape of the spectral lines. We ran fewer copies than planned (72 here). The final fit uses velocities and positions together, with both planets. Single-companion checks recovered periods close to published values for HD 217107 c and HD 68475 b. HARPS got new fibres in 2015, which shifts its velocities. We combined a reference step from 76 quiet stars with this target's template and pipeline velocities to estimate a 48.5 m/s adjustment. One night (BJD 2454922.5) is 48 m/s off in two reductions and was left out.

## Results
The outer orbit improves the ln likelihood by 71. The best shuffled copy reached 27. The fitted extra noise before 2015 falls from 5.6 to 1.7 m/s. In a simple fit penalized chi-squared falls from 802 to 39 for 64 nights.

| Test | Mass (Jupiters, 95%) |
|---|---|
| All data | 4.0 to 6.1 |
| Without the lowest night (2015) | 3.8 to 6.3 |
| Shift of 2015 left free | 3.6 to 6.3 |
| Without Hipparcos | 3.4 to 6.7 |

## Discussion
Part B of our rule has no pass. In the blind check, the joint solution cost about 8.9 more astrometric chi-squared units than a free single orbit, where the cutoff is 6. These models differ, and we have no matched two-orbit test. Without Hipparcos the fit favors a tilt of 139 degrees instead of about 45. So the period rests on the velocities. Only seven nights follow the change of 2015, and their bisectors track the slow signal (r about −0.98), so part C is uncertain there. With line-shape terms in each era the period grows to about 38 years. Nights up to 2014 alone show the curve but not the turn.

With the inner signal removed, the velocity should be near its maximum around 2025 and fall by about 34 (1 to 52) m/s from mid-2027 to mid-2031. A second AI model fitted overlapping data without seeing our numbers and found 4.8 (4.0 to 5.8) Jupiters. This is a consistency check, not independent confirmation. No astronomer has reviewed this yet.
