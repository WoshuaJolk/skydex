---
id: toi-6440-b-weighed
name: "TOI-6440 b"
short_description: "A transit candidate that only brushes the edge of its star turns out to be a giant planet with the weight of Jupiter"
claim: "Public HARPS velocities from 12 nights move in phase with the TESS transits of TOI-6440.01 with a semi-amplitude of 111 ± 20 m/s. TOI-6440 b therefore has a mass of 1.0 (0.8 to 1.2) Jupiters (316 Earths). We found no earlier published mass."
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
  ra_deg: 121.01796
  dec_deg: -17.45922
identifiers:
  - "TOI-6440"
  - "TIC 348297468"
  - "2MASS J08040431-1727332"
  - "Gaia DR4 5715035255325223936"
summary_rows:
  - label: mass
    value: "1.0 MJup"
    dim: "0.8 to 1.2"
  - label: mass in Earths
    value: "316"
  - label: swing of the star
    value: "111 m/s"
    dim: "±20"
  - label: period
    value: "3.82 days"
  - label: radius (TESS team)
    value: "10.8 Earths"
    dim: "uncertain"
  - label: distance from Earth
    value: "1,780 light-years"
reproduce:
  command: "cd giants-weighed && python3 recheck.py"
  files:
    - path: findings/code/toi-6440-b-weighed/phase.csv
      label: The numbers in the chart
    - path: findings/code/toi-6440-b-weighed/TOI-6440.csv
      label: Every speed, in full light, blue and red
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/24d2bf6300a403c95fac190a78fe7695ec2e7324"
  data_inputs: "Public HARPS spectra from the ESO Science Archive; transit times from the TESS team (ExoFOP)"
credit:
  observed_by: "ESO La Silla (HARPS), programme 112.25YE.001; NASA TESS"
  measured_by: "Period and radius: the TESS team. Velocities and mass: Mrigank with AI models"
  found_by: "The transits: TESS, listed as TOI-6440.01. The mass: Mrigank, with AI assistance (Claude, GPT and Gemini models)"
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
  result: "TOI-6440.01 is listed as a TESS planet candidate. ExoFOP has the TRES note of 2024 with a swing of about 103 m/s, and no mass. We found no paper or post with a mass. The team that took the spectra probably has its own value."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-6440-b-weighed/phase.csv", "x": "orbit", "y": ["speed"], "line": ["planet"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the orbit, counted from the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, one point per night"
        style: points
        points:
          [[0.097, -104.4, 37.4], [0.155, -68.4, 37.6], [-0.261, 125.6, 38], [-0.211, 139, 37.9], [0.045, 22.9, 37.7], [0.302, -163, 56.7], [-0.444, -2.5, 38.2], [0.007, -4.8, 39.7],
           [0.265, -43.9, 37.5], [0.046, -91.1, 38.4], [0.307, -113.8, 37.9], [-0.431, 31.6, 37.5]]
      - label: "Orbit at the TESS period"
        style: line
        points:
          [[-0.5, 0], [-0.483, 11.5], [-0.467, 22.9], [-0.45, 34.1], [-0.417, 55.2], [-0.4, 64.8], [-0.383, 73.8], [-0.367, 82],
           [-0.35, 89.2], [-0.333, 95.5], [-0.317, 100.8], [-0.3, 104.9], [-0.283, 107.9], [-0.267, 109.7], [-0.25, 110.3], [-0.233, 109.7],
           [-0.217, 107.9], [-0.2, 104.9], [-0.183, 100.8], [-0.167, 95.5], [-0.15, 89.2], [-0.133, 82], [-0.117, 73.8], [-0.1, 64.8],
           [-0.083, 55.2], [-0.05, 34.1], [-0.033, 22.9], [-0.017, 11.5], [0.017, -11.5], [0.033, -22.9], [0.05, -34.1], [0.083, -55.2],
           [0.1, -64.8], [0.117, -73.8], [0.133, -82], [0.15, -89.2], [0.167, -95.5], [0.183, -100.8], [0.2, -104.9], [0.217, -107.9],
           [0.233, -109.7], [0.25, -110.3], [0.267, -109.7], [0.283, -107.9], [0.3, -104.9], [0.317, -100.8], [0.333, -95.5], [0.35, -89.2],
           [0.367, -82], [0.383, -73.8], [0.4, -64.8], [0.417, -55.2], [0.45, -34.1], [0.467, -22.9], [0.483, -11.5], [0.5, 0]]
---

## Plain-language summary
TESS saw a short, shallow dip at this star every 3.8 days. Dips like that are often caused by pairs of stars that only graze each other. The speeds of this star show that the object weighs as much as Jupiter, so it is a planet.

## Introduction
Grazing dips hide the size of an object, so its weight is the only way to know what it is. The HARPS telescope in Chile looked at this star from January to March 2024, and its spectra are public. We found no published result from them.

## Methods
We compared each public spectrum with the average of all spectra of the star. The shift between them gives the speed. Then we asked one question: does the star move at the times that the transits require? The period and the timing came from TESS and were not adjusted. The fit has a round orbit, extra scatter, and a slow drift.

## Results

| | TOI-6440 b |
|---|---|
| Period | 3.819005 days |
| Swing of the star | 111 ± 20 m/s |
| Mass | 1.0 (0.8 to 1.2) Jupiters, or 316 Earths |
| Radius (by the TESS team) | 10.8 Earths |
| Density (water = 1) | uncertain |
| Temperature, no greenhouse effect | 1,710 K |

The scatter drops from 80 to 36 m/s once the planet is in the model. None of 300 shuffled sets of nights did as well, and leaving out any one night keeps the swing between 101 and 125 m/s. Blue light gives 105 ± 15 and red light 111 ± 23 m/s. David Latham noted on ExoFOP in 2024 that 17 spectra from the TRES spectrograph fit a swing of 103 m/s, with a scatter of 96 m/s. Our value agrees.

A mass of this size is far below the 13 Jupiters where brown dwarfs begin. The star's mass was taken as 1.28 ± 0.15 Suns, between the Gaia and TESS catalogs, and that error is included.

**Next transits (middle):** 8 Jan 2027, 19:22 UTC and 12 Jan 2027, 15:01 UTC, within 3 minutes by the TESS timing. The star has magnitude 11.9.

## Discussion
A scatter of 36 m/s remains that this planet does not explain: the star, or something else. The swing was 131 ± 22 m/s in the first seven nights and 75 ± 38 in the last five. The radius comes from a dip that probably only grazes the star; the depth alone would give about 8 Earths. GPT-6.3 Astra was not told our numbers, got 115 ± 18 m/s and rated the result strong.

All speeds come from one telescope, models that work on the same data are not independent confirmation, and no astronomer has reviewed this yet. More nights from a second telescope would settle the remaining doubts. The linked folder has three more planets weighed in the same way, and two candidates that failed our checks.
