---
id: eleven-listed-cepheids-ellipsoidal-binaries
name: "Eleven Stars Listed as Cepheids Are Close Binaries"
short_description: "Velocities and TESS light show that these stars change brightness because of an orbit at twice the listed period"
claim: "Eleven stars that variable-star catalogues list as Cepheids are close binaries. In Gaia DR4 their velocities run through one cycle while the listed period runs twice, and TESS light has two minima per orbit at the two phases where the velocity crosses its mean. A pulsating star would go through one velocity cycle per light cycle. Gaia DR4 already holds the orbits, and other lists had already rejected seven of the eleven as Cepheids or called them rotating stars; the new part is that they are binaries."
claim_type: audit
kind: literature-correction
batch_count: 11
uat:
  - "Cepheid variable stars"
  - "Ellipsoidal variable stars"
  - "Spectroscopic binary stars"
moving: false
coords:
  ra_deg: 114.670121
  dec_deg: 9.296549
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "ASAS J073841+0917.9"
  - "Gaia DR4 3149297315394138496"
  - "ASAS J101650-2029.6"
  - "Gaia DR4 5668176921600494848"
  - "ASAS J192639+1556.4"
  - "Gaia DR4 4321609119882689536"
  - "ASAS J141310-6110.8"
  - "Gaia DR4 5866584168496902784"
  - "ASAS J231531-8551.0"
  - "Gaia DR4 6343442812433603200"
  - "ASAS J212933-4158.3"
  - "Gaia DR4 6578851138158955136"
  - "ASAS J211803-5926.0"
  - "Gaia DR4 6453204927930752256"
  - "WISE J120614.0-695848"
  - "Gaia DR4 5855905131769047168"
  - "ASASSN-V J142057.19-685924.7"
  - "Gaia DR4 5846682286476832384"
  - "WISE J103331.9-500629"
  - "Gaia DR4 5363913874916690176"
  - "ASASSN-V J120758.89-694040.8"
  - "Gaia DR4 5856123071271901184"
summary_rows:
  - label: "Stars that pass both tests and were not already called binary"
    value: "11"
    dim: "from 29 candidates"
  - label: "Orbit period over listed period"
    value: "1.998 to 2.001"
    dim: "Gaia DR4 spectroscopic orbits"
  - label: "Velocity swing"
    value: "50 to 139 km/s"
    dim: "5 to 65 times what Cepheids with the same light range show"
  - label: "Control: known close binaries passing"
    value: "29 of 32"
    dim: "DR4 Cepheids passing: 0 of 15"
reproduce:
  command: "python3 findings/code/eleven-listed-cepheids-ellipsoidal-binaries/check.py"
  files:
    - path: findings/code/eleven-listed-cepheids-ellipsoidal-binaries/chart.csv
      label: The numbers in the chart
    - path: findings/code/eleven-listed-cepheids-ellipsoidal-binaries/check.py
      label: "Recomputes the numbers for the eleven stars and counts the control results (Python with numpy, under a minute)"
    - path: findings/code/eleven-listed-cepheids-ellipsoidal-binaries/stars.csv
      label: The eleven stars and the Cepheid controls
    - path: findings/code/eleven-listed-cepheids-ellipsoidal-binaries/rv.csv
      label: Gaia DR4 single velocities
    - path: findings/code/eleven-listed-cepheids-ellipsoidal-binaries/tess.csv
      label: TESS light, averaged in 3-hour bins
    - path: findings/code/eleven-listed-cepheids-ellipsoidal-binaries/g.csv
      label: Gaia DR4 G magnitudes
    - path: findings/code/eleven-listed-cepheids-ellipsoidal-binaries/light_test_77.csv
      label: Results of the tests for candidates and controls
  data_inputs: "Gaia DR4 epoch radial velocities and photometry; TESS QLP light curves (MAST)."
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia; TESS"
  release: "Gaia DR4; TESS Quick-Look Pipeline light curves"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC. Public TESS data, NASA/MAST."
