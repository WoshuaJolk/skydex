---
id: h367684-cold-classical-46au
name: "H367684"
short_description: "A candidate icy body on a calm, nearly round orbit beyond Neptune"
claim: "Candidate distant object H367684: a 44.18 au, e 0.047, i 1.86°, 46.1 au from the Sun, roughly 60-140 km across, with positions on 7 nights from March 2018 to March 2019. Not independently confirmed."
claim_type: link
status: candidate
kind: trans-neptunian-object
uat: [Trans-Neptunian objects, Orbit determination]
moving: true
discoverer: "Leon Verdin (@ayaxpeleo)"
discovered_date: "2026-12-28"
viewer: solar-orbit
coords: {ra_deg: 175.976305, dec_deg: 3.751340, epoch_mjd: 58232.37241}
identifiers: [H367684, H365524, H307836]
summary_rows:
  - {label: "Distance", value: "46.1443 ± 0.0018 au"}
  - {label: "Orbit", value: "a 44.181 ± 0.012 au · e 0.0465 ± 0.0021 · i 1.8556 ± 0.0003°", dim: "N-body fit, 1 sigma"}
  - {label: "Positions", value: "12 reported + 3 ours", dim: "7 nights, March 2018 - March 2019"}
  - {label: "Brightness", value: "r about 24.7-25.2"}
  - {label: "Size", value: "about 60-140 km", dim: "assumes albedo 0.15-0.04, from r 24.7-25.2"}
viewer_data:
  el: {a: 44.181, e: 0.0465, i: 1.8556, node: 97.9759, peri: 274.7680, M0: 161.9453, n: 0.00335620, epoch: 2458441.5000}
  obs_jd: [2458196.0, 2458196.1, 2458232.9, 2458517.1, 2458519.1, 2458519.2, 2458520.0, 2458544.9, 2458550.9]
reproduce:
  files:
    - {path: findings/code/h367684-cold-classical-46au/positions.txt, label: "12 reported positions and those measured here"}
    - {path: findings/code/h367684-cold-classical-46au/orbit.json, label: "N-body orbit fit quoted here, with residuals and 1-sigma errors"}
    - {path: findings/code/h367684-cold-classical-46au/notes.md, label: "Known-object check in full and data acknowledgement"}
  data_inputs: "MPC Isolated Tracklet File; public HSC-SSP PDR3 single exposures"
credit:
  observed_by: "Subaru Telescope, Hyper Suprime-Cam (station T09); picture nights: public HSC exposures (HSC-SSP PDR3)"
  measured_by: "Reported positions: volunteers of the COIAS citizen science project (station T09, MPC programme code 4), via the MPC Isolated Tracklet File (measurers not named there). Positions of the picture nights: this work."
  found_by: "Sightings: volunteers of the COIAS citizen science project. Link and picture nights: Leon Verdin (@ayaxpeleo); analysis done with Claude (Anthropic)."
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
  result: "No public link or orbit found. A joint-orbit test against public positions since 1995 and the MPC tracklet file found no tracklet of two or more positions, and no pair of nights, that fits. One single position fits, which proves nothing. Not ruled out: an object public only as one position, or in unreadable tables or unasked sources. Rows of H307836 appear in J. Bae's tracklet tables (Zenodo 25104382), with no link claimed there."
reported_to: "not yet"
---

## Plain-language summary

This looks like a small icy body, roughly 60-140 km across. It stays about 42 to 46 au from the Sun on a nearly round, flat path and takes about 290 years per lap. Volunteers of the COIAS project had reported it; we joined three of their reports and found it in combined images of further nights.

One au is the distance from the Earth to the Sun; Neptune is at 30 au.

## Introduction

Unassigned tracklets of station T09 from March 2018 and February-March 2019 move like one object of the undisturbed part of the Kuiper belt.

## Methods

Pass criteria were fixed beforehand. Public HSC exposures of other nights were then added along the orbit and compared with 1,000 sets of tracks placed where nothing should be.

## Results

| Night (UT) | Who | Signal and magnitude | Control result |
|---|---|---|---|
| 18 Mar 2018; 4, 5 Feb, 8 Mar 2019 | reported by T09 (not ours) | 12 positions | - |
| 2 Feb 2019 | this work | S/N 5.1 | in the 2019 sum |
| 2 Mar 2019 | this work | S/N 5.1 | in the 2019 sum |
| 2, 7, 28 Feb, 2 Mar 2019 summed | this work, rule fixed first | S/N 7.2; r 25.15 | largest of 1,000 control sets 4.06 |
| 24 Apr 2018 | this work | S/N 6.9 (three z exposures) | in the April sum |
| 22, 24 Apr 2018 summed | this work, rule fixed first | S/N 7.3; r 24.7 | largest control 4.50 |

The reduced chi-square of the orbit fit is high (see below) with 0.15 arcsec assumed for the reported positions.

Orbit (N-body fit with the planets and light time to 15 positions, this work, findings/code/h367684-cold-classical-46au/orbit.json; linear 1 sigma): a = 44.181 ± 0.012 au, e = 0.0465 ± 0.0021, i = 1.8556 ± 0.0003°, q = 42.126 ± 0.084 au, distance r = 46.1443 ± 0.0018 au; chi-square 43.1 for 24 degrees of freedom.

## Discussion

This is a candidate. The detections are faint and rest on summed exposures; April 2018 depends on three z exposures, with light patches and an unexplained dip nearby. H307836 is joined through April 2018 only: the 2019 nights alone predict the March 2018 place only to within 391 arcsec, so they cannot test that part of the link. Its three rows appear in the tracklet tables of J. Bae (Zenodo 25104382), without a link there. A detection in 2017 or 2020, predicted before the pixels are read, would settle it.
