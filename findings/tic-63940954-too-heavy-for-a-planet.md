---
id: tic-63940954-too-heavy-for-a-planet
name: TIC 63940954
short_description: "A published planet candidate weighs 89 Jupiters: most likely a tiny star, not a planet"
claim: "The transiting planet candidate TIC 63940954.01 (P = 15.4786 d) has a mass of 0.085 ± 0.003 solar masses (89 ± 3 Jupiter masses), so it is not a planet but most likely a very-low-mass star. 14 archival ESO spectra match velocities predicted beforehand from Gaia DR4 and TESS."
claim_type: reclassification
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Low mass stars
  - Radial velocity
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 36.06607
  dec_deg: -19.96845
identifiers:
  - "TIC 63940954"
  - "Gaia DR4 5130124515637263232"
  - "2MASS J02241585-1958060"
  - "HATS545-003"
summary_rows:
  - label: companion mass
    value: "0.085 M☉"
    dim: "±0.003"
  - label: companion radius
    value: "0.106 R☉"
    dim: "±0.004"
  - label: period
    value: "15.478645 d"
    dim: "±0.000017"
  - label: eccentricity
    value: "0.280"
    dim: "±0.008"
  - label: velocity swing (K)
    value: "6.85 km/s"
    dim: "±0.06"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tic-63940954-too-heavy-for-a-planet/vel2.csv", "x": "phase", "y": ["gaia", "eso"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of an orbit after the dip"
    y_label: "Star velocity (km/s)"
    series:
      - label: "Gaia DR4"
        style: points
        points:
          [[-0.403, 3.66, 2.48], [0.428, -3.74, 3.22], [0.4555, -3.7, 2.67], [0.4879, -4.32, 6.09], [-0.4912, 3.52, 4.88], [-0.475, -3.9, 3.44], [0.4642, -7, 2.47], [0.0424, -4.64, 2.99],
           [-0.1184, 5.57, 1.6], [0.4474, -7.99, 2], [-0.2271, 7.88, 3.73], [0.2887, -4.96, 2.85], [-0.4127, 0.67, 3.61], [0.0537, 1, 4.96], [0.0698, -4.4, 3.05], [0.086, 33.09, 7.65],
           [0.0908, -0.94, 2.44], [0.1022, -2.76, 3.81], [0.1345, -4.26, 2.97], [0.1393, -3.67, 2.64], [0.1506, -2.97, 3.14], [0.1668, -6.53, 2.4], [0.183, -1.86, 2.42], [0.1991, -7.78, 4.02],
           [0.2039, -1.81, 2.49], [0.2153, -3.21, 2.08], [0.2315, -1.84, 2.34], [0.2476, -4.02, 2.06], [0.2799, -5.61, 2.44], [0.0776, -2.9, 2.41], [0.4198, -3.58, 2.58], [-0.1218, 0.64, 3.27],
           [-0.1373, 8.25, 2.39], [-0.3132, 7.5, 3.12], [0.1518, -3.77, 2.5]]
      - label: "ESO spectra (measured after the prediction)"
        style: points
        points:
          [[0.3981, -5.94], [-0.4127, 1.03], [0.046, -0.5], [0.266, -4.86], [0.4559, -5.43], [-0.47, -2.95], [-0.2856, 7.71], [0.337, -5.89],
           [0.3977, -6.02], [-0.4743, -3.08], [0.2416, -4.45], [0.4994, -3.9], [0.4011, -5.88], [0.2747, -5.01]]
      - label: "Best orbit"
        style: line
        points:
          [[-0.5, -4.16], [-0.49, -3.76], [-0.48, -3.31], [-0.47, -2.8], [-0.46, -2.25], [-0.45, -1.64], [-0.44, -0.98], [-0.43, -0.29],
           [-0.42, 0.44], [-0.41, 1.2], [-0.39, 2.73], [-0.38, 3.48], [-0.37, 4.21], [-0.36, 4.88], [-0.35, 5.5], [-0.34, 6.05],
           [-0.33, 6.52], [-0.32, 6.92], [-0.31, 7.24], [-0.3, 7.48], [-0.29, 7.64], [-0.28, 7.73], [-0.27, 7.76], [-0.26, 7.74],
           [-0.25, 7.66], [-0.24, 7.54], [-0.23, 7.39], [-0.22, 7.2], [-0.21, 6.98], [-0.2, 6.75], [-0.19, 6.49], [-0.18, 6.22],
           [-0.16, 5.65], [-0.14, 5.05], [-0.07, 2.92], [-0.05, 2.33], [-0.02, 1.46], [0, 0.9], [0.02, 0.36], [0.04, -0.17],
           [0.06, -0.68], [0.09, -1.42], [0.11, -1.89], [0.13, -2.35], [0.16, -2.99], [0.19, -3.6], [0.21, -3.98], [0.24, -4.5],
           [0.26, -4.82], [0.28, -5.11], [0.3, -5.37], [0.32, -5.59], [0.34, -5.77], [0.35, -5.84], [0.36, -5.89], [0.37, -5.93],
           [0.38, -5.96], [0.39, -5.96], [0.4, -5.94], [0.41, -5.91], [0.42, -5.84], [0.43, -5.75], [0.44, -5.64], [0.45, -5.49],
           [0.46, -5.3], [0.47, -5.08], [0.48, -4.82], [0.49, -4.51], [0.5, -4.16]]
