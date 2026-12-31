---
id: three-cepheid-companion-masses-gaia-dr4
name: "Companion Masses for the Cepheids FO Carinae, IT Carinae and SY Normae"
short_description: "Gaia DR4 positions give the orbit tilts, and with published speeds the companions weigh 4.6, 1.5 and 4.0 suns"
claim: "With the published radial-velocity orbits held within their errors, the Gaia DR4 positions give orbit tilts of 54 deg (46 to 61 at 3 sigma) for the Cepheid FO Car, 66 deg (59 to 72) for IT Car and 134 deg (126 to 146) for SY Nor. For Cepheid masses of 6.1, 6.0 and 6.8 suns the companions have 4.6, 1.5 and 4.0 suns. The full ranges are 3.7 to 6.1, 1.3 to 1.9 and 3.0 to 6.3. For FO Car, Gaia DR4 lists 5.6 suns for the companion, more than it lists for the Cepheid; the velocities favour a companion lighter than the Cepheid."
claim_type: audit
kind: measurement
uat:
  - "Cepheid variable stars"
  - "Astrometric binary stars"
  - "Spectroscopic binary stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 165.377826
  dec_deg: -62.290787
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
identifiers:
  - "FO Car"
  - "IT Car"
  - "SY Nor"
  - "Gaia DR4 5241780677399802624"
  - "Gaia DR4 5337191279937200256"
  - "Gaia DR4 5884729035255064064"
  - "Shetye et al. 2024 (arXiv:2405.19840)"
  - "Kervella et al. 2019 (arXiv:1903.03632)"
  - "Kervella et al. 2019 (arXiv:1908.00545)"
summary_rows:
  - label: "FO Car"
    value: "4.6 suns (3.7 to 6.1)"
    dim: "tilt 54 deg (46 to 61); period 1667.6 d; Cepheid 6.1 suns"
  - label: "IT Car"
    value: "1.5 suns (1.3 to 1.9)"
    dim: "tilt 66 deg (59 to 72); period 1249.3 d; Cepheid 6.0 suns"
  - label: "SY Nor"
    value: "4.0 suns (3.0 to 6.3)"
    dim: "tilt 134 deg (126 to 146); period 551.9 d; Cepheid 6.8 suns"
  - label: "FO Car in Gaia DR4"
    value: "5.6 suns (5.1 to 6.2)"
    dim: "for a Cepheid of 5.1 suns; the velocities with that mass give 4.2"
reproduce:
  command: "python3 findings/code/three-cepheid-companion-masses-gaia-dr4/check_cepheids.py"
  files:
    - path: findings/code/three-cepheid-companion-masses-gaia-dr4/check_cepheids.py
      label: "Orbit fits, tilts and companion masses (Python with numpy and scipy, under a minute)"
    - path: findings/code/three-cepheid-companion-masses-gaia-dr4/gaia_visits.csv
      label: "Gaia DR4 position for each visit to the three stars"
    - path: findings/code/three-cepheid-companion-masses-gaia-dr4/companions.csv
      label: "Tilts and companion masses with their ranges"
    - path: findings/code/three-cepheid-companion-masses-gaia-dr4/tilt_scan.csv
      label: "The numbers in the chart"
  data_inputs: "Gaia DR4 epoch astrometry, orbit and mass tables (ESA archive); radial-velocity orbits and Cepheid masses from arXiv:2405.19840, entered in the script as constants."
credit:
  observed_by: "ESA Gaia; the VELOCE project (radial velocities)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2026-12-31"
  sources:
    - "SIMBAD paper lists since 2019 for all three stars (mirror simbad.idia.ac.za), 2026-12-31"
    - "arXiv abstracts on Cepheids with Gaia DR4, and the text of arXiv:2612.03559 and 2612.03531, 2026-12-31"
    - "Text of arXiv:2405.19840, 1903.03632 and 1908.00545, 2026-12-31"
    - "Zenodo and the Skydex index by star name, 2026-12-31"
    - "Gaia DR4 orbit and mass tables, 2026-12-31"
  result: "The tilts are public: Gaia DR4 lists 50.7, 66.9 and 135.8 deg for FO Car, IT Car and SY Nor. Its mass table gives a companion mass for FO Car only (5.64 suns) and lower and upper limits for IT Car (1.36 and 7.64) and SY Nor (3.28 and 14.10). SY Nor was already known to have a companion of type B4.5V. No text found that gives a measured companion mass for any of the three from the velocities and the tilt together."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/three-cepheid-companion-masses-gaia-dr4/tilt_scan.csv", "x": "tilt_deg", "line": ["fo_car", "it_car", "sy_nor"]}
    mode: "scatter"
    x_label: "Tilt of the orbit (degrees)"
    y_label: "Rise in chi-square above the best fit"
    series:
      - label: "FO Car"
        style: line
        points:
          [[15, 95.1], [18, 88.6], [21, 81.1], [24, 72.8], [27, 63.9], [30, 54.6], [33, 45.1], [36, 35.7],
           [39, 26.6], [42, 18.3], [45, 11], [48, 5.3], [51, 1.5], [54, 0], [57, 1.3], [60, 5.9],
           [63, 14], [66, 26], [69, 42.1], [72, 62.6], [75, 87.6]]
      - label: "IT Car"
        style: line
        points:
          [[6, 97.1], [9, 96.3], [12, 95.1], [15, 93.5], [18, 91.4], [21, 88.7], [24, 85.3], [27, 81.2],
           [30, 76.3], [33, 70.8], [36, 64.5], [39, 57.7], [42, 50.4], [45, 42.6], [48, 34.7], [51, 26.7],
           [54, 19.1], [57, 12], [60, 6.1], [63, 1.9], [66, 0], [69, 1.3], [72, 6.7], [75, 17.1],
           [78, 33.2], [81, 55.6], [84, 84.6]]
      - label: "SY Nor"
        style: line
        points:
          [[114, 72.1], [117, 47.8], [120, 29.6], [123, 16.6], [126, 8], [129, 2.9], [132, 0.4], [135, 0.1],
           [138, 1.2], [141, 3.4], [144, 6.3], [147, 9.7], [150, 13.2], [153, 16.8], [156, 20.3], [159, 23.5],
           [162, 26.5], [165, 29.1], [168, 31.2], [171, 33], [174, 34.2]]
