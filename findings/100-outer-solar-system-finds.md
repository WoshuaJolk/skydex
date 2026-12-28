---
id: 100-outer-solar-system-finds
name: 100 Outer Solar System Finds
batch_count: 100
short_description: "20 possible new worlds and earlier sightings of objects discovered in 2026"
subtitle: "A catalog of candidate discoveries, orbital links, precoveries and recoveries"
claim: "We identified 20 potentially new objects among the first 63 entries in our 100-entry catalog. We also linked four observing seasons for E1-HE30 and extended the observational records of 2026 HD28 and 2026 HO17 back to 2014."
claim_type: "Team catalog of candidate discoveries, links, recoveries and precoveries"
kind: outer-solar-system-catalog
uat:
  - Small Solar System bodies
  - Trans-Neptunian objects
moving: true
discoverer: "Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3), Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: null
  figure: findings/assets/100-outer-solar-system-finds/distances.webp
  figure_caption: "Estimated distances from the Sun for 97 entries. Three lack estimates. Short arcs can admit several distances."
coords: null
identifiers: []
summary_rows:
  - label: Candidate discoveries
    value: "20"
    dim: "No public counterpart in our initial review of 63 entries"
  - label: Most distant recovery
    value: "90.28 AU"
    dim: "2021 DR15 at the time of observation"
  - label: E1-HE30
    value: "4 seasons"
    dim: "Our fit places perihelion near 29.4 AU"
credit:
  observed_by: "Vera C. Rubin Observatory, the Blanco telescope and DECam at CTIO, Subaru and Hyper Suprime-Cam, and the original observing teams credited in the linked reports. Rubin Observatory is funded by the U.S. National Science Foundation and the U.S. Department of Energy."
  measured_by: "Original survey and archive contributors, Samir Mohammad, Mithil Salunkhe and Wentao Li. Published comparison measurements from Huang et al."
  found_by: "Samir Mohammad, Mithil Salunkhe and Wentao Li. Earlier reports and prior observations are credited in the catalog. OpenAI Codex assisted with analysis and preparation."
data:
  survey: "Rubin, DECam, Subaru HSC and the public archives cited in the team reports"
  release: "Team catalog of 27 December 2026, Rubin DP2 and public alerts, published MPC observations, archival images and Huang et al. December 2026 release"
  usage_rules: "We share only derived results, public references and summary counts under the Rubin data policy (https://rubinobservatory.org/for-scientists/data-policy). No proprietary observations, source tables, fluxes or images are included."
known_check:
  date: "2026-12-27"
  sources:
    - "Ten earlier team reports on Skydex covering twelve entries"
    - "56 team-reported tracks and 346 Rubin tracks published by Huang et al."
    - "Public designations, Skydex observation files and the records cited in the catalog"
  result: "We link 12 entries to earlier team publications. Of the other 88 entries, six share observations with Huang et al. We flag those observations and identify the additional work for each object. Our 56 previously reported tracks help prevent double counting. An unmatched entry alone does not establish discovery priority."
reported_to: "Reporting status varies by object. See the catalog and original team reports. This compilation has no separate MPC submission."
reproduce:
  command: null
  files:
    - path: findings/code/100-outer-solar-system-finds/catalog.csv
      label: "All 100 finds with evidence, distance ranges, prior observations and earlier reports"
  repo: null
  data_inputs: "Count each recorded distance range once per row to reproduce the figure. The linked reports provide public evidence. Checking the underlying Rubin DP2 observations requires authorized access."
---

## Plain-language summary

Our catalog brings together 100 outer Solar System finds, including 20 possible new worlds identified in our initial review of 63 entries. We also found images of 2026 HD28 and 2026 HO17 from 2014, extending the record of each object to roughly 12 years.

## Introduction

We identified 76 candidate tracks and investigated 24 cases involving earlier sightings, recoveries or possible matches between named objects. Our [full sample](code/100-outer-solar-system-finds/catalog.csv) ranges from possible Jupiter Trojans to [2021 DR15](https://skydex.org/2021-dr15), which we recovered at about 90 astronomical units (AU) from the Sun.

## Methods

We used Rubin Data Preview 2 for 75 entries and drew on public Rubin alerts, published astrometry and archival images from DECam and Subaru. We fitted orbits across nights, checked predictions against older images and compared observation times, positions and detection identifiers with published records. For E1-HE30, we repeated the search at 3,184 displaced positions to measure how often unrelated observations could fit the orbit.

## Results

For E1-HE30, we linked our 2025 track to three 2014 observations filed as S034857 and used both seasons to predict its position in 2015. Images from 2015 and 2021 support a four-season orbit with a barycentric semimajor axis of 606.1 ± 0.9 AU and a perihelion of 29.4 AU. Eleven displaced searches produced acceptable matches, but none fit as well as S034857.

| Contribution | Entries | Example |
|---|---:|---|
| Candidate or unresolved tracks | 76 | SN00106 spans 388 days |
| Proposed archival links | 5 | E1-HE30 links four seasons |
| Precoveries and possible earlier sightings | 12 | 2026 HD28 and 2026 HO17 reach back to 2014 |
| Recoveries of known objects | 4 | 2021 QB98 |
| Proposed matches between designations | 3 | 2014 HV209 and 2019 GP207 |

## Discussion

[Huang et al.](https://huggingface.co/datasets/huangzs/decam-tno-candidates) published five of the six Rubin detections of E1-HE30, so our contribution is the link across seasons. Our team reported nine of the 20 candidates to the Minor Planet Center, and discovery credit remains open. For single-season candidates, the strongest test is an image taken when competing orbits predict different positions.
