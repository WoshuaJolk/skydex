---
id: hd-108236-b-c-same-mass
name: "HD 108236 b and c"
short_description: "Two planets of one star weigh the same, 4.7 and 4.8 Earths, but one is rock and one is puffy"
claim: "The transiting planets HD 108236 b and c have the same mass within the errors, 4.67 ± 0.40 and 4.78 ± 0.62 Earth masses, but different densities, 6.4 ± 0.6 and 2.8 ± 0.4 g/cm³. Planet b fits rock; planet c is 8 sigma too large for pure rock. The masses come from 239 public HARPS, ESPRESSO and PFS velocities on 212 nights. We found no earlier masses for them above 5 sigma."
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
  ra_deg: 186.5740627
  dec_deg: -51.3630519
identifiers:
  - "HD 108236"
  - "TOI-1233"
  - "TIC 260647166"
  - "Gaia DR4 6125644402384918784"
summary_rows:
  - label: mass of b
    value: "4.67 M⊕"
    dim: "±0.40"
  - label: mass of c
    value: "4.78 M⊕"
    dim: "±0.62"
  - label: radius of b
    value: "1.587 R⊕"
    dim: "±0.028, Hoyer et al. 2022"
  - label: radius of c
    value: "2.122 R⊕"
    dim: "±0.025, Hoyer et al. 2022"
  - label: density of b
    value: "6.4 g/cm³"
    dim: "±0.6"
  - label: density of c
    value: "2.8 g/cm³"
    dim: "±0.4"
reproduce:
  command: "python3 hd108236/fit.py main"
  files:
    - path: findings/code/hd-108236-b-c-same-mass/hd108236.csv
      label: The numbers in the chart
    - path: findings/code/hd-108236-b-c-same-mass/nights.csv
      label: All 212 nightly velocities, with the spots and the other planets removed
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/54ac12d3895f7537a1dea48c9e2e434210577dc8"
  data_inputs: "Public HARPS and ESPRESSO spectra (ESO Science Archive); PFS velocities of Teske et al. 2021; periods and transit times of Bonfanti et al. 2021; radii of Hoyer et al. 2022"
credit:
  observed_by: "ESO La Silla (HARPS) programmes 1102.C-0249 (Armstrong), 1102.C-0923 and 106.21TJ.001 (Gandolfi); ESO Paranal (ESPRESSO) programmes 113.26VA.001 (Wilson), 1104.C-0350 and 110.24CD.003 (Pepe), 115.27WY.001 (Zak); Magellan PFS (Teske et al. 2021); NASA TESS; ESA CHEOPS"
  measured_by: "Mrigank with AI models, from the public spectra"
  found_by: "Planets: Daylan et al. 2021 and Bonfanti et al. 2021. First rough masses: Teske et al. 2021. These masses: Mrigank, with Claude and GPT models"
