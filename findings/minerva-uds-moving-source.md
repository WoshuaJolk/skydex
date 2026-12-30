---
id: minerva-uds-moving-source
name: Webb catches a faint outer Solar System candidate moving within exposures
short_description: It moved 18.8″ between visits. Stacked detector reads trace a shift of just 1.5 pixels within exposures.
claim: A blind NIRCam search recovered a moving source in two visits. Early and late detector reads from 24 exposures show a consistent shift in the measured direction of motion.
claim_type: new discovery
kind: Distant Solar System object candidate
uat:
- Trans-Neptunian objects
moving: true
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: findings/assets/minerva-uds-moving-source/webb.webp
  cutout_label: Twelve NIRCam exposures from 25 July 2025, registered on the sky. Orange ticks follow the fitted path across four filters. North is up and east is left. Smoothing and a contrast stretch make the faint source visible.
  crosshair: false
  fov_arcsec: 2.32
  figure: findings/assets/minerva-uds-moving-source/reads.webp
  figure_caption: The upper panels combine 24 exposures aligned and rotated so the motion points right. Early and late pairs of detector reads are 161 seconds apart. The difference shows a loss on the left and a gain on the right. The histogram
    compares the measured direction with shifted positions.
coords:
  ra_deg: 34.28766795813262
  dec_deg: -5.139493840350228
  epoch_mjd: 60881.6566286661
identifiers:
- UDS-25A
summary_rows:
- label: Measured time span
  value: 20.26 hours
- label: Apparent speed
  value: 1.0″ per hour
- label: F140M flux
  value: 68 ± 6 nJy
- label: Fitted range
  value: About 36 au
