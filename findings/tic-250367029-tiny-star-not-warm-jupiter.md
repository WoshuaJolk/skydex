---
id: tic-250367029-tiny-star-not-warm-jupiter
name: "TIC 250367029"
short_description: "A \"warm Jupiter\" candidate is most likely a tiny star, and its listed period was wrong"
claim: "The transiting candidate TIC 250367029.01 has a period of 27.2682 d, not the listed 22.3095 d, and a companion mass of 0.085 ± 0.005 solar masses (88 ± 5 Jupiter masses). It is most likely a very-low-mass star, not a warm Jupiter. An orbit from 16 public HARPS spectra predicted the times of four TESS dips."
claim_type: reclassification
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Low mass stars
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
  ra_deg: 223.731888
  dec_deg: -50.391378
identifiers:
  - "TIC 250367029"
  - "Gaia DR4 5901325716597570944"
  - "TYC 8288-1207-1"
summary_rows:
  - label: companion mass
    value: "0.085 M☉"
    dim: "±0.005"
  - label: companion radius
    value: "1.1 RJup"
    dim: "±0.1"
  - label: period
    value: "27.26823 d"
    dim: "±0.00008"
  - label: listed period
    value: "22.3095 d"
    dim: "ruled out"
  - label: eccentricity
    value: "0.558"
    dim: "±0.001"
  - label: velocity swing (K)
    value: "6.091 km/s"
    dim: "±0.008"
reproduce:
  command: "python3 survey/free.py test3/velocities.csv test3/targets.csv orbits.csv"
  files:
    - path: findings/code/tic-250367029-tiny-star-not-warm-jupiter/tic250367029.csv
      label: The numbers in the chart
    - path: findings/code/tic-250367029-tiny-star-not-warm-jupiter/harps_velocities.csv
      label: Velocity from each of the 16 HARPS spectra, with ESO file names
    - path: findings/code/tic-250367029-tiny-star-not-warm-jupiter/tess_dips.csv
      label: TESS brightness around the four dips
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/9ec66dc0d236a08198bac8c1613586a162d06978"
  data_inputs: "HARPS Phase 3 spectra (ESO Science Archive); Gaia DR4 epoch radial velocities; TESS light curves (TARS, SPOC, QLP from MAST)"
credit:
  observed_by: "ESO La Silla (HARPS) programme 114.277Z (Wittenmyer, Grunblatt); ESA Gaia; NASA TESS"
  measured_by: "Mrigank with AI models, from the public spectra"
  found_by: "Dips and planet candidate: S. Grunblatt, March 2024 (ExoFOP). True period, orbit and mass: Mrigank, with Claude and GPT models"
