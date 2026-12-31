---
id: h504843-distant-object-49au
name: "H504843"
short_description: "A candidate icy body 50 times farther from the Sun than Earth, joined from four reports"
claim: "Candidate distant object H504843: a 43.68 ± 0.16 au, e 0.138 ± 0.007, i 12.86 ± 0.03° (1 sigma), 49.7 au from the Sun, roughly 50-100 km across, seen on 6 nights from 21 January to 3 April 2017. Not independently confirmed."
claim_type: link
status: candidate
kind: trans-neptunian-object
uat: [Trans-Neptunian objects, Orbit determination]
moving: true
discoverer: "Leon Verdin (@ayaxpeleo)"
discovered_date: "2026-12-29"
viewer: solar-orbit
coords: {ra_deg: 150.876631, dec_deg: 2.928711, epoch_mjd: 57806.37101}
identifiers: [H504856, H504843, H504852, H504861]
summary_rows:
  - {label: "Distance", value: "49.675 ± 0.026 au"}
  - {label: "Orbit", value: "a 43.68 ± 0.16 au · e 0.1381 ± 0.0066 · i 12.859 ± 0.028°", dim: "N-body fit, 1 sigma"}
  - {label: "Positions", value: "14 reported + 2 ours", dim: "6 nights, 21 January - 3 April 2017"}
  - {label: "Brightness", value: "r about 25.8-26.0"}
  - {label: "Size", value: "about 50-100 km", dim: "assumes albedo 0.15-0.04"}
viewer_data:
  el: {a: 43.681, e: 0.1381, i: 12.8591, node: 292.4533, peri: 45.7828, M0: 172.6309, n: 0.00341396, epoch: 2457794.5000}
  obs_jd: [2457774.9, 2457775.0, 2457777.0, 2457777.1, 2457783.9, 2457784.0, 2457784.1, 2457806.9, 2457816.8, 2457817.0, 2457846.9]
reproduce:
  files:
    - {path: findings/code/h504843-distant-object-49au/positions.txt, label: "14 reported positions and those measured here"}
    - {path: findings/code/h504843-distant-object-49au/orbit.json, label: "N-body orbit fit quoted here, with residuals and 1-sigma errors"}
    - {path: findings/code/h504843-distant-object-49au/notes.md, label: "Known-object check in full and data acknowledgement"}
  data_inputs: "MPC Isolated Tracklet File; public HSC-SSP PDR3 single exposures"
credit:
  observed_by: "Subaru Telescope, Hyper Suprime-Cam (station T09); picture nights: public HSC exposures (HSC-SSP PDR3)"
  measured_by: "Reported positions: volunteers of the COIAS citizen science project (station T09, MPC programme code 4), via the MPC Isolated Tracklet File (measurers not named there). Positions of the picture nights: this work."
  found_by: "Sightings: volunteers of the COIAS citizen science project. Link and picture nights: Leon Verdin (@ayaxpeleo); analysis done with Claude (Anthropic). The report numbers H504843, H504852, H504856 and H504861 are close together, so a volunteer may already have seen that they belong together; we found no public note of it."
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
  result: "No public link or listing of this object found. A joint-orbit test against public positions since 1995 and the MPC tracklet file found no tracklet of two or more positions, and no pair of nights, that fits. Not ruled out: an object public only as one position, or in unreadable tables or unasked sources."
reported_to: "not yet"
---

## Plain-language summary

This looks like a small icy world, roughly 50-100 km across. It stays about 38 to 50 au from the Sun and takes about 290 years per lap. Volunteers of the COIAS project had reported it four times; we joined the reports and found it on two more nights.

One au is the distance from the Earth to the Sun; Neptune is at 30 au.

## Introduction

Four unassigned tracklets of station T09 (21, 23 and 30 January and 4 March 2017) move like one distant body.

## Methods

The 14 reported positions were fitted with one orbit, and public HSC r exposures of two other nights were added along the predicted motion, compared with 300 displaced control regions. A second, separate analysis repeated 22 February blind.

## Results

| Night (UT) | Who | Signal and magnitude | Control result |
|---|---|---|---|
| 21, 23, 30 Jan, 4 Mar 2017 | reported by T09 (not ours) | 14 positions | - |
| 22 Feb 2017, r | this work, repeated blind | S/N 9.1 (first run 8.0); r 25.95 | 0 of 300 displaced regions (highest 3.8) |
| 3 Apr 2017, r | this work, not blind | S/N 15.4, 17 exposures; r 25.80 | highest of 300 displaced regions 6.6 |

When one reported night at a time is left out of the fit, its first position is predicted to 0.16-0.51 arcsec. Tracklet H504861 tests little: without it the place is uncertain by 24 arcsec.

Orbit (N-body fit with the planets and light time to 16 positions, this work, findings/code/h504843-distant-object-49au/orbit.json; linear 1 sigma): a = 43.68 ± 0.16 au, e = 0.1381 ± 0.0066, i = 12.859 ± 0.028°, q = 37.65 ± 0.42 au, distance r = 49.675 ± 0.026 au; chi-square 27.1 for 26 degrees of freedom.

## Discussion

This is a candidate. The 3 April run was not blind, both analyses used the same pixels, and the 22 February peak lies 0.47 arcsec (about 2.9 sigma) from the prediction, with only 6 usable exposures. A wrong zero point in the first blind run was corrected after the pixels had been read, with the pass criteria unchanged. All data lie within 72 days. A measurement in another year, 2016 or 2018, at a place predicted beforehand, would settle it and fix the orbit much better.
