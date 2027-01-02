---
id: toi-6409-b-weighed
name: "TOI-6409 b"
short_description: "A swollen giant planet with a 37-hour year, 1.7 times as wide as Jupiter, now weighed: 1.34 Jupiters"
claim: "Public HARPS velocities from 14 nights move in phase with the TESS transits of TOI-6409.01 with a semi-amplitude of 206 ± 7 m/s. TOI-6409 b therefore has a mass of 1.34 (1.23 to 1.45) Jupiters (426 Earths). We found no earlier published mass."
claim_type: measurement
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - Transit photometry
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 106.45012
  dec_deg: -35.25614
identifiers:
  - "TOI-6409"
  - "TIC 97279971"
  - "2MASS J07054803-3515221"
  - "Gaia DR4 5578530470116727936"
summary_rows:
  - label: mass
    value: "1.34 MJup"
    dim: "1.23 to 1.45"
  - label: mass in Earths
    value: "426"
  - label: swing of the star
    value: "206 m/s"
    dim: "±7"
  - label: period
    value: "1.53 days (37 hours)"
  - label: radius (TESS team)
    value: "19.2 Earths"
    dim: "±0.9"
  - label: distance from Earth
    value: "2,400 light-years"
reproduce:
  command: "cd giants-weighed && python3 recheck.py"
  files:
    - path: findings/code/toi-6409-b-weighed/phase.csv
      label: The numbers in the chart
    - path: findings/code/toi-6409-b-weighed/TOI-6409.csv
      label: Every speed, in full light, blue and red
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/24d2bf6300a403c95fac190a78fe7695ec2e7324"
  data_inputs: "Public HARPS spectra from the ESO Science Archive; transit times from the TESS team (ExoFOP)"
credit:
  observed_by: "ESO La Silla (HARPS), programme 114.27NN.001; NASA TESS"
  measured_by: "Period and radius: the TESS team. Velocities and mass: Mrigank with AI models"
  found_by: "The transits: TESS, listed as TOI-6409.01. The mass: Mrigank, with AI assistance (Claude, GPT and Gemini models)"
data:
  survey: "HARPS, TESS"
  release: "Public data from the ESO archive and ExoFOP"
  usage_rules: "Public data. ESO: cite the HARPS programme. TESS: credit NASA and ExoFOP."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and ExoFOP"
    - "arXiv and DataCite"
    - "GitHub, Skydex, Sciscape"
  result: "TOI-6409.01 is listed as a TESS planet candidate. ExoFOP has no mass and no finished velocity study. We found no paper or post with a mass. The team that took the spectra probably has its own value."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-6409-b-weighed/phase.csv", "x": "orbit", "y": ["speed"], "line": ["planet"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the orbit, counted from the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, one point per night"
        style: points
        points:
          [[0.458, -52.2, 16.3], [0.074, -98.8, 28.4], [0.468, -37.5, 17.2], [-0.095, 104.7, 17.5], [-0.328, 220.4, 17.1], [0.324, -187.2, 16.4], [0.424, -95.5, 16.8], [-0.273, 195.8, 17.1],
           [0.375, -157.6, 18], [-0.172, 137.6, 17.9], [-0.215, 202.1, 17.4], [0.416, -100.8, 17.2], [0.182, -175.6, 17.2], [-0.174, 197.7, 16.6]]
      - label: "Orbit at the TESS period"
        style: line
        points:
          [[-0.5, 0], [-0.483, 21.5], [-0.467, 42.8], [-0.45, 63.6], [-0.417, 102.9], [-0.4, 120.9], [-0.383, 137.7], [-0.367, 152.9],
           [-0.35, 166.4], [-0.333, 178.2], [-0.317, 187.9], [-0.3, 195.7], [-0.283, 201.2], [-0.267, 204.6], [-0.25, 205.7], [-0.233, 204.6],
           [-0.217, 201.2], [-0.2, 195.7], [-0.183, 187.9], [-0.167, 178.2], [-0.15, 166.4], [-0.133, 152.9], [-0.117, 137.7], [-0.1, 120.9],
           [-0.083, 102.9], [-0.05, 63.6], [-0.033, 42.8], [-0.017, 21.5], [0.017, -21.5], [0.033, -42.8], [0.05, -63.6], [0.083, -102.9],
           [0.1, -120.9], [0.117, -137.7], [0.133, -152.9], [0.15, -166.4], [0.167, -178.2], [0.183, -187.9], [0.2, -195.7], [0.217, -201.2],
           [0.233, -204.6], [0.25, -205.7], [0.267, -204.6], [0.283, -201.2], [0.3, -195.7], [0.317, -187.9], [0.333, -178.2], [0.35, -166.4],
           [0.367, -152.9], [0.383, -137.7], [0.4, -120.9], [0.417, -102.9], [0.45, -63.6], [0.467, -42.8], [0.483, -21.5], [0.5, 0]]
---

## Plain-language summary
TESS saw something wide pass in front of this star every 37 hours. A planet 1.7 times as wide as Jupiter can do that, and so can a small star. The speeds of the star tell them apart: it is a planet, a third heavier than Jupiter but so swollen that it would float on water.

## Introduction
Of 1,559 transiting planets with a measured mass in the NASA archive, 29 are wider than this one. Why some hot giants swell this much is an open question, and every weighed example helps. The HARPS telescope in Chile looked at this star from December 2024 to March 2025, and its spectra are public. We found no published result from them.

## Methods
We compared each public spectrum with the average of all spectra of the star. The shift between them gives the speed. Then we asked one question: does the star move at the times that the transits require? The period and the timing came from TESS and were not adjusted. The fit has a round orbit, extra scatter, and a slow drift.

## Results

| | TOI-6409 b |
|---|---|
| Period | 1.530428 days |
| Swing of the star | 206 ± 7 m/s |
| Mass | 1.34 (1.23 to 1.45) Jupiters, or 426 Earths |
| Radius (by the TESS team) | 19.2 Earths |
| Density (water = 1) | 0.33 |
| Temperature, no greenhouse effect | 2,450 K |

The swing is the largest and cleanest of the four planets that we weighed in this batch. The scatter drops from 155 to 15 m/s once the planet is in the model. None of 300 shuffled sets of nights did as well, and leaving out any one night keeps the swing between 200 and 211 m/s. Blue light gives 207 ± 6 and red light 204 ± 8 m/s.

A mass of this size is far below the 13 Jupiters where brown dwarfs begin. The star's mass was taken as 1.24 ± 0.14 Suns, between the Gaia and TESS catalogs, and that error is included.

**Next transits (middle):** 5 Jan 2027, 03:41 UTC and 6 Jan 2027, 16:25 UTC, within 2 minutes by the TESS timing. The star has magnitude 12.8.

## Discussion
The scatter of 15 m/s that remains is larger than the errors of the speeds. The fits of two AI models had our answer. Gemini 4 Neon remeasured the spectra in its own way and got 204 ± 9 m/s; both models rated the result strong.

All speeds come from one telescope, models that work on the same data are not independent confirmation, and no astronomer has reviewed this yet. More nights from a second telescope would settle the remaining doubts. The linked folder has three more planets weighed in the same way, and two candidates that failed our checks.