data:
  survey: "ESO archive, TESS, Gaia"
  release: "HARPS spectra from February to March 2025; TESS sectors 11, 38, 65 and 103; Gaia DR4"
  usage_rules: "Public data. ESO: cite the programme IDs. TESS: credit NASA/MAST. Gaia: credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "NASA Exoplanet Archive (planet and TOI tables)"
    - "ExoFOP candidate page and notes"
    - "arXiv, OpenAlex, Zenodo, GitHub, Skydex"
  result: "Listed on ExoFOP as a warm Jupiter candidate with a 22.3095 day period. No published orbit, mass or period correction was found, and Gaia DR4 has no orbit for it. The team that took the HARPS spectra has had them since 2025 and may already know."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-250367029-tiny-star-not-warm-jupiter/tic250367029.csv", "x": "phase", "y": ["gaia", "harps"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of an orbit after the dip"
    y_label: "Star velocity (km/s)"
    series:
      - label: "Gaia DR4 (not used to find the orbit)"
        style: points
        points:
          [[0.1227, -9.087, 1.338], [-0.4045, 3.265, 1.672], [-0.0376, -1.4, 1.791], [-0.0349, 2.168, 1.418], [0.4412, 3.409, 1.113], [0.1166, -8.659, 2.948], [-0.3002, 3.302, 1.385], [0.351, 0.442, 1.702],
           [0.3601, 0.874, 2.349], [0.3785, 1.672, 1.471], [-0.2844, 2.26, 1.457], [0.4791, 2.977, 1.31], [-0.0356, -1.017, 1.047], [-0.0329, -2.943, 1.169], [-0.3422, -1.124, 3.366], [-0.2491, 1.978, 1.232],
           [-0.2427, 2.097, 1.322], [-0.1095, -4.443, 1.347], [-0.4855, 2.34, 1.454], [0.1516, -7.164, 2.568], [0.1581, -3.742, 1.3], [0.1608, -4.948, 1.596], [-0.4933, 3.35, 1.689], [-0.4905, 2.321, 1.248]]
      - label: "HARPS spectra"
        style: points
        points:
          [[-0.3792, 2.558], [-0.2309, 1.571], [0.2821, 1.665], [0.3558, 2.514], [-0.498, 2.849], [-0.4246, 2.632], [-0.3144, 2.142], [-0.1317, 0.392],
           [0.012, -3.778], [0.0881, -8.796], [0.1621, -4.542], [0.3045, 2.037], [0.4516, 2.858], [-0.4782, 2.807], [-0.3239, 2.264], [-0.2536, 1.782]]
      - label: "Orbit, 27.27 days"
        style: line
        points:
          [[-0.5, 2.858], [-0.475, 2.826], [-0.445, 2.764], [-0.415, 2.677], [-0.385, 2.567], [-0.355, 2.432], [-0.325, 2.273], [-0.295, 2.086],
           [-0.27, 1.907], [-0.245, 1.704], [-0.22, 1.474], [-0.195, 1.212], [-0.175, 0.976], [-0.155, 0.712], [-0.135, 0.414], [-0.115, 0.078],
           [-0.1, -0.206], [-0.085, -0.52], [-0.07, -0.87], [-0.055, -1.263], [-0.045, -1.553], [-0.035, -1.868], [-0.03, -2.036], [-0.02, -2.396],
           [-0.01, -2.789], [0, -3.222], [0.01, -3.698], [0.015, -3.953], [0.02, -4.222], [0.025, -4.503], [0.03, -4.798], [0.035, -5.106],
           [0.04, -5.428], [0.045, -5.763], [0.05, -6.111], [0.055, -6.469], [0.075, -7.941], [0.08, -8.287], [0.085, -8.606], [0.09, -8.883],
           [0.095, -9.103], [0.1, -9.251], [0.105, -9.312], [0.11, -9.274], [0.115, -9.131], [0.12, -8.882], [0.125, -8.535], [0.13, -8.103],
           [0.135, -7.605], [0.14, -7.059], [0.155, -5.327], [0.16, -4.765], [0.165, -4.226], [0.17, -3.715], [0.175, -3.235], [0.18, -2.786],
           [0.185, -2.369], [0.19, -1.982], [0.195, -1.624], [0.2, -1.294], [0.205, -0.988], [0.21, -0.706], [0.215, -0.446], [0.22, -0.205],
           [0.225, 0.017], [0.23, 0.223], [0.235, 0.413], [0.24, 0.59], [0.245, 0.754], [0.255, 1.047], [0.265, 1.301], [0.275, 1.521],
           [0.28, 1.621], [0.29, 1.8], [0.3, 1.956], [0.315, 2.154], [0.33, 2.317], [0.345, 2.45], [0.36, 2.558], [0.38, 2.671],
           [0.395, 2.735], [0.415, 2.798], [0.435, 2.84], [0.455, 2.863], [0.475, 2.869], [0.5, 2.858]]
---

## Plain-language summary
A star dims by about 0.35% for ten hours at a time, and it was listed as having a giant planet every 22.3 days. The star's own motion shows that the object goes around every 27.3 days and weighs 88 times as much as Jupiter, so it is most likely one of the smallest stars that can exist.

## Introduction
Giant planets and the smallest stars have about the same size, so a dip alone cannot tell them apart. TESS had seen only one dip per visit for this star, which left the period open to a wrong guess.

## Methods
We measured velocities from 16 public HARPS spectra and searched for an orbit without using the TESS period. From the velocities alone we computed when the dips should fall, and only then looked at the TESS data. As a check, 24 Gaia DR4 velocities from 2015 to 2020 were not used to find the orbit. A second AI model repeated the work blind, with its own code.

## Results
All 16 velocities fit one orbit, with about 0.02 km/s left over. No orbit at 22.3095 days fits. The Gaia velocities agree (chi-square 27 for 24 points, against 145 for a steady star).

| TESS sector | Dip predicted by the velocities (BJD − 2457000) | Dip found |
|---|---|---|
| 11 (2019) | 1618.70 ± 0.20 | 1618.53 |
| 38 (2021) | 2354.89 ± 0.13 | 2354.76 |
| 65 (2023) | 3091.08 ± 0.06 | 3091.01 |
| 103 (2026) | 4154.47 ± 0.04 | 4154.49 |

The old period was an alias: 33 × 22.3095 and 27 × 27.2682 are both 736.2 days. The blind check gave 27.2682 ± 0.0002 days and the same four dips.

## Discussion
The mass assumes a host star of 1.20 ± 0.10 Suns, a catalogue value. There is a 17% chance that the companion is below 0.080 Suns, where a brown dwarf is possible. A very close unresolved star is not excluded. We found this orbit after opening the spectra to test a different prediction, made from Gaia at the listed period, and that prediction failed. Anyone can test the new period: the next dip should be centred on 21 January 2027 at 15:32 UTC, give or take 0.1 hours. No astronomer has reviewed this yet.