reproduce:
  command: python3 -B findings/code/minerva-uds-moving-source/verify.py
  data_inputs: Included JWST measurements, detector motion scores, shifted controls and solar system ephemerides. The README gives MAST retrieval and raw detector replay instructions.
  files:
  - path: findings/code/minerva-uds-moving-source/README.md
    label: Methods, sources and replay instructions
  - path: findings/code/minerva-uds-moving-source/verify.py
    label: Offline numerical checks
  - path: findings/code/minerva-uds-moving-source/ramp.py
    label: Test for motion within individual exposures
  - path: findings/code/minerva-uds-moving-source/ramp.csv
    label: Fitted tracks and 24 raw motion scores
  - path: findings/code/minerva-uds-moving-source/trial.py
    label: Orbit fit with the JWST observer trajectory
  - path: findings/code/minerva-uds-moving-source/figures.py
    label: Rebuild the telescope animation and raw image stacks
  - path: findings/code/minerva-uds-moving-source/holdout_difference.csv
    label: Second visit prediction and displaced controls
  - path: findings/code/minerva-uds-moving-source/phasefit.csv
    label: Visit positions and angular rates
  - path: findings/code/minerva-uds-moving-source/centroid-strict.csv
    label: Individual exposure centroids
  - path: findings/code/minerva-uds-moving-source/acquisition.py
    label: acquisition.py
  - path: findings/code/minerva-uds-moving-source/aligned.csv
    label: aligned.csv
  - path: findings/code/minerva-uds-moving-source/all-scores.csv
    label: all-scores.csv
  - path: findings/code/minerva-uds-moving-source/blind.csv
    label: blind.csv
  - path: findings/code/minerva-uds-moving-source/cov.csv
    label: cov.csv
  - path: findings/code/minerva-uds-moving-source/detector_ledger.csv
    label: detector_ledger.csv
  - path: findings/code/minerva-uds-moving-source/digital.py
    label: digital.py
  - path: findings/code/minerva-uds-moving-source/engine.cpp
    label: engine.cpp
  - path: findings/code/minerva-uds-moving-source/ephemeris.csv
    label: ephemeris.csv
  - path: findings/code/minerva-uds-moving-source/extract.py
    label: extract.py
  - path: findings/code/minerva-uds-moving-source/first-scores.csv
    label: first-scores.csv
  - path: findings/code/minerva-uds-moving-source/fullscan.py
    label: fullscan.py
  - path: findings/code/minerva-uds-moving-source/future.csv
    label: future.csv
  - path: findings/code/minerva-uds-moving-source/getcal.py
    label: getcal.py
  - path: findings/code/minerva-uds-moving-source/gm.csv
    label: gm.csv
  - path: findings/code/minerva-uds-moving-source/holdA.py
    label: holdA.py
  - path: findings/code/minerva-uds-moving-source/holdDiffA.py
    label: holdDiffA.py
  - path: findings/code/minerva-uds-moving-source/holdout_frames.csv
    label: holdout_frames.csv
  - path: findings/code/minerva-uds-moving-source/holdout_summary.csv
    label: holdout_summary.csv
  - path: findings/code/minerva-uds-moving-source/images14.py
    label: images14.py
  - path: findings/code/minerva-uds-moving-source/jpl.csv
    label: jpl.csv
  - path: findings/code/minerva-uds-moving-source/jwfull.csv
    label: jwfull.csv
  - path: findings/code/minerva-uds-moving-source/literature.csv
    label: literature.csv
  - path: findings/code/minerva-uds-moving-source/moving-main.csv
    label: moving-main.csv
  - path: findings/code/minerva-uds-moving-source/mpc.csv
    label: mpc.csv
  - path: findings/code/minerva-uds-moving-source/orbit.py
    label: orbit.py
  - path: findings/code/minerva-uds-moving-source/physical.py
    label: physical.py
  - path: findings/code/minerva-uds-moving-source/pipeline.py
    label: pipeline.py
  - path: findings/code/minerva-uds-moving-source/plan.py
    label: plan.py
  - path: findings/code/minerva-uds-moving-source/planets.csv
    label: planets.csv
  - path: findings/code/minerva-uds-moving-source/pre.txt
    label: pre.txt
  - path: findings/code/minerva-uds-moving-source/pursue.cpp
    label: pursue.cpp
  - path: findings/code/minerva-uds-moving-source/raw-grid.csv
    label: raw-grid.csv
  - path: findings/code/minerva-uds-moving-source/raw-receipt.csv
    label: raw-receipt.csv
  - path: findings/code/minerva-uds-moving-source/raw.py
    label: raw.py
  - path: findings/code/minerva-uds-moving-source/scope.md
    label: scope.md
  - path: findings/code/minerva-uds-moving-source/search.csv
    label: search.csv
  - path: findings/code/minerva-uds-moving-source/second-scores.csv
    label: second-scores.csv
  - path: findings/code/minerva-uds-moving-source/spacious-grid.csv
    label: spacious-grid.csv
  - path: findings/code/minerva-uds-moving-source/standard-grid.csv
    label: standard-grid.csv
  - path: findings/code/minerva-uds-moving-source/sw0.csv
    label: sw0.csv
  - path: findings/code/minerva-uds-moving-source/sw1.csv
    label: sw1.csv
  - path: findings/code/minerva-uds-moving-source/tracklets.csv
    label: tracklets.csv
  - path: findings/code/minerva-uds-moving-source/upgrade.py
    label: upgrade.py
  - path: findings/code/minerva-uds-moving-source/variants.csv
    label: variants.csv
  - path: findings/code/minerva-uds-moving-source/webb_ephem.txt
    label: webb_ephem.txt
  - path: findings/code/minerva-uds-moving-source/webtwo.csv
    label: webtwo.csv
  - path: findings/code/minerva-uds-moving-source/diag.py
    label: Recheck sky proximity at the recorded epochs
  - path: findings/code/minerva-uds-moving-source/cone.csv
    label: The 21 nearby entries flagged in Skydex
  - path: findings/code/minerva-uds-moving-source/separations.csv
    label: Dated moving entry positions compared with trial trajectories
  - path: findings/code/minerva-uds-moving-source/roman-observer.csv
    label: Roman observer sample used in the comparison
  - path: findings/code/minerva-uds-moving-source/roman.csv
    label: Representative locations for 265 Roman catalog rows
  - path: findings/code/minerva-uds-moving-source/roman-distance.csv
    label: Minimum sampled separation for each Roman comparison
