---
parent: roman-1400-xmm-lss-tnos
id: s084-909-day-arc
title: Archival images give Roman candidate R1400-S084 a 909-day observation arc
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-27'
summary: A candidate trans-Neptunian object seen by Roman over 1.89 days also appears in archival DECam and VST images. The fitted arc runs from June 2024 to December 2026. A 2023 test fell short.
images:
  cutout: findings/followups/roman-1400-xmm-lss-tnos/assets/s084-909-day-arc/roman.webp
  crosshair: false
  fov_arcsec: 9.17
  cutout_label: Four Roman WFI exposures on 23 December 2026. Brackets follow R1400-S084. North is up and east is left.
  figure: findings/followups/roman-1400-xmm-lss-tnos/assets/s084-909-day-arc/decam.webp
  figure_caption: DECam stacks aligned on the predicted positions and compared with the same sky on other dates. The 2025 search and 2024 test are shown separately.
evidence:
- label: Fitted arc
  value: 29 June 2024 to 25 December 2026, spanning 909.18 days.
- label: DECam forecast
  value: 20 of 21 positive nights in 2024. The fixed score of 11.08 exceeds all 2,776 absolute controls.
- label: VST check
  value: 15 positive measurements in 17 usable images across five nights.
- label: Orbit
  value: Barycentric distance 51.86 au and semimajor axis 46.23 au. The 2023 positions are excluded.
reproduce:
  command: python3 -B findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/replay.py
  files:
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/replay.py
    label: Start here for the offline replay
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/README.md
    label: Results, limitations and checks
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/METHODS.md
    label: Image methods and public archive commands
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/verify.py
    label: Confirm the DECam forecast and control results
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/rebuild.py
    label: Retrieve verified detector files from NOIRLab
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/gallery.py
    label: Rebuild the DECam animation
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_gallery.py
    label: Rebuild the Roman animation
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_verify.py
    label: Repeat the VST test
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/requirements.txt
    label: Tested Python versions
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/dynamics.py
    label: dynamics.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/fit.py
    label: fit.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/flux.py
    label: flux.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/gaia.csv
    label: gaia.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/integrate.py
    label: integrate.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/itf.py
    label: itf.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/known.py
    label: known.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/lastnight.py
    label: lastnight.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/late/translated.csv
    label: late/translated.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/mpc_check.csv
    label: mpc_check.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_ast.py
    label: omega_ast.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_cache.py
    label: omega_cache.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_data/matched-stars.csv
    label: omega_data/matched-stars.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_data/rank.csv
    label: omega_data/rank.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_off.py
    label: omega_off.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_rebuild.py
    label: omega_rebuild.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_score.py
    label: omega_score.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_source.py
    label: omega_source.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_stationary.py
    label: omega_stationary.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/omega_zp.py
    label: omega_zp.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/planets.csv
    label: planets.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/projection.py
    label: projection.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/records.py
    label: records.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/samefield.py
    label: samefield.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/samples/image-000.csv
    label: samples/image-000.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/samples/image-032.csv
    label: samples/image-032.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/samples/image-064.csv
    label: samples/image-064.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/samples/psf-000.csv
    label: samples/psf-000.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/samples/psf-032.csv
    label: samples/psf-032.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/search/pca_draws.csv
    label: search/pca_draws.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/search/translated.csv
    label: search/translated.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/search.py
    label: search.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/sections-0.json
    label: sections-0.json
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/sections-1.json
    label: sections-1.json
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/sections-2.json
    label: sections-2.json
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/stack.cpp
    label: stack.cpp
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/star_fields.csv
    label: star_fields.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/stress.py
    label: stress.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/test2023/translated.csv
    label: test2023/translated.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/test2024/translated.csv
    label: test2024/translated.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_aperture.py
    label: wfi_aperture.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_calibrate.py
    label: wfi_calibrate.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_color.py
    label: wfi_color.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_cross.py
    label: wfi_cross.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_data/S084-paired-f213-translations.csv
    label: wfi_data/S084-paired-f213-translations.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_data/S084-zeropoints.csv
    label: wfi_data/S084-zeropoints.csv
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_forecast.py
    label: wfi_forecast.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_measure.py
    label: wfi_measure.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_pair.py
    label: wfi_pair.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_source.py
    label: wfi_source.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_transform.py
    label: wfi_transform.py
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/s084-909-day-arc/wfi_verify.py
    label: wfi_verify.py
  data_inputs: Public Roman program 1400, DECam instcal, ESO VST OmegaCAM, Gaia DR3, PS1 DR2, MPC, JPL
---

The [Roman XMM-LSS catalog by @lbillings-pixel with Claude](https://skydex.org/roman-1400-xmm-lss-tnos) lists 17 positions of this candidate trans-Neptunian object over 1.89 days. A source moving along the predicted path in independent ground-based images supports a much longer link, from 29 June 2024 to 25 December 2026.

The search combined the 17 positions with two more Roman F129 detections from the parent study’s test pass. In 32 archival DECam exposures from 2025 I searched 11.26 million trajectories. That many trials make a chance peak a concern. I used the 2025 images to fit the trajectory and reserved the 2024 images for a test at fixed positions.

**The signal repeated on two telescopes.** In 44 DECam images from 2024, 20 of 21 nights gave positive measurements. The score was 11.08. Among 2,776 nearby translated tracks, the largest absolute score was 4.95. Measuring the same sky positions on other dates and subtracting that light gave 8.25, versus a maximum of 3.68 in 1,711 comparisons. VST/OmegaCAM independently gave 6.43 versus 4.84 in 1,233 controls. Two of 19 VST exposures failed quality checks. These scores compare positions in the data and have no Gaussian significance assigned.

**An earlier season fell short.** The 2023 DECam test scored 4.97, below the 5.5 threshold and the largest control of 5.38. I excluded those images from the fitted arc.

The favored solution uses 19 Roman positions and 74 DECam image patches. It puts the object about 51.86 au from the Solar System barycenter, with semimajor axis about 46.23 au and perihelion about 35.98 au. Dropping individual DECam nights gives a semimajor-axis jackknife uncertainty of 0.024 au. Changing the background treatment moves the estimate by up to 0.07 au.

A further check used four Roman F213 exposures on 26 December. The forecast moved 6.19 arcseconds in five hours. Both pairs gave positive signals after subtraction of the opposite epoch. The estimated flux was 468 ± 71 nJy. These measurements were kept outside the orbital fit.

The original candidate credit belongs to @lbillings-pixel. The identification remains provisional. The observations span 909 days in the fitted sample. The orbital period would be centuries. No official designation, diameter or composition is inferred.

Analysis by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
