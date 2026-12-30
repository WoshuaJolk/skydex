---
id: sfjc-roman-xmm-lss-tnos
name: "SFJC-R1"
batch_count: 34
short_description: "Thirty-four faint distant bodies, 15 to 58 au from the Sun, in Roman survey images"
claim: "Thirty-three trans-Neptunian object candidates of AB 24.7-26.9 at 32-59 au, and a centaur candidate at 14.6 au, in public Roman images of the XMM-LSS field, not among the objects already published from it. SFJC-R1, at 37 au and inclined by 28 degrees, has a semi-major axis above 100 au if it is bound; SFJC-R5 and R6 have ones above 85 and 60 au."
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
identifiers: ["SFJC-R1", "SFJC-R2", "SFJC-R3", "SFJC-R4", "SFJC-R5", "SFJC-R6", "SFJC-R7", "SFJC-R8", "SFJC-R9", "SFJC-R10", "SFJC-R11", "SFJC-R12", "SFJC-R13", "SFJC-R14", "SFJC-R15", "SFJC-R16", "SFJC-R17", "SFJC-R18", "SFJC-R19", "SFJC-R20", "SFJC-R21", "SFJC-R22", "SFJC-R23", "SFJC-R24", "SFJC-R25", "SFJC-R26", "SFJC-R27", "SFJC-R28", "SFJC-R29", "SFJC-R30", "SFJC-R31", "SFJC-R32", "SFJC-R33", "SFJC-R34"]
summary_rows:
  - label: distances from the Sun
    value: "14.6 au (R34); 32.5-58 au (the others)"
    dim: "each body's range is in bodies.csv"
  - label: brightness
    value: "AB 24.7-26.9"
  - label: arcs
    value: "2.5-4.6 days, 5-18 positions each"
    dim: "49 of the 281 positions were kept out of the search"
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
    - [35.2405358, -3.2052456, 57.9]
    - [36.5827148, -3.2700719, 48.0]
    - [36.9723715, -3.2050270, 47.7]
    - [36.7596599, -3.5832057, 45.5]
    - [36.8913967, -4.5717062, 43.8]
    - [36.7974386, -6.4030064, 41.8]
    - [34.7826936, -3.4806192, 40.9]
    - [34.0671972, -4.7393219, 39.7]
    - [37.1605640, -4.8415909, 39.0]
    - [35.4071700, -3.0923364, 38.8]
    - [34.8226158, -3.2687713, 36.6]
    - [37.0534940, -5.5806018, 36.4]
    - [36.5424498, -6.5388574, 35.0]
    - [34.5965346, -6.0801647, 14.6]
reproduce:
  command: python3 findings/code/sfjc-roman-xmm-lss-tnos/fit.py
  files:
    - path: findings/code/sfjc-roman-xmm-lss-tnos/fit.py
      label: Bound orbits allowed by the positions, and the test on the held-out ones (numpy)
    - path: findings/code/sfjc-roman-xmm-lss-tnos/astrometry.csv
      label: 281 single-exposure positions with exposure names and Roman's location
    - path: findings/code/sfjc-roman-xmm-lss-tnos/bodies.csv
      label: Brightness, distance and orbit ranges of all 34, and the rule that found each
    - path: findings/code/sfjc-roman-xmm-lss-tnos/control.py
      label: How often a simulated ordinary orbit passes for a wide one (R1; others by name and distance)
    - path: findings/code/sfjc-roman-xmm-lss-tnos/images.csv
      label: Signal at the predicted place in each image, and at blank places beside it (images with a star or galaxy there are left out)
    - path: findings/code/sfjc-roman-xmm-lss-tnos/image_places.csv
      label: Places of R5, R6 and R11 to R34 measured in the images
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
  date: "2026-12-30"
  sources: ["Skydex, with the full tables of roman-1400-xmm-lss-tnos", "IMCCE SkyBoT (R1 to R20)", "Minor Planet Center orbits, computed for Roman's position"]
  result: "No detection shared with a published object of this field, and no catalogued body within 10 arcmin as seen from Roman, except 2025 WX46, predicted 4 arcmin from R5: it is a different body, 9 au farther out and more than two magnitudes brighter; and 2017 RZ137, 8 arcmin from R23, two magnitudes brighter and on a well-known orbit. The Minor Planet Center's isolated tracklets were not compared."
reported_to: "not yet"
---

## Plain-language summary
Roman's survey images show 34 faint, slow-moving bodies that were not on the published lists for this patch of sky. All but one are beyond Neptune, or near its distance; the last, R34, is between Saturn and Uranus. Most are probably a few tens of kilometres across; some may follow long, stretched orbits.

