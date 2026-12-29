---
id: sfjc-roman-cosmos-tnos
name: "SFJC-C1"
batch_count: 9
short_description: "Nine faint distant worlds, 34 to 57 au from the Sun, found by linking Roman's COSMOS dates"
claim: "Nine trans-Neptunian object candidates of AB 24.8-25.6 at 34-57 au in public Roman images of the COSMOS field, each linked over two to five dates. SFJC-C1, seen on five dates over 52 days, is 57.5 au from the Sun on a stretched orbit: semi-major axis 67-93 au, perihelion 32-36 au."
claim_type: candidate-detection
status: candidate
kind: trans-Neptunian object candidates
uat:
  - Trans-Neptunian objects
  - Scattered disk objects
moving: true
discoverer: "J. Cody (@sfjc)"
discovered_date: "2026-12-28"
viewer: solar-orbit
images:
  cutouts:
    - src: findings/assets/sfjc-roman-cosmos-tnos/epoch1.webp
      label: "SFJC-C1 · Roman F062, 2026-10-24 10:40 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/sfjc-roman-cosmos-tnos/epoch2.webp
      label: "SFJC-C1 · Roman F062, 2026-11-12 00:57 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/sfjc-roman-cosmos-tnos/epoch3.webp
      label: "SFJC-C1 · Roman F106, 2026-12-07 15:40 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/sfjc-roman-cosmos-tnos/epoch4.webp
      label: "SFJC-C1 · Roman F062, 2026-12-15 05:53 UTC"
      crosshair: [0.5, 0.5]
  fov_arcsec: 2.75
  figure: findings/assets/sfjc-roman-cosmos-tnos/figure.webp
  figure_caption: "Each body in five images, the median of all its images, and the same sky on another date (2.75 arcsec wide)"
coords:
  ra_deg: 150.1677458
  dec_deg: 2.0367224
  epoch_mjd: 61337.445008
identifiers: ["SFJC-C1", "SFJC-C2", "SFJC-C3", "SFJC-C4", "SFJC-C5", "SFJC-C6", "SFJC-C7", "SFJC-C8", "SFJC-C9"]
summary_rows:
  - label: distances from the Sun
    value: "57.5, 44.2, 36.5, 37.5, 40.7, 38.6, 46.7, 42.4 and 35.2 au"
    dim: "C1 to C9"
  - label: brightness
    value: "AB 24.8-25.6"
  - label: arcs
    value: "52 days for C1 and C2, 8 days for the others"
    dim: "9-26 positions each"
  - label: lead object
    value: "SFJC-C1: 57.5 au, a 67-93 au, e about 0.55"
viewer_data:
  dots:
    - [150.1677458, 2.0367224, 57.5]
    - [150.0435327, 2.6288605, 44.2]
    - [150.1599340, 2.3926061, 36.5]
    - [150.0856161, 2.5109365, 37.5]
    - [150.1104190, 2.3770651, 40.7]
    - [150.4679894, 1.8247313, 38.6]
    - [150.3507379, 1.8856087, 46.7]
    - [150.7719869, 2.5562800, 42.4]
    - [150.4354959, 2.2397269, 35.2]
reproduce:
  command: python3 findings/code/sfjc-roman-cosmos-tnos/fit.py
  files:
    - path: findings/code/sfjc-roman-cosmos-tnos/fit.py
      label: Bound orbits allowed by the positions, and each date predicted from the others (numpy)
    - path: findings/code/sfjc-roman-cosmos-tnos/astrometry.csv
      label: 165 single-exposure positions with exposure names and Roman's location
    - path: findings/code/sfjc-roman-cosmos-tnos/control.py
      label: How often a simulated ordinary orbit passes for one as wide as C1's
    - path: findings/code/sfjc-roman-cosmos-tnos/images.csv
      label: Signal at the predicted place in each image, and at blank places beside it
  repo: null
  data_inputs: "Public Roman WFI detector catalogues and images of COSMOS (programs 1049, 1091 and 1095) at MAST (names in astrometry.csv)"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, programs 1049, 1091 and 1095"
  measured_by: "J. Cody (@sfjc) with Claude (Anthropic), on Roman's public source catalogues"
  found_by: "J. Cody (@sfjc) with Claude (Anthropic)"
---

## Plain-language summary
Roman looked at the COSMOS field on five dates between October and December 2026. By joining the faint moving points seen on different dates, we found nine bodies beyond Neptune, or near its distance, that we found on no published list. The farthest is 57 times as far from the Sun as the Earth is, and follows a long, stretched orbit.

## Introduction
Several people have already published distant bodies from these images, among them [CT1](https://skydex.org/roman-cosmos-distant-object-ct1), [J100300.0+020042](https://skydex.org/roman-1091-j1003000p020042) and [MOV-1049-B](https://skydex.org/roman-eight-distant-mover-candidates). Most were seen on one or two dates, which leaves distances uncertain. We linked all five.

## Methods
We linked single-exposure catalogue positions, using Roman's own location, on 1.7 square degrees. The rule was set on 0.5 square degrees, where C3 to C5 lie, then frozen and run once on the rest. There, seven scrambled skies gave no false body, none of 1,293 simulated asteroids was taken for a distant body, and 512 of 516 simulated distant bodies with enough detections were found.

## Results
C1 and C2 were seen on all five dates. Leaving out any one date, the others predict it to 0.1 arcsec or better.

| Object | AB | Dates | From the Sun (au) | Inclination (deg) | Perihelion (au) | Semi-major axis (au) |
|---|---|---|---|---|---|---|
| SFJC-C1 | 24.8 | 5 | 57.5 | 9.6 | 32-36 | 67-93 |
| SFJC-C2 | 24.9 | 5 | 44.2 | 19.2 | 42-44 | 47-48 |
| SFJC-C3 | 25.1 | 3 | 36.2-37.0 | 17.3-18.2 | 21-37 | over 43 |
| SFJC-C4 | 25.0 | 2 | 36.8-38.2 | 11.7-12.7 | 21-38 | over 42 |
| SFJC-C5 | 25.3 | 3 | 40.2-41.2 | 9.6-10.2 | 20-40 | over 41 |
| SFJC-C6 | 25.4 | 2 | 37.8-39.6 | 24.4-25.8 | 20-39 | over 41 |
| SFJC-C7 | 25.1 | 3 | 46.0-47.6 | 9.6-10.1 | 18-33 | over 39 |
| SFJC-C8 | 25.2 | 2 | 40.6-44.4 | 8.9-10.6 | 18-38 | over 39 |
| SFJC-C9 | 25.6 | 2 | 33.8-36.8 | 20.3-27.3 | 20-36 | over 43 |

Ranges are formal 95 per cent limits for bound orbits. 70 more images hold a predicted place where the catalogues gave us nothing to link; 65 show a signal above 3 sigma there (blank places beside them: 1 per cent), among them 9 of 9 for C9 on 7 December and all 6 for C4 on 8 December.

## Discussion
C1 comes near Neptune's distance and is a scattered-disc candidate. In 200 simulated ordinary orbits with its times and errors, one came out as wide. C2 is on a nearly round orbit, like the classical Kuiper belt. The other orbits stay open: eight days fix the distance, but not the shape. C6, C8 and C9 rest on two dates, so their orbits are the loosest. None shares a detection with a posted object or lies near a catalogued distant body as seen from Roman. Older COSMOS images could extend C1 and C2 by years.
