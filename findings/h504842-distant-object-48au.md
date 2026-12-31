---
id: h504842-distant-object-48au
name: "H504842"
short_description: "A candidate icy body on a long orbit, seen again almost a year after its first sighting"
claim: "Candidate distant object H504842: a 75.6 ± 3.7 au, e 0.54 ± 0.03, i 10.47° (1 sigma), 48.5 au from the Sun, roughly 70-130 km across, seen on 6 nights spanning 359 days (January 2017 to January 2018). Not independently confirmed."
claim_type: link
status: candidate
kind: trans-neptunian-object
uat: [Trans-Neptunian objects, Orbit determination]
moving: true
discoverer: "Leon Verdin (@ayaxpeleo)"
discovered_date: "2026-12-29"
viewer: solar-orbit
coords: {ra_deg: 149.623496, dec_deg: 1.122314, epoch_mjd: 57786.58244}
identifiers: [H504842, H504858, H504850]
summary_rows:
  - {label: "Distance", value: "48.4714 ± 0.0046 au"}
  - {label: "Orbit", value: "a 75.6 ± 3.7 au · e 0.542 ± 0.033 · i 10.4707 ± 0.0008°", dim: "N-body fit, 1 sigma"}
  - {label: "Arc", value: "359 days", dim: "9 reported positions + 4 ours"}
  - {label: "Brightness", value: "i 25.4, r 25.3"}
  - {label: "Size", value: "about 70-130 km", dim: "assumes albedo 0.15-0.04"}
viewer_data:
  el: {a: 75.569, e: 0.5417, i: 10.4707, node: 249.8007, peri: 340.6191, M0: 334.7130, n: 0.00150034, epoch: 2457823.5000}
  obs_jd: [2457777.0, 2457777.1, 2457787.1, 2457816.8, 2457817.0, 2457819.0, 2457834.8, 2458136.0]
reproduce:
  files:
    - {path: findings/code/h504842-distant-object-48au/positions.txt, label: "9 reported positions and those measured here"}
    - {path: findings/code/h504842-distant-object-48au/orbit.json, label: "N-body orbit fit quoted here, with residuals and 1-sigma errors"}
    - {path: findings/code/h504842-distant-object-48au/notes.md, label: "Known-object check in full and data acknowledgement"}
  data_inputs: "MPC Isolated Tracklet File; public HSC-SSP PDR3 single exposures"
credit:
  observed_by: "Subaru Telescope, Hyper Suprime-Cam (station T09); picture nights: public HSC exposures (HSC-SSP PDR3)"
  measured_by: "Reported positions: volunteers of the COIAS citizen science project (station T09, MPC programme code 4), via the MPC Isolated Tracklet File (measurers not named there). Positions of the picture nights: this work."
  found_by: "Sightings: volunteers of the COIAS citizen science project. Link and picture nights: Leon Verdin (@ayaxpeleo); analysis done with Claude (Anthropic). The report numbers H504842, H504850 and H504858 are close together, so a volunteer may already have seen that they belong together; we found no public note of it."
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

This looks like a small icy world, roughly 70-130 km across and about 48 au from the Sun. It seems to follow a long, stretched path, whose size is still uncertain. Volunteers of the COIAS project had reported it; we joined three of their reports and found it on three more nights.

One au is the distance from the Earth to the Sun; Neptune is at 30 au.

## Introduction

Three unassigned tracklets of station T09 (23 January, 4 and 22 March 2017) move like one distant body.

## Methods

Public HSC exposures of other nights were searched along the orbit under rules fixed beforehand, with control places; a blind second analysis fixed its 6 March positions before the measurement was written.

## Results

| Night (UT) | Who | Signal and magnitude | Control result |
|---|---|---|---|
| 23 Jan, 4, 22 Mar 2017 | reported by T09 (not ours) | 9 positions | - |
| 2 Feb 2017, i | blind second analysis | S/N 7.5; i 25.39 | passes the second analysis's checks; the first was inconclusive |
| 6 Mar 2017, r | first analysis | S/N 9.3, 2 exposures; r 25.33 | above all 400 controls (highest 3.6) |
| 17 Jan 2018, i | blind second analysis, sealed night | S/N 7.5; i 25.54 | passes only after two criteria were changed |

The blind analysis fixed its 6 March positions before the measurement was written; they agree to 0.02-0.07 arcsec. The source moves 0.84 arcsec between the two exposures of 6 March, as predicted (0.86), and is absent at that place on other dates.

Orbit (N-body fit with the planets and light time to 13 positions, this work, findings/code/h504842-distant-object-48au/orbit.json; linear 1 sigma): a = 75.6 ± 3.7 au, e = 0.542 ± 0.033, i = 10.4707 ± 0.0008°, q = 34.63 ± 0.77 au, distance r = 48.4714 ± 0.0046 au; chi-square 21.5 for 20 degrees of freedom.

## Discussion

This is a candidate. No night passed all of the first analysis's checks as written (6 March fails only one: test objects were recovered 78% of the time, 90% required). The 2018 night needed two criteria changed, has a possible fixed faint source under one exposure (without it S/N 5.6) and tests the orbit only weakly, since the predicted zone was 26 arcsec long. Without report H504850 the size of the orbit is barely held. A further detection in 2018 or 2019, predicted beforehand, would settle it.
