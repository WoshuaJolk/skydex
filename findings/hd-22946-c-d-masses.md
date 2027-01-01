---
id: hd-22946-c-d-masses
name: "HD 22946 c and d"
short_description: "Two planets weighed from public spectra, 6.6 and 13.1 Earths; only upper limits had been published"
claim: "Public ESPRESSO velocities from 104 nights give masses for two transiting planets of HD 22946 (TOI-411): 6.6 ± 1.0 Earths for c (9.57 days) and 13.1 ± 1.7 Earths for d (47.4 days). Planet b shows only a hint, 3.4 ± 0.8. Only upper limits were published before, as far as we could find. Both c and d are too light for their size to be bare rock."
claim_type: characterization
kind: exoplanet
uat:
  - Exoplanets
  - Exoplanet systems
  - Radial velocity
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 54.8194989
  dec_deg: -42.763089
identifiers:
  - "HD 22946"
  - "TOI-411"
  - "TIC 100990000"
  - "Gaia DR4 4848767461548943104"
summary_rows:
  - label: mass of c
    value: "6.6 M⊕"
    dim: "±1.0"
  - label: mass of d
    value: "13.1 M⊕"
    dim: "±1.7"
  - label: mass of b, hint only
    value: "3.4 M⊕"
    dim: "±0.8"
  - label: density of c
    value: "2.9 g/cm³"
    dim: "2.4 to 3.4"
  - label: density of d
    value: "4.1 g/cm³"
    dim: "3.5 to 4.7"
  - label: radii of c and d
    value: "2.33 and 2.61 R⊕"
    dim: "Garai et al. 2023"
reproduce:
  command: "python3 hd22946/fit.py"
  files:
    - path: findings/code/hd-22946-c-d-masses/hd22946.csv
      label: The numbers in the chart
    - path: findings/code/hd-22946-c-d-masses/nights.csv
      label: All 104 nightly velocities, with the other planets removed
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/4b13677066563e126c07b5f60729cf1ce94c4602"
  data_inputs: "Public ESPRESSO velocities (DACE) and spectra (ESO Science Archive); periods, transit times and radii of Garai et al. 2023"
credit:
  observed_by: "ESO Paranal (ESPRESSO) programmes 0102.C-0456 (Van Eylen), 1104.C-0350, 108.2254 and 110.24CD (Pepe); NASA TESS; ESA CHEOPS"
  measured_by: "Mrigank with AI models, from the public spectra"
  found_by: "Planets: Cacciapuoti et al. 2022 and Garai et al. 2023, who also gave the first mass limits. These masses: Mrigank, with Claude and GPT models"
