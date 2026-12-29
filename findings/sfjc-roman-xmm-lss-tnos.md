---
id: sfjc-roman-xmm-lss-tnos
name: "SFJC-R1"
batch_count: 20
short_description: "Twenty more faint distant worlds, 33 to 51 au from the Sun, in Roman survey images"
claim: "Twenty trans-Neptunian object candidates of AB 25.6-26.9 at 32-52 au in public Roman images of the XMM-LSS field, not among the objects already published from it. SFJC-R1, at 37 au and inclined by 28 degrees, has a semi-major axis above 100 au if it is bound; SFJC-R5 and R6 have ones above 85 and 60 au."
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
  figure_caption: "R1 to R11 in five exposures each, the median of its exposures, and the same sky on another date (2.75 arcsec wide)"
coords:
  ra_deg: 34.5789285
  dec_deg: -5.9691372
  epoch_mjd: 61397.3345756
identifiers: ["SFJC-R1", "SFJC-R2", "SFJC-R3", "SFJC-R4", "SFJC-R5", "SFJC-R6", "SFJC-R7", "SFJC-R8", "SFJC-R9", "SFJC-R10", "SFJC-R11", "SFJC-R12", "SFJC-R13", "SFJC-R14", "SFJC-R15", "SFJC-R16", "SFJC-R17", "SFJC-R18", "SFJC-R19", "SFJC-R20"]
summary_rows:
  - label: distances from the Sun
    value: "37.0, 45, 51, 32.5, 36.3, 38.3, 35.7, 38.9, 42.3, 39.4, 37.1, 45.9, 39.4, 42.4, 42.0, 51.0, 37.8, 45.0, 45.1 and 40.2 au"
    dim: "R1 to R20"
  - label: brightness
    value: "AB 25.6-26.9"
  - label: arcs
    value: "2.5-4.4 days, 7-18 positions each"
    dim: "47 of the 188 positions were kept out of the search"
  - label: lead object
    value: "SFJC-R1: inclination 28 deg, a > 100 au if bound"
viewer_data:
  dots:
    - [34.5789285, -5.9691372, 37.0]
    - [36.6349100, -4.5510011, 45.1]
    - [37.1743414, -5.3405390, 51.0]
    - [35.4927192, -5.7004382, 32.5]
    - [37.3418481, -4.2693905, 36.3]
    - [36.7291323, -6.1889180, 38.3]
    - [34.8802129, -6.1535425, 35.7]
    - [35.4290876, -3.4286595, 38.9]
    - [34.6402283, -3.4502872, 42.3]
    - [34.2963178, -3.5863754, 39.4]
    - [36.7318067, -5.9173271, 37.1]
    - [37.3286252, -4.3827337, 45.9]
    - [35.7575464, -3.4630973, 39.4]
    - [37.1386220, -3.7643295, 42.4]
    - [36.9268940, -3.8227672, 42.0]
    - [35.7167872, -6.0115554, 51.0]
    - [35.5362393, -5.9706735, 37.8]
    - [34.8355180, -5.0016792, 45.0]
    - [35.9705393, -6.1010497, 45.1]
    - [35.5298479, -5.0994963, 40.2]
reproduce:
  command: python3 findings/code/sfjc-roman-xmm-lss-tnos/fit.py
  files:
    - path: findings/code/sfjc-roman-xmm-lss-tnos/fit.py
      label: Bound orbits allowed by the positions, and the test on the held-out ones (numpy)
    - path: findings/code/sfjc-roman-xmm-lss-tnos/astrometry.csv
      label: 188 single-exposure positions with exposure names and Roman's location
    - path: findings/code/sfjc-roman-xmm-lss-tnos/control.py
      label: How often a simulated ordinary orbit passes for a wide one (R1; others by name and distance)
    - path: findings/code/sfjc-roman-xmm-lss-tnos/images.csv
      label: Signal at the predicted place in each image, and at blank places beside it (an image of R19 with a star there is left out)
    - path: findings/code/sfjc-roman-xmm-lss-tnos/image_places.csv
      label: Places of R5, R6 and R11 to R20 measured in the images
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
Roman's survey images show twenty faint, slow-moving bodies beyond Neptune, or near its distance, that were not on the published list for this patch of sky. Each is probably a few tens of kilometres across; some may follow long, stretched orbits.

