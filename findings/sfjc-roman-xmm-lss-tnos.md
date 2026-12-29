---
id: sfjc-roman-xmm-lss-tnos
name: "SFJC-R1"
batch_count: 7
short_description: "Seven more faint distant worlds, 33 to 51 au from the Sun, in Roman survey images"
claim: "Seven trans-Neptunian object candidates of AB 25.6-26.8 at 32-52 au in public Roman images of the XMM-LSS field, not among the objects already published from it. SFJC-R1, at 37 au and inclined by 28 degrees, has a semi-major axis above 100 au if it is bound; SFJC-R5 and R6 have ones above 90 and 60 au."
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
    - src: findings/assets/sfjc-roman-xmm-lss-tnos/epoch1.webp
      label: "SFJC-R1 · Roman F146, 2026-12-24 07:17 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/sfjc-roman-xmm-lss-tnos/epoch2.webp
      label: "SFJC-R1 · Roman F129, 2026-12-25 00:19 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/sfjc-roman-xmm-lss-tnos/epoch3.webp
      label: "SFJC-R1 · Roman F129, 2026-12-25 18:58 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/sfjc-roman-xmm-lss-tnos/epoch4.webp
      label: "SFJC-R1 · Roman F146, 2026-12-27 17:52 UTC (not used in the search)"
      crosshair: [0.5, 0.5]
  fov_arcsec: 2.75
  figure: findings/assets/sfjc-roman-xmm-lss-tnos/figure.webp
  figure_caption: "Each body on five dates, the median of its exposures, and the same sky on another date (2.75 arcsec wide)"
coords:
  ra_deg: 34.5789285
  dec_deg: -5.9691372
  epoch_mjd: 61397.3345756
identifiers: ["SFJC-R1", "SFJC-R2", "SFJC-R3", "SFJC-R4", "SFJC-R5", "SFJC-R6", "SFJC-R7"]
summary_rows:
  - label: distances from the Sun
    value: "37.0, 45, 51, 32.5, 36.3, 38.6 and 35.7 au"
    dim: "R1 to R7"
  - label: brightness
    value: "AB 25.6-26.8"
  - label: arcs
    value: "3.6-4.4 days, 8-18 positions each"
    dim: "16 of the 74 positions were kept out of the search"
  - label: lead object
    value: "SFJC-R1: inclination 28 deg, a > 100 au if bound"
viewer_data:
  dots:
    - [34.5789285, -5.9691372, 37.0]
    - [36.6349100, -4.5510011, 45.1]
    - [37.1743414, -5.3405390, 51.0]
    - [35.4927192, -5.7004382, 32.5]
    - [37.3418481, -4.2693905, 36.3]
    - [36.7291323, -6.1889180, 38.6]
    - [34.8802129, -6.1535425, 35.7]
reproduce:
  command: python3 findings/code/sfjc-roman-xmm-lss-tnos/fit.py
  files:
    - path: findings/code/sfjc-roman-xmm-lss-tnos/fit.py
      label: Bound orbits allowed by the positions, and the test on the held-out ones (numpy)
    - path: findings/code/sfjc-roman-xmm-lss-tnos/astrometry.csv
      label: 74 single-exposure positions with exposure names and Roman's location
    - path: findings/code/sfjc-roman-xmm-lss-tnos/control.py
      label: How often a simulated ordinary orbit passes for a wide one (R1; others by name and distance)
    - path: findings/code/sfjc-roman-xmm-lss-tnos/images.csv
      label: Signal at the predicted place in each image, and at blank places beside it
  repo: null
  data_inputs: "Public Roman WFI program 1400 detector catalogues and images at MAST (names in astrometry.csv)"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, High-Latitude Wide-Area Survey (program 1400)"
  measured_by: "J. Cody (@sfjc) with Claude (Anthropic), on Roman's public source catalogues"
  found_by: "J. Cody (@sfjc) with Claude (Anthropic); the field was first searched by @lbillings-pixel"
data:
  survey: Roman WFI program 1400, XMM-LSS field
  release: "MAST public products, images of 23-27 December 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-29"
  sources: ["Skydex, with the full tables of roman-1400-xmm-lss-tnos", "IMCCE SkyBoT", "Minor Planet Center orbits, computed for Roman's position"]
  result: "No detection shared with a published object of this field, and no catalogued body within 10 arcmin as seen from Roman, except 2025 WX46, predicted 4 arcmin from R5: it is a different body, 9 au farther out and more than two magnitudes brighter. The Minor Planet Center's isolated tracklets were not compared."
reported_to: "not yet"
---

## Plain-language summary
Roman's survey images show seven faint, slow-moving bodies beyond Neptune, or near its distance, that were not on the published list for this patch of sky. Each is probably a few tens of kilometres across, and some of them may follow long, stretched orbits.

## Introduction
@lbillings-pixel published [164 distant candidates](https://skydex.org/roman-1400-xmm-lss-tnos) from this field, and @WoshuaJolk [confirmed the farthest](https://skydex.org/98au-object). We used that list to test a linking program of our own on 2.3 square degrees of the field, where it found R1 to R4 beyond the list; R5 to R7 come from further parts of the field, searched afterwards with the same program.

## Methods
We linked single-exposure catalogue positions, using Roman's own location, into tracks of six or more detections in at least four epochs. In the part of the field kept for a blind test, the program found 33 of 34 published objects, and it made no false links with the epochs shifted, the sky mirrored or the parallax reversed. R1 and R4 come from that part; R2 and R3 come from the strip on which the program was tuned. In the further parts, 35 scrambled skies gave no false link.

## Results
Sixteen detections kept out of the search lie within 0.10 arcsec of the predictions. The images show a point source for all seven, also in the median of each one's exposures.

| Object | AB | From the Sun (au) | Inclination (deg) | Perihelion (au) | Semi-major axis (au) |
|---|---|---|---|---|---|
| SFJC-R1 | 25.6 | 37.0 | 27.6-27.8 | 30-37 | over 108 |
| SFJC-R2 | 26.2 | 44.7-45.5 | 17.8-18.0 | 31-45 | over 73 |
| SFJC-R3 | 26.8 | 50.3-51.7 | 19.8-21.4 | 26-51 | over 53 |
| SFJC-R4 | 26.3 | 32.4-32.6 | 27.0-27.9 | 13-25 | over 29 |
| SFJC-R5 | 25.7 | 36.1-36.5 | 27.7-28.3 | 29-36 | over 90 |
| SFJC-R6 | 26.4 | 38.3-38.9 | 34.7-37.2 | 26-39 | over 61 |
| SFJC-R7 | 26.8 | 35.6-35.8 | 19.7-20.0 | 24-36 | over 56 |

Ranges are formal 95 per cent limits for bound orbits. R4 would cross Neptune's orbit.

## Discussion
Four days do not fix an orbit, and true errors may exceed the formal ones. In 40 simulated ordinary orbits with R1's times and errors, the same fit wrongly gave a semi-major axis above 100 au once; for R5 and R6 none of 40 came out above 60 au. The wide orbits still need confirming. One more candidate is left out for now, because it missed its prediction in the held-out images by 0.4 arcsec. @WoshuaJolk linked 171 objects in this field and lists one; some of these may be among the others. Roman images weeks from now would narrow the orbits greatly.

## Corrections
- 2026-12-29: Added R5 to R7 from further parts of the same field, with their positions and images. The date of discovery is now given in UTC. Nothing measured for R1 to R4 changed.