reproduce:
  command: "python3 code/check_eso.py"
  files:
    - path: findings/code/tic-63940954-too-heavy-for-a-planet/vel2.csv
      label: The numbers in the chart
    - path: findings/code/tic-63940954-too-heavy-for-a-planet/eso_predictions.csv
      label: Velocities predicted from Gaia and TESS before the spectra were opened
    - path: findings/code/tic-63940954-too-heavy-for-a-planet/eso_velocities.csv
      label: Velocities measured from the 20 public ESO spectra
    - path: findings/code/tic-63940954-too-heavy-for-a-planet/three_companions.csv
      label: All numbers for this star and two related ones
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/66d0812bb51d5071187415c048fa289aaf377f90"
  data_inputs: "Gaia DR4 epoch radial velocities; TESS light curves (MAST); FEROS and HARPS Phase 3 spectra (ESO Science Archive)"
credit:
  observed_by: "ESA Gaia; NASA TESS; ESO La Silla (FEROS, HARPS) programmes 098.A-9019, 098.A-9006, 098.C-0292, 0105.A-9001, 0107.A-9003, 0108.A-9003"
  measured_by: "Gaia DPAC (Gaia velocities); Mrigank with AI models (ESO velocities)"
  found_by: "Dips: Salinas et al. 2025 and Lafarga et al. 2026 (RAVEN). Orbit and mass: Mrigank, with Claude and GPT models"
data:
  survey: "Gaia, TESS, ESO archive"
  release: "Gaia DR4; TESS to sector 97; ESO spectra from 2016 and 2021"
  usage_rules: "Public data. Gaia: credit ESA/Gaia/DPAC. ESO: cite the programme IDs."
known_check:
  date: "2026-12-31"
  sources:
    - "arXiv, Zenodo, GitHub, Skydex, VSX, SIMBAD (no entry for this star)"
    - "ExoFOP candidate page and observing notes"
    - "17 public lists of Gaia DR4 and TESS companions and eclipsing stars (named in the repository README)"
    - "VizieR was down and could not be checked"
    - "Zenodo 25652003 and 25733863 could not be downloaded and were not checked"
  result: "Listed only as a planet candidate. No published orbit, mass or rejection as a planet was found. Professional teams took the ESO spectra and may already know."
reported_to: "not yet"
---

## Plain-language summary
A star dims by 1% every 15.5 days, as if a giant planet were crossing it, and in 2026 it was listed as a high-probability planet. The star is being pulled far too hard for that. The object weighs 89 times as much as Jupiter but is about the same size, so it is most likely one of the smallest stars.

## Introduction
Giant planets, brown dwarfs and the smallest stars all have about the same size, so a dip in brightness cannot tell them apart. The star's velocity can, and Gaia DR4 now gives velocities for many candidates.

## Methods
We fitted an eccentric orbit to 35 Gaia DR4 velocities, with the period and dip time fixed by TESS. We wrote down the velocity this orbit predicts for 14 nights in 2016 and 2021, and only then downloaded public ESO spectra from those nights and measured them against a Sun-like line list. As a control, the same scan was run at four wrong periods for each of 7,638 signals; it also recovered 20 known companions.

## Results
All 14 velocities fell inside the predicted 68% range (rms difference 0.65 km/s, against a spread of 3.7 km/s). None of 100,000 random reorderings of the nights did as well. The combined orbit gives 0.085 ± 0.003 solar masses, a radius of 0.106 ± 0.004 solar radii and log g 5.32 ± 0.04. A second AI model, given only the data, measured 0.086 ± 0.003.

| Companion | Period (d) | Mass (M☉) | First flagged as not a planet by |
|---|---|---|---|
| TIC 63940954 | 15.4786 | 0.085 ± 0.003 | this entry |
| TIC 165795955 | 79.343 | 0.091 ± 0.008 | Canli, 23 Dec 2026 (0.057–0.141) |
| TIC 199735531 | 31.3087 | 0.119 ± 0.007 | Jütte, 30 Dec 2026 (no mass) |

The other two were found separately in the same scan. Ground velocities support both (APOGEE and LAMOST; ESO).

## Discussion
The mass assumes one normal host star of 1.07 ± 0.055 solar masses. The ESO spectra alone fit 15.62 days about as well; the dips and Gaia settle the period. There is a 6% chance that the mass is below 0.080 solar masses, where a brown dwarf becomes possible. A faint unresolved third star is not excluded and is the main way this could be wrong. High-resolution imaging and a few precise velocities near the fastest part of the orbit would test this. No astronomer has reviewed it yet.
