---
id: h477771-distant-object-58au
name: "H477771"
short_description: "A candidate icy body 58 times farther from the Sun than Earth"
claim: "Candidate distant object H477771: loose orbit with a 47-67 au, e 0.23-0.61, i 7.2-7.6° (95% ranges), 57.8 au from the Sun, roughly 120-240 km across, seen on 5 nights from February to April 2019. Not independently confirmed; the nights differ in strength."
claim_type: link
status: candidate
kind: trans-neptunian-object
uat: [Trans-Neptunian objects, Orbit determination]
moving: true
discoverer: "Leon Verdin (@ayaxpeleo)"
discovered_date: "2026-12-29"
viewer: solar-orbit
coords: {ra_deg: 185.555538, dec_deg: 2.251901, epoch_mjd: 58519.53951}
identifiers: [H477769, H477771]
summary_rows:
  - {label: "Distance", value: "57.80 ± 0.16 au"}
  - {label: "Orbit", value: "a 47.0 ± 1.6 au · e 0.26 ± 0.12 · i 7.34 ± 0.11°", dim: "N-body fit, 1 sigma"}
  - {label: "Arc", value: "two months", dim: "9 reported positions + 6 ours"}
  - {label: "Brightness", value: "i 24.56, z 24.21"}
  - {label: "Size", value: "about 120-240 km", dim: "assumes albedo 0.15-0.04"}
viewer_data:
  el: {a: 47.027, e: 0.2648, i: 7.3434, node: 38.4540, peri: 301.7109, M0: 217.7094, n: 0.00305624, epoch: 2458560.5000}
  obs_jd: [2458520.0, 2458520.1, 2458546.1, 2458577.9, 2458578.0, 2458579.0, 2458579.1, 2458579.8]
reproduce:
  files:
    - {path: findings/code/h477771-distant-object-58au/positions.txt, label: "9 reported positions and those measured here"}
    - {path: findings/code/h477771-distant-object-58au/orbit.json, label: "N-body orbit fit quoted here, with residuals and 1-sigma errors"}
    - {path: findings/code/h477771-distant-object-58au/notes.md, label: "Known-object check in full and data acknowledgement"}
  data_inputs: "MPC Isolated Tracklet File; public HSC-SSP PDR3 single exposures"
credit:
  observed_by: "Subaru Telescope, Hyper Suprime-Cam (station T09); picture nights: public HSC exposures (HSC-SSP PDR3)"
  measured_by: "Reported positions: volunteers of the COIAS citizen science project (station T09, MPC programme code 4), via the MPC Isolated Tracklet File (measurers not named there). Positions of the picture nights: this work."
  found_by: "Sightings: volunteers of the COIAS citizen science project. Link and picture nights: Leon Verdin (@ayaxpeleo); analysis done with Claude (Anthropic). The report numbers H477769 and H477771 are close together, so a volunteer may already have seen that they belong together; we found no public note of it."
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
  result: "No public link or listing of this object found. A joint-orbit test against public positions since 1995 and the MPC tracklet file found no tracklet of two or more positions, and no pair of nights, that fits. 3 single positions fit, none pairing with another night. Not ruled out: an object public only as one position, or in unreadable tables or unasked sources. The similar Skydex entries dso0141 and dso0181 (F. Liao) are other objects."
reported_to: "not yet"
---

## Plain-language summary

This looks like a small icy world, roughly 120-240 km across and about 58 au from the Sun. The shape of its path is still uncertain. Volunteers of the COIAS project had reported it on two nights; we joined the reports and found it on three more nights, of which only one passes all our preset checks.

One au is the distance from the Earth to the Sun; Neptune is at 30 au.

## Introduction

Two unassigned tracklets of station T09 on 4 and 5 April 2019 move like one very distant body.

## Methods

Public HSC exposures of other nights were searched along the orbit under rules fixed beforehand and compared with control places.

## Results

| Night (UT) | Who | Signal and magnitude | Control result |
|---|---|---|---|
| 4, 5 Apr 2019 | reported by T09 (not ours) | 9 positions | - |
| 5 Feb 2019, i | this work | S/N 15.4; i 24.56 | fails one preset check: test objects recovered 88% of the time, 90% required |
| 3 Mar 2019, z | this work | test value 9.5; z 24.21 | 0 of 400 controls; passes all checks |
| 6 Apr 2019, i | this work, after its preset test had failed | 2 exposures, 5.8 and 6.3 sigma | - |

The exposures of 8 April 2019 were not usable. All 9 reported lines were unidentified at the MPC look-up.

Orbit (N-body fit with the planets and light time to 15 positions, this work, findings/code/h477771-distant-object-58au/orbit.json; linear 1 sigma): a = 47.0 ± 1.6 au, e = 0.26 ± 0.12, i = 7.34 ± 0.11°, q = 34.6 ± 4.6 au, distance r = 57.80 ± 0.16 au; chi-square 22.3 for 24 degrees of freedom. Sampled orbits give wider, one-sided 95% ranges (from the sampled orbits): a 47 to 67 au, e 0.23 to 0.61.

## Discussion

This is a candidate. Only 3 March passes all preset checks: 5 February misses the required recovery rate and 6 April was seen after its preset test had failed. An orbit fitted without 3 March misses it by 3.2 sigma, mostly because of one reported 4 April position, which is kept. All data span two months, so the size and shape of the orbit are loose. A detection in 2018 or 2020, at a place predicted beforehand, would settle both the link and the orbit.
