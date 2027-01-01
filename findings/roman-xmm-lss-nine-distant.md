---
id: roman-xmm-lss-nine-distant
name: "RXL0217"
batch_count: 9
short_description: "Nine more distant worlds, 27 to 69 au away, at the edges and faint limit of a Roman survey field"
claim: "Nine candidate distant Solar System objects of AB 23.7-26.9 at 27-69 au in public Roman images of the XMM-LSS field, in none of the lists already published from it. Each also shows in images that the search did not use."
claim_type: candidate-detection
kind: moving-object-tracklet
uat:
  - Trans-Neptunian objects
moving: true
discoverer: "@pie-tras with Claude (Anthropic)"
discovered_date: "2026-12-29"
viewer: solar-orbit
images:
  cutouts:
    - src: findings/assets/roman-xmm-lss-nine-distant/epoch1.webp
      label: "RXL0217 · Roman F087, 2026-12-24 04:59 UTC"
      crosshair: [0.0769, 0.5988]
    - src: findings/assets/roman-xmm-lss-nine-distant/epoch2.webp
      label: "RXL0217 · Roman F129, 2026-12-24 22:02 UTC (not used in the search)"
      crosshair: [0.4441, 0.5175]
    - src: findings/assets/roman-xmm-lss-nine-distant/epoch3.webp
      label: "RXL0217 · Roman F106, 2026-12-25 06:58 UTC"
      crosshair: [0.6332, 0.4731]
    - src: findings/assets/roman-xmm-lss-nine-distant/epoch4.webp
      label: "RXL0217 · Roman F129, 2026-12-25 20:55 UTC"
      crosshair: [0.9231, 0.4012]
  fov_arcsec: 56
  figure: findings/assets/roman-xmm-lss-nine-distant/figure.webp
  figure_caption: "All nine at their predicted places (2.3 arcsec wide, detector orientation). Orange: unused images. Right: same places on another date."
coords:
  ra_deg: 35.00550925
  dec_deg: -3.19640349
  epoch_mjd: 61397.239257
identifiers: ["RXL0181", "RXL0182", "RXL0200", "RXL0201", "RXL0204", "RXL0217", "RXL0224", "RXL0226", "RXL0230"]
summary_rows:
  - label: distances
    value: "39.0, 39.7, 42.8, 41.0, 38.9, 53.5, 26.8, 69.2 and 49.7 au"
    dim: "in the order of the names; errors 0.2-2.5 au, three times the formal ones (see Corrections)"
  - label: brightness
    value: "AB 23.7-26.9 in F146"
  - label: arcs
    value: "1.7-4.4 days, 6-8 linked positions each"
    dim: "no orbits"
  - label: images not used in the search
    value: "above S/N 3 in 48 of 62"
    dim: "blank places beside them in the same images: 3.4 percent (17 of 503)"
viewer_data:
  dots:
    - [36.63429984, -6.51764835, 39.0]
    - [35.78384379, -6.46441891, 39.7]
    - [36.21307990, -6.48753853, 42.8]
    - [35.34760652, -5.94469258, 41.0]
    - [33.84041911, -5.75655851, 38.9]
    - [35.00550925, -3.19640349, 53.5]
    - [34.08769290, -6.06443917, 26.8]
    - [35.76644021, -3.46178026, 69.2]
    - [36.27691743, -5.54344514, 49.7]
reproduce:
  command: python3 findings/code/roman-xmm-lss-nine-distant/verify.py
  files:
    - path: findings/code/roman-xmm-lss-nine-distant/verify.py
      label: Recomputes the test on unused images
    - path: findings/code/roman-xmm-lss-nine-distant/images.csv
      label: Signal-to-noise at each predicted place, at blank places beside it and on other dates
    - path: findings/code/roman-xmm-lss-nine-distant/objects.csv
      label: Position, distance (with the formal error) and brightness of the nine
    - path: findings/code/roman-xmm-lss-nine-distant/distance_check.csv
      label: Distances from a few days against those from orbits, seven bodies (added in the correction)
    - path: findings/code/roman-xmm-lss-nine-distant/astrometry.csv
      label: The linked single-exposure positions with exposure names and Roman's location
    - path: findings/code/roman-xmm-lss-nine-distant/known_objects.py
      label: Asks MPChecker for known bodies near each object
    - path: findings/code/roman-xmm-lss-nine-distant/known_objects.txt
      label: What MPChecker answered on 2026-12-29
    - path: findings/code/roman-xmm-lss-nine-distant/known_objects_skybot.csv
      label: What SkyBoT answered on 2026-12-29
  repo: https://github.com/pie-tras/astro-research
  data_inputs: "Public Roman WFI program 1400 source catalogues and images at MAST (names in the tables)"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, Wide Field Instrument, program 1400"
  measured_by: "@pie-tras with Claude (Anthropic), on Roman's public source catalogues"
  found_by: "@pie-tras with Claude (Anthropic). First single moving object in program 1400 by @obergnick; field first searched by @lbillings-pixel, then @WoshuaJolk and @sfjc"
