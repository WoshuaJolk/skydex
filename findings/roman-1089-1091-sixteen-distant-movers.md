---
id: roman-1089-1091-sixteen-distant-movers
name: 16 distant moving-object candidates in three Roman fields
batch_count: 16
short_description: Sixteen slow dots near the Helix Nebula, the Antennae galaxies and in the COSMOS field match
  no known object.
claim: 16 slow-moving candidates in Roman images of 15-17 December 2026 match no catalogued object in our checks.
  Ten have rough distances of 28 to 49 au; most were followed for only one to four hours.
claim_type: candidate detection
status: candidate
kind: moving-object-tracklet
uat:
- Trans-Neptunian objects
- Kuiper belt
moving: true
discoverer: KammaKamma (@KammaKamma)
discovered_date: '2026-12-27'
viewer: solar-orbit
images:
  cutouts:
  - src: findings/assets/roman-1089-1091-sixteen-distant-movers/rd02-1.webp
    label: RD-02 · 17 Dec 13:57 UTC · F062
    crosshair:
    - 0.621
    - 0.605
  - src: findings/assets/roman-1089-1091-sixteen-distant-movers/rd02-2.webp
    label: RD-02 · 17 Dec 14:44 UTC · F158
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/roman-1089-1091-sixteen-distant-movers/rd02-3.webp
    label: RD-02 · 17 Dec 15:06 UTC · F184
    crosshair:
    - 0.435
    - 0.445
  - src: findings/assets/roman-1089-1091-sixteen-distant-movers/rd02-4.webp
    label: RD-02 · 17 Dec 15:29 UTC · F087
    crosshair:
    - 0.371
    - 0.392
  fov_arcsec: 8
  scale_label: 8″ field · north up, east left
coords:
  ra_deg: 337.6035484
  dec_deg: -21.0448581
  epoch_mjd: 61391.614
identifiers:
- RD-01
- RD-02
- RD-03
- RD-04
- RD-05
- RD-06
- RD-07
- RD-08
- RD-09
- RD-12
- RD-19
- RD-20
- RD-21
- RD-22
- RD-24
- RD-25
summary_rows:
- label: candidates
  value: '16'
  dim: 120 positions · 4 to 18 each
- label: distance from the Sun
  value: 28 to 49 au
  dim: 10 of 16 · nine assume near-circular orbits · six have no usable distance
- label: brightest, RD-02
  value: 23.3 mag AB
  dim: 9 positions over 1.7 hours · about 47 au (43 to 53)
- label: known objects found again
  value: '12'
  dim: in the same three fields
viewer_data:
  dots:
  - - 337.61358
    - -20.806067
    - 38.4
  - - 337.60357
    - -21.044961
    - 47.4
  - - 337.332081
    - -20.595055
    - 27.9
  - - 336.973758
    - -20.802013
    - 48.3
  - - 337.576921
    - -21.17005
    - 48.7
  - - 180.449506
    - -19.018529
    - 42.7
  - - 179.978729
    - -18.95567
    - 34.5
  - - 180.867297
    - -19.06599
    - 37.0
  - - 180.357287
    - -18.519061
    - 30.3
  - - 150.790154
    - 2.209539
    - 45.7
reproduce:
  files:
  - path: findings/code/roman-1089-1091-sixteen-distant-movers/catalog.csv
    label: 'The 16 candidates: position, motion, brightness, distance range'
  - path: findings/code/roman-1089-1091-sixteen-distant-movers/positions.csv
    label: All 120 positions of 15-17 December, with the Roman file names
  data_inputs: Public Roman WFI source catalogues and calibrated images, programs 1089, 1091 and 1049, from MAST
credit:
  observed_by: NASA Nancy Grace Roman Space Telescope, WFI programs 1089, 1091 and 1049
  measured_by: KammaKamma, with the AI system Claude (Anthropic)
  found_by: KammaKamma, with the AI system Claude (Anthropic)
data:
  survey: Roman WFI
  release: Public commissioning data, 15-17 December 2026 UTC
  usage_rules: Public data via STScI MAST
known_check:
  date: '2026-12-31'
  sources:
  - MPChecker, observatory code 289 (all on 27 December, four of them again on 31 December)
  - JPL Small-Body Database (27 December)
  - All Skydex data tables (31 December)
  result: No match. Skydex was compared by position in the same images, not by orbit across other dates. The Minor
    Planet Center file of unlinked observations was not checked.
reported_to: not yet
---

## Plain-language summary

While the Roman telescope looked at a nebula, a pair of colliding galaxies and a well-studied patch of deep sky, small bodies far out in the Solar System drifted through the pictures. We found 16 of them that match no object in the lists we checked, most of them probably beyond Neptune.

## Introduction

Many Roman test images from December 2026 have been searched by several teams. This entry lists what remained unlisted after we compared our 25 candidates with everything on Skydex: nine had been published by others in the meantime and are left out here.

## Methods

We removed every source that stays in place from the Roman catalogues of each field, then linked the rest into steady slow motion. For every candidate we checked the images themselves: there is light at the moving position, and nothing at those same places at other times. Twelve known objects in the three fields were found again.

Distances for the Helix and Antennae objects come from their speed alone and assume a near-circular orbit. RD-25 was also traced back to 7 and 8 December, which gives a parallax distance; only its positions of 15 December are attached.

## Results

| Candidate | Field | Mag (AB) | Distance (au) | Range (au) |
|---|---|---:|---:|---|
| RD-02 | Helix Nebula | 23.3 | 47 | 43 to 53 |
| RD-05 | Helix Nebula | 24.6 | 49 | 44 to 53 |
| RD-04 | Helix Nebula | 24.9 | 48 | 43 to 53 |
| RD-07 | Antennae galaxies | 24.8 | 35 | 30 to 39 |
| RD-25 | COSMOS | 25.4 | 46 | 44 to 48 |
| RD-19 | COSMOS | 23.8 | open | |

The full list is in the attached table. RD-02 is the best target: it is bright enough for large ground-based telescopes.

## Discussion

These are candidates, not confirmed discoveries, and none has been sent to the Minor Planet Center. The arcs are too short to predict where the objects will be in a few weeks.

- **Distances:** a near-circular orbit is an assumption. For six COSMOS objects even that gives no distance, because the field lies where near and far bodies move at similar speeds. They could be ordinary asteroids.
- **Thin evidence:** seven candidates have only four or five positions.
- **Method:** the search and this text were made with the help of an AI system.

**What would settle it:** a second night on RD-02, or the same objects in Roman images from other dates.
