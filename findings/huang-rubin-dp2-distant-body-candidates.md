---
id: huang-rubin-dp2-distant-body-candidates
name: 276 distant Solar System candidates from Rubin Data Preview 2
batch_count: 276
short_description: 276 candidate distant worlds linked in early Rubin Observatory data; 50 now have official names
claim: A search of Rubin Observatory's Data Preview 2 source catalogue links 276 candidate distant bodies, apart from those in our DECam list. On 2026-12-29, 50 of them share detections with objects that now have MPC designations; the other 226 remain candidates, most with loose one-season orbits.
claim_type: link
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
moving: true
discoverer: Zesen Huang (@huangzesen)
discovered_date: '2026-12-03'
viewer: solar-orbit
identifiers:
- R- identifiers of huangzs/decam-tno-candidates (full list in catalog.csv)
summary_rows:
- label: objects
  value: 276, with 3,146 detections
  dim: median 6 nights over 56 days
- label: MPC match
  value: 50 designated by 2026-12-29
  dim: same detections; 226 without a match
- label: orbits
  value: 191 of 276 are loose
  dim: one season; ranges in catalog.csv
- label: seen on other nights
  value: 129 seen again, 39 unsure
  dim: 108 not tested or no test power
viewer_data:
  orbits_file: findings/code/huang-rubin-dp2-distant-body-candidates/catalog.csv
reproduce:
  command: null
  files:
  - path: findings/code/huang-rubin-dp2-distant-body-candidates/catalog.csv
    label: '276 bodies: orbit with ranges, H, nights, tests, MPC match'
  repo: null
  data_inputs: 'Rubin DP2 DiaSource identifiers for every detection: rubin_detections.csv in https://huggingface.co/datasets/huangzs/decam-tno-candidates'
credit:
  observed_by: NSF-DOE Vera C. Rubin Observatory
  measured_by: 'Rubin Observatory (DP2 catalogue positions); orbits by Zesen Huang (@huangzesen; X: x.com/zesenhuang) and the OpenRSI Astronomy team, with AI agents (mainly Claude)'
  found_by: 'Zesen Huang (@huangzesen; X: x.com/zesenhuang) and the OpenRSI Astronomy team, with AI agents (mainly Claude)'
contact: https://x.com/zesenhuang
data:
  survey: Vera C. Rubin Observatory
  release: Data Preview 2 (DP2)
  usage_rules: Only derived orbits and summary values are given here; no images.
known_check:
  date: '2026-12-29'
  sources:
  - MPC Distant.txt and MPC observations of likely matches (2026-12-29)
  - MPCORB, ITF, comets and SkyBoT (2026-11-29 to 2026-12-02)
  result: 50 bodies share at least two detections (same time, within 1.5 arcsec) with a designated object. We fetched MPC observations only for objects with a similar orbit, position and brightness, so a few matches could be missing.
reported_to: not yet
---

## Plain-language summary
The new Rubin Observatory has begun photographing the southern sky, and its early data hold many slow, distant bodies. We linked 276 candidates in those data, and 50 of them now have official designations.

## Introduction
Rubin is expected to find most of its distant bodies with its own software. A separate search of the early data tests what can be linked, and points to bodies worth following.

## Methods
We linked catalogued Rubin detections from 2025-04-25 to 2026-01-05 into orbits that include the pull of all the planets. Each link was checked against MPC files, against fixed sources, and on other nights along its predicted path, with shifted paths as the control. On 2026-12-29 we compared our detections with the MPC's own records of similar objects.

## Results
Fifty of the 276 share detections with a designated object, so they are real but not claimed as new. The other 226 had no match. Of all 276, 129 were seen again on other nights, 39 gave an unsure result, and 108 were not tested or could not be.

## Discussion
**Most orbits are loose:** 191 rest on one short season, so their size and shape can change a lot, and the catalogue gives the ranges. We have not measured the false-link rate, and 87 bodies have some positions on or near fixed sources.

We left out 70 of the 346 bodies in the [full dataset](https://huggingface.co/datasets/huangzs/decam-tno-candidates): 19 that are already in our DECam dataset, 35 without a full bound orbit, and 16 that lie partly on fixed sources and were not clearly seen again. A second season of images would settle most of the rest.
