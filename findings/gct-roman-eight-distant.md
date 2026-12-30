---
id: gct-roman-eight-distant
name: "GCS0261 to GCS0268"
batch_count: 8
short_description: "Eight distant worlds in Roman images, the farthest near 95 and 100 au"
claim: "Eight candidate trans-Neptunian objects of AB 26.8-27.4 at 49-100 au in public Roman images of the XMM-LSS field, found by adding images along the motion. None is in a published list. All eight also show in three filters that the search did not use."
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
    - src: findings/assets/gct-roman-eight-distant/epoch1.webp
      label: "GCS0261 · Roman F146, 2026-12-23 10:50 UTC, 3 exposures added along the motion"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-eight-distant/epoch2.webp
      label: "GCS0261 · Roman F146, 2026-12-24 05:51 UTC, 2 exposures"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-eight-distant/epoch3.webp
      label: "GCS0261 · Roman F146, 2026-12-27 19:31 UTC, 2 exposures"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-eight-distant/epoch4.webp
      label: "GCS0261 · Roman F087, F106 and F129, not used in the search"
      crosshair: [0.5, 0.5]
  fov_arcsec: 5
  scale_label: '0.5" (~36,000 km)'
  figure: findings/assets/gct-roman-eight-distant/figure.webp
  figure_caption: "Columns: the eight. Rows: F146 passes, their sum, the other filters, and the same places on other dates (blue). 3 arcsec wide."
coords:
  ra_deg: 34.5294856
  dec_deg: -4.1307497
  epoch_mjd: 61397.4515294
identifiers: ["GCS0261", "GCS0262", "GCS0263", "GCS0264", "GCS0265", "GCS0266", "GCS0267", "GCS0268"]
summary_rows:
  - label: distances
    value: "100.0, 95.4, 67.1, 55.4, 53.9, 53.1, 49.8 and 48.9 au"
    dim: "in the order of the names; ranges in the table"
  - label: brightness
    value: "AB 26.8-27.4 in F146"
  - label: arcs
    value: "3.9 to 4.4 days, 20-25 exposures each"
    dim: "no orbits"
  - label: filters not used in the search
    value: "S/N 7 to 15 in F087, F106 and F129 together"
    dim: "none of 393 false tracks from scrambled images passes the same test"
viewer_data:
  dots:
    - [34.5294856, -4.1307497, 100.0]
    - [35.1144246, -4.8095304, 95.4]
    - [35.9661494, -6.0238827, 67.1]
    - [35.0382249, -5.2689479, 55.4]
    - [35.9571215, -5.5460661, 53.9]
    - [35.1746801, -6.1262302, 53.1]
    - [34.2194625, -5.7730137, 49.8]
    - [34.8544155, -5.6176842, 48.9]
reproduce:
  command: python3 findings/code/gct-roman-eight-distant/fit.py
  files:
    - path: findings/code/gct-roman-eight-distant/fit.py
      label: Fits the distance of each object from the single-exposure positions
    - path: findings/code/gct-roman-eight-distant/astrometry.csv
      label: Position, brightness and S/N in every exposure, with exposure names and Roman's place
    - path: findings/code/gct-roman-eight-distant/objects.csv
      label: Position, distance, brightness and size range of the eight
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
  sources: ["Skydex, with every table of the Roman XMM-LSS entries as of 14:31 UTC", "Minor Planet Center isolated tracklets", "Minor Planet Center comet orbits"]
  result: "No match for the eight. The nearest published detection of another object is 21 arcsec away."
reported_to: "not yet"
---

## Plain-language summary
Eight faint points in Roman's images creep across the sky as bodies beyond Neptune do. Two of them are about 95 and 100 times farther from the Sun than Earth is. In a single image they are close to the noise; they stand out when the images are added along their motion. All our objects from this field are now kept on [one page](https://skydex.org/gct-roman-xmm-lss-tnos).

## Introduction
@lbillings-pixel published [164 distant candidates](https://skydex.org/roman-1400-xmm-lss-tnos) from this field, and @sfjc [twenty](https://skydex.org/sfjc-roman-xmm-lss-tnos), @pie-tras [nine](https://skydex.org/roman-xmm-lss-nine-distant) and Wentao Li, Samir Mohammad and Mithil Salunkhe [nine more](https://skydex.org/roman-1400-nine-faint-distant-worlds). Those searches link detections from single exposures. We searched the pixels instead. This entry holds the objects beyond 48 au from the first 40 percent of the field that match none of theirs.

## Methods
We removed the fixed sky and added the F146 images of three passes (23 to 27 December) along many trial motions, using Roman's own location. A track had to reach S/N 9.5. We then measured the light at the predicted places in F087, F106 and F129, taken at other times: we asked for S/N 5 or more, a flux in line with F146 and a signal in every filter. None of 393 false tracks from scrambled images, away from bright stars, passes. A blind test on nine parts of the field recovered 14 of 16 published objects brighter than AB 26.5.

## Results
| Object | Distance (au) | F146 (AB) | Diameter (km) | S/N F146 | S/N other filters |
|---|---|---|---|---|---|
| GCS0261 | 100.0 (96-104) | 26.9 | 120-240 | 15 | 11 |
| GCS0262 | 95.4 (92-99) | 27.3 | 95-190 | 13 | 7 |
| GCS0263 | 67.1 (64-70) | 26.8 | 60-120 | 19 | 15 |
| GCS0264 | 55.4 (54-57) | 27.4 | 30-60 | 11 | 10 |
| GCS0265 | 53.9 (52-56) | 27.2 | 30-60 | 12 | 9 |
| GCS0266 | 53.1 (51-55) | 27.4 | 27-55 | 10 | 9 |
| GCS0267 | 49.8 (48-52) | 27.1 | 27-54 | 14 | 14 |
| GCS0268 | 48.9 (47-51) | 27.3 | 24-48 | 12 | 12 |

Distances are from the centre of the Solar System, fitted in the pixels of all four filters without assuming a bound orbit; the ranges include the 2 percent scatter we find on published objects. The attached script, which uses only single-exposure positions, agrees within 2 percent. Diameters are for albedos between 20 and 5 percent. The images of other dates show no fixed source there that could make these signals.

## Discussion
These are candidates without orbits. Four days fix the distance but not the perihelion: if bound, GCS0261 comes to 25-42 au and GCS0262 to 21-34 au, so neither needs to be detached. For GCS0261 two halves of the data give 97 and 103 au, so its range is wide. GCS0262 is the weaker of the two: two of its 14 exposures in the other filters do not show it. GCS0266 lies over faint fixed light in some exposures, which was subtracted. GCS0261 is not [R1400-S059](https://skydex.org/98au-object), which lies at a similar distance but elsewhere and is brighter (AB 26.1). Roman images of the field some weeks from now would settle all eight.
