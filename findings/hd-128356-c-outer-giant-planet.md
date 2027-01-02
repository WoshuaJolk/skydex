---
id: hd-128356-c-outer-giant-planet
name: "HD 128356 c"
short_description: "A candidate outer giant of about 3 Jupiters, and a shorter period for the inner planet"
claim: "CORALIE and HARPS velocities of HD 128356 from 1999 to 2024, with Gaia DR4 and Hipparcos positions, show a candidate outer planet of 3.0 Jupiters (95%: 1.9 to 4.6) with a period of about 39 years (30 to 65). Exopost had flagged such a companion. Our nights also favor 290.7 days for the known planet, where earlier papers found about 298."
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
  ra_deg: 219.270268
  dec_deg: -25.80325
identifiers:
  - "HD 128356"
  - "HIP 71481"
  - "Gaia DR4 6223838830917236224"
summary_rows:
  - label: outer planet, mass
    value: "3.0 MJup"
    dim: "1.9 to 4.6"
  - label: outer planet, period
    value: "about 39 years"
    dim: "30 to 65"
  - label: outer planet, distance
    value: "about 10.6 AU"
  - label: inner planet, period
    value: "290.7 days"
    dim: "published: about 298"
  - label: velocity nights
    value: "121"
  - label: distance from Earth
    value: "85 light-years"
reproduce:
  command: "cd outer-giants && python3 recheck.py"
  files:
    - path: findings/code/hd-128356-c-outer-giant-planet/hd128356.csv
      label: The numbers in the chart
    - path: findings/code/hd-128356-c-outer-giant-planet/HD128356_nights.csv
      label: CORALIE and HARPS, 121 nights
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/0e74486c6fa978a0ccbb364d71adfdc67c787cca"
  data_inputs: "HARPS RVBank velocities; CORALIE reduced spectra (ESO archive, public since 6 November 2026); Gaia DR4 epoch astrometry; Hipparcos; Hipparcos-Gaia catalogue (Brandt 2021); Exopost DR4GT5 (arXiv:2611.12841)"
