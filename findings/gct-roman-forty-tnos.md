---
id: gct-roman-forty-tnos
name: "GCS0269 to GCS0308"
batch_count: 40
short_description: "Forty more faint objects beyond Neptune in Roman images"
claim: "Forty candidate trans-Neptunian objects of AB 26.6-27.6 at 33-48 au in public Roman images of the XMM-LSS field, found by adding images along the motion. None is in a published list. All forty also show in three filters that the search did not use."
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
    - src: findings/assets/gct-roman-forty-tnos/epoch1.webp
      label: "GCS0269 · Roman F146, 2026-12-23 10:55 UTC, 4 exposures added along the motion"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-forty-tnos/epoch2.webp
      label: "GCS0269 · Roman F146, 2026-12-24 05:51 UTC, 2 exposures"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-forty-tnos/epoch3.webp
      label: "GCS0269 · Roman F146, 2026-12-27 19:25 UTC, 3 exposures"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-forty-tnos/epoch4.webp
      label: "GCS0269 · Roman F087, F106 and F129, not used in the search"
      crosshair: [0.5, 0.5]
  fov_arcsec: 5
  scale_label: '0.5" (~17,000 km)'
  figure: findings/assets/gct-roman-forty-tnos/figure.webp
  figure_caption: "Each object: F146 sum, sum of the other filters, and the same places on other dates (blue). 2.7 arcsec wide, fixed sky left in."
coords:
  ra_deg: 34.8674041
  dec_deg: -4.2465384
  epoch_mjd: 61397.45549398
identifiers: ["GCS0269", "GCS0270", "GCS0271", "GCS0272", "GCS0273", "GCS0274", "GCS0275", "GCS0276", "GCS0277", "GCS0278", "GCS0279", "GCS0280", "GCS0281", "GCS0282", "GCS0283", "GCS0284", "GCS0285", "GCS0286", "GCS0287", "GCS0288", "GCS0289", "GCS0290", "GCS0291", "GCS0292", "GCS0293", "GCS0294", "GCS0295", "GCS0296", "GCS0297", "GCS0298", "GCS0299", "GCS0300", "GCS0301", "GCS0302", "GCS0303", "GCS0304", "GCS0305", "GCS0306", "GCS0307", "GCS0308"]
summary_rows:
  - label: distances
    value: "33.2 to 48.3 au"
    dim: "each known to about 2 percent"
  - label: brightness
    value: "AB 26.6-27.6 in F146"
  - label: arcs
    value: "4.3 to 4.6 days, 17-31 exposures each"
    dim: "no orbits"
  - label: filters not used in the search
    value: "S/N 6 to 15 in F087, F106 and F129 together"
    dim: "none of 393 false tracks from scrambled images passes the same test"
viewer_data:
  dots:
    - [34.8674041, -4.2465384, 48.3]
    - [34.7871104, -4.9210121, 47.7]
    - [34.5033108, -6.0365853, 47.3]
    - [35.1288759, -4.3225839, 47.1]
    - [34.6121144, -6.1684260, 46.4]
    - [35.6384555, -4.8638469, 46.0]
    - [34.7566736, -5.3323639, 45.9]
    - [35.7717742, -5.4647728, 43.5]
    - [34.3243946, -5.5469903, 43.3]
    - [34.4706883, -5.5041075, 42.9]
    - [34.7034365, -5.0336950, 42.6]
    - [34.4385907, -6.0374330, 42.4]
    - [35.5966904, -4.9056282, 42.3]
    - [35.0513782, -4.2290653, 42.1]
    - [34.2544008, -4.7572725, 41.6]
    - [34.8245349, -6.0379917, 41.5]
    - [35.5711338, -5.6923928, 41.4]
    - [34.6564644, -5.9362281, 41.1]
    - [35.6961856, -5.5573180, 40.9]
    - [34.1545192, -4.3183707, 40.8]
    - [35.2681151, -4.2322161, 40.4]
    - [35.1113062, -5.7643685, 40.0]
    - [35.5665156, -4.6743572, 39.8]
    - [35.0504631, -5.4003889, 39.4]
    - [35.8038212, -4.8149068, 39.3]
    - [35.1735927, -5.6923668, 38.9]
    - [35.0404936, -5.3111912, 38.1]
    - [35.3276241, -6.0659443, 37.8]
    - [35.0821064, -4.8893164, 37.7]
    - [35.4652593, -5.0216994, 36.9]
    - [34.4299281, -4.3390626, 36.8]
    - [34.5057925, -4.3738163, 36.6]
    - [35.9247131, -4.1372736, 36.6]
    - [35.9473873, -4.9357450, 36.3]
    - [35.2743905, -4.7598388, 35.3]
    - [35.8936640, -5.0201581, 34.5]
    - [35.5146622, -5.6220134, 34.3]
    - [35.9480054, -6.2328124, 34.2]
    - [35.6300386, -5.8198598, 33.3]
    - [34.9325454, -4.3356144, 33.2]
