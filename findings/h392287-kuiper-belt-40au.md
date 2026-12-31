---
id: h392287-kuiper-belt-40au
name: "H392287"
short_description: "A faint candidate body beyond Neptune, joined from three reports and seen on one more night"
claim: "Candidate distant object H392287: a 44.1 ± 4.2 au, i 13.24 ± 0.02° (1 sigma), eccentricity not yet determined, 40.4 au from the Sun, roughly 40-75 km across; three reported tracklets (March 2014 and March 2015) and one picture night. Not independently confirmed; the evidence is weak: one night of new detection, at S/N about 6."
claim_type: link
status: candidate
kind: trans-neptunian-object
uat: [Trans-Neptunian objects, Orbit determination]
moving: true
discoverer: "Leon Verdin (@ayaxpeleo)"
discovered_date: "2026-12-30"
viewer: solar-orbit
coords: {ra_deg: 217.899332, dec_deg: -0.740388, epoch_mjd: 57099.64047}
identifiers: [H392287, H392309, H409626]
summary_rows:
  - {label: "Distance", value: "40.423 ± 0.085 au"}
  - {label: "Orbit", value: "a 44.1 ± 4.2 au · e 0.11 ± 0.34 · i 13.235 ± 0.023°", dim: "N-body fit, 1 sigma"}
  - {label: "Positions", value: "12 reported + 1 ours"}
  - {label: "Brightness", value: "r about 25.6"}
  - {label: "Size", value: "about 40-75 km", dim: "assumes albedo 0.15-0.04"}
viewer_data:
  el: {a: 44.062, e: 0.1115, i: 13.2353, node: 130.0462, peri: 131.6531, M0: 322.1057, n: 0.00336983, epoch: 2457102.5000}
  obs_jd: [2456745.0, 2456745.1, 2457100.1, 2457102.1, 2457104.1]
reproduce:
  files:
    - {path: findings/code/h392287-kuiper-belt-40au/positions.txt, label: "12 reported positions and those measured here"}
    - {path: findings/code/h392287-kuiper-belt-40au/orbit.json, label: "N-body orbit fit quoted here, with residuals and 1-sigma errors"}
    - {path: findings/code/h392287-kuiper-belt-40au/notes.md, label: "Known-object check in full and data acknowledgement"}
  data_inputs: "MPC Isolated Tracklet File; public HSC-SSP PDR3 single exposures"
credit:
  observed_by: "Subaru Telescope, Hyper Suprime-Cam (station T09); picture nights: public HSC exposures (HSC-SSP PDR3)"
  measured_by: "Reported positions: volunteers of the COIAS citizen science project (station T09, MPC programme code 4), via the MPC Isolated Tracklet File (measurers not named there). Positions of the picture nights: this work."
  found_by: "Sightings: volunteers of the COIAS citizen science project (H409626 also listed by Mira-Ao). Link and picture night: Leon Verdin (@ayaxpeleo); analysis done with Claude (Anthropic)."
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
  result: "No public link found. A joint-orbit test against public positions since 1995 and the MPC tracklet file found no tracklet of two or more positions, and no pair of nights, that fits. Not ruled out: an object public only as one position, or in unreadable tables or unasked sources. H409626, one of its three tracklets, stands as a one-night candidate in the COIAS Mira-Ao list."
reported_to: "not yet"
---

## Plain-language summary

This looks like a small body beyond Neptune, roughly 40-75 km across and now about 40 au from the Sun. Its path is still uncertain. Volunteers of the COIAS project had reported it; we joined three of their reports and found it on one more night.

One au is the distance from the Earth to the Sun; Neptune is at 30 au.

## Introduction

Three unassigned tracklets of station T09 from March 2014 and March 2015 move like one object.

## Methods

Two separately written analyses measured public HSC r exposures of 18 March 2015 along the predicted track, with control places; summed exposures of 25 March to 23 May 2015 were a further test.

## Results

| Night (UT) | Who | Signal and magnitude | Control result |
|---|---|---|---|
| 28 Mar 2014; 2015 March | reported by T09 (not ours) | 12 positions | - |
| 18 Mar 2015, r | two analyses, repeat not fully blind | S/N 6.1 and 6.9; r 25.6 | above all control places in both |
| 25 Mar - 23 May 2015 summed | first analysis | S/N 6.6 | passes |
| same, repeated | second analysis | S/N 5.8 | above 400 controls, fails one preset check |

The two analyses place 18 March 0.09-0.12 arcsec apart. The summed later nights have no usable positions and are not in the orbit fit, so its size and shape are loose; with them as a constraint the first analysis narrows the semi-major axis to 43.7-44.7 au.

Orbit (N-body fit with the planets and light time to 13 positions, this work, findings/code/h392287-kuiper-belt-40au/orbit.json; linear 1 sigma): a = 44.1 ± 4.2 au, e = 0.11 ± 0.34, i = 13.235 ± 0.023°, q = 39 ± 12 au, distance r = 40.423 ± 0.085 au; chi-square 6.4 for 20 degrees of freedom.

## Discussion

This is a candidate. On 18 March the first analysis fails one preset check, the one against a stationary source, and passes a second criterion also set beforehand. Both analyses used the same exposures, and the 2014 tracklet cannot be tested by leaving it out. H409626 stands alone on a public one-night list (COIAS, Mira-Ao). A measured position in April or May 2015, or in 2016, would settle both the link and the orbit.