## Introduction
@lbillings-pixel published [164 distant candidates](https://skydex.org/roman-1400-xmm-lss-tnos) from this field, and @WoshuaJolk [confirmed the farthest](https://skydex.org/98au-object). We tested our own linking program against that list on 2.3 square degrees, where it also found R1 to R4; R5 to R11 come from the rest of the field, searched with the same program, and R12 to R20 from a second, looser rule.

## Methods
We linked single-exposure catalogue positions, using Roman's own location, into tracks of six or more detections in at least four epochs. In the part kept for a blind test (R1 and R4), the program found 33 of 34 published objects and made no false links with the epochs shifted, the sky mirrored or the parallax reversed. R2 and R3 come from the strip on which it was tuned. In the rest, 70 scrambled skies gave no false link, and 193 of the 200 published objects with enough detections were found.

R12 to R20 are weaker cases: five to seven linked detections in only three epochs. We accepted such a track if images of 27 December, not used for the linking, showed it at the predicted place in at least two exposures and two thirds of those available. The rule was written after four such tracks had been seen there, so it is not blind. Nine of 11 tracks passed; none of 439 wrong places did, nor any of the seven such tracks from scrambled skies.

## Results
For R1 to R11, 20 of the 22 detections kept out of the search lie within 0.15 arcsec of the predictions; R11's two lie within 0.04 when measured in the images. For R12 to R20, the places measured in the images of 27 December lie within 0.12 arcsec; with catalogue positions, R18 and R19 miss by 1.1, within their wide allowance. Of 114 images of these nine that no rule used, 100 show more than 3 sigma at the predicted place. All twenty show a point source, also in their medians.

![R12 to R20, centred on their fitted orbits: five exposures each, the median of all, and the same sky on another date (2.75 arcsec wide)](findings/assets/sfjc-roman-xmm-lss-tnos/figure2.webp)

| Object | AB | From the Sun (au) | Inclination (deg) | Perihelion (au) | Semi-major axis (au) |
|---|---|---|---|---|---|
| SFJC-R1 | 25.6 | 37.0 | 27.6-27.8 | 30-37 | over 108 |
| SFJC-R2 | 26.2 | 44.7-45.5 | 17.8-18.0 | 31-45 | over 73 |
| SFJC-R3 | 26.8 | 50.3-51.7 | 19.8-21.4 | 26-51 | over 53 |
| SFJC-R4 | 26.3 | 32.4-32.6 | 27.0-27.9 | 13-25 | over 29 |
| SFJC-R5 | 25.7 | 35.9-36.7 | 27.7-28.3 | 28-37 | over 85 |
| SFJC-R6 | 26.4 | 38.1-38.5 | 34.1-35.9 | 26-38 | over 60 |
| SFJC-R7 | 26.8 | 35.6-35.8 | 19.7-20.0 | 24-36 | over 56 |
| SFJC-R8 | 26.3 | 38.7-39.1 | 21.8-22.8 | 23-39 | over 50 |
| SFJC-R9 | 26.3 | 42.0-42.6 | 17.3-18.0 | 18-36 | over 39 |
| SFJC-R10 | 26.4 | 38.5-40.3 | 16.1-16.3 | 24-40 | over 52 |
| SFJC-R11 | 26.6 | 36.9-37.3 | 19.6-20.0 | 21-37 | over 45 |
| SFJC-R12 | 25.8 | 44.9-46.7 | 19.2-22.1 | 17-37 | over 38 |
| SFJC-R13 | 26.4 | 38.9-39.9 | 19.1-20.9 | 20-40 | over 42 |
| SFJC-R14 | 26.8 | 42.1-42.7 | 22.4-23.1 | 18-39 | over 39 |
| SFJC-R15 | 26.6 | 41.7-42.3 | 25.5-27.6 | 19-39 | over 39 |
| SFJC-R16 | 26.9 | 50.6-51.4 | 18.9-18.9 | 21-41 | over 43 |
| SFJC-R17 | 26.5 | 37.6-38.0 | 20.0-20.6 | 19-38 | over 40 |
| SFJC-R18 | 26.6 | 44.8-45.2 | 29.2-30.2 | 23-45 | over 48 |
| SFJC-R19 | 26.9 | 44.5-45.7 | 20.4-22.2 | 19-38 | over 39 |
| SFJC-R20 | 26.4 | 39.9-40.5 | 27.1-28.3 | 18-38 | over 38 |

Ranges are formal 95 per cent limits for bound orbits; those of R5, R6 and R11 to R20 use places measured in the images. R4 would cross Neptune's orbit.

## Discussion
Four days do not fix an orbit, and true errors may exceed the formal ones. In 40 simulated ordinary orbits with R1's times and errors, the same fit wrongly gave a semi-major axis above 100 au once; for R5 and R6 none of 40 came out above 60 au. The wide orbits still need confirming. @WoshuaJolk linked 171 objects in this field and lists one; some of these may be among the others. Roman images weeks from now would help greatly.

## Corrections
- 2026-12-29: Added R5 to R7 from further parts of the field. The date of discovery is now in UTC.
- 2026-12-29: Added R8 to R11 from the rest of the field; R11 is the candidate left out before.
- 2026-12-29: Added R12 to R20. With places measured in the images, the semi-major axes of R5 and R6 are over 85 and 60 au, not 90 and 61, and the ranges of R5, R6 and R11 changed slightly. R11's poor fit came from two catalogue positions.
