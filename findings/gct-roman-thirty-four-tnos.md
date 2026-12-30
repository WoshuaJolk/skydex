---
id: gct-roman-thirty-four-tnos
name: "GCS0309 to GCS0342"
batch_count: 34
short_description: "Thirty-four more faint distant objects in Roman images, the farthest near 57 au"
claim: "Thirty-four candidate distant objects of AB 26.6-27.6 at 28-57 au in public Roman images of the XMM-LSS field, found by adding images along the motion. None is in a published list. All 34 also show in three filters that the search did not use."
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
    - src: findings/assets/gct-roman-thirty-four-tnos/epoch1.webp
      label: "GCS0309 · Roman F146, 2026-12-23 16:12 UTC, 2 exposures added along the motion"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-thirty-four-tnos/epoch2.webp
      label: "GCS0309 · Roman F146, 2026-12-24 11:03 UTC, 3 exposures"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-thirty-four-tnos/epoch3.webp
      label: "GCS0309 · Roman F146, 2026-12-27 15:00 UTC, 1 exposures"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-thirty-four-tnos/epoch4.webp
      label: "GCS0309 · Roman F087, F106 and F129, not used in the search"
      crosshair: [0.5, 0.5]
  fov_arcsec: 5
  scale_label: '0.5" (~20,000 km)'
  figure: findings/assets/gct-roman-thirty-four-tnos/figure.webp
  figure_caption: "Each object: F146 sum, sum of the other filters, and the same places on other dates (blue). 2.7 arcsec wide, fixed sky left in."
coords:
  ra_deg: 36.1811980
  dec_deg: -5.0352876
  epoch_mjd: 61397.67550639
identifiers: ["GCS0309", "GCS0310", "GCS0311", "GCS0312", "GCS0313", "GCS0314", "GCS0315", "GCS0316", "GCS0317", "GCS0318", "GCS0319", "GCS0320", "GCS0321", "GCS0322", "GCS0323", "GCS0324", "GCS0325", "GCS0326", "GCS0327", "GCS0328", "GCS0329", "GCS0330", "GCS0331", "GCS0332", "GCS0333", "GCS0334", "GCS0335", "GCS0336", "GCS0337", "GCS0338", "GCS0339", "GCS0340", "GCS0341", "GCS0342"]
summary_rows:
  - label: distances
    value: "28.2 to 56.7 au"
    dim: "each known to about 2 percent"
  - label: brightness
    value: "AB 26.6-27.6 in F146"
  - label: arcs
    value: "4.4 to 4.6 days, 18-28 exposures each"
    dim: "no orbits"
  - label: filters not used in the search
    value: "S/N 6 to 15 in F087, F106 and F129 together"
    dim: "none of 393 false tracks from scrambled images passes the same test"
viewer_data:
  dots:
    - [36.1811980, -5.0352876, 56.7]
    - [36.2328909, -4.4235985, 50.0]
    - [36.2649512, -4.4653791, 49.8]
    - [35.4357334, -4.5567203, 49.2]
    - [35.9319502, -4.4867790, 48.9]
    - [35.8169157, -3.6434733, 48.5]
    - [36.2135304, -4.3380976, 47.8]
    - [35.5919842, -4.2956655, 45.6]
    - [36.4598100, -4.4380739, 44.2]
    - [35.8024148, -3.9034918, 43.5]
    - [35.4445459, -4.2265980, 43.0]
    - [35.3250718, -3.5471196, 42.9]
    - [36.3141795, -3.7406463, 42.5]
    - [35.6014562, -4.5086343, 41.9]
    - [36.2981437, -4.4113858, 41.3]
    - [36.3253771, -4.5558678, 40.3]
    - [35.6410719, -4.4956226, 40.0]
    - [34.6346846, -3.7024872, 39.6]
    - [34.3538161, -3.6374964, 39.5]
    - [35.9545607, -3.6330818, 39.2]
    - [36.1327240, -4.6015585, 39.1]
    - [35.8708430, -4.4249913, 38.9]
    - [35.5895930, -4.4913169, 38.5]
    - [36.3069101, -3.6087983, 38.2]
    - [35.9913824, -3.8127522, 38.0]
    - [36.4921396, -3.6839313, 37.7]
    - [35.5294737, -4.1234793, 37.6]
    - [35.3879193, -3.8422106, 37.1]
    - [36.2673987, -3.6772568, 36.1]
    - [36.5174861, -3.7456299, 35.7]
    - [34.6230466, -3.8614230, 35.1]
    - [34.5410033, -3.7227064, 34.9]
    - [36.1521978, -3.6043879, 32.7]
    - [36.5784679, -3.7856143, 28.2]
