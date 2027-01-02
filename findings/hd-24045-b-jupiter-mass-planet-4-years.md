---
id: hd-24045-b-jupiter-mass-planet-4-years
name: "HD 24045 b"
short_description: "A weak candidate of about one Jupiter on a 4-year orbit, from 44 old velocity nights plus positions"
claim: "Exopost previously flagged the long-period candidate. The 44 CORALIE nights of HD 24045 from December 2000 to August 2023 favor about 1,470 days. Adding Gaia DR4 and Hipparcos gives 1,463 +18/−19 days and 1.10 +0.14/−0.13 Jupiter masses. The orbit shape is poorly constrained, and one night with a distorted line matters."
claim_type: candidate
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - Astrometric exoplanet detection
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 57.298018
  dec_deg: -17.97158
identifiers:
  - "HD 24045"
  - "HIP 17852"
  - "Gaia DR4 5107292160254970368"
summary_rows:
  - label: mass
    value: "1.10 MJup"
    dim: "+0.14/−0.13"
  - label: period
    value: "1,463 days"
    dim: "+18/−19"
  - label: distance from the star
    value: "2.4 AU"
  - label: velocity semi-amplitude K
    value: "18.9 m/s"
    dim: "+3.8/−3.5"
  - label: velocity nights
    value: "44"
  - label: distance from Earth
    value: "131 light-years"
reproduce:
  command: "cd hd823-hd24045-hd136257 && python3 recheck.py"
  files:
    - path: findings/code/hd-24045-b-jupiter-mass-planet-4-years/hd24045.csv
      label: The numbers in the chart
    - path: findings/code/hd-24045-b-jupiter-mass-planet-4-years/HD24045_CORALIE_nights.csv
      label: 44 CORALIE nights
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/0e74486c6fa978a0ccbb364d71adfdc67c787cca"
  data_inputs: "CORALIE reduced spectra (ESO archive, public since 6 November 2026); Gaia DR4 epoch astrometry; Hipparcos; Hipparcos-Gaia catalogue (Brandt 2021); Exopost DR4GT5 (arXiv:2611.12841)"
credit:
  observed_by: "Geneva Observatory (CORALIE, Euler telescope, La Silla); ESA Gaia and Hipparcos"
  measured_by: "Mrigank with AI models, from velocities in the public files"
  found_by: "Exopost (W. Thompson et al., arXiv:2611.12841, fits of December 2026) previously flagged this long-period candidate from a catalogue fit including astrometry and Gaia velocity variability. Velocity analysis: Mrigank, with AI assistance (Claude and GPT models). The letter is a working label. The date is the date of our analysis"
data:
  survey: "ESO archive, Gaia DR4, Hipparcos"
  release: "CORALIE data release of 6 November 2026; Gaia DR4"
  usage_rules: "Public data. ESO: cite the CORALIE data release, and for HARPS and NIRPS the programme IDs. Gaia and Hipparcos: credit ESA."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive and exoplanet.eu"
    - "arXiv and the web"
    - "GitHub, Skydex, Sciscape"
    - "Exopost"
    - "ADS and the full text of Zenodo records were not searched; VizieR did not answer"
  result: "Exopost's automatic fit to the positions predicts a companion of 1.1 Jupiters at 3.2 AU. We found no published velocity orbit and no named planet."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-24045-b-jupiter-mass-planet-4-years/hd24045.csv", "x": "phase", "y": ["coralie"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of an orbit (closest approach at 0.5)"
    y_label: "Star velocity (m/s)"
    series:
      - label: "CORALIE, 44 nights"
        style: points
        points:
          [[0.1607, -17.17, 8.65], [0.1658, -7.82, 9.25], [0.1748, 8.01, 7.64], [0.1781, 1.16, 10.93], [0.1859, -8.64, 10.8], [0.1913, -13.3, 8.37], [0.2109, -0.66, 11.08], [0.3745, -1.08, 10.59],
           [0.375, 17.74, 11.09], [0.3922, 16.02, 11.39], [0.397, 15.39, 8.67], [0.4098, -8.53, 10.63], [0.4367, 20.34, 10.55], [0.4585, 14.96, 10.68], [0.4665, 24.09, 8.46], [0.4998, 45.26, 9.56],
           [0.5061, 38.01, 11.7], [0.6183, 1.96, 10.48], [0.6274, -3.56, 10.59], [0.6375, -2.26, 9.26], [0.6546, -1.51, 9.19], [0.6566, -8.54, 9.1], [0.6578, 11.62, 9.47], [0.6865, 18.04, 9.37],
           [0.6874, 19.14, 10.99], [0.6921, -3.02, 9.21], [0.6989, 0.51, 9.24], [0.705, -22.82, 9.16], [0.7139, -18.22, 9.17], [0.7153, -8.85, 9.19], [0.7155, -1.48, 8.9], [0.716, 3.63, 9.24],
           [0.7162, -1.69, 8.39], [0.7169, -1.82, 8.46], [0.7174, -5.77, 9.23], [0.7181, 6.6, 9.73], [0.7208, -1.01, 9.13], [0.932, -7.67, 9.3], [0.954, -9.89, 12.4], [0.9545, -15.48, 9.21],
           [0.9604, -26.03, 8.48], [0.9611, -15.35, 9.3], [0.9682, -11.01, 9.33], [0.9692, -13.88, 8.57]]
      - label: "Best orbit, 1,463 days"
        style: line
        points:
          [[0, -10.78], [0.0252, -10.72], [0.042, -10.63], [0.0672, -10.43], [0.0924, -10.14], [0.1092, -9.89], [0.1345, -9.44], [0.1597, -8.87],
           [0.1849, -8.17], [0.2017, -7.61], [0.2185, -6.98], [0.2353, -6.26], [0.2521, -5.43], [0.2689, -4.48], [0.2857, -3.4], [0.3025, -2.14],
           [0.3109, -1.44], [0.3193, -0.69], [0.3277, 0.13], [0.3361, 1.01], [0.3445, 1.96], [0.3529, 3], [0.3613, 4.12], [0.3697, 5.34],
           [0.3782, 6.67], [0.3866, 8.11], [0.395, 9.68], [0.4034, 11.39], [0.4118, 13.24], [0.4202, 15.23], [0.4286, 17.36], [0.437, 19.62],
           [0.4538, 24.33], [0.4622, 26.64], [0.4706, 28.76], [0.479, 30.54], [0.4874, 31.83], [0.4958, 32.47], [0.5042, 32.4], [0.5126, 31.61],
           [0.521, 30.19], [0.5294, 28.29], [0.5378, 26.07], [0.563, 18.87], [0.5714, 16.59], [0.5798, 14.43], [0.5882, 12.43], [0.5966, 10.58],
           [0.605, 8.88], [0.6134, 7.31], [0.6218, 5.88], [0.6303, 4.56], [0.6387, 3.36], [0.6471, 2.25], [0.6555, 1.23], [0.6639, 0.3],
           [0.6723, -0.57], [0.6807, -1.36], [0.6891, -2.1], [0.6975, -2.78], [0.7143, -4], [0.7311, -5.04], [0.7479, -5.95], [0.7647, -6.74],
           [0.7815, -7.43], [0.7983, -8.02], [0.8151, -8.54], [0.8319, -8.99], [0.8571, -9.55], [0.8824, -9.99], [0.8992, -10.22], [0.9244, -10.49],
           [0.9496, -10.67], [0.9748, -10.77], [1, -10.78]]