reproduce:
  command: python3 findings/code/gct-roman-forty-tnos/fit.py
  files:
    - path: findings/code/gct-roman-forty-tnos/fit.py
      label: Fits the distance of each object from the single-exposure positions
    - path: findings/code/gct-roman-forty-tnos/astrometry.csv
      label: Position, brightness and S/N in every exposure, with exposure names and Roman's place
    - path: findings/code/gct-roman-forty-tnos/objects.csv
      label: Position, distance and its range, brightness, S/N and size range of the forty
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
  sources: ["Skydex, with every table of the Roman XMM-LSS entries as of 15:03 UTC", "Minor Planet Center isolated tracklets", "Minor Planet Center comet orbits"]
  result: "No match for the forty. The nearest published detection of another moving object is 23 arcsec away."
reported_to: "not yet"
---

## Plain-language summary
Forty faint points in Roman's images creep across the sky as bodies beyond Neptune do. Each is close to the noise in a single image and stands out when the images are added along its motion. With the [eight more distant ones](https://skydex.org/gct-roman-eight-distant) published earlier today, they are all the new objects we confirm in the first 40 percent of the field. All our objects from this field are now kept on [one page](https://skydex.org/gct-roman-xmm-lss-tnos).

## Introduction
@lbillings-pixel published [164 distant candidates](https://skydex.org/roman-1400-xmm-lss-tnos) from this field, and @sfjc [twenty](https://skydex.org/sfjc-roman-xmm-lss-tnos), @pie-tras [nine](https://skydex.org/roman-xmm-lss-nine-distant) and Wentao Li, Samir Mohammad and Mithil Salunkhe [nine more](https://skydex.org/roman-1400-nine-faint-distant-worlds). Those searches link detections from single exposures. We searched the pixels instead. Tracks that match one of their objects are left out here.

## Methods
We removed the fixed sky and added the F146 images of three passes (23 to 27 December) along many trial motions, using Roman's own location. A track had to reach S/N 9.5. We then measured the light at the predicted places in F087, F106 and F129, taken at other times: we asked for S/N 5 or more, a flux in line with F146 and a signal in every filter. None of 393 false tracks from scrambled images, away from bright stars, passes. A blind test on nine parts of the field recovered 14 of 16 published objects brighter than AB 26.5.

## Results
| Distance (au) | Objects | Names | F146 (AB) | Diameter (km) |
|---|---|---|---|---|
| 45.9 to 48.3 | 7 | GCS0269 to GCS0275 | 27.0 to 27.6 | 20 to 50 |
| 42.1 to 43.5 | 7 | GCS0276 to GCS0282 | 26.6 to 27.4 | 17 to 51 |
| 40.0 to 41.6 | 8 | GCS0283 to GCS0290 | 26.6 to 27.4 | 16 to 46 |
| 38.1 to 39.8 | 5 | GCS0291 to GCS0295 | 26.8 to 27.4 | 14 to 39 |
| 36.3 to 37.8 | 7 | GCS0296 to GCS0302 | 26.6 to 27.6 | 13 to 37 |
| 33.2 to 35.3 | 6 | GCS0303 to GCS0308 | 26.8 to 27.4 | 12 to 30 |

Every object has its own line in objects.csv and its positions in astrometry.csv. Distances are from the centre of the Solar System, fitted in the pixels of all four filters without assuming a bound orbit; the ranges include the 2 percent scatter we find on published objects. The attached script, which uses only single-exposure positions, agrees within 2 percent for 39 objects and within 5 percent for GCS0287. Diameters are for albedos between 20 and 5 percent.

## Discussion
These are candidates without orbits: four days fix the distance but not the orbit. Most are at the distance of the classical belt, and nothing here says that any of them is unusual. GCS0287, GCS0290, GCS0293 and GCS0296 lie over faint fixed light in some F146 exposures, which was subtracted; they are clean in the other filters. GCS0271 is the least certain in F146, with only four usable single positions. Roman images of the field some weeks from now would lengthen all forty arcs.

## Corrections
- 2026-12-29: objects.csv now also gives the F146 S/N in the search itself (last column). The S/N 9.5 threshold applies to that number, which is 9.6 or more for every object. The other F146 S/N is a second measurement at the final positions, and it is lower than 9.5 for GCS0271, GCS0290 and GCS0296.
