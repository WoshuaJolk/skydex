---
id: roman-1400-nine-tracks
name: Nine moving objects in Roman’s XMM-LSS field
short_description: Eight tracks fit distances of 2.53–3.43 AU from the Sun. The ninth, X014, fits 9.11 AU.
claim: Nine tracks passed three position tests and show motion during individual Roman exposures. None has a secure identification in our searches.
claim_type: candidate-detection
kind: moving-object-tracklet
uat:
- Minor planets
- Solar system
moving: true
discoverer: Philip Youssef (@phyous)
discovered_date: '2026-12-29'
credit:
  observed_by: NASA Roman Space Telescope, WFI program 1400
  measured_by: Philip Youssef with AI assistance
  found_by: Philip Youssef (@phyous), AI-assisted analysis
data:
  survey: Roman WFI, XMM-LSS
  release: Program 1400, 23–27 December 2026 UTC
  usage_rules: Public data via STScI MAST. Derived measurements and source credits below.
known_check:
  date: '2026-12-30'
  sources:
  - MPCORB
  - Lowell ASTORB
  - MPC comet elements
  - MPC near-duplicate lookup
  - Skydex Roman catalogs
  result: No secure match for these nine. Original X044 and X128 excluded as likely recoveries. No claim of priority.
reported_to: Roman Field Notes, public analysis
batch_count: 9
viewer: solar-orbit
coords:
  ra_deg: 34.3952547517543
  dec_deg: -5.000055260223123
  epoch_mjd: 61399.05397113275
identifiers:
- Roman Field Notes X001
- Roman Field Notes X014
- Roman Field Notes X017
- Roman Field Notes X018
- Roman Field Notes X020
- Roman Field Notes X023
- Roman Field Notes X035
- Roman Field Notes X042
- Roman Field Notes X063
summary_rows:
- label: Sky positions
  value: 226 over five dates
- label: Within-exposure motion
  value: 98 of 98 in predicted direction
- label: X014 solar distance
  value: 9.11 AU, short arc
viewer_data:
  dots:
  - x: 1.61494729
    y: 2.04200877
    z: -0.606945233
  - x: 7.04486257
    y: 5.15233652
    z: -2.62265204
  - x: 1.87251355
    y: 2.19307806
    z: -0.792238923
  - x: 1.63347105
    y: 2.03267709
    z: -0.697608882
  - x: 2.24311896
    y: 2.43234342
    z: -0.884953435
  - x: 1.89218553
    y: 2.16781401
    z: -0.707960649
  - x: 1.91850334
    y: 2.23255181
    z: -0.785086654
  - x: 1.52293025
    y: 1.92583577
    z: -0.598960087
  - x: 1.70828158
    y: 2.06513068
    z: -0.644089411
reproduce:
  files:
  - path: findings/code/roman-1400-nine-tracks/catalog.csv
    label: Nine tracks, fit tests and midpoint ecliptic XYZ coordinates in AU. lo20 and hi20 give the sensitivity range.
  - path: findings/code/roman-1400-nine-tracks/positions.csv
    label: 226 Roman positions in ICRS degrees, estimated UTC midpoints and WFI file IDs
  - path: findings/code/roman-1400-nine-tracks/reads.csv
    label: Detector diagnostics for 98 fit exposures. Projected centroids p1 to p4 are in pixels.
  repo: https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6
  data_inputs: Public Roman WFI program 1400. The linked analysis includes methods, per-exposure references and checks.
images:
  cutouts:
  - src: findings/assets/roman-1400-nine-tracks/x0.webp
    label: X014 · F129 · Dec 25, 01:12:04 UTC
  - src: findings/assets/roman-1400-nine-tracks/x1.webp
    label: X014 · F129 · Dec 25, 01:17:43 UTC
  - src: findings/assets/roman-1400-nine-tracks/x2.webp
    label: X014 · F129 · Dec 25, 01:23:28 UTC
  cutout: findings/assets/roman-1400-nine-tracks/x0.webp
  cutout_label: X014 · F129 · Dec 25, 01:12:04 UTC
  crosshair: false
  fov_arcsec: 4.6
