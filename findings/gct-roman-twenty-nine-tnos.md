---
id: gct-roman-twenty-nine-tnos
name: "GCS0343 to GCS0371"
batch_count: 29
short_description: "Twenty-nine more faint distant objects in Roman images, the farthest near 67 au"
claim: "Twenty-nine candidate distant objects of AB 26.6-27.5 at 33-67 au in public Roman images of the XMM-LSS field, found by adding images along the motion. None is in a published list. All 29 also show in three filters that the search did not use."
claim_type: candidate-detection
kind: moving-object-tracklet
uat:
  - Trans-Neptunian objects
  - Kuiper belt
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-12-29"
viewer: solar-orbit
images:
  cutouts:
    - src: findings/assets/gct-roman-twenty-nine-tnos/epoch1.webp
      label: "GCS0343 · Roman F146, 2026-12-23 17:39 UTC, 1 exposures added along the motion"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-twenty-nine-tnos/epoch2.webp
      label: "GCS0343 · Roman F146, 2026-12-24 12:29 UTC, 3 exposures"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-twenty-nine-tnos/epoch3.webp
      label: "GCS0343 · Roman F146, 2026-12-27 12:47 UTC, 2 exposures"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-twenty-nine-tnos/epoch4.webp
      label: "GCS0343 · Roman F087, F106 and F129, not used in the search"
      crosshair: [0.5, 0.5]
  fov_arcsec: 5
  scale_label: '0.5" (~20,000 km)'
  figure: findings/assets/gct-roman-twenty-nine-tnos/figure.webp
  figure_caption: "Each object: F146 sum, sum of the other filters, and the same places on other dates (blue). 2.7 arcsec wide, fixed sky left in."
coords:
  ra_deg: 36.9046175
  dec_deg: -5.5761699
  epoch_mjd: 61397.73548627
identifiers: ["GCS0343", "GCS0344", "GCS0345", "GCS0346", "GCS0347", "GCS0348", "GCS0349", "GCS0350", "GCS0351", "GCS0352", "GCS0353", "GCS0354", "GCS0355", "GCS0356", "GCS0357", "GCS0358", "GCS0359", "GCS0360", "GCS0361", "GCS0362", "GCS0363", "GCS0364", "GCS0365", "GCS0366", "GCS0367", "GCS0368", "GCS0369", "GCS0370", "GCS0371"]
summary_rows:
  - label: distances
    value: "33.3 to 67.1 au"
    dim: "most known to about 2 percent"
  - label: brightness
    value: "AB 26.6-27.5 in F146"
  - label: arcs
    value: "4.4 to 4.5 days, 17-29 exposures each"
    dim: "no orbits"
  - label: filters not used in the search
    value: "S/N 7 to 14 in F087, F106 and F129 together"
    dim: "none of 393 false tracks from scrambled images passes the same test"
viewer_data:
  dots:
    - [36.9046175, -5.5761699, 67.1]
    - [36.9175969, -5.6098054, 61.3]
    - [36.3092173, -6.0556159, 57.6]
    - [36.0452968, -5.4282068, 55.4]
    - [36.9185260, -5.5633592, 54.2]
    - [36.6233074, -5.4025492, 52.2]
    - [36.6843033, -5.3838712, 51.9]
    - [36.6843018, -5.0095275, 51.2]
    - [36.9939840, -5.7577938, 47.2]
    - [36.4121377, -5.4826112, 46.8]
    - [36.7313077, -4.7656704, 45.0]
    - [36.9435906, -5.4791614, 44.7]
    - [36.1503466, -4.7312190, 43.9]
    - [36.4898238, -4.9261042, 43.7]
    - [36.8131290, -5.2452011, 43.7]
    - [36.1099050, -5.3176850, 43.1]
    - [36.3826518, -6.2622675, 41.6]
    - [36.9507289, -4.3540240, 41.0]
    - [36.8189289, -5.0442680, 41.0]
    - [36.3883003, -6.0833943, 40.9]
    - [36.3753401, -5.3275382, 39.2]
    - [36.6990675, -5.6544653, 39.1]
    - [36.5511876, -4.8478640, 38.7]
    - [36.3104151, -4.6723616, 38.4]
    - [36.7769593, -5.4977390, 38.3]
    - [36.6389385, -5.2121965, 38.1]
    - [37.0752581, -4.7374698, 37.2]
    - [36.7580239, -5.7319381, 35.4]
    - [36.4347734, -6.2940304, 33.3]
