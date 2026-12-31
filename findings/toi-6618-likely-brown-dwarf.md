---
id: toi-6618-likely-brown-dwarf
name: TOI-6618
short_description: "A TESS planet candidate weighs 39 Jupiters: most likely a brown dwarf"
claim: "The transiting planet candidate TOI-6618.01 (P = 35.789 d) has a mass of 38.8 ± 3.6 Jupiter masses, so it is not a planet but most likely a brown dwarf. 12 public ESO spectra confirm an orbit predicted from Gaia DR4 and TESS and posted publicly beforehand."
claim_type: reclassification
kind: brown dwarf
uat:
  - Brown dwarfs
  - Transits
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
  ra_deg: 84.885928
  dec_deg: -59.005736
identifiers:
  - "TOI-6618"
  - "TIC 350432166"
  - "Gaia DR4 4759939772566926592"
  - "TYC 8531-493-1"
  - "2MASS J05393262-5900206"
summary_rows:
  - label: companion mass
    value: "38.8 MJup"
    dim: "±3.6"
  - label: companion radius
    value: "0.95 RJup"
    dim: "±0.05"
  - label: period
    value: "35.789 d"
  - label: eccentricity
    value: "0.27"
    dim: "±0.02"
  - label: velocity swing (K)
    value: "2.16 km/s"
    dim: "±0.09"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-6618-likely-brown-dwarf/velocities.csv", "x": "phase", "y": ["gaia", "eso"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of an orbit after the dip"
    y_label: "Star velocity (km/s)"
    series:
      - label: "Gaia DR4 (used for the prediction)"
        style: points
        points:
          [[0.0777, -3.32, 3.32], [-0.1033, 2.07, 1.93], [-0.4138, 0.71, 3.4], [-0.3829, 5.69, 2.73], [-0.0382, 0.53, 2.53], [-0.1187, 2.41, 3.65], [-0.3642, 1.79, 1.87], [0.1332, -2.67, 2.88],
           [0.1353, -0.29, 6.99], [0.1752, 0.3, 2.1], [-0.0606, -2.8, 3.83], [-0.0195, 2.18, 2.18], [-0.0175, 1.04, 2.33], [-0.3161, 0.14, 3.1], [-0.314, 1.88, 2.06], [0.2793, -3.65, 2.95],
           [0.2813, -5.3, 2.4], [-0.4753, 1.15, 3.35], [-0.4773, 1.82, 1.66], [-0.1486, 2.16, 1.94], [-0.2012, 8.9, 2.76], [-0.3473, -0.4, 3.34], [-0.4487, -5.01, 3.42], [0.3126, -1.23, 1.98],
           [0.0837, -1.87, 2.1], [-0.148, -0.44, 1.86], [-0.4492, 0.94, 2.22], [0.3073, -1.81, 2], [-0.0109, 6.51, 2.76]]
      - label: "ESO spectra (opened after the prediction was posted)"
        style: points
        points:
          [[-0.0686, 1.75], [-0.0131, 0.68], [0.1548, -1.01], [-0.4829, -0.96], [-0.3143, 0.72], [-0.1772, 2.65], [0.2979, -1.76], [-0.3612, 0.12],
           [-0.1663, 2.77], [0.081, -0.43], [0.1705, -1.12], [-0.3842, -0.01]]
      - label: "Best orbit"
        style: line
        points:
          [[-0.5, -1.1], [-0.49, -1.04], [-0.47, -0.9], [-0.44, -0.66], [-0.43, -0.56], [-0.42, -0.47], [-0.41, -0.37], [-0.39, -0.15],
           [-0.38, -0.03], [-0.36, 0.23], [-0.33, 0.65], [-0.32, 0.81], [-0.31, 0.96], [-0.3, 1.13], [-0.28, 1.45], [-0.27, 1.62],
           [-0.25, 1.94], [-0.24, 2.09], [-0.23, 2.23], [-0.22, 2.36], [-0.21, 2.48], [-0.2, 2.57], [-0.19, 2.65], [-0.18, 2.7],
           [-0.17, 2.72], [-0.16, 2.72], [-0.15, 2.69], [-0.14, 2.64], [-0.13, 2.56], [-0.12, 2.46], [-0.11, 2.34], [-0.1, 2.21],
           [-0.09, 2.06], [-0.08, 1.9], [-0.02, 0.88], [0, 0.56], [0.02, 0.26], [0.03, 0.13], [0.04, -0.01], [0.07, -0.37],
           [0.08, -0.47], [0.09, -0.58], [0.11, -0.76], [0.14, -1], [0.15, -1.06], [0.16, -1.13], [0.17, -1.19], [0.2, -1.34],
           [0.21, -1.38], [0.22, -1.41], [0.23, -1.45], [0.25, -1.51], [0.28, -1.57], [0.3, -1.59], [0.31, -1.59], [0.32, -1.6],
           [0.34, -1.6], [0.37, -1.57], [0.41, -1.49], [0.43, -1.43], [0.46, -1.31], [0.49, -1.16], [0.5, -1.1]]
