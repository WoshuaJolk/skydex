---
parent: 2025-ne552-precovery
id: ne552-palomar-2009
title: Palomar images from 2009 support the predicted path of trans-Neptunian object 2025 NE552
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-27'
summary: In 2009, Palomar recorded excess light along the predicted path on 21 of 22 nights. On 18 of 20 nights with comparison images, the same spot was brighter when NE552 was expected there. The images support a possible recovery seven years before the first DECam position.
images:
  cutout: findings/followups/2025-ne552-precovery/assets/ne552-palomar-2009/palomar.webp
  crosshair: false
  fov_arcsec: 48.0
  cutout_label: Two Palomar Transient Factory R exposures on 22 July 2009, 109 minutes apart. The brackets stay fixed around the two predictions. North is up and east is left. The smoothed images share a sky grid and color scale. This pair was chosen after inspecting the data.
  figure: findings/followups/2025-ne552-precovery/assets/ne552-palomar-2009/surveys.webp
  figure_caption: Images aligned on the predicted motion and averaged by night, with a separate brightness scale for each survey. Orange marks the predicted center. The counts compare the signal there with displaced paths.
evidence:
- label: Palomar in 2009
  value: 40 exposures on 22 nights. The stacked peak lies 0.56″ from the prediction.
- label: Same sky on other dates
  value: 18 of 20 nights favor the predicted date. None of 72 shifted paths match the mean difference.
- label: Pan-STARRS1
  value: 19 of 23 nights positive in 2009–14. The mean exceeds all 317 eligible shifted paths.
- label: ZTF
  value: 260 of 310 nights positive in 2018–25. The mean exceeds all 432 comparison paths.
reproduce:
  command: python3 -B findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/review.py
  data_inputs: Offline checks use the included PTF, PS1, ZTF and Legacy DR10 measurements. The README describes the separate orbit, image and Gaia DR3 reductions.
  files:
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/DE440.csv
    label: DE440.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/JPL.json
    label: JPL.json
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/MPC.json
    label: MPC.json
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/README.md
    label: README.md
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/aperture.csv
    label: aperture.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/assess.py
    label: assess.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/basic.csv
    label: basic.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/bigwarps.py
    label: bigwarps.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/blink.py
    label: blink.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/candidate.csv
    label: candidate.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/centroid.py
    label: centroid.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/centroid_injections.csv
    label: centroid_injections.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/centroids.csv
    label: centroids.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/clearance.csv
    label: clearance.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/downps.py
    label: downps.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/edge_tests.csv
    label: edge_tests.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/edges.py
    label: edges.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/engine.cpp
    label: engine.cpp
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/fetch.py
    label: fetch.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/figure.py
    label: figure.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/forecast.py
    label: forecast.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/gaia_stars.csv
    label: gaia_stars.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/gaiafit.py
    label: gaiafit.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/geom.py
    label: geom.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/getptf.py
    label: getptf.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/jobs.csv
    label: jobs.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/july0.csv
    label: july0.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/july1.csv
    label: july1.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/july_injections.csv
    label: july_injections.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/july_legacy.csv
    label: july_legacy.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/july_stationary.csv
    label: july_stationary.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/julycandidate.csv
    label: julycandidate.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/julycentroid.py
    label: julycentroid.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/julycentroids.csv
    label: julycentroids.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/julyfit.py
    label: julyfit.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/julypixels.py
    label: julypixels.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/julytest.py
    label: julytest.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/large.py
    label: large.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/legacy.csv
    label: legacy.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/legacy.py
    label: legacy.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/map0.csv
    label: map0.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/map1.csv
    label: map1.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/masked.csv
    label: masked.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/mpc.csv
    label: mpc.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/nearest.csv
    label: nearest.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/neighbors.py
    label: neighbors.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/nights.csv
    label: nights.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/obscodes.txt
    label: obscodes.txt
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/offgrid.csv
    label: offgrid.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/orbit.py
    label: orbit.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/paired_robustness.csv
    label: paired_robustness.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/pairs_check.csv
    label: pairs_check.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/pairs_ptf.csv
    label: pairs_ptf.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/pairs_ptf.py
    label: pairs_ptf.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/palomar_stack.csv
    label: palomar_stack.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/pan.py
    label: pan.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/peak_trials.csv
    label: peak_trials.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/peaks.csv
    label: peaks.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/positions.csv
    label: positions.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/precise.py
    label: precise.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/protocol.txt
    label: protocol.txt
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ptf_fg.csv
    label: ptf_fg.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ptf_fgtests.csv
    label: ptf_fgtests.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ptf_grid.csv
    label: ptf_grid.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ptf_scores.csv
    label: ptf_scores.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ptf_stars.csv
    label: ptf_stars.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ptf_summary.csv
    label: ptf_summary.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ptf_target.csv
    label: ptf_target.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ptflist.py
    label: ptflist.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ptfmeasure.py
    label: ptfmeasure.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ptfsky.py
    label: ptfsky.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/reduction.py
    label: reduction.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/retry.py
    label: retry.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/review.py
    label: review.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/sampleps.py
    label: sampleps.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/scores.csv
    label: scores.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/seed.py
    label: seed.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/sensitivity.csv
    label: sensitivity.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/skytest.py
    label: skytest.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/spatial.csv
    label: spatial.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/stability.py
    label: stability.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/summary.csv
    label: summary.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/trajectory.py
    label: trajectory.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/wide.csv
    label: wide.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf.py
    label: ztf.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf0.csv
    label: ztf0.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf1.csv
    label: ztf1.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf2.csv
    label: ztf2.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf3.csv
    label: ztf3.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf_collect.py
    label: ztf_collect.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf_fetch.py
    label: ztf_fetch.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf_get.py
    label: ztf_get.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf_maps.py
    label: ztf_maps.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf_measure.py
    label: ztf_measure.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf_plan.py
    label: ztf_plan.py
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf_stack.csv
    label: ztf_stack.csv
  - path: findings/followups/2025-ne552-precovery/code/ne552-palomar-2009/ztf_summary.csv
    label: ztf_summary.csv
---

## What the earlier images show

The [Minor Planet Center](https://minorplanetcenter.net/) lists 20 positions for 2025 NE552 over 427 days. [Nikhil Vinay Sharma](https://doi.org/10.5281/zenodo.25099487) identified five possible earlier positions in DECam images from 2016 to 2018. I used those 25 positions to predict where this distant object would have appeared in three other surveys. I kept the orbit fixed throughout the image tests.

## A check against background stars

A background star can make the predicted spot look bright. I measured that same spot in other Palomar images taken within seven days, when NE552 should have moved 10 to 50 arcseconds away. The predicted date gave more light on 18 of 20 comparable nights in 2009 and 27 of 31 across all years.

I repeated the comparison along 72 nearby paths. None matched the mean difference for 2009, even when I removed each date in turn from both the target and reference images. July matters. Removing that month leaves seven comparable nights in 2009, and eight displaced paths then match or exceed the result. The paths share pixels and noise, so these ranks cannot give a discovery probability.

## How far back can we trace it?

The closest look comes from two Palomar exposures on 22 July. A faint spot moves 1.68 arcseconds west in 109 minutes, close to the predicted 1.85 arcseconds. Its northward displacement differs from the forecast by 0.44 arcseconds. I chose this pair after inspection. In three Pan-STARRS1 images on 17 September, a stationary source fits slightly better over the short 13-minute interval.

The earliest Palomar images and the last catalog position are 17.19 years apart. The first night alone is weak. The evidence supports a recovery across the 2009 season, with no new individual positions submitted to the MPC. These data leave the object's diameter and dwarf planet status unresolved.

Analysis by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