## Introduction
@lbillings-pixel published [164 distant candidates](https://skydex.org/roman-1400-xmm-lss-tnos) from this field, and @WoshuaJolk [confirmed the farthest](https://skydex.org/98au-object). We tested our own linking program against that list on 2.3 square degrees, where it also found R1 to R4; R5 to R11 come from the rest of the field, R12 to R20 from a looser rule, and R21 to R34 from a second linking.

## Methods
We linked single-exposure catalogue positions, using Roman's own location, into tracks of six or more detections in at least four epochs. In the part kept for a blind test (R1 and R4), the program found 33 of 34 published objects and made no false links with the epochs shifted, the sky mirrored or the parallax reversed. R2 and R3 come from the strip on which it was tuned. In the rest, 70 scrambled skies gave no false link, and 193 of the 200 published objects with enough detections were found.

R12 to R20 are weaker: five to seven linked detections in only three epochs. We accepted such a track if images of 27 December, not used for the linking, showed it in at least two exposures and two thirds of those available. The rule was written after four such tracks had been seen there, so it is not blind. Nine of 11 passed; none of 439 wrong places did, nor any of the seven from scrambled skies.

R21 to R34 come from linking the whole field again, because the first program had missed bodies that others found. A track may now begin with any two detections 0.15 to 1.05 days apart, and F146 images of 27 December are linked too. The rule was fixed beforehand. Six or more detections in at least four epochs make a strong track; neither 84 scrambled skies nor 24,000 simulated asteroids gave one. Five detections, or six or more in three epochs, make a weak one: the skies gave five and the asteroids six, more than the four and two we had allowed. We therefore accept a weak track only if images outside it show the body. R22, R23, R24, R30 and R32 are weak, with five linked detections each; the other images show them at 8.5 to 18.4 sigma together, against at most 2.7 on 40 blank tracks beside each (for R22 and R23, after removing the light of nearby galaxies).

## Results
For R1 to R11, 20 of the 22 detections kept out of the search lie within 0.15 arcsec of the predictions; R11's two lie within 0.04 when measured in the images. For R12 to R20, the places measured in the images of 27 December lie within 0.12 arcsec; with catalogue positions, R18 and R19 miss by 1.1, within their wide allowance. The detections of R23 and R30 kept out lie within 0.14. All 34 show a point source, also in their medians.

![R12 to R20, centred on their fitted orbits: five exposures each, the median of all, and the same sky on another date (2.75 arcsec wide)](findings/assets/sfjc-roman-xmm-lss-tnos/figure2.webp)

![R21 to R34 in the same way (* linked), with the median of the exposures not linked](findings/assets/sfjc-roman-xmm-lss-tnos/figure3.webp)

| Object | AB | From the Sun (au) | Inclination (deg) | Perihelion (au) | Semi-major axis (au) |
|---|---|---|---|---|---|
| SFJC-R1 | 25.6 | 37.0 | 27.6-27.8 | 30-37 | over 108 |
| SFJC-R5 | 25.7 | 35.9-36.7 | 27.7-28.3 | 28-37 | over 85 |
| SFJC-R6 | 26.4 | 38.1-38.5 | 34.1-35.9 | 26-38 | over 60 |
| SFJC-R21 | 26.1 | 57.3-58.6 | 31.1-36.2 | 21-36 | over 47 |
| SFJC-R22 | 26.5 | 47.4-48.6 | 22.0-24.6 | 27-48 | over 56 |
| SFJC-R30 | 24.7 | 38.3-39.3 | 16.1-16.6 | 21-39 | over 44 |
| SFJC-R34 | 26.7 | 14.5-14.6 | 26.7-27.2 | 12-14 | over 26 |

All 34 are in bodies.csv. Ranges are formal 95 per cent limits for bound orbits; those of R5, R6 and R11 to R34 use places measured in the images. R4 would cross Neptune's orbit, and R34 is a centaur candidate.

## Discussion
Four days do not fix an orbit, and true errors may exceed the formal ones: R23, R24, R29, R33 and R34 scatter 1.4 to 1.6 times their errors, and their ranges are widened for it. In 40 simulated ordinary orbits with R1's times and errors, the same fit wrongly gave a semi-major axis above 100 au once; for R5 and R6 none of 40 came out above 60 au. The wide orbits still need confirming. @WoshuaJolk linked 171 objects in this field and lists one; some of ours may be among the others. Roman images weeks from now would help greatly.

## Corrections
- 2026-12-29: Added R5 to R7 from further parts of the field. The date of discovery is now in UTC.
- 2026-12-29: Added R8 to R11 from the rest of the field; R11 is the candidate left out before.
- 2026-12-29: Added R12 to R20. With places measured in the images, the semi-major axes of R5 and R6 are over 85 and 60 au, not 90 and 61, and the ranges of R5, R6 and R11 changed slightly.
- 2026-12-30: Added R21 to R34 from a second linking of the whole field. The full table is now in bodies.csv, and fit.py also tries distances from 12 to 24 au, for R34.
