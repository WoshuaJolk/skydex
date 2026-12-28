---
parent: roman-1400-xmm-lss-tnos
id: r1400-s107-webb-arc
title: Webb images support a 338-day observation arc for trans-Neptunian candidate R1400-S107
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-27'
summary: Roman recorded R1400-S107 over 19 hours in December 2026. A moving source in 34 Webb images from January fits the same orbit. All 29 usable images set aside for testing show a peak near the predicted position.
images:
  cutout: findings/followups/roman-1400-xmm-lss-tnos/assets/r1400-s107-webb-arc/visit002.webp
  crosshair: false
  fov_arcsec: 3.15
  cutout_label: R1400-S107 moves north across 12 Webb NIRCam exposures on 20 January 2026. Brackets follow the predicted position. North is up and east is left. The field spans 3.15 arcseconds.
  figure: findings/followups/roman-1400-xmm-lss-tnos/assets/r1400-s107-webb-arc/motion.webp
  figure_caption: Three visits on 20 January. Within each panel, red, yellow and cyan mark successive F140M exposures. The ticks show the predicted positions. The source moved 11.81 arcseconds in 10.72 hours.
evidence:
- label: Observation arc
  value: 20 January to 24 December 2026, spanning 338.223 days.
- label: Forecast test
  value: 29 of 29 usable images have nearby peaks. At the exact forecast coordinates, 18 exceed 4.5 times the image scatter.
- label: Comparison paths
  value: The strongest of 151,404 displaced paths matched three peaks.
- label: Joint orbit fit
  value: 34 Webb and 8 Roman positions give χ² = 37.0 on 78 degrees of freedom. The fitted barycentric distance is 45.47 au.
reproduce:
  command: python3 -B findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/verify.py
  data_inputs: The offline replay reads the included measurements, forecasts, controls and ephemerides. The README links the public Roman catalog, Webb images and the full reconstruction.
  files:
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/README.md
    label: Methods, caveats, archive links and regeneration commands
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/astrometry.psv
    label: 34 Webb positions and spacecraft vectors in ADES format
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/figures.py
    label: Rebuild both figures from the telescope products
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/fit.csv
    label: Roman and Webb positions with astrometric residuals
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/horizons.csv
    label: Spacecraft ephemeris samples
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/predictions.csv
    label: Sky predictions for detector tests
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/s107-ellipses.csv
    label: Nearest nominal MPCORB predictions at the two epochs
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/verify.py
    label: Offline reproduction of the orbit and control tests
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/archives.csv
    label: archives.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/bootstrap.csv
    label: bootstrap.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/color_archives.csv
    label: color_archives.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/color_positions.csv
    label: color_positions.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/color_registration.csv
    label: color_registration.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/directions.csv
    label: directions.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/display.csv
    label: display.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/distinct.py
    label: distinct.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/dynamics.py
    label: dynamics.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/earth.csv
    label: earth.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/earth_all.csv
    label: earth_all.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/experiments.csv
    label: experiments.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/extract.py
    label: extract.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/field.py
    label: field.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/field_positions.csv
    label: field_positions.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/field_scores.csv
    label: field_scores.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/forced.csv
    label: forced.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/fullscan.py
    label: fullscan.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/gaia.csv
    label: gaia.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/gm.csv
    label: gm.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/identifications.csv
    label: identifications.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/initial.csv
    label: initial.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/integrate.py
    label: integrate.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/integration.csv
    label: integration.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/itf.py
    label: itf.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/itf_nearest.csv
    label: itf_nearest.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/known.py
    label: known.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/lastnight.csv
    label: lastnight.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/lastnight.py
    label: lastnight.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/literature.csv
    label: literature.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/local_peaks.csv
    label: local_peaks.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/localnoise.csv
    label: localnoise.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/localnoise.py
    label: localnoise.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/mpc_check.csv
    label: mpc_check.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/mpc_obs.csv
    label: mpc_obs.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/mpc_receipts.csv
    label: mpc_receipts.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/neighbors.csv
    label: neighbors.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/nircam.csv
    label: nircam.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/objects.csv
    label: objects.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/omitgroups.csv
    label: omitgroups.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/omitgroups.py
    label: omitgroups.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/others.csv
    label: others.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/pairs.csv
    label: pairs.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/parallax.csv
    label: parallax.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/planets.csv
    label: planets.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/planning.py
    label: planning.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/pointings.csv
    label: pointings.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/positions.py
    label: positions.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/projections.csv
    label: projections.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/projections.py
    label: projections.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/records.py
    label: records.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/requirements.txt
    label: requirements.txt
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/roman.csv
    label: roman.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/rotations.csv
    label: rotations.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/s107-scan-input.csv
    label: s107-scan-input.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/search.csv
    label: search.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/sensitivity.csv
    label: sensitivity.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/sequences.csv
    label: sequences.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/signed.csv
    label: signed.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/signed.py
    label: signed.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/stars.csv
    label: stars.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/states.csv
    label: states.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/stress.csv
    label: stress.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/survey.py
    label: survey.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/systematics.py
    label: systematics.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/timeline.csv
    label: timeline.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/trajectory.cpp
    label: trajectory.cpp
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/translations.csv
    label: translations.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/trials.csv
    label: trials.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/visit1.csv
    label: visit1.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/webb.csv
    label: webb.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/r1400-s107-webb-arc/wrong.csv
    label: wrong.csv
---

## One moving source in two observing windows

[The Roman search by @lbillings-pixel](https://skydex.org/roman-1400-xmm-lss-tnos) identified R1400-S107 in eight positions over 19 hours. A search of the [MINERVA survey](https://arxiv.org/abs/2507.19706) found a moving source on three Webb NIRCam detectors on 20 January 2026. Its motion links the January images to the Roman observations in December. If the association holds, the observation arc spans **338.223 days**.

## Testing the predicted motion

I used the eight Roman positions and five usable Webb measurements from the first search to predict the remaining Webb positions. Two of 36 short-wave exposures had no usable pixels at the predicted location, one in the initial search and one in the test.

All 29 usable test exposures showed a peak above 4.5 times the image scatter within the search radius. That radius was 0.06 arcsecond for the interleaved exposures and 0.10 arcsecond for the two later visits. At the exact predicted pixel, all 29 scores were positive and 18 exceeded the same threshold. Registering the images against field sources raised the count to 26 in a separate check.

Bright stationary sources can outscore the moving source if we simply add up pixel brightness. Twenty-six displaced paths equaled or exceeded the uncapped sum. The decisive difference was repetition. Among 151,404 translated paths, the best matched only three nearby peaks. The translations share pixels and cannot give an independent false-alarm probability.

## What the orbit constrains

As an additional test, I combined the Roman positions with just one average Webb position. The resulting orbit predicted the January rate of motion to within 0.002 arcsecond per hour. Among 221 Roman tracks tested against the 34 Webb measurements, S107 gave the closest fit. The joint solution puts it about 45.5 astronomical units from the Solar System barycenter. Its long-term orbital classification is uncertain.

I also left out one Roman filter and visit group and one entire Webb visit at a time. In all nine combinations the largest prediction error was below 0.044 arcsecond. This tests how much each group influences the fit. The same 42 positions appear in several tests.

All three Webb visits occurred on the same day. This is a candidate precovery of the source reported by @lbillings-pixel. R1400-S107 is a local catalog identifier. The supporting files include the astrometry, failed attempts, identity checks and sky positions for future observations. No official orbit or designation is implied.

Analysis by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
