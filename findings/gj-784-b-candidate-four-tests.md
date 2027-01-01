---
id: gj-784-b-candidate-four-tests
name: "GJ 784 b (candidate)"
short_description: "A possible planet 20 light-years away passes two new tests; an infrared test falls just short"
claim: "The 2019 planet candidate GJ 784 b (6.6586 days, at least 10.3 ± 1.4 Earths) passed two tests whose rules were written first, and two questions are undecided. The star moved on time in 31 unused ESPRESSO nights, and Gaia DR4 gives a 21.15-day spin, not the 19.98 days that simple spots need. Our own velocities from 39 nights of CRIRES+ spectra show a swing of 3.4 ± 1.2 m/s on time, just short of our posted rule. TESS was undecided. It remains an unconfirmed candidate."
claim_type: candidate
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - Stellar rotation
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 303.4773906
  dec_deg: -45.1647305
identifiers:
  - "GJ 784"
  - "HD 191849"
  - "HIP 99701"
  - "TIC 129276723"
  - "Gaia DR4 6673000841376349696"
summary_rows:
  - label: period
    value: "6.65855 days"
    dim: "±0.00036"
  - label: swing of the star
    value: "4.94 m/s"
    dim: "±0.68, without CRIRES+"
  - label: minimum mass
    value: "10.3 M⊕"
    dim: "±1.4, if a planet"
  - label: swing in CRIRES+
    value: "3.4 m/s"
    dim: "±1.2, our measurement"
  - label: spin of the star (Gaia)
    value: "21.15 days"
    dim: "3 of 2,000 shuffles"
  - label: distance
    value: "20 light-years"
reproduce:
  command: "python3 gj784/fit.py"
  files:
    - path: findings/code/gj-784-b-candidate-four-tests/gj784.csv
      label: The numbers in the chart
    - path: findings/code/gj-784-b-candidate-four-tests/nights.csv
      label: 162 nightly velocities from HARPS, ESPRESSO and NIRPS
    - path: findings/code/gj-784-b-candidate-four-tests/crires_nights.csv
      label: Our CRIRES+ velocities, one row per night
    - path: findings/code/gj-784-b-candidate-four-tests/crires_spectra.csv
      label: Our CRIRES+ velocities, one row per spectrum, with ESO file names
    - path: findings/code/gj-784-b-candidate-four-tests/crires_points.csv
      label: CRIRES+ velocities read from the published figure
    - path: findings/code/gj-784-b-candidate-four-tests/gaia_visits.csv
      label: Gaia DR4 brightness, one row per visit
    - path: findings/code/gj-784-b-candidate-four-tests/57_candidates.csv
      label: The same kind of check for 57 candidates of the 2019 list
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/16a33083f85cc8cdf58f94c72c8657b7d7b25a4a"
  data_inputs: "ESO archive spectra (HARPS, ESPRESSO, NIRPS, CRIRES+); gas-cell and air reference files from viper; HARPS-RVBank; CRIRES+ velocities read from Fig. 6 of Köhler et al. 2025 (arXiv:2505.08315); Gaia DR4 epoch photometry; CARMENES DR1"
credit:
  observed_by: "ESO La Silla (HARPS, NIRPS) programmes 072.C-0488, 183.C-0972, 085.C-0019, 087.C-0831, 089.C-0732, 091.C-0034, 111.251P, 112.25NZ; ESO Paranal (ESPRESSO) 1102.C-0744, 1104.C-0350, 108.2254; CRIRES+ 60.A-9051, 108.22CH, 109.23FA, 110.2447, 111.24SC, 112.25VY (and Köhler et al. 2025); ESA Gaia; NASA TESS"
  measured_by: "Mrigank with AI models, from the public spectra"
  found_by: "Candidate: Tuomi et al. 2019 (arXiv:1906.04644). These tests: Mrigank, with Claude and GPT models"
