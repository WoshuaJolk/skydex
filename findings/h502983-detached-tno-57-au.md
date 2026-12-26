---
id: h502983-detached-tno-57-au
name: "H502983 = H366757: an icy world 57 au away"
short_description: "An unlisted icy world 57 times as far out as Earth, found right where its orbit said it would be in 2013"
claim: "Two unlinked 2016 Subaru tracklets, H502983 and H366757, are one trans-Neptunian object at 56.9 au (a = 61.9 au, e = 0.40, q = 37.05 au, i = 18.5 deg). It is recovered in stacked public DECam images from 2013 to 2022, including a 12-sigma detection in autumn 2013, 0.25 arcsec from a position fixed beforehand. The link awaits review by the Minor Planet Center."
claim_type: link
status: candidate
kind: trans-Neptunian object
uat:
  - Trans-Neptunian objects
  - Detached objects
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
  epoch_mjd: 57572.01737
identifiers: ["H502983", "H366757"]
summary_rows:
  - label: Orbit
    value: "a 61.9 au · e 0.40 · q 37.05 au · i 18.5°"
    dim: "Barycentric; 95% range of a: 61.88 to 61.97 au. One lap takes about 490 years"
  - label: Distance
    value: "56.9 au in July 2016"
    dim: "57 times as far from the Sun as Earth"
  - label: Prediction test, 2013
    value: "12.0 sigma, 0.25 arcsec away"
    dim: "Best of 3,000 blank searches: 4.5 sigma"
  - label: Size
    value: "about 130 to 270 km"
    dim: "Estimate from r = 24.3; depends on how dark the surface is"
viewer_data:
  export_pill: "H502983 · an icy world 57 au away"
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
      label: "Fits one orbit to all the positions"
    - path: findings/code/h502983-detached-tno-57-au/subaru_positions.csv
      label: "14 Subaru positions, as listed in the ITF"
    - path: findings/code/h502983-detached-tno-57-au/decam_stacked_positions.csv
      label: "Stacked DECam positions (not single-exposure astrometry)"
    - path: findings/code/h502983-detached-tno-57-au/blank_searches_2013.csv
      label: "3,000 blank searches of the 2013 images"
  data_inputs: "MPC Isolated Tracklet File; DECam exposures of the Dark Energy Survey (2012B-0001), NOIRLab Astro Data Archive"
credit:
  observed_by: "Subaru Telescope observers (tracklets); Dark Energy Survey with DECam, CTIO"
  measured_by: "Subaru positions: their submitters, via the Minor Planet Center. Stacks and orbit: Harvey Yorke, with AI agents; literature search with Valyu"
  found_by: "Tracklets: the Subaru submitters. Link and recovery: Harvey Yorke"
data:
  survey: "MPC ITF (Subaru, T09); DECam (W84)"
  release: "ITF of 24 December 2026; public DECam images"
  usage_rules: "Public data; credit the Dark Energy Survey, DECam and NOIRLab"
known_check:
  date: "2026-12-24"
  sources: ["MPC distant objects (10,382 orbits)", "Dark Energy Survey list (814 objects)", "2026 discovery lists", "GitHub", "Skydex"]
  result: "Not on any list checked. The Subaru or Dark Energy Survey teams may have an unpublished identification."
reported_to: "Minor Planet Center Helpdesk, 2026-12-24, TNONSHLP-401, no answer yet"
---

## Plain-language summary

Far beyond Neptune there is a small icy world, probably 130 to 270 km across, that takes about 490 years to circle the Sun. We worked out its orbit from a few nights of public data, wrote down where it should have been in 2013, and found it there.

## Introduction

The Minor Planet Center keeps a public file of short sightings that nobody has tied to a known object. Two of them, from the Subaru telescope in July 2016, looked like the same slow, distant body.

## Methods

The object is too faint for single Dark Energy Survey images, so we added many together along possible orbits, starting with 2015 to 2017. That orbit then fixed the search area and the pass mark for autumn 2013 before those images were used. A blind check with separate code repeated the search.

## Results

| Images | Signal | Best blank search |
|---|---|---|
| 2015 to 2017 (orbit search) | 10.2 sigma | 7.9 of 3,000 |
| **2013 (predicted first)** | **12.0 sigma** | **4.5 of 3,000** |
| 2016 Sep and 2018 | 6.1 sigma | 6.15 of 3,000 |
| 2022 (separate code) | 7.2 sigma | 6.9 of 4,000 |

At its closest it comes no nearer to the Sun than 37 au, well clear of Neptune. In 151 simulated versions of its orbit over 10 million years, Neptune never locked it into a repeating pattern.

![H502983 in 17 stacked images from 2013, against 3,000 blank searches, and its orbit](findings/assets/h502983-detached-tno-57-au/figure.webp)

## Discussion

The Subaru positions alone do not fix the size of the orbit; that rests on the stacked detections. The 2016 to 2018 check is weak, and calling the object "detached" is a matter of definition, since its closest point dips to 36.7 au over time. A new image from a large telescope, or word from the Subaru or Dark Energy Survey teams, would settle it.

## Corrections