credit:
  observed_by: NASA, ESA and CSA, JWST GO 7814 MINERVA, PI Adam Muzzin.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe using public JWST NIRCam observations and Gaia reference stars.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: JWST NIRCam MINERVA
  release: Public GO 7814 imaging of the UKIDSS Ultra Deep Survey field on 25–26 July 2025.
  usage_rules: MAST public data products. The tables contain derived quantities, product identifiers, checksums, and JPL Horizons and DE440s ephemeris excerpts.
known_check:
  date: '2026-12-29'
  sources:
  - MPCORB
  - MPC Isolated Tracklet File
  - JPL Small-Body Database
  - Skydex
  - arXiv
  - Crossref
  - OpenAlex
  - Zenodo
  result: The nearest nominal MPCORB track missed by 537″ RMS. Skydex flagged 21 nearby articles. A coarse orbit screen found no close match among their dated moving reference positions or a further 265 Roman catalog rows. An isolated pair has
    no measured motion and a large brightness discrepancy. Identification remains open.
reported_to: not yet
---

## Plain-language summary

A point of light crossed a field of distant galaxies at about one arcsecond per hour. Webb saw it again nearly 19 hours later. Even during a five-minute exposure, its image should shift by a few detector pixels. Combining the early and late detector readings reveals that motion.

## Introduction

[MINERVA](https://www.stsci.edu/jwst/science-execution/program-information?id=7814) used Webb to study distant galaxies. We searched its public images for objects moving in the foreground. We call this source UDS-25A. Its estimated distance places it near the Kuiper belt, although the short observation arc also permits distances inside Neptune’s orbit.

## Methods

We searched the entire NIRCam A2 detector in 12 exposures on 25 July 2025. That track predicted where to look on detector B3 the next day. We tested eleven trial distances there and repeated the search at shifted sky positions. A separate full-detector search recovered the same track on B3.

We then tested the motion inside the exposures. Each image has six groups of detector readings. Subtracting the counts accumulated early from those accumulated late removes steady light. A moving source should leave two adjacent patches of opposite sign. We measured that pattern along the fitted direction and perpendicular to it.

## Results

The two visit centers are 18.78 hours apart and separated by 18.78″. In the initial second-visit aperture test, 50 of 106,310 shifted paths scored higher. After suppressing stationary sources, all 12 frames gave positive signals and the combined score exceeded all 106,351 usable comparisons.

The early and late detector intervals are 161 seconds apart. The expected shift is about 0.045″, or 1.5 pixels. The combined motion score was 9.50 along the track and 0.32 across it. The strongest of 16,964 shifted comparisons scored 4.32. Each visit separately exceeded its own controls.

Our [earlier MINERVA study](https://skydex.org/webb-nircam-false-motion) found that spots near bright stars can jump when Webb switches between B4 and B2. This source moves **within** each A2 and B3 visit. In all eight three-exposure sequences taken through a single filter, the first and last centroids differ by 0.217–0.260″ along the fitted direction and less than 0.018″ across it. Each interval lasts about 14 minutes.

## Discussion

Our [Roman-selected S107 study](https://skydex.org/roman-1400-xmm-lss-tnos#followup-r1400-s107-webb-arc) also used MINERVA, but its three Webb visits were on 20 January 2026. Those data do not enter this July 2025 result.

Webb’s changing velocity helps constrain the distance. A fit with zero radial velocity favors about 36 au from Webb. A wider search of bound trajectories gives a plausible range of 28–51 au under the adopted errors. Looser errors allow roughly 23–63 au.

The Skydex proximity check flagged 21 nearby articles. We compared the dated moving positions at their own epochs. A separate check of 265 Roman catalog rows found no sampled track closer than about 580″.

The detector checks reuse the same exposures. The shifted paths overlap and the scores are not statistical significances. We found no convincing catalog match. A third observing date is needed to establish the orbit and identity. The present data do not establish a size or dwarf planet status.
