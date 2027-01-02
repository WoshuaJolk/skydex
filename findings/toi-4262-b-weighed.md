---
id: toi-4262-b-weighed
name: "TOI-4262 b"
short_description: "Six public HARPS nights give a weight for a giant planet on a 6-day orbit: about 0.78 Jupiters"
claim: "Public HARPS velocities from 6 nights move in phase with the TESS transits of TOI-4262.01 with a semi-amplitude of 75 ± 11 m/s. TOI-4262 b therefore has a mass of 0.78 (0.65 to 0.91) Jupiters (247 Earths). We found no earlier published mass."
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
  ra_deg: 126.33542
  dec_deg: -47.04304
identifiers:
  - "TOI-4262"
  - "TIC 53365065"
  - "2MASS J08252053-4702352"
  - "Gaia DR4 5516495474321863296"
summary_rows:
  - label: mass
    value: "0.78 MJup"
    dim: "0.65 to 0.91"
  - label: mass in Earths
    value: "247"
  - label: swing of the star
    value: "75 m/s"
    dim: "±11"
  - label: period
    value: "6.00 days"
  - label: radius (TESS team)
    value: "11.4 Earths"
    dim: "±0.5"
  - label: distance from Earth
    value: "1,100 light-years"
reproduce:
  command: "cd giants-weighed && python3 recheck.py"
  files:
    - path: findings/code/toi-4262-b-weighed/phase.csv
      label: The numbers in the chart
    - path: findings/code/toi-4262-b-weighed/TOI-4262.csv
      label: Every speed, in full light, blue and red
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/24d2bf6300a403c95fac190a78fe7695ec2e7324"
  data_inputs: "Public HARPS spectra from the ESO Science Archive; transit times from the TESS team (ExoFOP)"
credit:
  observed_by: "ESO La Silla (HARPS), programme 110.2460.001; NASA TESS"
  measured_by: "Period and radius: the TESS team. Velocities and mass: Mrigank with AI models"
  found_by: "The transits: TESS, listed as TOI-4262.01. The mass: Mrigank, with AI assistance (Claude, GPT and Gemini models)"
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
  result: "TOI-4262.01 is listed as a TESS planet candidate. ExoFOP has no mass and no velocity study. We found no paper or post with a mass. The team that took the spectra probably has its own value."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-4262-b-weighed/phase.csv", "x": "orbit", "y": ["speed"], "line": ["planet"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the orbit, counted from the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, one point per night"
        style: points
        points:
          [[0.122, -39.31, 12.48], [0.282, -70.51, 12.71], [0.454, -51.06, 13.39], [-0.384, 63.28, 12.47], [-0.051, 23.94, 12.51], [-0.218, 69.91, 12.43]]
      - label: "Orbit at the TESS period"
        style: line
        points:
          [[-0.5, 0], [-0.483, 7.88], [-0.467, 15.68], [-0.45, 23.3], [-0.417, 37.7], [-0.4, 44.31], [-0.383, 50.45], [-0.367, 56.03],
           [-0.35, 60.99], [-0.333, 65.29], [-0.317, 68.88], [-0.3, 71.7], [-0.283, 73.75], [-0.267, 74.98], [-0.25, 75.39], [-0.233, 74.98],
           [-0.217, 73.75], [-0.2, 71.7], [-0.183, 68.88], [-0.167, 65.29], [-0.15, 60.99], [-0.133, 56.03], [-0.117, 50.45], [-0.1, 44.31],
           [-0.083, 37.7], [-0.05, 23.3], [-0.033, 15.68], [-0.017, 7.88], [0.017, -7.88], [0.033, -15.68], [0.05, -23.3], [0.083, -37.7],
           [0.1, -44.31], [0.117, -50.45], [0.133, -56.03], [0.15, -60.99], [0.167, -65.29], [0.183, -68.88], [0.2, -71.7], [0.217, -73.75],
           [0.233, -74.98], [0.25, -75.39], [0.267, -74.98], [0.283, -73.75], [0.3, -71.7], [0.317, -68.88], [0.333, -65.29], [0.35, -60.99],
           [0.367, -56.03], [0.383, -50.45], [0.4, -44.31], [0.417, -37.7], [0.45, -23.3], [0.467, -15.68], [0.483, -7.88], [0.5, 0]]
---

## Plain-language summary
TESS saw a planet as wide as Jupiter pass in front of this star every 6 days. Six nights of public speeds give it a weight of about 0.78 Jupiters. Six nights are few, so this weight is good but not final.

## Introduction
The star is fairly bright and the planet is an ordinary hot giant, useful for comparing with the swollen ones. The HARPS telescope in Chile looked at this star from January and February 2023, and its spectra are public. We found no published result from them.

## Methods
We compared each public spectrum with the average of all spectra of the star. The shift between them gives the speed. Then we asked one question: does the star move at the times that the transits require? The period and the timing came from TESS and were not adjusted. The fit has a round orbit, extra scatter.

## Results

| | TOI-4262 b |
|---|---|
| Period | 5.997789 days |
| Swing of the star | 75 ± 11 m/s |
| Mass | 0.78 (0.65 to 0.91) Jupiters, or 247 Earths |
| Radius (by the TESS team) | 11.4 Earths |
| Density (water = 1) | 0.9 |
| Temperature, no greenhouse effect | 1,370 K |

The scatter drops from 57 to 12 m/s once the planet is in the model. Three of 300 shuffled sets of nights did as well. Leaving out any one night keeps the swing between 71 and 80 m/s. Blue light gives 79 ± 9 and red light 69 ± 5 m/s.

A mass of this size is far below the 13 Jupiters where brown dwarfs begin. The star's mass was taken as 1.25 ± 0.17 Suns, between the Gaia and TESS catalogs, and that error is included.

**Next transits (middle):** 6 Jan 2027, 00:04 UTC and 12 Jan 2027, 00:00 UTC, within 4 minutes by the TESS timing. The star has magnitude 11.7.

## Discussion
There are only six nights. Without the timing of the transits, a period of 1.2 days would fit as well, and the shape of the orbit is unknown. Gemini 4 Neon remeasured the spectra in its own way, got 78 ± 10 m/s and prefers an error of ± 13. Two AI models rated the result supported, not strong. Both had our answer.

All speeds come from one telescope, models that work on the same data are not independent confirmation, and no astronomer has reviewed this yet. More nights from a second telescope would settle the remaining doubts. The linked folder has three more planets weighed in the same way, and two candidates that failed our checks.
