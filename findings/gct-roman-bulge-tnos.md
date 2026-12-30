---
id: gct-roman-bulge-tnos
name: "GCS0390 to GCS0411"
batch_count: 22
short_description: "22 new distant objects in front of the galactic bulge"
claim: "22 candidate objects at 30-48 au, AB 23.7-25.8, crossing the crowded star fields of Roman program 1054 on 29-30 September 2026. Seven more paths in the same images were published first by Henry Paradiz, and we find all seven again."
claim_type: candidate-detection
kind: moving-object-tracklet
uat:
  - Trans-Neptunian objects
  - Kuiper belt
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-12-30"
viewer: solar-orbit
images:
  cutouts:
    - src: findings/assets/gct-roman-bulge-tnos/moving.webp
      label: "GCS0394 · Roman F146, 29-30 September 2026, 31 exposures added along its motion"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-roman-bulge-tnos/rest.webp
      label: "The same exposures added without following the motion"
      crosshair: [0.5, 0.5]
  fov_arcsec: 1.87
  scale_label: '1.9" wide · north is 30 degrees right of up'
  figure: findings/assets/gct-roman-bulge-tnos/figure.webp
  figure_caption: "The 22 objects, each in the sum of the F146 exposures that follows its motion. Each is 1.9 arcsec wide."
coords:
  ra_deg: 267.7940902
  dec_deg: -29.7133719
  epoch_mjd: 61312.94880
identifiers: ["GCS0390", "GCS0391", "GCS0392", "GCS0393", "GCS0394", "GCS0395", "GCS0396", "GCS0397", "GCS0398", "GCS0399", "GCS0400", "GCS0401", "GCS0402", "GCS0403", "GCS0404", "GCS0405", "GCS0406", "GCS0407", "GCS0408", "GCS0409", "GCS0410", "GCS0411"]
summary_rows:
  - label: distances
    value: "30 to 48 au"
    dim: "for ordinary bound orbits, each known to about 2 au"
  - label: brightness
    value: "AB 23.7-25.8 in F146"
  - label: arcs
    value: "2.4 to 5.3 hours, 20-35 exposures each"
    dim: "one night, no orbits"
  - label: false tracks expected
    value: "about 0.1"
    dim: "from 972 control skies"
viewer_data:
  dots:
    - [266.8055196, -29.4843594, 45.3]
    - [267.5596398, -30.0247543, 32.8]
    - [267.9552418, -30.1803001, 45.2]
    - [267.2431164, -29.8901773, 41.0]
    - [267.7940902, -29.7133719, 33.3]
    - [267.9501071, -29.5325240, 43.2]
    - [267.9867849, -29.9763575, 40.0]
    - [268.0041272, -29.4309927, 47.7]
    - [268.2245087, -29.5166881, 31.1]
    - [268.1550225, -29.4114853, 29.6]
    - [267.7884387, -29.1812041, 30.8]
    - [267.5569362, -29.3055198, 47.1]
    - [267.7652728, -29.0681628, 30.6]
    - [268.5555051, -29.1547811, 40.2]
    - [268.0101579, -28.9357107, 33.6]
    - [267.9289844, -28.7104673, 30.4]
    - [268.5723554, -28.6273095, 46.3]
    - [268.7776217, -28.7679899, 44.5]
    - [268.9248564, -28.6881731, 37.7]
    - [268.5764450, -28.4002666, 44.4]
    - [268.4059699, -28.3669565, 29.8]
    - [268.2060999, -28.3045061, 36.4]
reproduce:
  command: python3 findings/code/gct-roman-bulge-tnos/motion.py
  files:
    - path: findings/code/gct-roman-bulge-tnos/motion.py
      label: Fits the motion of each object from its positions
    - path: findings/code/gct-roman-bulge-tnos/astrometry.csv
      label: Positions, brightness and S/N, with Roman's place
    - path: findings/code/gct-roman-bulge-tnos/objects.csv
      label: Position, motion, distance and its range, brightness, S/N and size range of each
  repo: null
  data_inputs: "Public Roman WFI program 1054 images at MAST, filter F146, 29-30 September 2026"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument, program 1054"
  measured_by: "Gioele Cerati with Claude (Anthropic), on Roman's public calibrated images"
  found_by: "Gioele Cerati with Claude (Anthropic). Henry Paradiz (@hparadiz) was the first to publish moving objects in these images"
