---
id: four-distant-worlds-roman-1400-orbits
name: "R1400-S140, S068, S117 and S067: four worlds beyond Neptune"
batch_count: 4
short_description: "Four faint worlds beyond Neptune, first seen days ago, now have orbits from images up to 13 years old"
claim: "Orbits for four trans-Neptunian candidates that @lbillings-pixel first published from Roman images. Stacked public DECam images show each one where its orbit predicts, which extends arcs of 4 to 5 days to 11-13 years. Barycentric semi-major axes are 49.79 (S140), 45.12 (S068), 47.13 (S117) and 41.56 au (S067). None matches a known object in the sources checked."
claim_type: confirmation
kind: trans-Neptunian object
uat:
  - Trans-Neptunian objects
  - Kuiper belt
  - Orbit determination
moving: true
discoverer: "@lbillings-pixel (first report); orbits and archival images by James Guillochon (@guillochon), with Claude (Anthropic)"
discovered_date: "2026-12-25"
viewer: solar-orbit
images:
  cutouts:
  - src: findings/assets/four-distant-worlds-roman-1400-orbits/s140.webp
    label: "R1400-S140 · 307 DECam images stacked, 2013-2026"
    crosshair: false
  - src: findings/assets/four-distant-worlds-roman-1400-orbits/s068.webp
    label: "R1400-S068 · 156 DECam images stacked, 2014-2025"
    crosshair: false
  - src: findings/assets/four-distant-worlds-roman-1400-orbits/s117.webp
    label: "R1400-S117 · 227 DECam images stacked, 2016-2025"
    crosshair: false
  - src: findings/assets/four-distant-worlds-roman-1400-orbits/s067.webp
    label: "R1400-S067 · 64 DECam images stacked, 2013-2024"
    crosshair: false
  fov_arcsec: 14.3
  scale_label: null
coords:
  ra_deg: 36.239676
  dec_deg: -4.832321
  epoch_mjd: 61401.62527
identifiers: ["R1400-S140", "R1400-S068", "R1400-S117", "R1400-S067"]
summary_rows:
  - label: first reported by
    value: "@lbillings-pixel, 2026-12-25"
  - label: S140
    value: "a 49.79 au, e 0.218, i 24.4 deg"
    dim: "39.0 au from the Sun; arc 13.3 years, 325 images"
  - label: S068
    value: "a 45.12 au, e 0.238, i 25.5 deg"
    dim: "35.9 au from the Sun; arc 12.1 years, 169 images"
  - label: S117
    value: "a 47.13 au, e 0.270, i 21.5 deg"
    dim: "35.2 au from the Sun; arc 11.0 years, 235 images; older images weak"
  - label: S067
    value: "a 41.56 au, e 0.113, i 18.2 deg"
    dim: "41.2 au from the Sun; arc 13.3 years, 76 images"
viewer_data:
  export_pill: "Four orbits beyond Neptune"
  orbits:
  - label: R1400-S140
    color: '#f59e0b'
    a: 49.957251
    e: 0.220786
    i: 24.378801
    node: 167.988899
    peri: 238.469184
    M0: 353.642702
    n: 0.00279130
    epoch: 2461398.80000
  - label: R1400-S068
    color: '#38bdf8'
    a: 45.171847
    e: 0.238329
    i: 25.517688
    node: 75.172421
    peri: 276.281236
    M0: 23.561127
    n: 0.00324640
    epoch: 2461398.80000
  - label: R1400-S117
    color: '#a78bfa'
    a: 47.313821
    e: 0.273198
    i: 21.494625
    node: 153.504762
    peri: 267.482803
    M0: 345.377201
    n: 0.00302846
    epoch: 2461398.80000
  - label: R1400-S067
    color: '#34d399'
    a: 41.624913
    e: 0.110933
    i: 18.203679
    node: 151.824544
    peri: 150.933645
    M0: 78.937095
    n: 0.00367007
    epoch: 2461398.80000