data:
  survey: "ESO archive (HARPS, ESPRESSO), Magellan PFS, TESS, CHEOPS"
  release: "ESO Science Archive on 31 December 2026; VizieR table of Teske et al. 2021"
  usage_rules: "Public data. ESO: cite the programme IDs. TESS: credit NASA/MAST. Gaia: credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "NASA Exoplanet Archive and exoplanet.eu"
    - "ExoFOP"
    - "arXiv, and the papers citing the three discovery papers (arXiv:2004.11314, 2101.00663, 2210.08912)"
    - "Full text of the ESPRESSO team overview (arXiv:2605.27002)"
    - "Zenodo, GitHub, Skydex"
    - "OpenAlex and DACE did not answer and were not checked"
  result: "Rough masses exist. Teske et al. 2021 gave 4.3 ± 1.5 and 4.0 ± 1.8 Earths, and Hoyer et al. 2022 gave 3.6 and 5.1 from the same velocities, calling them only indicative. We found no later masses. The teams that took the HARPS and ESPRESSO spectra may have their own in preparation."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-108236-b-c-same-mass/hd108236.csv", "x": "phase", "y": ["b", "c"], "line": ["b_orbit", "c_orbit"], "err": "b_error"}
    mode: "scatter"
    x_label: "Fraction of an orbit after the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "Planet b, averages of 12 to 23 nights"
        style: points
        points:
          [[-0.4563, 0.71, 0.31], [-0.3742, 1.34, 0.32], [-0.2869, 1.98, 0.4], [-0.205, 1.96, 0.39], [-0.1198, 1.53, 0.28], [-0.0407, 0.46, 0.41], [0.045, -0.4, 0.34], [0.1269, -1.5, 0.29],
           [0.1965, -1.86, 0.32], [0.2935, -2.22, 0.32], [0.3731, -1.64, 0.53], [0.4498, -0.62, 0.35]]
      - label: "Planet c, averages of 14 to 25 nights (drawn 7 m/s lower)"
        style: points
        points:
          [[-0.4654, -6.94], [-0.364, -5.37], [-0.3037, -5.5], [-0.2037, -5.32], [-0.1336, -5.24], [-0.0358, -6.49], [0.0364, -7.43], [0.1355, -8.09],
           [0.1969, -8.98], [0.2992, -8.32], [0.3605, -8.4], [0.4512, -8.2]]
      - label: "Orbit of b, 3.80 days"
        style: line
        points:
          [[-0.5, 0], [-0.4667, 0.44], [-0.4333, 0.86], [-0.4, 1.24], [-0.3833, 1.41], [-0.3667, 1.56], [-0.35, 1.7], [-0.3333, 1.82],
           [-0.3167, 1.92], [-0.3, 2], [-0.2833, 2.06], [-0.2667, 2.09], [-0.25, 2.1], [-0.2333, 2.09], [-0.2167, 2.06], [-0.2, 2],
           [-0.1833, 1.92], [-0.1667, 1.82], [-0.15, 1.7], [-0.1333, 1.56], [-0.1167, 1.41], [-0.1, 1.24], [-0.0667, 0.86], [-0.0333, 0.44],
           [0.0333, -0.44], [0.0667, -0.86], [0.1, -1.24], [0.1167, -1.41], [0.1333, -1.56], [0.15, -1.7], [0.1667, -1.82], [0.1833, -1.92],
           [0.2, -2], [0.2167, -2.06], [0.2333, -2.09], [0.25, -2.1], [0.2667, -2.09], [0.2833, -2.06], [0.3, -2], [0.3167, -1.92],
           [0.3333, -1.82], [0.35, -1.7], [0.3667, -1.56], [0.3833, -1.41], [0.4, -1.24], [0.4333, -0.86], [0.4667, -0.44], [0.5, 0]]
      - label: "Orbit of c, 6.20 days"
        style: line
        points:
          [[-0.5, -7], [-0.4667, -6.62], [-0.4333, -6.26], [-0.4167, -6.09], [-0.4, -5.93], [-0.3833, -5.78], [-0.3667, -5.64], [-0.35, -5.52],
           [-0.3333, -5.42], [-0.3167, -5.33], [-0.3, -5.26], [-0.2833, -5.21], [-0.2667, -5.18], [-0.25, -5.17], [-0.2333, -5.18], [-0.2167, -5.21],
           [-0.2, -5.26], [-0.1833, -5.33], [-0.1667, -5.42], [-0.15, -5.52], [-0.1333, -5.64], [-0.1167, -5.78], [-0.1, -5.93], [-0.0833, -6.09],
           [-0.0667, -6.26], [-0.0333, -6.62], [0.0333, -7.38], [0.0667, -7.74], [0.0833, -7.91], [0.1, -8.07], [0.1167, -8.22], [0.1333, -8.36],
           [0.15, -8.48], [0.1667, -8.58], [0.1833, -8.67], [0.2, -8.74], [0.2167, -8.79], [0.2333, -8.82], [0.25, -8.83], [0.2667, -8.82],
           [0.2833, -8.79], [0.3, -8.74], [0.3167, -8.67], [0.3333, -8.58], [0.35, -8.48], [0.3667, -8.36], [0.3833, -8.22], [0.4, -8.07],
           [0.4167, -7.91], [0.4333, -7.74], [0.4667, -7.38], [0.5, -7]]
---

## Plain-language summary
HD 108236 is a bright, Sun-like star 211 light-years away with five known planets. Its two inner planets turn out to weigh the same, a little under five Earths each. One is a ball of rock. The other is a third wider, so it must carry a lot of light material, such as a thin layer of hydrogen or a great deal of water.

## Introduction
Small planets come in two sizes, with few in between. One explanation is that planets close to their star lost their air and shrank. Two planets of the same mass around one star are a good test, because the star and the age are the same for both. Earlier velocities gave only rough masses here.

## Methods
We measured velocities from 158 public HARPS and 51 public ESPRESSO spectra and added 33 published PFS velocities. Three exposures were left out: two very noisy ones and the only ESPRESSO one from 2023. Periods and transit times were fixed to published values. Star spots, which move this star by about 3 m/s, were modelled together with the five planets. The main rules were written before we measured any HARPS velocity, but they were kept on our computer, so the date cannot be checked from outside.

## Results

| | b (3.80 days) | c (6.20 days) |
|---|---|---|
| Swing of the star, all data | 2.10 ± 0.16 m/s | 1.83 ± 0.22 m/s |
| HARPS alone | 2.17 ± 0.22 | 1.57 ± 0.24 |
| ESPRESSO alone | 1.94 ± 0.32 | 2.77 ± 0.52 |
| PFS alone | 1.86 ± 0.28 | 1.94 ± 0.35 |
| First half, second half | 2.03, 2.17 | 1.97, 1.65 |
| Wrong orbits that fit as well | 0 of 4,000 | 0 of 4,000 |

**One of our five rules failed as written.** It allowed at most 1 in 1,000 random transit times to fit as well; the results were 1.0% (b) and 5.9% (c). Times right beside the true one always fit nearly as well, so no real planet could pass it. We replaced it, after seeing the data, with the wrong-orbit test in the table.

The outer planets d, e and f were not detected. They weigh less than 4.5, 8.9 and 5.4 Earths (95%).

A second AI model worked from the raw files without seeing our numbers and got 4.76 ± 0.39 and 4.69 ± 0.55 Earths. That is not independent confirmation, because the data are the same.

## Discussion
Planet b gets 1.9 times as much starlight as c, so lost air would explain the difference. One pair cannot prove it: the planets could also have been born different. Density alone cannot tell hydrogen from water on planet c, and both would fit. In NASA's archive we found three similar pairs, all around fainter stars: Kepler-80, K2-38 and TOI-178.

The weak points are the spots and planet c, where HARPS and ESPRESSO differ by 2.1 sigma. We assumed circular orbits; slightly stretched ones change the swings by less than 0.05 m/s. Without a spot model both planets still pass, but a search that ignores the transits then finds c only fourth. No astronomer has reviewed this yet.