reproduce:
  command: python3 findings/code/gct-roman-thirty-four-tnos/fit.py
  files:
    - path: findings/code/gct-roman-thirty-four-tnos/fit.py
      label: Fits the distance of each object from the single-exposure positions
    - path: findings/code/gct-roman-thirty-four-tnos/astrometry.csv
      label: Position, brightness and S/N in every exposure, with exposure names and Roman's place
    - path: findings/code/gct-roman-thirty-four-tnos/objects.csv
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
  sources: ["Skydex, with every table of the Roman XMM-LSS entries as of 15:34 UTC", "Minor Planet Center isolated tracklets", "Minor Planet Center comet orbits"]
  result: "No match for the 34. The nearest published detection of another object (R1400-S143) is 8 arcsec from GCS0332 and moves differently."
reported_to: "not yet"
---

## Plain-language summary
Thirty-four faint points in Roman's images creep across the sky as bodies beyond Neptune do. The farthest is about 57 times farther from the Sun than Earth is. Each is close to the noise in a single image and stands out when the images are added along its motion. With the [eight](https://skydex.org/gct-roman-eight-distant) and the [forty](https://skydex.org/gct-roman-forty-tnos) published earlier today they make 82 new objects in the first 60 percent of the field. All our objects from this field are now kept on [one page](https://skydex.org/gct-roman-xmm-lss-tnos).

## Introduction
@lbillings-pixel published [164 distant candidates](https://skydex.org/roman-1400-xmm-lss-tnos) from this field, and @sfjc [twenty](https://skydex.org/sfjc-roman-xmm-lss-tnos), @pie-tras [nine](https://skydex.org/roman-xmm-lss-nine-distant) and Wentao Li, Samir Mohammad and Mithil Salunkhe [nine more](https://skydex.org/roman-1400-nine-faint-distant-worlds). Those searches link detections from single exposures. We searched the pixels instead. Tracks that match one of their objects are left out here.

## Methods
We removed the fixed sky and added the F146 images of three passes (23 to 27 December) along many trial motions, using Roman's own location. A track had to reach S/N 9.5. We then measured the light at the predicted places in F087, F106 and F129, taken at other times: we asked for S/N 5 or more, a flux in line with F146 and a signal in every filter. None of 393 false tracks from scrambled images, away from bright stars, passes. A blind test on nine parts of the field recovered 14 of 16 published objects brighter than AB 26.5.

## Results
| Distance (au) | Objects | Names | F146 (AB) | Diameter (km) |
|---|---|---|---|---|
| 48.5 to 56.7 | 6 | GCS0309 to GCS0314 | 26.9 to 27.5 | 22 to 77 |
| 43.0 to 47.8 | 5 | GCS0315 to GCS0319 | 27.0 to 27.6 | 17 to 46 |
| 40.0 to 42.9 | 6 | GCS0320 to GCS0325 | 26.8 to 27.3 | 17 to 47 |
| 38.0 to 39.6 | 8 | GCS0326 to GCS0333 | 26.8 to 27.4 | 14 to 40 |
| 36.1 to 37.7 | 4 | GCS0334 to GCS0337 | 26.6 to 27.3 | 14 to 39 |
| 28.2 to 35.7 | 5 | GCS0338 to GCS0342 | 27.0 to 27.3 | 9 to 29 |

Every object has its own line in objects.csv and its positions in astrometry.csv. Distances are from the centre of the Solar System, fitted in the pixels of all four filters without assuming a bound orbit; the ranges include the 2 percent scatter we find on published objects. The attached script, which uses only single-exposure positions, agrees within 2 percent for 33 objects and within 6 percent for GCS0315, which has few usable positions. Diameters are for albedos between 20 and 5 percent.

## Discussion
These are candidates without orbits: four days fix the distance but not the orbit. GCS0309, the farthest, is seen in 6 exposures of F146 and in 14 of the other filters; if bound, its perihelion can lie anywhere between 28 and 58 au. Six objects are beyond 48 au, and GCS0342, at 28 au, is now closer than Neptune. GCS0312 is the weakest in the other filters (S/N 6). GCS0314, GCS0322, GCS0328, GCS0329, GCS0337 and GCS0338 lie over or beside faint fixed light in some F146 exposures, which was subtracted; the remaining exposures still show them. Roman images of the field some weeks from now would lengthen all these arcs.

## Corrections
- 2026-12-29: objects.csv now also gives the F146 S/N in the search itself (last column). The S/N 9.5 threshold applies to that number, which is 10.0 or more for every object. The other F146 S/N is a second measurement at the final positions, and it is lower than 9.5 for GCS0315.
- 2026-12-29: the distance of GCS0315 is less certain than the others. Its single-exposure positions alone give 45.3 au with an error of 2.6 au, and 42 to 61 au when one day is left out.
