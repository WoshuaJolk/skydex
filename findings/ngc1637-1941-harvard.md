---
id: ngc1637-1941-harvard
name: NGC 1637 field · 1941–42
short_description: A possible winter brightening recorded on glass plates from two continents
claim: Seven Harvard measurements on five nights show a possible optical transient near NGC 1637, with a defect warning on every detection.
claim_type: archival analysis
status: candidate
kind: archival optical transient candidate
uat:
- Transient sources
- Photographic photometry
- Light curves
moving: false
discoverer: Ben Church (@benvchurch)
github:
- benvchurch
discovered_date: '2026-12-22'
viewer: data-plot
images:
  cutout: findings/assets/ngc1637-1941-harvard/ma09162.webp
  cutout_label: 1941 Dec 21 · MA09162 · retained
  cutouts:
  - src: findings/assets/ngc1637-1941-harvard/ma09137.webp
    label: 1941 Dec 10 · MA09137 · comparison
  - src: findings/assets/ngc1637-1941-harvard/ma09162.webp
    label: 1941 Dec 21 · MA09162 · retained
  - src: findings/assets/ngc1637-1941-harvard/rl03896.webp
    label: 1941 Dec 22 · RL03896 · caution
  - src: findings/assets/ngc1637-1941-harvard/ma09166.webp
    label: 1941 Dec 22 · MA09166 · caution
  - src: findings/assets/ngc1637-1941-harvard/br02892.webp
    label: 1941 Dec 24 · BR02892 · retained
  - src: findings/assets/ngc1637-1941-harvard/ma09206.webp
    label: 1942 Jan 12 · MA09206 · caution
  - src: findings/assets/ngc1637-1941-harvard/br02909.webp
    label: 1942 Jan 14 · BR02909 · retained
  - src: findings/assets/ngc1637-1941-harvard/ma09694.webp
    label: 1942 Dec 07 · MA09694 · comparison
  crosshair: true
  fov_arcsec: 272
  figure: findings/assets/ngc1637-1941-harvard/sequence.webp
  figure_caption: Three Harvard plates and five nights of photometry. Every detection carries a defect warning.
coords:
  ra_deg: 70.37651
  dec_deg: -2.84682
  epoch_mjd: 30349.22615
identifiers: []
summary_rows:
- label: Retained nights
  value: '3'
  dim: of 5
- label: Approximate B
  value: 14.5–14.7
  dim: retained
- label: Defect flags
  value: 7 of 7
  dim: detections
viewer_data:
  plot:
    mode: scatter
    x_label: Days from 1941-12-21 UTC
    y_label: B-equivalent magnitude
    invert_y: true
    series:
    - label: Retained nights
      points:
      - - 0.0
        - 14.67292
        - 0.3515
      - - 2.81635
        - 14.52936
        - 0.4552
      - - 24.71473
        - 14.64415
        - 0.4525
    - label: Trailed or doubled
      points:
      - - 0.89062
        - 14.64181
        - 0.3395
      - - 21.8035
        - 14.18395
        - 0.3568
    - label: Working depth only
      points:
      - - -11.06346
        - 16.5
reproduce:
  command: python3 findings/code/ngc1637-1941-harvard/verify.py
  files:
  - path: findings/code/ngc1637-1941-harvard/README.md
    label: Methods and data access
  - path: findings/code/ngc1637-1941-harvard/calibrations.csv
    label: Calibration draws
  - path: findings/code/ngc1637-1941-harvard/lightcurve.csv
    label: Light curve and quality information
  - path: findings/code/ngc1637-1941-harvard/photometry.csv
    label: Per-plate estimates and cross-checks
  - path: findings/code/ngc1637-1941-harvard/plates.csv
    label: Cutout manifest and registration
  - path: findings/code/ngc1637-1941-harvard/recovery.csv
    label: Injection and recovery trials
  - path: findings/code/ngc1637-1941-harvard/rings.csv
    label: Measured radial profiles
  - path: findings/code/ngc1637-1941-harvard/ross.csv
    label: Ross aperture comparison
  - path: findings/code/ngc1637-1941-harvard/standards.csv
    label: Comparison stars
  - path: findings/code/ngc1637-1941-harvard/verify.py
    label: Reproduce numerical checks
  data_inputs: DASCH DR7 cutouts and plate photometry at https://dasch.cfa.harvard.edu/dr7/ using the plate IDs, centers and solution numbers in plates.csv. See README.md.
