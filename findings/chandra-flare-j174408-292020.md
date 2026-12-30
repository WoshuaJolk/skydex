---
id: chandra-flare-j174408-292020
name: "X-ray flare near the Galactic Centre, 17th June 2025"
short_description: "A hidden object near the Milky Way's centre flared in X-rays for about two hours, once"
claim: "Public Chandra data show an apparently unreported hard X-ray flare on 17th June 2025 at 17h44m08.06s −29°20′20.7″ (J2000, good to about 1″): 81 photons (0.5–7 keV) against 1.9 expected from background, mostly within about two hours. Nothing significant appears there on 19 other visits from 2001 to 2025. The source is a candidate of unknown type."
claim_type: new discovery
status: candidate
kind: transient
uat: ["X-ray transient sources", "X-ray sources", "Galactic center"]
moving: false
discoverer: "Paul Friend (@paulamihc)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/chandra-flare-j174408-292020/before.webp
      label: "Chandra ACIS-I · 16th June 2025"
    - src: findings/assets/chandra-flare-j174408-292020/flare.webp
      label: "Chandra ACIS-I · 17th June 2025"
    - src: findings/assets/chandra-flare-j174408-292020/after.webp
      label: "Chandra ACIS-I · 23rd June 2025"
  cutout_label: "Chandra ACIS-I · 0.5–7 keV · same brightness scale · north up, east left"
  fov_arcsec: 40
coords:
  ra_deg: 266.033564
  dec_deg: -29.339077
  epoch_mjd: 60843.4
identifiers: ["Chandra ObsID 30967"]
summary_rows:
  - {label: Flare, value: "81 photons", dim: "1.9 expected from background; ObsID 30967, 17th June 2025"}
  - {label: Duration, value: "about 2 hours", dim: "middle 90% of the photons span 109 minutes; still fading when the visit ended"}
  - {label: Energy, value: "78 of 81 above 2 keV", dim: "median 3.8 keV, so probably behind a lot of dust and gas"}
  - {label: Quiet visits, value: "19, from 2001 to 2025", dim: "the flare's busiest half hour was 27 to 350 times each visit's 95% limit"}
  - {label: Nearest known X-ray source, value: "6.8″ away", dim: "2CXO J174407.5-292018"}
reproduce:
  command: "python3 findings/code/chandra-flare-j174408-292020/analyse.py DATA_DIR"
  files:
    - path: findings/code/chandra-flare-j174408-292020/lightcurve.csv
      label: The numbers in the chart
    - {path: findings/code/chandra-flare-j174408-292020/analyse.py, label: "Downloads the public files and rebuilds the measurements"}
    - {path: findings/code/chandra-flare-j174408-292020/photons.csv, label: "The 81 photons: time, energy and position"}
    - {path: findings/code/chandra-flare-j174408-292020/visits.csv, label: "All 20 visits, with the limit for each"}
    - {path: findings/code/chandra-flare-j174408-292020/tie.csv, label: "16 catalogued sources used to fix the position"}
  data_inputs: "Chandra level 2 event files for the 20 observations in visits.csv, from the public HEASARC archive; Chandra Source Catalog 2.1 positions"
credit:
  observed_by: "NASA Chandra X-ray Observatory. The flare was recorded in Q. Daniel Wang's observing programme on G359.55+0.16; earlier visits belong to several other teams"
  measured_by: "Claude (Anthropic), from public Chandra event files"
  found_by: "Paul Friend, with search and analysis by Claude (Anthropic)"
