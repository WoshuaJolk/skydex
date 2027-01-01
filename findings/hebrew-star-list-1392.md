---
id: hebrew-star-list-1392
name: "A double substitution fits 17 of 24 declinations in the Hebrew star list for 1392"
short_description: "A double substitution fits 17 of 24 declinations in the 1392 Hebrew star list within two arcminutes."
claim: "At a fixed tilt of 23°33′, a double substitution fits 17 of Goldstein’s 24 edited declinations within 2′ versus three for ordinary conversion. Ordinary conversion reaches at most four at any single tilt from 0° to 90°."
claim_type: "numerical reconstruction"
kind: historical astronomy
moving: false
discoverer: "Joshua Wicoff (@jowicoff)"
discovered_date: "2026-12-20"
viewer: figure
images:
  figure: findings/assets/hebrew-star-list-1392/comparison-v1.png
  figure_caption: "Blocks count matches within 2′ at 23°33′, irrespective of row order. Optimizing the tilt raises the ordinary count from 3 to 4."
coords: null
identifiers: ["Goldstein 1985, Star Lists in Hebrew, p. 201", "Hebrew star list for epoch 1392"]
summary_rows:
  - {label: "Ordinary at 23°33′", value: "3/24 within 2′"}
  - {label: "Best ordinary tilt", value: "4/24 within 2′"}
  - {label: "Substitution at 23°33′", value: "17/24 within 2′"}
viewer_data: {}
reproduce:
  command: "python3 findings/code/hebrew-star-list-1392/reproduce.py --check && python3 findings/code/hebrew-star-list-1392/reproduce.py"
  files:
    - {path: findings/code/hebrew-star-list-1392/reproduce.py, label: "Conversion, variants and continuous tilt test"}
    - {path: findings/code/hebrew-star-list-1392/positions.csv, label: "24 rows and earlier inputs"}
    - {path: findings/code/hebrew-star-list-1392/variant_D.csv, label: "Declination variants"}
    - {path: findings/code/hebrew-star-list-1392/results/residuals.csv, label: "All residuals and equivalent formulation"}
    - {path: findings/code/hebrew-star-list-1392/results/scores.csv, label: "Fixed-angle scores"}
    - {path: findings/code/hebrew-star-list-1392/results/intervals.csv, label: "Admissible tilts by row"}
    - {path: findings/code/hebrew-star-list-1392/results/maxima.csv, label: "Maximum simultaneous matches"}
    - {path: findings/code/hebrew-star-list-1392/results/choices.csv, label: "Sensitivity to editorial choices"}
    - {path: findings/code/hebrew-star-list-1392/results/illustrations.csv, label: "Alternative calculations"}
    - {path: findings/code/hebrew-star-list-1392/README.md, label: "Instructions, units and output fields"}
    - {path: findings/code/hebrew-star-list-1392/SOURCES.md, label: "Transcription choices and mathematical precedents"}
    - {path: findings/code/hebrew-star-list-1392/LICENSE.txt, label: "Rights and MIT notice"}
    - {path: findings/code/hebrew-star-list-1392/SHA256SUMS.txt, label: "Original file checksums"}
  data_inputs: "https://joshuawicoff.com/hebrew-stars-1392/Hebrew-Stars-1392-Methods-v1.zip"
credit:
  observed_by: "Historical star list for epoch 1392. The comparison uses an edited table."
  measured_by: "Bernard R. Goldstein edited the numbers. OpenAI ChatGPT agents transcribed and compared them."
  found_by: "Joshua Wicoff (Independent Researcher, ORCID 0009-0004-8884-2305) directed the investigation. OpenAI ChatGPT agents located sources, proposed and tested explanations, wrote and ran code, drafted text and figures and performed internal checks."
data:
  survey: "Goldstein, Star Lists in Hebrew, Centaurus 28 (1985), pp. 185–208"
  release: "Open Inquiry v1.0, 2026-12-21"
  usage_rules: "Original analysis, documentation and figure CC BY 4.0, code MIT. Historical numerical facts only. Source editions retain their own rights."
known_check:
  date: "2026-12-22"
  sources: ["Goldstein 1985", "Plofker 2000", "Misra 2022", "Van Brummelen 2021", "Skydex findings, follow-ups and pull requests"]
  result: "The substitution has precedents. No equivalent Skydex entry located for this 24-row test. Priority and historical attribution remain open."
reported_to: "Open Inquiry, 2026-12-21, https://joshuawicoff.com/hebrew-stars-1392/"
---

## Plain-language summary

A Hebrew star list for the year 1392 gives each star’s distance north or south of the celestial equator, its declination. [Joshua Wicoff’s study](https://joshuawicoff.com/hebrew-stars-1392/) found that replacing the usual angle in both places where it appears in a formula brings 17 of 24 entries within two arcminutes of the printed values, compared with three using the standard calculation at the same tilt.

## Introduction

[Bernard Goldstein’s edition, p. 201](https://sites.pitt.edu/~brg/pdfs/brg_ii_6.pdf#page=17), gives the stars’ coordinates relative to the Sun’s apparent path as well as their declinations. The test asks whether a substitution discussed by [Plofker](https://doi.org/10.1177/002182860003100103), [Misra](https://doi.org/10.18732/hssa75) and [Van Brummelen](https://doi.org/10.1007/s00407-020-00261-0) can explain the discrepancies between the two.

## Methods

For longitude λ, latitude β and tilt ε, calculate declination as asin[cos ε × sin(β + z) / cos z]. Replace the ordinary angle z = atan(tan ε × sin λ) in both places with asin(sin ε × sin λ), keeping ε at 23°33′ for both calculations. Separately, solve for each row’s acceptable tilts from 0° to 90° and count overlapping intervals to give ordinary conversion its best single tilt with the printed inputs fixed.

## Results

At the fixed tilt, 21 rows improve and the median absolute error falls from 20.26′ to 0.95′. Ordinary conversion reaches at most four matches within 2′ even with the tilt optimized. Rows 2, 10, 11, 12, 15, 19 and 21 still miss under substitution, with row 15 off by over 18 degrees.

| Row 18 at longitude 213°30′ and latitude +44°30′ | Declination |
| --- | --- |
| Ordinary at 23°33′ | +29°01.70′ |
| Substitution at 23°33′ | +29°39.01′ |
| Goldstein’s table | +29°40′ |

## Discussion

The method and tilt emerged during exploration, and Goldstein used recalculation to choose some readings. Ordinary conversion using the right ascension of the corresponding ecliptic point as longitude gives identical predictions to the substitution, leaving the procedure and authorship unresolved. A fresh transcription of a single manuscript, made without seeing the predictions, could test how much the fit depends on editorial choices.

## Corrections

- 2027-01-01 — Named the 1392 list and gave the fit and tolerance in the short description. The analysis and conclusions are unchanged.