---

## Plain-language summary
HD 24045 is a star estimated to be a little less massive than the Sun, 131 light-years away. Old velocities show it swinging once every four years, as if a planet about as heavy as Jupiter pulls on it. The satellites Gaia and Hipparcos see a matching shift on the sky. We used only 44 nights, so this is a candidate that needs more data.

## Introduction
Positions of stars now point to thousands of possible planets, but one method alone can be fooled. Two kinds of data that agree are much harder to explain away.

## Methods
In December 2026 Exopost fitted 84,802 stars automatically, using Gaia DR4 and Hipparcos positions and Gaia velocity variability. We asked whether old CORALIE velocities follow the orbits it predicts. The rule was written first and kept on our computer, so its date cannot be checked from outside. We revised its second part before opening any test star, because known systems failed it. All five calibration systems then passed, but they shaped the rule, so they do not validate it independently. We screened 26 stars, then 34 usable stars from a second list of 38. The first part of the rule compared peaks of circular orbits with 200 copies shuffled within each instrument era (the written plan said eccentric orbits). The second part used an unnormalized score and compared period, phase and size with 20,000 simulated unrelated orbits. HD 24045 alone passed. HD 823 narrowly missed the second part. No star of the second list passed. We excluded two 2024 windows with apparent common velocity shifts of roughly 100 to 200 m/s (MJD 60490.4-60492.9 and 60605.0-60605.9).

The final fit uses velocities and positions together.

## Results
The star passed the rule as we ran it. One of 200 shuffled copies matched or beat its circular peak, and 0.46% of unrelated orbits matched or beat its score in the second part. Velocities alone favour about 1,470 days.

| Data used | Period (days, 95%) | Mass (Jupiters, 95%) |
|---|---|---|
| Positions only | 1,366 to 2,518 | 0.75 to 1.81 |
| CORALIE and astrometry | 1,412 to 1,502 | 0.85 to 1.38 |

Gaia DR4 lists the star in nss_acceleration_astro (JerkColour, catalogue significance 6.4), so it moves along a curved path. We found no Gaia orbital solution.

## Discussion
The nights are few and spread over 23 years. The highest night (MJD 55613.58) has an unusually broad line. Without it the swing drops from about 26 to 18–20 m/s, and a very eccentric 54-day orbit fits the velocities slightly better than the 4-year one. In a wide circular search of the velocities a 54-day period nearly ties. The fit to the positions favours four years, but it starts at 300 days, so it does not test 54 days directly. The line width (2007 to 2014) and the line contrast (before 2007) follow the velocity (r about 0.63 and −0.82), so activity remains a concern. Checked era by era, the star misses the third part of our rule (limit 0.5), which our script pooled over the eras.

The shape of the orbit is poorly known: the joint fit gives e = 0.42, simple least squares on the velocities 0.65, and about 0.15 with line-shape terms. Two AI models asked to break this claim called it weaker than we had first written. The median date of the next maximum is April 2027, with a 95% range from early 2027 to late 2030. More precise nights between July 2027 and March 2028 could constrain the orbit. A second AI model refitted the data without seeing our numbers and recovered a similar signal from the same data, so this is not independent confirmation. No astronomer has reviewed this yet.