credit:
  observed_by: Harvard College Observatory plate collection, digitized by DASCH
  measured_by: DASCH DR7 and Ben Church, with OpenAI Codex assistance
  found_by: Ben Church (@benvchurch)
data:
  survey: Harvard College Observatory / DASCH
  release: DR7
  usage_rules: DASCH attribution and acknowledgments at https://dasch.cfa.harvard.edu/citing/ and in the accompanying README.
known_check:
  date: '2026-12-28'
  sources:
  - Skydex
  - Asiago / Open Supernova Catalog historical list
  - Gaia DR3
  - NED
  - AAVSO VSX
  - ALeRCE / ZTF
  - SIMBAD (unavailable)
  result: No matching historical supernova identified in the list checked. Two Gaia DR3 sources lie at 3.4″ and 5.7″ (G = 20.43 and 20.87). NED lists SSTSL2 J044130.47-025053.9 at 5.7″. The Skydex fading-star report is 51″ away. No VSX match within 20″ or ZTF alert object within 15″. SIMBAD was unavailable. Identification remains open.
reported_to: not yet
---

## Plain-language summary

A spot northeast of the center of NGC 1637 appears in Harvard photographs taken in Massachusetts and South Africa in 1941–42. It might be a temporary brightening, but the bright background makes it hard to separate a star from structure in the galaxy.

## Introduction

I searched the Harvard plates for repeated point-like changes in a survey of nearby galaxies. This position is about 52″ from the center of NGC 1637 and 51″ from the [separate fading-star candidate](https://skydex.org/vanished-stars-hendrik) reported by Hendrik. The two positions and epochs are distinct.

## Methods

I registered the scans on field stars, fit a nonlinear photographic response to six concentric rings around comparison stars with Gaia synthetic B and V magnitudes, and estimated the local background around the candidate. I combined observations by UTC date. The plot shows medians with approximate central 68% intervals from 50,000 simulations including correlated calibration, color and camera uncertainties. These conditional intervals exclude errors from a misidentified source or an incorrect galaxy model.

All seven DASCH detections at the candidate position carry [defect-filter bit 25](https://dasch.cfa.harvard.edu/data-guide/). I retained three dates after separately excluding plates whose sleeves warn of trailing or doubled images. At the marked location, an injection test using seven stars on ten quiet Metcalf images recovered 69 of 70 trials at B = 16.0–16.5. The December 10 depth is approximate.

## Results

The three retained peaks lie within 2.3″ of the adopted position. Their brightness estimates overlap, so the timing of any maximum remains unknown.

| UTC date | Harvard plates | Approximate B | Use |
|---|---|---:|---|
| 1941 Dec 10 | MA09137 | fainter than ~16.5 | Comparison |
| Dec 21 | MA09162 | 14.67 | Retained |
| Dec 22 | MA09165, RL03896, MA09166 | 14.64 | Doubled or trailed |
| Dec 24 | BR02892 | 14.53 | Retained |
| 1942 Jan 12 | MA09206 | 14.18 | Trailed |
| Jan 14 | BR02909 | 14.64 | Retained |

On December 22, two cameras recorded an excess at the same start time at Oak Ridge. The Ross plate ranks first among 49 aligned Ross images in three overlapping apertures. This check reuses a selected observation.

![Plate sequence and light curve](assets/ngc1637-1941-harvard/sequence.webp)

## Discussion

A foreground variable, blended light or a systematic response to the galaxy remains plausible. Two faint Gaia sources lie within 6″. Neither they nor a modern infrared variable have a secure link to the 1941 signal. A second December 21 scan, RL03893, could not be registered reliably.

An independent deep exposure around January 14 would be particularly valuable. I have requested Sonneberg plate SON014C005447. A blank would be informative only if stars of comparable brightness are detectable there. The source remains unclassified.