---

## Plain-language summary
Cepheids are pulsating stars used to measure distances, and their masses are hard to obtain. Many have a companion. The speed of the Cepheid along our line of sight gives the companion's mass only if the tilt of the orbit is known. Gaia has now followed three such orbits on the sky, so the tilt can be measured. The companions of FO Carinae and SY Normae are heavy, with about 4 to 5 suns. The one of IT Carinae is light, with about 1.5.

## Introduction
The VELOCE project (Shetye and co-workers 2024, arXiv:2405.19840) published radial-velocity orbits for Cepheids, with the pulsation removed. The orbits of FO Car and IT Car were new. That of SY Nor was already known. Kervella and co-workers (2019, arXiv:1903.03632) had found IT Car and SY Nor moving unevenly on the sky, which pointed to companions, without an orbit or a measured mass. Gaia DR4 now provides the position of each star at every visit.

## Methods
We averaged the Gaia positions within each visit (82, 87 and 101 visits) and fitted a position, a straight motion, a parallax and one orbit. The period, the eccentricity and the direction of closest approach were held within the errors of the VELOCE orbit. SY Nor has a circular orbit, so the last was free. We stepped the tilt with everything else free, and the ranges quoted are where chi-square rises by less than 9.

The companion mass follows from the tilt, the size of the orbit from the velocities and the mass of the Cepheid. We used the Cepheid masses given by VELOCE, which come from a relation between period and mass. The full ranges allow these to be wrong by 20 percent.

A fourth star, ASAS J084951-4627.2, met the same first cuts. We left it out because its positions fit the published period and distance poorly.

## Results
The tilts and masses are in the table above. The tilts agree with those Gaia DR4 lists to within 4 deg. With the tilt range alone, and the Cepheid masses fixed, the companions have 4.2 to 5.5 suns (FO Car), 1.5 to 1.7 (IT Car) and 3.4 to 5.7 (SY Nor).

The size of each orbit offers a separate test, because it was not used in the fit. The positions with the Gaia DR4 parallax give 2.56, 0.91 and 0.99 au for the orbit of the Cepheid. The velocities with our tilts give 2.62, 0.91 and 1.08 au. A bright companion makes the first number too small, which may explain SY Nor.

For FO Car, Gaia DR4 lists 5.11 suns for the Cepheid and 5.64 (5.12 to 6.17) for the companion, from the positions and the brightness of the two stars, without velocities. With a Cepheid of 5.11 suns the velocities give 4.2 suns at our tilt. Reaching 5.64 would need a tilt of about 42 deg, outside our 3-sigma range. A companion lighter than the Cepheid is also what is expected if the two formed together, since the heavier star evolves sooner.

We tested the method on 16 simulated orbits for each star, placed at the real visit times. The average recovered tilt was within 2.5 deg of the true one.

## Discussion
The masses depend on the Cepheid masses assumed. A Cepheid mass 20 percent higher raises the companion mass by 10 to 12 percent.

SY Nor is the least certain. If every visit error is doubled, its 3-sigma range of tilts becomes 119 deg to beyond 170 deg, with no useful upper limit on the mass. For FO Car the range becomes 36 to 67 deg and for IT Car 48 to 78. The companion of type B4.5V known for SY Nor (Evans 1994, as cited in arXiv:1908.00545) would normally have a mass in the upper half of our range. SY Nor also has a second, wider companion, and FO Car has a wide visual one. We did not model their light or the small shifts that pulsation causes in the position of a blended star.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic and Gemini, Google) under the author's direction; the author takes responsibility for all claims.*