reproduce:
  command: "python3 batch2/check_6618.py"
  files:
    - path: findings/code/toi-6618-likely-brown-dwarf/velocities.csv
      label: The numbers in the chart
    - path: findings/code/toi-6618-likely-brown-dwarf/predictions.csv
      label: Velocities predicted from Gaia and TESS, posted before the spectra were downloaded
    - path: findings/code/toi-6618-likely-brown-dwarf/eso_velocities.csv
      label: Velocities measured from the 12 public ESO spectra
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/dc122535ec7d3116e089818aacc41869fe391473"
  data_inputs: "Gaia DR4 epoch radial velocities; TESS light curve (MAST, SPOC); FEROS Phase 3 spectra (ESO Science Archive)"
credit:
  observed_by: "ESA Gaia; NASA TESS; ESO La Silla (FEROS) programmes 0109.A-9025, 0110.A-9035, 0110.A-9036"
  measured_by: "Gaia DPAC (Gaia velocities); Mrigank with AI models (ESO velocities)"
  found_by: "Dips: Montalto et al. 2020 and TESS. First Gaia-only fit: Munim Technologies, December 2026 (46 ± 12 Jupiters, not verified). Confirmed orbit and mass: Mrigank, with Claude and GPT models"
data:
  survey: "Gaia, TESS, ESO archive"
  release: "Gaia DR4; TESS to sector 97; ESO spectra from September 2022 to February 2023"
  usage_rules: "Public data. Gaia: credit ESA/Gaia/DPAC. ESO: cite the programme IDs."
known_check:
  date: "2027-01-01"
  sources:
    - "arXiv, OpenAlex, Zenodo, GitHub, Skydex, NASA Exoplanet Archive"
    - "ExoFOP candidate page and observing notes"
    - "Public December 2026 lists of Gaia DR4 and TESS companions (named in the repository README)"
    - "VizieR, VSX and SIMBAD did not answer on 1 January 2027 and were not checked for this star"
  result: "Listed as a planet candidate. Munim Technologies had an unverified Gaia-only fit of 46 ± 12 Jupiter masses and Semedo (Zenodo 25358425) a 99% upper limit of 78. No published ground-based orbit or mass was found. The team that took the ESO spectra may already know."
reported_to: "not yet"
---

## Plain-language summary
A star dims by 0.3% every 36 days, as if a giant planet were crossing it. The star is being pulled far too hard for that. The object weighs 39 times as much as Jupiter but is about the same size, so it is most likely a brown dwarf: too heavy for a planet and too light to shine like a star.

## Introduction
Giant planets, brown dwarfs and the smallest stars all have about the same size, so a dip in brightness cannot tell them apart. The star's velocity can. A June 2026 paper (arXiv:2606.29666) counted 49 known transiting brown dwarfs before adding its own.

## Methods
We fitted an orbit to 29 Gaia DR4 velocities, with the period and dip time fixed by TESS. TOI-6618 was one of 18 stars that met fixed selection rules. We pushed the predicted velocities, the scoring rules and the code to GitHub on 31 December 2026 at 19:22 UTC, and only then downloaded the public ESO spectra. As controls, the scoring rules were run on 7,200 made-up orbits (97.5% confirmed) and on made-up stars with a constant velocity (all refuted).

## Results
The 12 ESO velocities match the prediction as a set (p = 0.17) and rule out a constant velocity (p below 1e-100). They scatter by 0.09 km/s around the final orbit.

| Data used | Companion mass (Jupiters) |
|---|---|
| ESO spectra alone | 38.8 (35.3 to 42.3) |
| Gaia alone | 40 (27 to 54) |
| Both | 38.8 ± 3.6 |
| ESO spectra measured blind by a second AI model | 38.2 (34.4 to 42.1) |

Eight clean TESS dips give a radius of 0.95 ± 0.05 Jupiters. Of the 18 predictions in the batch, 10 were confirmed, 7 refuted and 1 could not be tested. All are listed in the repository.

## Discussion
The mass assumes one normal host star of 1.2 solar masses with a 12% error, and the radius assumes 1.90 solar radii, both from the TESS Input Catalog. The asymmetry of the spectral lines does not follow the velocity (p = 0.72). Their width shows a weak trend (p = 0.04) that better spectra should check. A faint unresolved star is not excluded and is the main way this could be wrong. High-resolution imaging would test it. No astronomer has reviewed it yet.