data:
  survey: Roman WFI program 1054, galactic bulge fields
  release: "MAST public products, images of 29-30 September 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-30"
  sources: ["Skydex, every entry on Roman program 1054 as of 12:43 UTC", "Minor Planet Center orbits", "Minor Planet Center isolated tracklets"]
  result: "No match for the 22: no listed orbit passes within 30 arcmin with a similar motion. Seven further tracks match the paths of Henry Paradiz within 0.05 arcsec and are listed under his designations."
reported_to: "not yet"
---

## Plain-language summary
22 faint points creep across Roman's images of the crowded star fields near the centre of our galaxy. They are not in the bulge: they belong to our own Solar System, 30 to 48 times farther from the Sun than Earth is, and pass in front of its stars.

## Introduction
On 12 December Henry Paradiz published [five](https://skydex.org/roman-1054-sagittarius-tracks-j1744307), [one](https://skydex.org/roman-1054-j1747241-291643) and [one](https://skydex.org/roman-1054-j1745146-285300) paths of distant objects in one of the six fields of this program. We searched all six. Our search finds his seven again, at the same places within 0.05 arcsec and with the same motion. They keep his designations in our tables and are not among the 22.

## Methods
We removed the fixed stars from the 35 public F146 exposures of each field, taken over 5.2 hours, and added the exposures along the possible motions of distant objects. The details of the star removal will be described in a separate paper. The same search on 972 control skies, where no real object can add up, gave a strongest signal of S/N 7.9. Every object here reached 8.2 or more in the search (snr_in_search in objects.csv). By extending the tail of the controls we expect about 0.1 false tracks in the whole search. We then measured each object again with a second program, on images downloaded anew: all 22 are there, at the same places, and the S/N in the table is from this measurement.

## Results
| Object | Distance (au) | F146 (AB) | S/N | Diameter (km) |
|---|---|---|---|---|
| GCS0390 | 45 (42-47) | 25.8 | 12 | 31-61 |
| GCS0391 | 33 (31-34) | 24.9 | 27 | 24-48 |
| GCS0392 | 45 (41-48) | 25.2 | 24 | 41-81 |
| GCS0393 | 41 (38-43) | 25.6 | 19 | 27-55 |
| GCS0394 | 33 (31-35) | 23.7 | 86 | 45-89 |
| GCS0395 | 43 (40-46) | 24.7 | 44 | 46-92 |
| GCS0396 | 40 (37-43) | 25.2 | 24 | 31-63 |
| GCS0397 | 48 (44-50) | 25.8 | 13 | 34-67 |
| GCS0398 | 31 (29-33) | 25.7 | 13 | 15-30 |
| GCS0399 | 30 (28-32) | 24.7 | 41 | 22-43 |
| GCS0400 | 31 (28-32) | 25.6 | 16 | 15-31 |
| GCS0401 | 47 (44-49) | 25.2 | 19 | 44-87 |
| GCS0402 | 31 (29-32) | 24.7 | 34 | 23-46 |
| GCS0403 | 40 (38-42) | 24.7 | 30 | 41-82 |
| GCS0404 | 34 (32-35) | 24.6 | 29 | 29-58 |
| GCS0405 | 30 (28-32) | 24.5 | 52 | 26-51 |
| GCS0406 | 46 (43-49) | 24.1 | 48 | 70-140 |
| GCS0407 | 44 (42-46) | 25.4 | 23 | 36-73 |
| GCS0408 | 38 (35-39) | 25.0 | 23 | 31-61 |
| GCS0409 | 44 (41-47) | 25.1 | 21 | 41-81 |
| GCS0410 | 30 (28-31) | 25.2 | 23 | 17-34 |
| GCS0411 | 36 (35-39) | 25.1 | 23 | 28-56 |

The largest is GCS0406, 70-140 km. Diameters are for albedos between 20 and 5 percent. Ranges in brackets hold 80 percent of the ordinary bound orbits that fit the motion. Positions are in astrometry.csv; each combines several consecutive exposures and is given only where the object is seen. The attached script checks that they follow a straight, steady motion.

## Depth
- Searched: 1.6 square degrees, 29-30 September 2026.
- Depth: half of the injected objects are found at about AB 25.6 in F146, from 25.3 to 26.1 depending on the star density.
- Images: 35 F146 exposures in each of six fields.

## Discussion
These are candidates without orbits: one night of five hours gives the distance only if the orbit is ordinary. If every bound orbit is allowed, between 8 and 41 percent of those with the same motion are closer than 25 au, almost all very eccentric. GCS0398 and GCS0400 were the weakest in the search. The motion of GCS0393, GCS0396, GCS0404 and GCS0406 comes mostly from the first hours of the night. The brightness scale, and so the depth, is good to about 0.2 mag. A second date would test every one of them.

## Corrections
None.