data:
  survey: Roman WFI program 1400, XMM-LSS field
  release: "MAST public products, images of 23-27 December 2026"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-29"
  sources: ["Skydex, with the full tables of roman-1400-xmm-lss-tnos and sfjc-roman-xmm-lss-tnos", "JPL and Minor Planet Center distant-object orbits", "Minor Planet Center isolated tracklets", "MPChecker, all minor planets within 45 arcmin of each object", "IMCCE SkyBoT, 5 arcmin cone at each object, places for the centre of the Earth (run by @pie-tras with Gemini)"]
  result: "No match for the nine. MPChecker lists no body that is both near one of them and moving like it; its places are for the centre of the Earth, hence the wide radius. SkyBoT lists five known asteroids, all over 100 arcsec away; its narrow cone covers only distant bodies, whose places differ by less than 5 arcmin from Roman. Published Skydex orbits without a usable epoch could not be compared."
reported_to: "not yet"
---

## Plain-language summary
Nine faint points in Roman's survey images creep across the sky as bodies beyond or near Neptune do. Others have already listed most of the distant objects in this field; these nine sit mainly at its edges or near the faint limit.

## Introduction
@lbillings-pixel published [164 distant candidates](https://skydex.org/roman-1400-xmm-lss-tnos) from this field (plus 50 in a tuning strip, after @obergnick's single-night candidate) and @sfjc [twenty more](https://skydex.org/sfjc-roman-xmm-lss-tnos). Our own search, made without knowing of theirs, found 232 objects. 221 of them are on those lists or in other Skydex entries, or were known before, which supports both searches. This entry holds only what was left.

## Methods
We linked single-exposure catalogue positions into groups of six or more on one orbit, using Roman's own location. Shuffled data gave no false group, so unrelated detections are unlikely to line up this way. We then measured the light at the predicted place in every image that covers it, including those the search had not used, at up to eight blank places beside it and at the same places on other dates.

## Results
All nine show in unused images: 48 of 62 are above S/N 3, against 3.4 percent (17 of 503) of blank places. RXL0217 shows in five of five, up to 2026-12-27. The four pictures of it hold the sky still while it moves 48 arcsec; most other sharp dots in them are cosmic rays.

| Object | F146 (AB) | Distance (au) | Arc (days) | Unused images above S/N 3 |
|---|---|---|---|---|
| RXL0181 | 25.9 | 39.0 ± 0.3 | 4.4 | 2 of 2 |
| RXL0182 | 24.5 | 39.7 ± 0.2 | 4.0 | 1 of 1 |
| RXL0200 | 26.0 | 42.8 ± 0.6 | 3.6 | 2 of 2 |
| RXL0201 | 26.7 | 41.0 ± 0.5 | 4.2 | 13 of 16 |
| RXL0204 | 23.7 | 38.9 ± 2.0 | 2.0 | 1 of 1 |
| RXL0217 | 25.2 | 53.5 ± 1.1 | 2.6 | 5 of 5 |
| RXL0224 | 26.3 | 26.8 ± 1.7 | 1.7 | 5 of 5 |
| RXL0226 | 26.7 | 69.2 ± 2.5 | 4.1 | 8 of 11 |
| RXL0230 | 26.9 | 49.7 ± 1.1 | 3.9 | 11 of 19 |

## Discussion
These are candidates without orbits: a few days fix the distance roughly and the orbit hardly at all. The distances assume a bound orbit. Their errors in the table are three times the formal ones, for the reason given under Corrections. RXL0182 and RXL0204 have only one unused image each. RXL0204 was seen on two dates only, so it is the least certain to be distant; the unused images of RXL0224 stretch its record from 1.7 to 3.6 days on three dates. Two further groups were left out because the test could not decide them. Roman images of the field weeks later would settle all nine.

## Corrections
2027-01-01: the distance errors first given here were too small. They were formal errors of 0.1-0.8 au, from fits to a few days of images. Seven bodies from the same search now have orbits from more data, so their distances can be checked:

| Body | Few days of Roman images (au) | Formal error (au) | From the orbit (au) | Miss, in formal errors |
|---|---|---|---|---|
| 2015 TP362 | 40.80 | 0.05 | 40.81 | 0.1 |
| 2017 RZ137 | 38.81 | 0.07 | 38.77 | 0.6 |
| 2025 VG39 | 39.80 | 0.04 | 39.70 | 2.4 |
| 2025 WX46 | 46.13 | 0.48 | 45.78 | 0.7 |
| RXL0158 | 56.20 | 1.97 | 52.12 | 2.1 |
| RXL0182 | 39.74 | 0.08 | 39.91 | 2.2 |
| RXL0204 | 38.91 | 0.68 | 37.15 | 2.6 |

The misses are about 1.8 formal errors (root mean square), so the formal errors are too small by about that factor. The errors above are now three times the formal ones, which covers all seven bodies; seven are few, so this is a rough rule. The orbits of 2025 VG39 and 2025 WX46 rest on only 38 and 49 days. The first four orbits are JPL's. The orbit of RXL0158 is a [follow-up to another entry](https://skydex.org/roman-1400-xmm-lss-tnos#followup-e1-rxl0158-13-year-orbit).

RXL0182 and RXL0204 have orbits by now, in the follow-ups below: they were 39.9 and 37.1 au from the Sun. The distances in the table stay as first measured. The positions, the brightnesses and the test on unused images do not change.
