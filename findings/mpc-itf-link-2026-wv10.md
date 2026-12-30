---
id: mpc-itf-link-2026-wv10
name: A five-night linkage for asteroid 2026 WV10
short_description: Four observatories tracked the same asteroid across five nights in November and December 2026.
claim: All 18 positions in this five-night candidate linkage match the MPC observation record for 2026 WV10 by time, position
  and station.
claim_type: link
kind: Asteroid tracklet linkage
uat:
- Main belt asteroids
- Astrometry
moving: true
discoverer: Nick (@NickPlaysCrypto)
discovered_date: '2026-12-19'
viewer: solar-orbit
viewer_data:
  el:
    a: 2.758257046621374
    e: 0.15776857463253
    i: 7.4498072916566
    node: 264.7137712526579
    peri: 213.8800336811106
    M0: 288.4356861974668
    n: 0.2151552606984136
    epoch: 2461200.5
    label: 2026 WV10
  obs_jd:
  - 2461373.931036
  - 2461373.936267
  - 2461373.941494
  - 2461373.946701
  - 2461376.020794
  - 2461376.026422
  - 2461376.032028
  - 2461376.03762
  - 2461378.859437
  - 2461378.872319
  - 2461378.885398
  - 2461380.28672
  - 2461380.2987
  - 2461380.31068
  - 2461381.837295
  - 2461381.8424420003
  - 2461381.8475719998
  - 2461381.852705
identifiers:
- 2026 WV10
- K26W10V
- JPL 54692426
- CF41KU2
- P12t08n
- P22tikx
- MZA3DD8
- CF5PAD2
summary_rows:
- label: Nights
  value: '5'
- label: Observatories
  value: '4'
- label: Matched positions
  value: '18'
reproduce:
  command: python3 findings/code/mpc-itf-link-2026-wv10/reproduce.py --live
  files:
  - path: findings/code/mpc-itf-link-2026-wv10/reproduce.py
    label: Check the inventory offline or add --live for MPC validation
  - path: findings/code/mpc-itf-link-2026-wv10/dossier.json
    label: Observation IDs, comparison hashes and orbit version
  data_inputs: MPC Isolated Tracklet File, OBS80, ADES XML and MPC orbit from 19 December 2026
credit:
  observed_by: University of Arizona Mt. Lemmon Survey (G96), Pan-STARRS 1 and 2 (F51, F52), Altay Astronomical Observatory
    (N94)
  measured_by: Original reporting teams at G96, F51, F52 and N94
  found_by: Nick (@NickPlaysCrypto), archival linkage only
data:
  survey: IAU Minor Planet Center
  release: MPC observations and orbit retrieved 20 December 2026 UTC
  usage_rules: Original teams credited. Public observation references, derived digests and offsets.
known_check:
  date: '2026-12-20'
  sources:
  - MPC WAMO, Observations and Orbits APIs
  - JPL Small-Body Database
  - JPL Horizons with supplied elements
  - Skydex
  result: Known main-belt asteroid. Five tracklets match the designation. No claim of discovery priority or new astrometry.
reported_to: Skydex linkage report only
---

## Plain-language summary

Four observatories saw a faint point of light moving among the stars on five nights. We linked the sightings, then found that all 18 positions appear in the Minor Planet Center's record for the main-belt asteroid [2026 WV10](https://minorplanetcenter.net/db_search/show_object?object_id=2026+WV10).

## Introduction

A tracklet follows an object over a short time, usually within one night. Connecting tracklets across nights is difficult because a short stretch of motion can fit several orbits.

## Methods

Our search of the [MPC Isolated Tracklet File](https://minorplanetcenter.net/iau/ITF/itf.txt.gz) grouped three nights by motion, tested a fourth and recovered a fifth on December 7. We compared each timestamp, sky position and station code at full MPC 80-column precision and checked the observation IDs and tracklet labels against [MPC ADES records](https://docs.minorplanetcenter.net/mpc-ops-docs/apis/get-obs/). The check rejects duplicate measurements and requires every selected measurement to occur in the designated record.

## Results

All five tracklets matched, with 18 distinct observation IDs. Using the MPC's 22-observation orbit as input to [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/), the calculated positions at the observing sites differed from the 18 recorded positions by 0.203 arcseconds RMS, with a maximum of 0.443 arcseconds. This checks the propagation of a fitted orbit using some of the same data.

| UTC date in 2026 | Station | Tracklet | Positions |
| --- | --- | --- | ---: |
| Nov 29 | Mt. Lemmon (G96) | CF41KU2 | 4 |
| Dec 1 | Pan-STARRS 1 (F51) | P12t08n | 4 |
| Dec 4 | Pan-STARRS 2 (F52) | P22tikx | 3 |
| Dec 5 | Altay (N94) | MZA3DD8 | 3 |
| Dec 7 | Mt. Lemmon (G96) | CF5PAD2 | 4 |

## Discussion

Four later positions from December 19 enter the MPC orbit but fall outside our five-night linkage. The [JPL Small-Body Database](https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html#/?sstr=2026%20WV10) still listed an earlier MPC solution using 11 observations through December 4, so a comparison must specify the orbit version. The original observing teams retain discovery and measurement credit, and the linked subset can be checked again against future revisions using the live replay.
