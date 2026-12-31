---
id: h504510-distant-object-41au
name: "H504510"
short_description: "A candidate small body beyond Neptune, joined from three reports and seen on two more nights"
claim: "Candidate distant object H504510: a 40.4 au (40.3-40.7), e 0.03 (0.02-0.07), i 25.8° (25.72-25.82), 41.2 au from the Sun, roughly 60-130 km across, on 5 nights from 16 March to 3 July 2016. Not independently confirmed; neither picture night passes all preset checks."
claim_type: link
status: candidate
kind: trans-neptunian-object
uat: [Trans-Neptunian objects, Orbit determination]
moving: true
discoverer: "Leon Verdin (@ayaxpeleo)"
discovered_date: "2026-12-30"
viewer: solar-orbit
coords: {ra_deg: 206.070219, dec_deg: -0.882865, epoch_mjd: 57572.26804}
identifiers: [H504510, H504517, H504844]
summary_rows:
  - {label: "Distance", value: "41.18 au", dim: "41.17-41.19"}
  - {label: "Orbit", value: "a 40.4 au · e 0.03 · i 25.8°", dim: "a 40.3-40.7, e 0.02-0.07, i 25.72-25.82"}
  - {label: Positions, value: "13 reported + 2 ours", dim: "16 March - 3 July 2016"}
  - {label: Brightness, value: "r about 24.5, i about 24.4-24.7"}
  - {label: "Size", value: "about 60-130 km", dim: "assumes albedo 0.15-0.04, from r 24.5"}
viewer_data:
  el: {a: 40.420, e: 0.0295, i: 25.7733, node: 45.4752, peri: 288.9573, M0: 231.6803, n: 0.00383536, epoch: 2457464.0913}
  obs_jd: [2457464.0, 2457464.1, 2457540.8, 2457540.9, 2457545.8, 2457545.9, 2457572.8]
reproduce:
  files:
    - {path: findings/code/h504510-distant-object-41au/positions.txt, label: "13 reported positions and those measured here"}
    - {path: findings/code/h504510-distant-object-41au/orbit.json, label: "N-body orbit fit quoted here, with residuals and 1-sigma errors"}
    - {path: findings/code/h504510-distant-object-41au/notes.md, label: "Known-object check in full and data acknowledgement"}
  data_inputs: "MPC Isolated Tracklet File; public HSC-SSP PDR3 single exposures"
credit:
  observed_by: "Subaru Telescope, Hyper Suprime-Cam (station T09); picture nights: public HSC exposures (HSC-SSP PDR3)"
  measured_by: "Reported positions: volunteers of the COIAS citizen science project (station T09, MPC programme code 4), via the MPC Isolated Tracklet File (measurers not named there). Positions of the picture nights: this work."
  found_by: "Sightings: volunteers of the COIAS citizen science project. Link and picture nights: Leon Verdin (@ayaxpeleo); analysis done with Claude (Anthropic). The report numbers H504510 and H504517 are close together, so a volunteer may already have seen that they belong together; we found no public note of it."
data:
  survey: "MPC ITF; Subaru HSC-SSP"
  release: "HSC-SSP Public Data Release 3; MPC ITF"
  usage_rules: "No images are republished. HSC data: NAOJ / HSC Collaboration (acknowledgement attached). Positions: the original observers and the Minor Planet Center."
known_check:
  date: "2026-12-31"
  sources:
    - "Skydex files added up to 31 December 2026, labels and positions"
    - "COIAS volunteer lists by Mira-Ao (https://github.com/Mira-Ao/COIAS_TNO) and dkbk (https://github.com/dkbk/misc_coias), read again 30 December 2026"
    - "Public candidate lists and repositories, 30 December 2026"
    - "MPC orbit file of 29 December, published positions and line look-up"
    - "MPC Isolated Tracklet File, 30 December"
  result: "No public link or listing of this object found. A joint-orbit test against public positions since 1995 and the MPC tracklet file found no tracklet of two or more positions, and no pair of nights, that fits. With our picture nights added, no single position fits either. Not ruled out: an object public only as one position, or in unreadable tables or unasked sources."
reported_to: "not yet"
---

## Plain-language summary

This looks like a small body beyond Neptune, roughly 60-130 km across. It stays about 39 to 42 au from the Sun on a tilted path and takes about 260 years per lap. Volunteers of the COIAS project had reported it; we joined three of their reports and found it on two more nights, neither of which passes all our preset checks.

One au is the distance from the Earth to the Sun; Neptune is at 30 au.

## Introduction

Three unassigned tracklets of station T09 (16 March, 1 and 6 June 2016) move like one distant body.

## Methods

Two separately written analyses measured public HSC exposures of 8 June and 3 July 2016 along the predicted motion, with 1,000 control places per test. They used the same exposures, so this is independent code, not independent data.

## Results

| Night (UT) | Who | Signal and magnitude | Control result |
|---|---|---|---|
| 16 Mar, 1, 6 Jun 2016 | reported by T09 (not ours) | 13 positions | - |
| 3 Jul 2016, r | two analyses | S/N 15.1; r 24.47 (second: 9.2; r 24.54) | 0 of 1,000 controls in each |
| 8 Jun 2016, i | second analysis, not fully blind | test value 7.3; i 24.66 | 0 of 1,000 controls (highest 3.4) |
| 8 Jun 2016, i | first analysis, afterwards, not blind | S/N 11.9; i 24.39 | - |

The two analyses place 3 July 0.012 arcsec apart. The second analysis also forced a measurement on 15 March (y, test value 4.7, supporting) and 7 March (g, not seen at the assumed brightness). The two 8 June magnitudes differ by 0.27 on the same two exposures, more than their errors suggest: i about 24.4-24.7.

Orbit (joint N-body fit of the 13 reported positions and the 3 July position, with planets, Moon, the Sun's relativity and light time, findings/code/h504510-distant-object-41au/orbit.json): a = 40.42 au (40.31-40.69), e = 0.029 (0.020-0.072), i = 25.773° (25.723-25.824), q = 39.2 au (37.8-39.6), distance 41.18 au (41.17-41.19); chi-square 11.5 for 22 degrees of freedom. The ranges show orbits that still fit the positions (chi-square rise up to 11.8); they are not probabilities. The perihelion direction and mean anomaly are poorly fixed. Adding the 8 June position gives a = 40.39 au, e = 0.026, chi-square 13.3 for 24.

## Discussion

This is a candidate. Neither added night passed all preset checks in both analyses, 8 June was not fully blind, and a faint source lies 0.7-1.0 arcsec from the 8 June track. The analyses are independent code on the same exposures, not independent data. No test night in another year is possible with the pictures we know, so only a new observation or an independent measurement can settle it.
