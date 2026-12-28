---
id: h502983-detached-tno-57-au
name: "H502983 and H366757 likely trace one body 57 au away"
short_description: "A possible orbit told us where to look in images from 2013. A faint dot turned up there."
claim: "Two Subaru tracklets from 2016, H502983 and H366757, likely trace one body at 56.9 au (barycentric a = 61.9 au, e = 0.40, q = 37.05 au, i = 18.5°). In 17 stacked DECam images from autumn 2013 we found a signal about 0.25 arcsec from the prediction (S/N 12.0), with further evidence in images from 2022."
claim_type: link
status: candidate
kind: trans-Neptunian object
uat:
  - Trans-Neptunian objects
  - Kuiper belt objects
moving: true
discoverer: "Harvey Yorke (@yorkeccak), with help from Valyu and AI agents"
discovered_date: "2026-12-24"
viewer: solar-orbit
images:
  cutouts:
    - src: "findings/assets/h502983-detached-tno-57-au/on_path.webp"
      label: "17 DECam images, Sep-Nov 2013, stacked on the predicted path"
      crosshair: [0.49, 0.5]
    - src: "findings/assets/h502983-detached-tno-57-au/wrong_path.webp"
      label: "The same 17 images, stacked on a deliberately wrong path"
  crosshair: false
  figure: "findings/assets/h502983-detached-tno-57-au/figure.webp"
  figure_caption: "Left: the 2013 stack on the predicted path and a wrong one. Below: 3,000 blank searches. Right: the orbit."
coords:
  ra_deg: 347.48492
  dec_deg: 1.42539
  epoch_mjd: 57572.51737
identifiers: ["H502983", "H366757"]
summary_rows:
  - label: Orbit
    value: "a 61.9 au · e 0.40 · q 37.05 au · i 18.5°"
    dim: "Barycentric fit. With our errors, a spans 61.88 to 61.97 au at 95%. One lap takes about 490 years."
  - label: Distance
    value: "56.9 au in July 2016"
    dim: "57 times as far from the Sun as Earth"
  - label: Prediction test, 2013
    value: "S/N 12.0, 0.25 arcsec away"
    dim: "Highest S/N in 3,000 blank searches was 4.5."
  - label: Size
    value: "about 130 to 270 km"
    dim: "From r = 24.3 if the surface reflects 5% to 20% of the light."
viewer_data:
  export_pill: "H502983 and H366757 likely trace one body 57 au away"
  obs_jd: 2457573.017
  el:
    a: 61.96179
    e: 0.402235
    i: 18.50823
    node: 187.07927
    peri: 57.45359
    M0: 55.80127
    n: 0.0020221309
    epoch: 2457574.2803
reproduce:
  command: "python3 findings/code/h502983-detached-tno-57-au/fit_orbit.py"
  files:
    - path: findings/code/h502983-detached-tno-57-au/fit_orbit.py
      label: "Fits 14 Subaru and three stacked DECam positions through 2018. Calculates the best blank score and quotes the 2013 signal."
    - path: findings/code/h502983-detached-tno-57-au/subaru_positions.csv
      label: "14 Subaru positions, as listed in the ITF"
    - path: findings/code/h502983-detached-tno-57-au/decam_stacked_positions.csv
      label: "Stacked DECam positions (not single-exposure astrometry)"
    - path: findings/code/h502983-detached-tno-57-au/blank_searches_2013.csv
      label: "3,000 blank searches of the 2013 images"
  data_inputs: "MPC Isolated Tracklet File; DECam exposures of the Dark Energy Survey (2012B-0001), NOIRLab Astro Data Archive"
credit:
  observed_by: "Subaru Telescope with Hyper Suprime-Cam (images); Dark Energy Survey with DECam, CTIO"
  measured_by: "Subaru positions: very likely contributors to the COIAS citizen-science project, judging by the H numbers, via the Minor Planet Center. Stacks and orbit: Harvey Yorke, with AI agents; literature search with Valyu"
  found_by: "Tracklets: Subaru submitters, very likely COIAS contributors. Link and recovery: Harvey Yorke"
data:
  survey: "MPC ITF (Subaru, T09); DECam (W84)"
  release: "ITF of 24 December 2026; public DECam images"
  usage_rules: "Public data; credit the Dark Energy Survey, DECam and NOIRLab"
known_check:
  date: "2026-12-24"
  sources: ["MPC distant objects (10,382 orbits)", "Dark Energy Survey list (814 objects)", "2026 discovery lists", "GitHub", "Skydex"]
  result: "Not on any list checked, including the public COIAS pair lists, which may predate H502983. COIAS contributors or the Subaru or Dark Energy Survey teams may have an unpublished identification."
reported_to: "Minor Planet Center Helpdesk, 24 December 2026, TNONSHLP-401"
---

## Plain-language summary

This body far beyond Neptune appears to take about 490 years to go round the Sun. It could be 130 to 270 km across, depending on how dark it is. We wrote down where to look in the 2013 images and found a faint dot there.

## Introduction

The Minor Planet Center keeps a public file of short sightings that nobody has tied to a known object. Two of them, from the Subaru telescope in July 2016, looked like the same slow, distant body.

## Methods

We added Dark Energy Survey images along possible paths, starting with 2015 to 2017. We fixed the search area and pass mark before looking at autumn 2013. A separate blind check missed all 388 artificial objects at first. The team revised the scoring before learning which path was real. That path then came first out of 1,115 usable paths.

## Results

| Images | Signal-to-noise ratio | Highest blank score |
|---|---|---|
| 2015 to 2017 (orbit search) | 10.2 | 7.9 of 3,000 |
| **2013 (predicted first)** | **12.0** | **4.5 of 3,000** |
| September 2016 and 2018 combined | 6.1 | 6.15 of 3,000 |
| 2022 (separate code) | 7.2 | 6.9 of 4,000 |

On 27 December 2026 we took a stricter look at the same 2022 images, with fixed stars removed. On both 30 August and 1 September a faint point lies within about 0.13 arcsec of the predicted place. The 30 August image passed the test we fixed beforehand. The 1 September image failed it, because 22 of 600 empty places looked as good and the limit was 1 percent. One blind check found the body and an earlier one did not. The link is still provisional.

The closest point of the present orbit is about 37 au from the Solar System’s centre of mass. We tested only the 3:1 resonance with Neptune. None of 151 trial orbits stayed in that pattern over 10 million years.

![H502983 in 17 stacked images from 2013, against 3,000 blank searches, and its orbit](findings/assets/h502983-detached-tno-57-au/figure.webp)

## Discussion

The Subaru sightings alone leave the orbit size uncertain. The 2016 and 2018 check is weak, and whether the body counts as detached depends on the definition. Its closest point dips to 36.7 au in the simulations. A fresh measurement near a predicted spot would test the link. The original observers may already know the object.

## Corrections

27 December 2026. Moved the coordinate time forward 12 hours to MJD 57572.51737. The orbit is unchanged. Corrected the 62 au label and the scope of the Neptune test. Clarified the classification, signal scores and revised blind check. Added the likely COIAS credit for the Subaru sightings. Added the stricter 2022 test, including the night that failed and the blind check that found nothing.