credit:
  observed_by: "Geneva Observatory (CORALIE); ESO HARPS programmes 079.C-0927, 081.C-0148, 084.C-0228, 087.C-0368, 088.C-0662, 089.C-0497, 091.C-0866 and 091.D-0469 via HARPS RVBank; ESA Gaia and Hipparcos"
  measured_by: "Mrigank with AI models, from public velocities and positions"
  found_by: "Exopost (arXiv:2611.12841; candidate). Velocity analysis: Mrigank, with AI assistance (Claude and GPT models). The letter is a working label. The date is the date of our analysis"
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
  result: "Jenkins et al. 2017 (arXiv:1603.09391) found planet b and no trend. Morgan et al. 2025 (arXiv:2510.02564) and Li et al. 2026 (arXiv:2611.31419) refitted b and report no outer planet. Li et al. list a clear Hipparcos-Gaia acceleration and fit it with b alone, seen nearly face-on. Exopost already flagged a possible distant companion (about 6.3 Jupiter masses at 18.5 AU). We found no earlier named HD 128356 c or published radial-velocity orbit for that outer candidate in the sources checked."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-128356-c-outer-giant-planet/hd128356.csv", "x": "year", "y": ["coralie", "harps"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Star velocity, inner planet removed (m/s)"
    series:
      - label: "CORALIE, 95 nights"
        style: points
        points:
          [[1999.21, 29.59, 6.5], [2004.27, 18.31, 2.98], [2004.28, 26.86, 3.39], [2005.23, 14.5, 3.98], [2005.25, 1.72, 4.12], [2005.48, 33.19, 8.5], [2006.1, 7.93, 4.27], [2006.1, 27.39, 3.67],
           [2006.1, -7.66, 6.64], [2006.1, -19.35, 6.69], [2006.11, -5.59, 4.72], [2006.11, -6.18, 5.76], [2006.12, -5.49, 5.94], [2006.12, -3.38, 3.48], [2006.15, -29.67, 4.71], [2006.15, 26.13, 3.94],
           [2006.16, 2.67, 3.38], [2006.16, 5.44, 3.53], [2006.24, -8.28, 6.79], [2006.25, 15.88, 6.68], [2006.33, -9.5, 4.64], [2006.38, 11.43, 5], [2006.4, 10.94, 5.32], [2007.06, 9.5, 4.65],
           [2007.09, -10.41, 4.6], [2007.13, 4.06, 4.33], [2007.15, 1.72, 5.41], [2007.17, 4.68, 4.45], [2007.19, -2.68, 5.13], [2007.19, 0.94, 3.65], [2015.17, -21.59, 3.23], [2018.56, -23.88, 2.32],
           [2018.63, -27.52, 3.62], [2018.64, -31.04, 2.35], [2019.02, -21.78, 3.55], [2019.14, -29.72, 4.68], [2019.16, -13.12, 2.12], [2019.23, -25.39, 2.12], [2019.32, -19.77, 2.34], [2019.42, -11.49, 2.64],
           [2019.5, -7.93, 2.71], [2019.54, -21.72, 2.1], [2019.58, -18.36, 5.59], [2019.66, -26.82, 2.05], [2020.04, -10.31, 2.46], [2020.05, -17.82, 2.58], [2020.09, -8.83, 2.33], [2020.13, -13.57, 2.68],
           [2020.15, -0.73, 2.17], [2020.2, -15.5, 2.47], [2021.05, -10.57, 3.58], [2021.06, -12.05, 2.69], [2021.09, -9.43, 2.21], [2021.11, -13.63, 2.52], [2021.12, -3.93, 2.68], [2021.14, -14.82, 2.25],
           [2021.18, -24.26, 2.15], [2021.19, -12.27, 2.37], [2021.23, -15.58, 3.22], [2021.25, -8.07, 2.61], [2021.28, -24.48, 2.36], [2021.3, -23.2, 2.25], [2021.32, -17.28, 2.72], [2021.37, -2.36, 3.56],
           [2021.41, -26.86, 4.66], [2021.56, -3.19, 2.28], [2021.56, -7.7, 2.32], [2021.58, -11.56, 2.67], [2021.59, -12.64, 2.32], [2021.69, -3.48, 7.88], [2022.01, -17.42, 3.32], [2022.09, -8.29, 3.41],
           [2022.11, -17.02, 1.5], [2022.17, -21.45, 2.38], [2022.26, -18.49, 2.47], [2022.35, -22.47, 3.58], [2022.36, -8.6, 2.73], [2022.45, -6.52, 2.77], [2022.65, -9.67, 3.08], [2023.13, -11.01, 2.91],
           [2023.22, -11.69, 2.23], [2023.31, -9.96, 3.5], [2023.33, -10.36, 3.41], [2023.39, -11.57, 2.68], [2023.51, -25.62, 3.07], [2023.63, -13.53, 2.89], [2024.07, 1.43, 3.22], [2024.13, -2.12, 3.03],
           [2024.24, -10.74, 2.81], [2024.38, -5.69, 3.13], [2024.43, -13.43, 5.14], [2024.48, -8.06, 3.65], [2024.53, -9.58, 3.48], [2024.57, -0.32, 3.31], [2024.62, -2.58, 3.54]]
      - label: "HARPS, 26 nights"
        style: points
        points:
          [[2007.4, -0.12], [2007.41, -2.02], [2007.73, 3.86], [2007.73, 0.39], [2008.3, -2.53], [2008.31, -3.41], [2008.31, 2.23], [2010.2, -9.08],
           [2011.24, -13.59], [2011.24, -13.03], [2011.24, -16.1], [2011.61, -14.51], [2011.62, -15.85], [2012.18, -14.03], [2012.18, -14.31], [2012.37, -19.9],
           [2012.37, -19.3], [2012.38, -20.19], [2012.7, -22.3], [2013.41, -23.71], [2013.41, -23.85], [2013.41, -22.29], [2013.43, -20.73], [2013.46, -22.49],
           [2013.47, -20.52], [2013.74, -23.5]]
      - label: "Best orbit"
        style: line
        points:
          [[1998.66, 13.82], [1998.89, 13.76], [1999.59, 13.5], [2000.29, 13.15], [2000.64, 12.94], [2001.23, 12.53], [2001.69, 12.14], [2002.16, 11.7],
           [2002.63, 11.2], [2002.98, 10.78], [2003.44, 10.16], [2003.79, 9.65], [2004.26, 8.9], [2004.61, 8.28], [2004.96, 7.61], [2005.42, 6.64],
           [2005.77, 5.84], [2006.12, 4.99], [2006.47, 4.07], [2006.71, 3.43], [2007.06, 2.41], [2007.52, 0.95], [2007.76, 0.17], [2008.11, -1.04],
           [2008.46, -2.32], [2008.92, -4.12], [2009.27, -5.54], [2009.62, -7], [2009.97, -8.5], [2011.26, -14.12], [2011.61, -15.61], [2011.84, -16.57],
           [2012.31, -18.4], [2012.54, -19.26], [2012.77, -20.06], [2013.12, -21.17], [2013.36, -21.83], [2013.59, -22.43], [2013.94, -23.2], [2014.29, -23.81],
           [2014.52, -24.13], [2014.75, -24.37], [2014.99, -24.55], [2015.34, -24.69], [2015.57, -24.7], [2015.92, -24.59], [2016.27, -24.36], [2016.62, -24.02],
           [2016.97, -23.57], [2017.2, -23.23], [2017.67, -22.43], [2018.02, -21.76], [2018.37, -21.04], [2018.95, -19.75], [2019.65, -18.11], [2021.75, -13.03],
           [2022.69, -10.85], [2023.38, -9.28], [2024.08, -7.77], [2024.9, -6.09], [2025.48, -4.94], [2026.53, -2.99]]