reproduce:
  command: python3 findings/code/four-distant-worlds-roman-1400-orbits/verify.py
  files:
    - path: findings/code/four-distant-worlds-roman-1400-orbits/verify.py
      label: Recomputes orbits and scores (Python 3, no packages, offline)
    - path: findings/code/four-distant-worlds-roman-1400-orbits/README.md
      label: What each table and script is
    - path: findings/code/four-distant-worlds-roman-1400-orbits/orbits.csv
      label: Orbital elements, errors and state vectors
    - path: findings/code/four-distant-worlds-roman-1400-orbits/older_images.csv
      label: DECam images before 2024, with position and signal-to-noise
    - path: findings/code/four-distant-worlds-roman-1400-orbits/shifted_scores.csv
      label: The same test on 1,000 shifted skies per object
    - path: findings/code/four-distant-worlds-roman-1400-orbits/planted.csv
      label: Planted objects recovered
    - path: findings/code/four-distant-worlds-roman-1400-orbits/rule.md
      label: Test rule, written before the older images were listed
  repo: null
  data_inputs: "Public DECam images (NOIRLab Astro Data Archive); public Roman WFI program 1400 positions from roman-1400-xmm-lss-tnos and its follow-up longer-roman-arcs; Gaia DR3; Legacy Surveys DR10; JPL Horizons vectors"
credit:
  observed_by: "Roman: High-Latitude Wide-Area Survey, program 1400. DECam: Dark Energy Survey (2012B-0001), Legacy Surveys (2014B-0404, 2016A-0190; Schlegel, Dey) and programs 2022A-499674 and 2024A-755342 (Shen), 2023B-184194 (Dey, Schlegel), 2024B-388081 and 2024B-763968"
  measured_by: "Claude (Anthropic), working with James Guillochon"
  found_by: "@lbillings-pixel, in Roman images"
data:
  survey: "DECam on the Blanco 4-m telescope; Roman WFI"
  release: "NOIRLab Astro Data Archive, public images of 2013 to 2026; MAST public Roman products"
  usage_rules: "Public data only"
known_check:
  date: "2026-12-28"
  sources: [Minor Planet Center distant-object orbits, Minor Planet Center Isolated Tracklet File, Skydex orbit tables]
  result: "All four were already published on Skydex as candidates without orbits (roman-1400-xmm-lss-tnos). Nothing else matches. This was not a full MPChecker search."
reported_to: "not yet"
---

## Plain-language summary

These four small worlds move beyond Neptune, 35 to 41 times farther from the Sun than Earth is. @lbillings-pixel [found them in December 2026](https://skydex.org/roman-1400-xmm-lss-tnos) with the Roman telescope, and older pictures from a telescope in Chile now show the paths they follow.

## Introduction

A few days of Roman images give a distance but no orbit. DECam has imaged this part of the sky since 2013, but these objects are too faint, at r of about 24.5, for most single DECam images.

## Methods

I added DECam images along every path the Roman positions allow, froze the best orbit, and tested it on images not yet used. The first steps are in two follow-ups: [S140, S068 and S117](https://skydex.org/roman-1400-xmm-lss-tnos#followup-decam-s140-s068-s117) in 2024-26, and [S067](https://skydex.org/roman-1400-xmm-lss-tnos#followup-decam-s067-s009) in 2013-24. New here is the same test for the first three on images from before 2024. The rule was written before those images were listed. Each score, close to a signal-to-noise ratio, had to beat 99.9 per cent of 1,000 shifted skies.

## Results

All four are found, and one orbit fits all the images of each.

| | S140 | S068 | S117 | S067 |
|---|---|---|---|---|
| **Score in older test images** | 10.5 | 14.7 | 6.0 | 7.7 |
| **Best of 1,000 shifted skies** | 5.4 | 6.3 | 5.6 | 5.7 |
| **Semi-major axis (au)** | 49.79 | 45.12 | 47.13 | 41.56 |
| **Perihelion (au)** | 38.9 | 34.4 | 34.4 | 36.9 |
| **Perihelion passage** | in 6 years | 20 years ago | in 13 years | 59 years ago |

The elements are barycentric; the 3D view uses heliocentric ones. For S140 and S068 I also left out half of the older images and predicted them from the rest. In all four cases no shifted position scored as high. With an assumed albedo of 4 to 15 per cent, the four are roughly 50 to 115 km across.

## Discussion

S117 is the weakest case before 2024, with only 11 images and a score just above the best shifted sky. Its 2024-26 images show it clearly, and its orbit hardly depends on the older ones. The orbit errors are formal, about 0.003 au or less in semi-major axis; an earlier fit of S068 moved by more than its formal error, so 0.03 au is a safer figure. I claim no resonance or class.

These are stacked signals, not positions in single images, so nothing was sent to the Minor Planet Center. The next step is measured positions, from deeper images or from stacks of single nights. Claude did the analysis and drafted this text.