---

## Plain-language summary

Watch the bright spot move up and right over eleven minutes. That is X014, the most distant of nine objects we followed across five days of [Roman observations](https://mast.stsci.edu/search/ui/#/roman_wfi). Its path bends just enough to put it near Saturn’s distance from the Sun. We do not know its full orbit.

## Measured

Select a local ID to replay that track in [Roman Field Notes](https://phyous.github.io/roman-1400/#shortlist). The viewer shows fitted positions relative to the Sun at each arc midpoint. The blink uses three F129 images on December 25, north up and east left. The coordinates above refer to the middle frame.

| Track | Positions | Hours | Distance from Sun (AU) | Sensitivity range (AU) |
|---|---:|---:|---:|---:|
| [X001](https://phyous.github.io/roman-1400/#X001) | 29 | 107.5 | 2.67 | 2.63–2.72 |
| [X014](https://phyous.github.io/roman-1400/#X014) | 28 | 105.9 | 9.11 | 8.83–9.42 |
| [X017](https://phyous.github.io/roman-1400/#X017) | 27 | 105.7 | 2.99 | 2.96–3.03 |
| [X018](https://phyous.github.io/roman-1400/#X018) | 24 | 106.4 | 2.70 | 2.67–2.73 |
| [X020](https://phyous.github.io/roman-1400/#X020) | 23 | 106.1 | 3.43 | 3.39–3.46 |
| [X023](https://phyous.github.io/roman-1400/#X023) | 25 | 109.5 | 2.96 | 2.94–2.99 |
| [X035](https://phyous.github.io/roman-1400/#X035) | 25 | 107.3 | 3.05 | 3.02–3.07 |
| [X042](https://phyous.github.io/roman-1400/#X042) | 26 | 106.9 | 2.53 | 2.51–2.55 |
| [X063](https://phyous.github.io/roman-1400/#X063) | 19 | 109.2 | 2.76 | 2.74–2.78 |

## How we tested the tracks

Of 133 tracks, we set aside two likely recoveries. Of the remaining 131, 34 predicted at least three repeat positions in each of three tests using December 24, the F213 filter and December 23. These nine also favored the expected trail direction in the pixels and stayed below 0.75″ in the worst median prediction error when omitting a visit. In 36 shifted controls for December 23, 35 recovered no tracks and one recovered one. Shared data and exploratory cuts prevent a reliable false-link probability.

In all 98 original fit exposures the source moved in the predicted direction between early and late detector reads. All 98 also carry a jump flag, common in known moving sources. Four successive centroids progressed in order in 96 exposures. Both exceptions were X014. These checks reuse the original photons.

## What remains open

On December 30 UTC, both the MPCORB and Lowell ASTORB screens recovered 83 of 83 comparison objects from Roman’s viewpoint. The nearest mean offset for the nine exceeded 99″ in both catalogs over December 24–27. One non-elliptic Lowell record (2026 DA94) was outside the solver. The MPC comet search and near-duplicate lookup (226 positions, 10″ and 60 seconds) gave no identification. Across 6,104 position rows in 11 Skydex Roman files for this field, no position within 30 minutes fell within 36″ of ours. Poorly known or unlinked objects can still match.

The [short-arc model](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/extension/range/release) uses Roman’s JPL Horizons trajectory and includes one extra F106 detection for X014. Ranges allow a 0.20″ increase in quadrature in the fit residual. They are sensitivity tests. We invite independent orbit links or new observations. No designation or first discovery is claimed.

[AI-assisted motion review](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/review/motion) · [Orbit checks](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/review/solar) · [Detector reads](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/extension/ramps/release) · [Roman Field Notes](https://phyous.github.io/roman-1400/#shortlist)