data:
  survey: "ESO archive (ESPRESSO), DACE, TESS, CHEOPS"
  release: "DACE and the ESO Science Archive, read on 1 January 2027"
  usage_rules: "Public data. ESO: cite the programme IDs. TESS: credit NASA/MAST. Gaia: credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "NASA Exoplanet Archive"
    - "ExoFOP"
    - "arXiv, and the papers citing the two earlier studies (arXiv:2209.09597, 2306.04468)"
    - "Zenodo, GitHub, Skydex, the web"
    - "Edward Roske's public planet list"
    - "Theses and papers under review cannot be searched"
  result: "Only limits exist. Garai et al. 2023 gave upper limits of 13.7, 9.7 and 26.6 Earths for b, c and d from the first 14 spectra. We found no later masses. The teams that took the spectra may have their own in preparation."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-22946-c-d-masses/hd22946.csv", "x": "phase", "y": ["c", "d"], "line": ["c_orbit", "d_orbit"], "err": "c_error"}
    mode: "scatter"
    x_label: "Fraction of an orbit after the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "Planet c"
        style: points
        points:
          [[-0.4494, 0.78, 0.73], [-0.3549, 1.68, 0.68], [-0.2461, 1.68, 0.71], [-0.1424, 0.98, 0.83], [-0.0425, 0.31, 0.7], [0.0481, -1.03, 1.38], [0.1479, -1.42, 0.57], [0.2532, -2.03, 0.78],
           [0.3491, -1.46, 0.71], [0.4442, 0, 1.07]]
      - label: "Planet d (drawn 7 m/s lower)"
        style: points
        points:
          [[-0.4519, -5.31], [-0.3402, -5.83], [-0.2452, -4.69], [-0.1492, -5.28], [-0.0549, -6.81], [0.0463, -7.69], [0.141, -8.71], [0.2554, -8.8],
           [0.3437, -9.04], [0.4361, -7.74]]
      - label: "Orbit of c, 9.57 days"
        style: line
        points:
          [[-0.5, 0], [-0.4833, 0.2], [-0.45, 0.58], [-0.4167, 0.94], [-0.3833, 1.26], [-0.3667, 1.4], [-0.35, 1.52], [-0.3333, 1.63],
           [-0.3167, 1.72], [-0.3, 1.79], [-0.2833, 1.84], [-0.2667, 1.87], [-0.25, 1.88], [-0.2333, 1.87], [-0.2167, 1.84], [-0.2, 1.79],
           [-0.1833, 1.72], [-0.1667, 1.63], [-0.15, 1.52], [-0.1333, 1.4], [-0.1167, 1.26], [-0.0833, 0.94], [-0.05, 0.58], [-0.0167, 0.2],
           [0.0167, -0.2], [0.0333, -0.39], [0.05, -0.58], [0.0833, -0.94], [0.1167, -1.26], [0.1333, -1.4], [0.15, -1.52], [0.1667, -1.63],
           [0.1833, -1.72], [0.2, -1.79], [0.2167, -1.84], [0.2333, -1.87], [0.25, -1.88], [0.2667, -1.87], [0.2833, -1.84], [0.3, -1.79],
           [0.3167, -1.72], [0.3333, -1.63], [0.35, -1.52], [0.3667, -1.4], [0.3833, -1.26], [0.4167, -0.94], [0.45, -0.58], [0.4833, -0.2],
           [0.5, 0]]
      - label: "Orbit of d, 47.4 days"
        style: line
        points:
          [[-0.5, -7], [-0.4833, -6.77], [-0.4333, -6.11], [-0.4167, -5.91], [-0.4, -5.72], [-0.3833, -5.54], [-0.3667, -5.38], [-0.35, -5.24],
           [-0.3333, -5.11], [-0.3167, -5.01], [-0.3, -4.93], [-0.2833, -4.87], [-0.2667, -4.83], [-0.25, -4.82], [-0.2333, -4.83], [-0.2167, -4.87],
           [-0.2, -4.93], [-0.1833, -5.01], [-0.1667, -5.11], [-0.15, -5.24], [-0.1333, -5.38], [-0.1167, -5.54], [-0.1, -5.72], [-0.0833, -5.91],
           [-0.0667, -6.11], [-0.0167, -6.77], [0.0167, -7.23], [0.0667, -7.89], [0.0833, -8.09], [0.1, -8.28], [0.1167, -8.46], [0.1333, -8.62],
           [0.15, -8.76], [0.1667, -8.89], [0.1833, -8.99], [0.2, -9.07], [0.2167, -9.13], [0.2333, -9.17], [0.25, -9.18], [0.2667, -9.17],
           [0.2833, -9.13], [0.3, -9.07], [0.3167, -8.99], [0.3333, -8.89], [0.35, -8.76], [0.3667, -8.62], [0.3833, -8.46], [0.4, -8.28],
           [0.4167, -8.09], [0.4333, -7.89], [0.4833, -7.23], [0.5, -7]]
---

## Plain-language summary
HD 22946 is a bright, Sun-like star 206 light-years away with three known planets. Their sizes were known, but not their weights. The star wobbles a little as each planet pulls on it, and public spectra now show two of those wobbles clearly. Planet c weighs 6.6 Earths and planet d 13.1. Both are too light to be bare rock, so they must carry gas or a lot of water.

## Introduction
Few planets this small have been weighed on orbits as long as 47 days, and the star is bright enough for further study. In 2023 the discovery team had 14 spectra and could give only upper limits. They estimated that 48 more would be enough. By now 92 more are public.

## Methods
We used 106 ESPRESSO velocities from DACE, averaged to 104 nights. Periods and transit times were fixed to the published values, so the velocities could only choose the size of each swing. Our rule, written before any fit, calls a mass measured when the swing is at least 5 times its error. The rule file was kept on our computer, so its date cannot be checked from outside.

## Results

| Swing of the star (m/s) | b (4.04 days) | c (9.57 days) | d (47.4 days) |
|---|---|---|---|
| Official velocities | 1.27 ± 0.31 | 1.88 ± 0.28 | 2.18 ± 0.29 |
| Our own velocities from the spectra | 1.27 ± 0.33 | 1.78 ± 0.31 | 2.29 ± 0.31 |
| With a model of star spots | 1.27 ± 0.30 | 1.89 ± 0.29 | 2.19 ± 0.29 |
| First half, second half | 1.11, 1.42 | 1.75, 2.06 | 2.14, 2.25 |
| Wrong orbits that fit as well | 0 of 20,000 | 0 of 20,000 | 0 of 20,000 |

Planets c and d pass the rule, at 6.7 and 7.6 sigma. Planet b does not, at 4.2.

A second AI model worked from the same velocities without seeing our numbers. It got 6.5 to 7.2 Earths for c, 12.4 to 13.6 for d and 3.4 to 4.0 for b. That is not independent confirmation, because the data are the same.

Without the known orbits the evidence is weaker. Both searches find 47 days first and 9.6 days second. In ours, shuffled data did as well at most once in 1,000 tries. The second model used a simpler search and gave its strongest peak a 10% chance of being a fluke. So the result rests on the orbits known from the transits.

## Discussion
All the velocities come from one instrument. The star may turn once in about 10.6 days, close to the orbit of planet c. With different models of star spots, c stays between 5.7 and 7.2 Earths and d between 11.7 and 13.8. We assumed circular orbits.

This star was the best case in a survey of many, and such cases can come out a little too heavy. No astronomer has reviewed this yet.
