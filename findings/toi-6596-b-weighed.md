---
id: toi-6596-b-weighed
name: "TOI-6596 b"
short_description: "A light giant planet on a calm 26-day orbit around a fairly bright star, now weighed: 0.37 Jupiters"
claim: "Public HARPS velocities from 21 nights move in phase with the TESS transits of TOI-6596.01 with a semi-amplitude of 24.6 ± 3.6 m/s. TOI-6596 b therefore has a mass of 0.37 (0.32 to 0.44) Jupiters (119 Earths). We found no earlier published mass."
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
  ra_deg: 166.72846
  dec_deg: -54.73888
identifiers:
  - "TOI-6596"
  - "TIC 306249066"
  - "2MASS J11065484-5444197"
  - "Gaia DR4 5347191819205627648"
summary_rows:
  - label: mass
    value: "0.37 MJup"
    dim: "0.32 to 0.44"
  - label: mass in Earths
    value: "119"
  - label: swing of the star
    value: "24.6 m/s"
    dim: "±3.6"
  - label: period
    value: "26.16 days"
  - label: radius (TESS team)
    value: "10.1 Earths"
    dim: "±0.5"
  - label: distance from Earth
    value: "720 light-years"
reproduce:
  command: "cd giants-weighed && python3 recheck.py"
  files:
    - path: findings/code/toi-6596-b-weighed/phase.csv
      label: The numbers in the chart
    - path: findings/code/toi-6596-b-weighed/TOI-6596.csv
      label: Every speed, in full light, blue and red
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/24d2bf6300a403c95fac190a78fe7695ec2e7324"
  data_inputs: "Public HARPS spectra from the ESO Science Archive; transit times from the TESS team (ExoFOP)"
credit:
  observed_by: "ESO La Silla (HARPS), programme 112.261U (parts 001, 002 and 004); NASA TESS"
  measured_by: "Period and radius: the TESS team. Velocities and mass: Mrigank with AI models"
  found_by: "The transits: TESS, listed as TOI-6596.01. The mass: Mrigank, with AI assistance (Claude, GPT and Gemini models)"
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
  result: "TOI-6596.01 is listed as a TESS planet candidate. ExoFOP has no mass and no velocity study. We found no paper or post with a mass. The team that took the spectra probably has its own value."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-6596-b-weighed/phase.csv", "x": "orbit", "y": ["speed"], "line": ["planet"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the orbit, counted from the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, one point per night"
        style: points
        points:
          [[0.108, -5.1, 8.48], [0.401, -8.36, 8.15], [-0.49, -8.05, 9.03], [0.471, -8.35, 12.15], [-0.456, 10.45, 9.23], [0.462, -11.74, 8.38], [-0.422, 16.88, 15.27], [-0.31, 22.75, 11.16],
           [-0.356, 6.27, 9.2], [-0.242, 35.17, 10.99], [-0.089, 14.15, 14.32], [-0.012, -3.09, 10.39], [0.424, -6.78, 8.7], [-0.266, 32.56, 8.52], [0.302, -18.48, 7.95], [0.345, -40.73, 8.05],
           [0.456, -19.7, 10.24], [0.071, -9.71, 8.12], [0.11, -9.67, 8.16], [0.146, -12.38, 8.92], [0.29, -21.43, 7.99]]
      - label: "Orbit at the TESS period"
        style: line
        points:
          [[-0.5, 0], [-0.483, 2.57], [-0.467, 5.11], [-0.45, 7.59], [-0.417, 12.28], [-0.4, 14.44], [-0.383, 16.44], [-0.367, 18.25],
           [-0.35, 19.87], [-0.333, 21.27], [-0.317, 22.44], [-0.3, 23.36], [-0.283, 24.03], [-0.267, 24.43], [-0.25, 24.56], [-0.233, 24.43],
           [-0.217, 24.03], [-0.2, 23.36], [-0.183, 22.44], [-0.167, 21.27], [-0.15, 19.87], [-0.133, 18.25], [-0.117, 16.44], [-0.1, 14.44],
           [-0.083, 12.28], [-0.05, 7.59], [-0.033, 5.11], [-0.017, 2.57], [0.017, -2.57], [0.033, -5.11], [0.05, -7.59], [0.083, -12.28],
           [0.1, -14.44], [0.117, -16.44], [0.133, -18.25], [0.15, -19.87], [0.167, -21.27], [0.183, -22.44], [0.2, -23.36], [0.217, -24.03],
           [0.233, -24.43], [0.25, -24.56], [0.267, -24.43], [0.283, -24.03], [0.3, -23.36], [0.317, -22.44], [0.333, -21.27], [0.35, -19.87],
           [0.367, -18.25], [0.383, -16.44], [0.4, -14.44], [0.417, -12.28], [0.45, -7.59], [0.467, -5.11], [0.483, -2.57], [0.5, 0]]
---

## Plain-language summary
TESS saw a planet almost as wide as Jupiter pass in front of this star every 26 days. We found no published weight. The speeds of the star say 0.37 Jupiters, or 119 Earths. That makes it a light giant, a little heavier than Saturn, and much cooler than the giants that hug their stars.

## Introduction
Most weighed giants have orbits of a few days and are roasted by their stars. The NASA archive has about a hundred weighed transiting giants with orbits above 20 days, and 37 of them have a star brighter than magnitude 11.3. A bright star makes the air of a planet easier to study. The HARPS telescope in Chile looked at this star from March 2024 to June 2025, and its spectra are public. We found no published result from them.

## Methods
We compared each public spectrum with the average of all spectra of the star. The shift between them gives the speed. Then we asked one question: does the star move at the times that the transits require? The period and the timing came from TESS and were not adjusted. The fit has a round orbit, extra scatter, and a slow drift.

## Results

| | TOI-6596 b |
|---|---|
| Period | 26.16221 days |
| Swing of the star | 24.6 ± 3.6 m/s |
| Mass | 0.37 (0.32 to 0.44) Jupiters, or 119 Earths |
| Radius (by the TESS team) | 10.1 Earths |
| Density (water = 1) | 0.63 |
| Temperature, no greenhouse effect | 750 K |

The scatter drops from 15 to 7 m/s once the planet is in the model. None of 300 shuffled sets of nights did as well, and leaving out any one night keeps the swing between 21 and 26 m/s. Blue light gives 25 ± 4 and red light 23 ± 6 m/s.

A mass of this size is far below the 13 Jupiters where brown dwarfs begin. The star's mass was taken as 1.08 ± 0.11 Suns, between the Gaia and TESS catalogs, and that error is included.

**Next transits (middle):** 13 Jan 2027, 23:50 UTC and 9 Feb 2027, 03:44 UTC, within 4 minutes by the TESS timing. The star has magnitude 11.0.

## Discussion
The depth of the lines of the star follows the speeds (correlation 0.50), which can be a sign of activity. Both follow the quality of the night, and with the 14 best nights alone the swing is still 21.5 ± 4.3 m/s. GPT-6.3 Astra did this check. It was not told our numbers, got 24.0 ± 3.0 m/s and rated the result strong.

All speeds come from one telescope, models that work on the same data are not independent confirmation, and no astronomer has reviewed this yet. More nights from a second telescope would settle the remaining doubts. The linked folder has three more planets weighed in the same way, and two candidates that failed our checks.