---

## Plain-language summary
HD 128356 is an orange star 85 light-years away with one known planet. Old and newly public velocities show a second, slower swing, and the star also moves along a curved path on the sky. A planet of about three Jupiters, twice as far out as Jupiter is from the Sun, can explain both. The data also favor a shorter period for the known planet than earlier papers gave.

## Introduction
An outer planet adds a slow drift to the velocities. Fits with few nights can be unsure about both the drift and the period of the inner planet.

## Methods
Exopost fitted a planet-mass companion far from the known orbit in this system. Its catalogue uses astrometry and Gaia velocity variability. We selected such systems to look for support in archival velocities. The rule was written first and kept on our computer, so its date cannot be checked from outside. It asks for (A) a clear gain in the velocities, above 100 shuffled copies, (B) agreement with the positions and (C) no link to the shape of the spectral lines. We ran fewer copies than planned (74 here). The final fit uses velocities and positions together, with both planets. Single-companion checks recovered periods close to published values for HD 217107 c and HD 68475 b. One CORALIE night was clipped, and two windows with apparent common CORALIE shifts were left out (MJD 60490.4-60492.9 and 60605.0-60605.9).

## Results
The outer orbit improves the ln likelihood by 46. The best shuffled copy reached 14. The fitted extra noise of HARPS falls from 9.1 to 2.0 m/s. In a simple fit penalized chi-squared falls from 348 to 131 for 121 nights.

Our nights favor 290.7 days for the inner planet (joint 95% interval 290.59 to 290.81), even in a velocity fit with just one orbit. HARPS alone favors 298 days with one orbit and barely distinguishes the periods with two. CORALIE strongly favors 290.7, including the 65 nights from 2015 to 2024. In the combined two-orbit fit the log likelihood advantage exceeds 100. We did not include the additional MINERVA-Australis data used by Morgan et al. The reason for the discrepancy remains open.

## Discussion
The velocities alone do not limit the outer period: against a simple parabola the closed orbit gains only 5.5 in ln likelihood. The mass and the period come from velocities and positions together. Part C of our rule is unclear: the HARPS spectra were reduced with four different masks. In a blind check, 12 ordinary K5 nights gave |r| up to 0.31. Six G2 nights gave a bisector correlation near 0.96, too few to settle the issue. Without the two nights with anomalous pipeline velocities the mass is 3.4 (2.2 to 4.7) Jupiters.

With the inner signal removed, the velocity should rise by about 12 (3 to 28) m/s from mid-2027 to mid-2031. A second AI model fitted overlapping data without seeing our numbers and found 3.2 (1.8 to 4.5) Jupiters. This is a consistency check, not independent confirmation. No astronomer has reviewed this yet.
