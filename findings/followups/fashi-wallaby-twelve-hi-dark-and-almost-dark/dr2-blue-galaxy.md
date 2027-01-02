---
parent: fashi-wallaby-twelve-hi-dark-and-almost-dark
id: dr2-blue-galaxy
kind: follow-up
author: "@citizenlee"
date: 2027-01-02
title: The revised FAST position is 18 arcseconds from the blue galaxy near J164748
summary: "The hydrogen position moved 36.6″. The blue galaxy is now 18.3″ away, and the line width at half maximum fell from 68.7 to 23.4 km/s. Another hydrogen source lies just inside the 500 kpc isolation cut in projection."
evidence:
  - label: Optical offset
    value: "50.1″ in DR1, 18.3″ in DR2"
  - label: Integrated flux in DR2
    value: "63% of DR1 by fit, 61% by direct sum"
  - label: Local random apertures
    value: "6,209 of 100,000 contain a comparably bright extended source within 18.3″"
  - label: Nearest gas neighbor
    value: "14.33′ away in DR2, velocity difference 41 km/s"
reproduce:
  command: python3 findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/check.py
  data_inputs: "FAST FASHI DR1 Tables 2 and 5, DR2 Table 2, Legacy Surveys DR9 Tractor and photo-z through NSF NOIRLab Data Lab. See README.md for the full rerun."
  files:
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/check.py
      label: Offline arithmetic and cross-checks
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/measure.py
      label: Rebuild from the radio and optical catalogues
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/radio.csv
      label: All four positions and line measurements
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/matches.csv
      label: Four sets of 100 matched comparison sources
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/neighbors.csv
      label: Closest velocity-selected neighbor in each release
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/sdss_control.csv
      label: Offsets for 1,436 spectroscopic associations
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/optical.csv
      label: Nearby extended optical sources and photometric redshifts
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/sky.csv
      label: Chart coordinates relative to DR1
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/incidence.csv
      label: Random aperture counts at three brightness limits
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/field.txt
      label: Background catalogue query
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/dr9.txt
      label: Candidate fields query
    - path: findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/README.md
      label: Inputs, controls, limitations and credits
viewer_data:
  plot:
    made_from: {"file": "findings/followups/fashi-wallaby-twelve-hi-dark-and-almost-dark/code/dr2-blue-galaxy/sky.csv", "x": "east", "y": ["north"], "by": "group"}
    mode: "scatter"
    x_label: "East of DR1 position (arcsec)"
    y_label: "North of DR1 position (arcsec)"
    series:
      - label: "DR1"
        style: points
        points:
          [[0, 0]]
      - label: "DR2"
        style: points
        points:
          [[11.06, 34.92]]
      - label: "Blue galaxy"
        style: points
        points:
          [[0.93, 50.11]]
      - label: "Other extended sources"
        style: points
        points:
          [[15.14, 54.7], [5.62, -12.85], [43.76, 80.7], [65.65, 2.26], [-14.03, -27.72], [-26.13, -38.21], [-73.64, 37.46], [-77.66, 23.74],
           [-80.09, 40.12], [-43.68, -44.77], [3.03, -71.53], [32.62, -80.55], [-4.98, -84.09]]
---

## Which source should get a spectrum first?

For the four Class A candidates from SinatrasC and Paradigma Discovery Well, I matched [FASHI DR2](https://arxiv.org/abs/2606.31539) within 3′ and 150 km/s. [Ruturaj Bhosale](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit) already noted the absence of J081001 and J070804. The two matches also pass 1.5′ and 50 km/s. DR2 incorporates earlier data.

| DR1 candidate | DR2 entry | Recovery among 100 similar DR1 sources |
|---|---|---|
| J164748 | 20260163046 | 98 |
| J081001 | No match | 98 |
| J070804 | No match | 99 |
| J064142 | 20260049981 | 100 |

**J164748 has changed considerably.** The fitted flux fell 37% and the half-maximum width fell from 68.7 to 23.4 ± 8.5 km/s. None of its 94 unambiguous comparison matches narrowed by as large a fraction. The width at 20% of peak is still 166 km/s, so a narrow core alone gives an uncertain picture of the gas.

The revised position is **18.3″ from the blue galaxy already flagged by the parent**, Legacy Surveys DR9 9907738792299197 at 251.950551°, +55.240419°. Among 1,436 velocity-consistent optical associations of similar radio signal-to-noise, 974 have at least this offset. A galaxy this bright or brighter occurs within that radius at 6.2% of local random positions. This field check uses the observed separation and brightness.

Its photometric redshift of 0.112 ± 0.046 favors a background object. A spectrum near the hydrogen redshift of 0.0298 would change the interpretation. If associated, its light implies roughly **3 solar units of hydrogen mass per unit g luminosity** at the DR2 distance.

## Isolation also depends on the distance convention

FASHI J164751.22+545950.7 is 13.75′ away in DR1 with a 71 km/s velocity difference, inside the stated isolation window at 469 kpc using the listed distance. Using angular diameter distances gives 443 kpc in DR1 and 482 kpc in DR2. Distance uncertainty can move the pair across the boundary. This is a projected neighbor, with no evidence here for a physical interaction.

The most useful next checks are optical spectroscopy and resolved hydrogen imaging. OpenAI Codex assisted with the analysis and checks.
