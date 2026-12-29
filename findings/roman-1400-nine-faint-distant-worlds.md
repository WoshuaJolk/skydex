---
id: roman-1400-nine-faint-distant-worlds
name: "LMS0253"
batch_count: 9
short_description: "Nine faint, slow-moving worlds, 15 to 55 au from the Sun, found in public Roman images"
claim: "Nine candidate distant Solar System objects of AB 25.2-26.8 at 15-55 au in public Roman images of the XMM-LSS field, matching no published object. Eight of them also show in images that the search did not use."
claim_type: candidate-detection
kind: moving-object-tracklet
uat:
  - Trans-Neptunian objects
  - Centaur group
moving: true
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), and Mithil Salunkhe (@mithils3), with Claude (Anthropic)"
discovered_date: "2026-12-29"
viewer: solar-orbit
images:
  cutouts:
    - src: findings/assets/roman-1400-nine-faint-distant-worlds/epoch1.webp
      label: "LMS0253 · Roman F146, 2026-12-23 14:41 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-1400-nine-faint-distant-worlds/epoch2.webp
      label: "LMS0253 · Roman F146, 2026-12-24 09:37 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-1400-nine-faint-distant-worlds/epoch3.webp
      label: "LMS0253 · Roman F106, 2026-12-25 07:04 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-1400-nine-faint-distant-worlds/epoch4.webp
      label: "LMS0253 · Roman F106, 2026-12-25 21:17 UTC"
      crosshair: [0.5, 0.5]
    - src: findings/assets/roman-1400-nine-faint-distant-worlds/epoch5.webp
      label: "LMS0253 · Roman F146, 2026-12-27 20:17 UTC"
      crosshair: [0.5, 0.5]
  fov_arcsec: 10
  figure: findings/assets/roman-1400-nine-faint-distant-worlds/figure.webp
  figure_caption: "Rows: the nine, in table order. Left: up to five detections. Far right: the first place on another date. 2.8 arcsec wide."
coords:
  ra_deg: 35.1578737
  dec_deg: -3.2231705
  epoch_mjd: 61397.6119576
identifiers: ["LMS0244", "LMS0251", "LMS0253", "LMS0268", "LMS0269", "LMS0270", "LMS0272", "LMS0274", "LMS0276"]
summary_rows:
  - label: distances from the Sun
    value: "15.5 to 54.6 au"
    dim: "formal errors 0.2-1.1 au, assuming bound orbits"
  - label: brightness
    value: "AB 25.2-26.8"
  - label: arcs
    value: "3.6-4.4 days, 4-8 positions each"
    dim: "no orbits"
  - label: images not used in the search
    value: "seen in 64 of 142"
    dim: "blank places beside them in the same images: 2 of 1,129"
viewer_data:
  dots:
    - [36.6670284, -6.4693419, 54.59]
    - [34.2293378, -4.5370037, 45.40]
    - [34.5333553, -6.1219046, 44.99]
    - [35.6111919, -5.5915921, 41.35]
    - [35.1578737, -3.2231705, 40.31]
    - [36.6830986, -6.5928501, 30.33]
    - [35.6316448, -5.2343198, 19.95]
    - [34.9893002, -5.0705341, 18.63]
    - [35.1938233, -4.8138778, 15.48]
reproduce:
  command: python3 findings/code/roman-1400-nine-faint-distant-worlds/verify.py
  files:
    - path: findings/code/roman-1400-nine-faint-distant-worlds/verify.py
      label: Recomputes the counts and the test on unused images
    - path: findings/code/roman-1400-nine-faint-distant-worlds/objects.csv
      label: Position, distance and brightness of the nine
    - path: findings/code/roman-1400-nine-faint-distant-worlds/astrometry.csv
      label: Every linked position, with exposure names, shape checks and Roman's location
    - path: findings/code/roman-1400-nine-faint-distant-worlds/astrometry.psv
      label: The 59 positions that pass every check, in ADES format
    - path: findings/code/roman-1400-nine-faint-distant-worlds/images.csv
      label: Light at each predicted place and at blank places beside it, in the unused images
  repo: null
  data_inputs: "Public Roman WFI program 1400 source catalogues and images at MAST (names in the tables)"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument, program 1400 (T. Barclay)"
  measured_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, on Roman's public source catalogues and images"
  found_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, equal credit, with Claude (Anthropic). The linking method follows @lbillings-pixel, who first searched the field."
data:
  survey: Roman WFI program 1400, XMM-LSS field
  release: "MAST public products, images of 23-27 December 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-29"
  sources: ["Skydex, with the full tables of roman-1400-xmm-lss-tnos, sfjc-roman-xmm-lss-tnos and roman-xmm-lss-nine-distant", "Minor Planet Center orbit and comet catalogues", "JPL orbits of trans-Neptunian objects and Centaurs", "Minor Planet Center isolated tracklets (ITF)"]
  result: "No match for the nine. The same Skydex comparison found all 255 of our tracks that were already published."
reported_to: "Minor Planet Center, 2026-12-29, submission 2026-12-29T13:00:05.461_0000CSx2, received and not yet accepted"
---

## Plain-language summary
Nine faint dots in Roman's survey images creep across the sky the way bodies near or beyond Neptune do. None is in the published lists, so they may be new.

## Introduction
@lbillings-pixel published [164 distant candidates](https://skydex.org/roman-1400-xmm-lss-tnos) from this field, @sfjc [twenty more](https://skydex.org/sfjc-roman-xmm-lss-tnos) and @pie-tras [nine more](https://skydex.org/roman-xmm-lss-nine-distant). Our own search accepted 278 tracks. This entry holds nine that match none of theirs.

## Methods
We linked single-exposure catalogue positions into tracks of six or more, using Roman's own location. A hundred searches of scrambled data gave no track, and the search recovered 106 of 134 simulated objects of AB 26.0-27.5. Each position here passed checks for cosmic rays and fixed sources, and each object passes on at least four occasions more than three hours apart. We then measured the light at each predicted place in images the search had not used, and at eight blank places beside it.

## Results
The nine show in 64 of 142 unused images, against 2 of 1,129 blank places (0.2 percent). Many of those images are too shallow to show objects this faint one at a time, so the table also gives the signal from all of them combined.

| Object | Brightness (AB) | Distance (au) | Positions | Seen in unused images | Combined S/N |
|---|---|---|---|---|---|
| LMS0244 | 26.2 | 54.6 | 8 | 3 of 6 | 5.4 |
| LMS0270 | 26.6 | 45.4 | 7 | 11 of 22 | 12.4 |
| LMS0272 | 26.7 | 45.0 | 5 | 4 of 19 | 8.0 |
| LMS0251 | 26.8 | 41.4 | 8 | 12 of 25 | 10.1 |
| LMS0253 | 26.2 | 40.3 | 8 | 3 of 7 | 6.3 |
| LMS0269 | 25.2 | 30.3 | 7 | none available | none |
| LMS0268 | 26.6 | 19.9 | 6 | 13 of 26 | 12.9 |
| LMS0276 | 26.8 | 18.6 | 4 | 8 of 19 | 10.5 |
| LMS0274 | 26.6 | 15.5 | 6 | 10 of 18 | 11.9 |

## Discussion
These are candidates without orbits: about four days fix the distance roughly and the orbit hardly at all. LMS0269 lies at the field's edge, where no unused image covers it, so it rests on its seven detections alone. LMS0244 shows in all three of its unused images at shorter wavelengths but in none of the three in F213, and its combined light is 0.36 of what we expected. We set four positions aside because their shapes were too elongated, and we left out six other tracks that did not pass every check. Images of the field weeks later would settle all nine.