reproduce:
  command: python3 findings/code/gct-roman-twenty-nine-tnos/fit.py
  files:
    - path: findings/code/gct-roman-twenty-nine-tnos/fit.py
      label: Fits the distance of each object from the single-exposure positions
    - path: findings/code/gct-roman-twenty-nine-tnos/astrometry.csv
      label: Position, brightness and S/N in every exposure, with exposure names and Roman's place
    - path: findings/code/gct-roman-twenty-nine-tnos/objects.csv
      label: Position, distance and its range, brightness, S/N and size range of each
  repo: null
  data_inputs: "Public Roman WFI program 1400 images at MAST (names in astrometry.csv)"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument, program 1400"
  measured_by: "Gioele Cerati with Claude (Anthropic), on Roman's public calibrated images"
  found_by: "Gioele Cerati with Claude (Anthropic). The field was first searched by @lbillings-pixel, then by @WoshuaJolk, @sfjc, @pie-tras and the group of @VictorLiwentao, @eidolon3 and @mithils3"
data:
  survey: Roman WFI program 1400, XMM-LSS field
  release: "MAST public products, images of 23-27 December 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-29"
  sources: ["Skydex, with every table of the Roman XMM-LSS entries as of 16:27 UTC", "Minor Planet Center isolated tracklets", "Minor Planet Center comet orbits"]
  result: "No match for the 29. The nearest published detection of another object (R1400-P018) is 26 arcsec from GCS0361."
reported_to: "not yet"
---

## Plain-language summary
Twenty-nine faint points in Roman's images creep across the sky as bodies beyond Neptune do. The farthest is about 67 times farther from the Sun than Earth is. Each is close to the noise in a single image and stands out when the images are added along its motion. With the [eight](https://skydex.org/gct-roman-eight-distant), the [forty](https://skydex.org/gct-roman-forty-tnos) and the [thirty-four](https://skydex.org/gct-roman-thirty-four-tnos) published earlier today they make 111 new objects in three quarters of the field. All our objects from this field are now kept on [one page](https://skydex.org/gct-roman-xmm-lss-tnos).

## Introduction
@lbillings-pixel published [164 distant candidates](https://skydex.org/roman-1400-xmm-lss-tnos) from this field, and @sfjc [twenty](https://skydex.org/sfjc-roman-xmm-lss-tnos), @pie-tras [nine](https://skydex.org/roman-xmm-lss-nine-distant) and Wentao Li, Samir Mohammad and Mithil Salunkhe [nine more](https://skydex.org/roman-1400-nine-faint-distant-worlds). Those searches link detections from single exposures. We searched the pixels instead. Tracks that match one of their objects are left out here.

## Methods
We removed the fixed sky and added the F146 images of three passes (23 to 27 December) along many trial motions, using Roman's own location. A track had to reach S/N 9.5. We then measured the light at the predicted places in F087, F106 and F129, taken at other times: we asked for S/N 5 or more, a flux in line with F146 and a signal in every filter. None of 393 false tracks from scrambled images, away from bright stars, passes. A blind test on nine parts of the field recovered 14 of 16 published objects brighter than AB 26.5. The test can still let the spike of a bright star through, so we also looked at the images of every track, and left out one for that reason.

## Results
| Distance (au) | Objects | Names | F146 (AB) | Diameter (km) |
|---|---|---|---|---|
| 51.2 to 67.1 | 8 | GCS0343 to GCS0350 | 26.6 to 27.5 | 28 to 128 |
| 44.7 to 47.2 | 4 | GCS0351 to GCS0354 | 27.0 to 27.5 | 19 to 52 |
| 43.1 to 43.9 | 4 | GCS0355 to GCS0358 | 27.0 to 27.5 | 17 to 45 |
| 40.9 to 41.6 | 4 | GCS0359 to GCS0362 | 27.2 to 27.4 | 17 to 38 |
| 38.1 to 39.2 | 6 | GCS0363 to GCS0368 | 26.8 to 27.4 | 15 to 39 |
| 33.3 to 37.2 | 3 | GCS0369 to GCS0371 | 26.8 to 27.0 | 13 to 36 |

Every object has its own line in objects.csv and its positions in astrometry.csv. Distances are from the centre of the Solar System, fitted in the pixels of all four filters without assuming a bound orbit; the ranges include the 2 percent scatter we find on published objects. The attached script, which uses only single-exposure positions, agrees within 2.5 percent for 28 objects and within 5 percent for GCS0357, which has few usable positions. Diameters are for albedos between 20 and 5 percent.

## Discussion
These are candidates without orbits: four days fix the distance but not the orbit. GCS0343, the farthest, is seen in 6 exposures of F146 and in 12 of the other filters, and the two halves of its data give the same distance; if bound, its perihelion can lie anywhere between 22 and 42 au. Eight objects are beyond 50 au. The distance of GCS0366 is less certain than the others (35 to 41 au). GCS0355, GCS0357 and GCS0360 have a bright star nearby, and GCS0348 passes over a faint galaxy in one of its F146 exposures, which was left out of the positions. Roman images of the field some weeks from now would lengthen all these arcs.
