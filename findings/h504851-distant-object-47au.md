---
id: h504851-distant-object-47au
name: "H504851"
short_description: "A candidate icy body 47 times farther from the Sun than Earth, on a tilted, stretched orbit"
claim: "Candidate distant object H504851: a 119.9 ± 9.9 au, e 0.62 ± 0.04, i 29.76 ± 0.05° (1 sigma), 47.0 au from the Sun, roughly 80-150 km across, seen on 6 nights from 16 March to 3 July 2016. Not independently confirmed."
claim_type: link
status: candidate
kind: trans-neptunian-object
uat: [Trans-Neptunian objects, Orbit determination]
moving: true
discoverer: "Leon Verdin (@ayaxpeleo)"
discovered_date: "2026-12-29"
viewer: solar-orbit
coords: {ra_deg: 207.113441, dec_deg: 0.914146, epoch_mjd: 57547.29346}
identifiers: [H504851, H504860, H504865]
summary_rows:
  - {label: "Distance", value: "46.996 ± 0.020 au"}
  - {label: "Orbit", value: "a 119.9 ± 9.9 au · e 0.623 ± 0.038 · i 29.756 ± 0.051°", dim: "N-body fit, 1 sigma"}
  - {label: Positions, value: "14 reported + 3 ours", dim: "6 nights, 16 March – 3 July 2016"}
  - {label: Brightness, value: "r about 25"}
  - {label: Size, value: "about 80–150 km", dim: "assumes albedo 0.15–0.04"}
viewer_data:
  el: {a: 119.907, e: 0.6228, i: 29.7555, node: 185.6662, peri: 48.4342, M0: 355.2235, n: 0.00075065, epoch: 2457522.5000}
  obs_jd: [2457464.1, 2457540.9, 2457544.9, 2457545.8, 2457545.9, 2457547.8, 2457572.8]
reproduce:
  files:
    - {path: findings/code/h504851-distant-object-47au/positions.txt, label: "14 reported positions and those measured here"}
    - {path: findings/code/h504851-distant-object-47au/orbit.json, label: "N-body orbit fit quoted here, with residuals and 1-sigma errors"}
    - {path: findings/code/h504851-distant-object-47au/notes.md, label: "Known-object check in full and data acknowledgement"}
  data_inputs: "MPC Isolated Tracklet File; HSC-SSP PDR3 single-exposure images of 5 and 8 June and 3 July 2016"
credit:
  observed_by: "Subaru Telescope, Hyper Suprime-Cam (station T09); pictures from the Hyper Suprime-Cam Subaru Strategic Program"
  measured_by: "Reported positions: volunteers of the COIAS citizen science project (station T09, MPC programme code 4), via the MPC Isolated Tracklet File (measurers not named there). Three positions of 5 June, 8 June and 3 July: this work."
  found_by: "Sightings: volunteers of the COIAS citizen science project. Link and picture nights: Leon Verdin (@ayaxpeleo); analysis done with Claude (Anthropic). The report numbers H504851, H504860 and H504865 are close together, so a volunteer may already have seen that they belong together; we found no public note of it."
data:
  survey: "MPC ITF; Subaru HSC-SSP"
  release: "HSC-SSP Public Data Release 3"
  usage_rules: "No images are republished. HSC data: NAOJ / HSC Collaboration (acknowledgement attached). Positions: the original observers and the Minor Planet Center."
known_check:
  date: "2026-12-31"
  sources:
    - "Skydex files added up to 31 December 2026, labels and positions"
    - "COIAS volunteer lists by Mira-Ao (https://github.com/Mira-Ao/COIAS_TNO) and dkbk (https://github.com/dkbk/misc_coias), read again 30 December 2026"
    - "Public candidate lists and repositories, 30 December 2026"
    - "MPC orbit file of 29 December, published positions and line look-up"
    - "MPC Isolated Tracklet File, 30 December"
  result: "No public link or listing of this object found. A joint-orbit test against public positions since 1995 and the MPC tracklet file found no tracklet of two or more positions, and no pair of nights, that fits. 2 single positions fit, none pairing with another night. Not ruled out: an object public only as one position, or in unreadable tables or unasked sources."
reported_to: "not yet"
---

## Plain-language summary

This looks like a small icy world, roughly 80-150 km across and 47 au from the Sun. It seems to follow a tilted, stretched path, which is still uncertain. Volunteers of the COIAS project had reported it on three nights as unconnected sightings; we joined them and found it on three further nights.

One au is the distance from the Earth to the Sun; Neptune is at 30 au.

## Introduction

Objects beyond Neptune that never come close to it are rare and help test how the outer Solar System was shaped.

## Methods

The 14 reported positions of 16 March, 1 June and 6 June 2016 were fitted with one orbit, and public HSC exposures of other nights were added along the motion that orbit predicts, with rules written down before the pixels were read and compared with displaced control regions. A second, separate analysis repeated 8 June blind, and the 3 July images were not examined until the place had been predicted.

## Results

| Night (UT) | Who | Signal and magnitude | Control result |
|---|---|---|---|
| 16 Mar, 1, 6 Jun 2016 | reported by T09 (not ours) | 14 positions | - |
| 5 Jun 2016, r | first analysis | S/N 13.4; r 24.9 | highest of 400 controls 3.3 |
| 8 Jun 2016, i | first analysis, blind repeat | S/N 23.2 (blind repeat 14.4); i 24.6 (24.8) | blind run: highest control 4.7 |
| 3 Jul 2016, r | blind analysis, sealed night | S/N 10.7; r 25.1 | highest of 300 controls 6.3 |

The 3 July place was predicted from the reported positions and 8 June only, and the source was found 0.24 arcsec from it.

Orbit (N-body fit with the planets and light time to 17 positions, this work, findings/code/h504851-distant-object-47au/orbit.json; linear 1 sigma): a = 119.9 ± 9.9 au, e = 0.623 ± 0.038, i = 29.756 ± 0.051°, q = 45.23 ± 0.97 au, distance r = 46.996 ± 0.020 au; chi-square 15.4 for 28 degrees of freedom.

## Discussion

This is a candidate. All nights lie within 110 days, so the size and shape of the orbit and a "detached" class (never coming near Neptune) can still change. On 3 July the object was nearly stationary, so motion could not be tested that night (a faint fixed source is excluded by 5 and 8 June), planted test objects were recovered only about half the time, and why the two analyses' S/N differ on 8 June is not known. A detection in 2015 or 2017, predicted beforehand, would settle the orbit.