known_check:
  date: "2027-01-01"
  sources:
    - "Live VSX, SIMBAD types, ASAS-SN, ZTF, ATLAS and ASAS catalogues, Gaia DR3 and DR4 eclipsing and classifier tables"
    - "SIMBAD paper lists; Anderson et al. (2024, VELOCE I); Schmidt et al. (2011); Green et al. (2023) TESS ellipsoidal tables"
    - "Skydex index and the local copy of its findings, arXiv, Zenodo"
    - "Gaia DR4 orbit, mass and Cepheid tables"
  result: "We found no work that calls these eleven stars binaries apart from the Gaia DR4 orbit tables. VELOCE I already lists three of them as not classical Cepheids, and ASAS-SN gives four others a rotating type. NASA ADS could not be searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/eleven-listed-cepheids-ellipsoidal-binaries/chart.csv", "x": "g_range", "y": ["swing_listed", "swing_cepheid"]}
    mode: "scatter"
    x_label: "Range of the Gaia G magnitude"
    y_label: "Velocity swing (km/s)"
    series:
      - label: "These eleven stars"
        style: points
        points:
          [[0.126, 96.3], [0.032, 139.5], [0.096, 51.1], [0.157, 95.1], [0.095, 80.4], [0.05, 50], [0.079, 59.5], [0.157, 74.4],
           [0.24, 97.6], [0.08, 125.1], [0.212, 74]]
      - label: "Gaia DR4 Cepheids (controls)"
        style: points
        points:
          [[0.561, 43.1], [0.676, 29.5], [0.647, 54.9], [0.487, 37.3], [0.598, 41], [0.465, 30.3], [0.289, 19.7], [0.458, 127.2],
           [0.637, 41.1], [0.696, 35.9], [0.274, 18.3], [0.695, 47.9], [0.621, 36.6], [0.743, 47.3], [0.662, 41.6]]
---

## Plain-language summary

A Cepheid pulsates, and its brightness follows. These eleven listed Cepheids are close pairs of stars. A star stretched by its partner brightens twice per orbit.

## Introduction

| Star | Type | Elsewhere | Listed (d) | Swing (Cepheid) |
|---|---|---|---|---|
| ASAS J073841+0917.9 | CW-FU | ROT | 17.739 | 96 (8) |
| ASAS J101650-2029.6 | DCEP-FO | V, VAR | 1.45162 | 139 (2)\* |
| ASAS J192639+1556.4 | DCEP-FU | V | 9.77107 | 51 (6) |
| ASAS J141310-6110.8 | DCEP-FU | V, SR | 17.685 | 95 (10) |
| ASAS J231531-8551.0 | CW-FU | ROT | 7.381 | 80 (6) |
| ASAS J212933-4158.3 | CW-FO | VAR | 4.4077 | 50 (3)\* |
| ASAS J211803-5926.0 | CW-FU | ROT: | 6.3469 | 59 (5) |
| WISE J120614.0-695848 | CEP | ROT | 10.7961 | 74 (10) |
| ASASSN-V J142057.19-685924.7 | CWA | CWA | 10.207 | 98 (16) |
| WISE J103331.9-500629 | CEP | - | 6.02263 | 125 (5)\* |
| ASASSN-V J120758.89-694040.8 | CWA | CWA | 11.236 | 74 (14) |

Elsewhere: ASAS-SN type (ROT rotating, SR semiregular); V = not a classical Cepheid in VELOCE I (Anderson et al. 2024). Swing: velocity in km/s, and that of a Cepheid with the same light range.

## Methods

We fitted Gaia DR4 velocities at the listed period and at twice it, and TESS light at the longer one. A star passes if the longer period fits over 4 times better (reduced chi-square below 5) and the light has two minima within 0.07 of an orbit of the two velocity crossings.

Of 32 known or listed close binaries 29 pass; of 15 DR4 Cepheids given an orbit of twice their period none does. The light test alone passes 3 Cepheids. A test on Gaia colours failed its control.

## Results

A blind search from 1 to 100 days finds the same orbits.

TESS may blend neighbours; Gaia separates them, and shows the same two minima for all eleven.

With radii of 4 to 29 Suns, each star fits its orbit for some mass between 0.6 and 3 Suns, and the expected stretching covers the observed light change.

## Discussion

A pulsating star could sit in an orbit of twice its period. The velocities limit any pulsation to 1.5 to 10 km/s, less than a Cepheid would show in eight stars and just above it in three (\*).

Gaia DR4 already has the orbits. Schmidt et al. (2011) measured ASAS J073841+0917.9 as cooler than the Cepheid strip. Both WISE stars and the last one are also in the files of `vsx-cepheids-too-faint`.

Limits: the control Cepheids are classical, while several of these stars are listed as type II. Eclipses may add to the minima.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 11, the number of objects that carry the finding. Nothing else changed.