data:
  survey: "Chandra ACIS"
  release: "Public Chandra Data Archive, level 2 event files"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-29"
  sources:
    - "SIMBAD, South African mirror (data to April 2026), 30 arcseconds around the flare"
    - "Chandra Source Catalog 2.1, 4XMM, Swift 2SXPS and LSXPS, eRASS1 and other X-ray tables at HEASARC and VizieR"
    - "AAVSO VSX, 14 arcseconds around the flare"
    - "NASA list of novae, 2025 and 2026"
    - "The Astronomer's Telegram, titles of notices 17225 to 18228 (June 2025 to 29th December 2026)"
    - "CuDiDi Chandra transient search (arXiv 2603.21791), which stops at the end of 2024"
    - "arXiv 2608.14830, the observing team's paper on this field"
    - "Skydex findings and comments; Dark Matter Observatory project page"
  result: "No earlier report found. The Chandra catalogue does not yet cover 2025. The Transient Name Server, NED and GCN circulars were not checked directly. The observing team may have noticed the flare without publishing it."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/chandra-flare-j174408-292020/lightcurve.csv", "x": "minutes", "y": ["photons_per_10_min"], "line": ["background_per_10_min"], "err": "error"}
    mode: "scatter"
    x_label: "Minutes into the 17th June visit"
    y_label: "X-ray photons per 10 minutes"
    series:
      - label: "Photons at the source"
        style: points
        points:
          [[5, 0, 0], [15, 0, 0], [25, 0, 0], [35, 0, 0], [45, 0, 0], [55, 0, 0], [65, 1, 1], [75, 0, 0],
           [85, 1, 1], [95, 2, 1.41], [105, 3, 1.73], [115, 4, 2], [125, 15, 3.87], [135, 13, 3.61], [145, 9, 3], [155, 9, 3],
           [165, 4, 2], [175, 6, 2.45], [185, 3, 1.73], [195, 1, 1], [205, 4, 2], [215, 4, 2], [223.3, 3.05, 2.16]]
      - label: "Expected background"
        style: line
        points:
          [[5, 0.086], [223.3, 0.086]]
---

## Plain-language summary

On 17th June 2025 something near the Milky Way's centre brightened in X-rays for about two hours, while NASA's Chandra telescope happened to be looking that way. It hasn't shown up on any other Chandra visit we checked, before or since, and we don't know what it is.

## Introduction

Short X-ray flares can come from active stars, or from white dwarfs, neutron stars and black holes pulling in gas from a companion. We searched 286 public Chandra observations from 2025 and 2026, most of them close to the Milky Way's plane, for sources that change within a single visit.

## Methods

We found sources in each observation, then tested whether each one's photons arrived evenly in time. In the first 198 observations 42 clean sources showed bursts at a level where chance should give about 0.6, and the method recovered all eight known flares and eclipses we tried. For this source we then measured 19 other visits, fitting the flare's position and the known source beside it together. Six more visits were left out because the position fell off the detectors.

## Results

The source gave 81 photons in a 5.6″ circle, with 1.9 expected from background. It rose quickly about two hours into the 3.8-hour visit and was still fading at the end. The photons fall on 81 different detector pixels, and the background stayed steady, so a detector fault or a background flare is unlikely.

Nothing significant appears at the position on the 19 other visits, including 16th June and 23rd June 2025. The flare's busiest half hour (21 photons per 1,000 seconds) was at least 27 times brighter than any steady source we could have missed, and more than 80 times on 17 of the visits.

Almost all the photons are above 2 keV, so the source is probably behind a lot of dust and gas. That also argues against a nova, whose first flash is much softer.

## Discussion

**We may not be the first to notice this.** The observation was made for Q. Daniel Wang's team, whose [published paper on this field](https://arxiv.org/abs/2608.14830) doesn't mention a flare. They may know of it without having published it, and we'd gladly credit them.

A very red star (Ks 11.7) lies about 1.2″ away. A star that bright would fall this close by chance about 3% of the time, but the offset is larger than our estimated position error (about 0.3″ in each direction, before any distortion away from the centre of the field). We treat it as a possible match only. We can't give a distance, a true brightness or a type.

This rests on one visit by one telescope. A second flare would confirm a repeating source, and a sharper X-ray position or an infrared spectrum of the red star would test whether it is the origin.