data:
  survey: "ESO archive, Gaia DR4, TESS"
  release: "ESO Science Archive and Gaia DR4, read on 1 and 2 January 2027"
  usage_rules: "Public data. ESO: cite the programme IDs. TESS: credit NASA/MAST. Gaia: credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive"
    - "arXiv, GitHub, Zenodo, Skydex, the web"
    - "SIMBAD and VizieR did not answer and were not checked"
    - "Theses and papers under review cannot be searched"
  result: "Listed as a candidate by Tuomi et al. 2019 and not in NASA's planet archive. We found no later paper that supports or rejects it. The teams that took the newer spectra may have their own result in preparation."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gj-784-b-candidate-four-tests/gj784.csv", "x": "phase", "y": ["visible", "nirps", "crires"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of an orbit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS and ESPRESSO, visible light"
        style: points
        points:
          [[0.068, 1.73, 1.49], [0.1939, 4.71, 1.25], [0.3167, 5.11, 1.84], [0.433, 2.11, 1.13], [0.5534, -2.58, 1.23], [0.677, -4.58, 1.43], [0.8183, -1.81, 1.56], [0.9412, -2.42, 1.11]]
      - label: "NIRPS, infrared"
        style: points
        points:
          [[0.1063, 4.82], [0.2391, 4.95], [0.4099, 2.69], [0.5844, -2.33], [0.7455, -3.44], [0.9324, -3.97]]
      - label: "CRIRES+, 2.2 micrometres (our measurement)"
        style: points
        points:
          [[0.0887, -0.03], [0.2489, 3.35], [0.4165, 2.57], [0.585, -1.74], [0.7913, -2.73], [0.9549, 0.75]]
      - label: "Planet with the best-fit swing"
        style: line
        points:
          [[0, 0], [0.0333, 1.03], [0.05, 1.53], [0.0667, 2.01], [0.0833, 2.47], [0.1, 2.91], [0.1167, 3.31], [0.1333, 3.67],
           [0.15, 4], [0.1667, 4.28], [0.1833, 4.52], [0.2, 4.7], [0.2167, 4.84], [0.2333, 4.92], [0.25, 4.94], [0.2667, 4.92],
           [0.2833, 4.84], [0.3, 4.7], [0.3167, 4.52], [0.3333, 4.28], [0.35, 4], [0.3667, 3.67], [0.3833, 3.31], [0.4, 2.91],
           [0.4167, 2.47], [0.4333, 2.01], [0.45, 1.53], [0.4667, 1.03], [0.4833, 0.52], [0.5333, -1.03], [0.55, -1.53], [0.5667, -2.01],
           [0.5833, -2.47], [0.6, -2.91], [0.6167, -3.31], [0.6333, -3.67], [0.65, -4], [0.6667, -4.28], [0.6833, -4.52], [0.7, -4.7],
           [0.7167, -4.84], [0.7333, -4.92], [0.75, -4.94], [0.7667, -4.92], [0.7833, -4.84], [0.8, -4.7], [0.8167, -4.52], [0.8333, -4.28],
           [0.85, -4], [0.8667, -3.67], [0.8833, -3.31], [0.9, -2.91], [0.9167, -2.47], [0.9333, -2.01], [0.95, -1.53], [0.9667, -1.03],
           [1, 0]]
---

## Plain-language summary
GJ 784 is a red dwarf 20 light-years away. In 2019 a team saw it move back and forth every 6.66 days, perhaps because of a planet. Newer data show the same motion, and the star spins at a rate that does not fit the simplest explanation by star spots. We also measured the star in deeper infrared light. The motion is there on time, a little weaker than expected, and just short of the mark we had set. The planet is well supported, not proven.

## Introduction
Dark spots on a spinning star can look like a planet. If this star turned once in 19.98 days, three times the planet's orbit, spots could make the signal. A planet moves the star equally in every colour. Spots should do less in the deeper infrared.

## Methods
We used 162 nightly velocities from 119 nights between 2004 and 2024. Eighty of those nights were not in the 2019 study. We wrote a rule before each test. The CRIRES+ and Gaia rules were posted publicly before we opened the data. The ESPRESSO and TESS rules stayed on our computer, so their dates cannot be checked from outside.

CRIRES+ velocities had been published only as a figure. We first read them from its pixels. Then we measured the public spectra with our own code: 39 nights through the gas cell, 11 of them in no paper that we know of. Code and velocities were frozen in public (commit 285a930) before we compared them with the predicted curve. The chart shows these velocities.

## Results

| Test | Result |
|---|---|
| Motion on time in 31 unused ESPRESSO nights | Passed: 4.2 ± 1.4 m/s. 8 of 2,000 random periods do as well |
| Spin of the star in Gaia brightness | Passed: 21.15 days. Nothing clear at 19.98 days |
| Same swing in CRIRES+, read from the figure | Undecided, leaning against: 1.0 ± 1.4 m/s, where 4.9 is expected |
| Same swing in CRIRES+, our measurement | Undecided: 3.4 ± 1.2 m/s, 2.9 times its error. The rule asks for 3 |
| The 11 new CRIRES+ nights alone | Undecided: 5.9 ± 3.1 m/s. Too few nights to decide |
| Spots at 6.66 days in TESS | Undecided: the cleaning can remove such a signal |

With the Gaia spin and our CRIRES+ velocities, adding a planet beats spots alone by at least 130,000 to 1. With four more nights known only from the figure it is 13,000 to 1. That assumes spots are half as strong for CRIRES+. With a spin of exactly 19.98 days and spots that last for decades, the odds can fall to 50 to 1, or 6 to 1 with those four nights.

A second AI model repeated the tests with its own code and got the same verdicts. It found a small slip in our correction for the Earth's motion. Put right, the swing is 3.5 ± 1.3 m/s, still undecided. The data are the same, so this is not independent confirmation.

## Discussion
The CRIRES+ swing fits a planet, and it also fits spots at half strength, so colour does not settle the question. The Gaia result does not rule out every kind of spot. A band of spots at another latitude could turn 6% faster than the rest.

GJ 784 also stood out among 57 candidates that we checked, and the best of many can look better than it is. No transit is seen. What would help most is the 33 Magellan nights of the 2019 study, about 20 more CRIRES+ nights, or a month of nightly spectra. No astronomer has reviewed this yet.

Updated on 2 January 2027: the first version had only the CRIRES+ values read from the figure.
