---
id: gct0495-twenty-years
parent: gct-archive-407-tnos
title: Four DECam images support a 20-year observation arc for trans-Neptunian object GCT0495
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-29'
summary: Two nights in 2020 connect CFHT observations from 2004–2007 to a possible Subaru sighting in 2024. The older data predict both Subaru positions within 0.10 arcseconds at the adopted weights.
evidence:
- label: Observation span
  value: The proposed association would extend the measured span from 1,098 to 7,329 days.
- label: DECam test
  value: All four sources fall within 0.16 arcseconds of the positions predicted from CFHT and Subaru.
- label: Subaru test
  value: The maximum offset falls from 2.73 to 0.096 arcseconds when the fit adds the two DECam nights to CFHT.
images:
  cutout: findings/followups/gct-archive-407-tnos/assets/gct0495-twenty-years/blink.webp
  cutout_label: DECam in VR alternates with an older Pan-STARRS1 r stack at each position. The upper field shows 3 January 2020 and the lower field 24 October 2020. Ticks mark predictions. Each strip spans 26.6 by 13.4 arcseconds, north up and east left.
  crosshair: false
  fov_arcsec: 26.62
  figure: findings/followups/gct-archive-407-tnos/assets/gct0495-twenty-years/residuals.webp
  figure_caption: The two DECam tests use CFHT plus Subaru. The Subaru test uses CFHT plus DECam. Subaru helped select the image fields in both directions.
reproduce:
  command: python3 -B findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/replay.py
  data_inputs: Offline checks use NumPy, pandas and the attached tables. The README explains how to rebuild the orbits and repeat the telescope image measurements.
  files:
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/GCT0495.txt
    label: G. Cerati’s original CFHT astrometry
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/README.md
    label: Sources, methods and limitations
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/figures.py
    label: Render both figures
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/held.csv
    label: Orbit tests by date and astrometric weight
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/local.py
    label: Test the nearest local peak
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/raw.csv
    label: Subaru tracklet from the MPC
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/refit.py
    label: Reconstruct all orbit fits
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/replay.py
    label: Check the evidence offline
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/retrieve.py
    label: Repeat image measurements using the archives
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/signal.csv
    label: DECam positions, controls and archive links
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/DE440.csv
    label: DE440.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/c4d_200103_035111.csv
    label: c4d_200103_035111.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/c4d_201024_070925.csv
    label: c4d_201024_070925.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/catalog.csv
    label: catalog.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/engine.cpp
    label: engine.cpp
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/geom.py
    label: geom.py
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/grid.csv
    label: grid.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/itf.csv
    label: itf.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/local.csv
    label: local.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/locals.csv
    label: locals.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/neighbors.csv
    label: neighbors.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/obscodes.txt
    label: obscodes.txt
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/peaks.csv
    label: peaks.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/prospective.csv
    label: prospective.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/ps1.txt
    label: ps1.txt
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/published.csv
    label: published.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/refgrid.csv
    label: refgrid.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/refmeasure.csv
    label: refmeasure.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/sample.py
    label: sample.py
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/solar.py
    label: solar.py
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/stats.csv
    label: stats.csv
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/test-plan.txt
    label: test-plan.txt
  - path: findings/followups/gct-archive-407-tnos/code/gct0495-twenty-years/trial.csv
    label: trial.csv
---

## Three telescopes across two decades

Gioele Cerati measured the trans-Neptunian object GCT0495 on nine nights with the Canada–France–Hawaii Telescope (CFHT). Those 22 positions span November 2004 to November 2007. The [GCT survey](https://skydex.org/gct-archive-407-tnos) and [survey paper](https://arxiv.org/abs/2611.14330) describe the broader search. The catalog lists it as a possible member of Neptune’s 3:2 resonance. I did not test that classification here.

I found two Subaru positions in the [Minor Planet Center’s isolated tracklet file](https://minorplanetcenter.net/iau/ITF/itf.txt.gz) under the label `x384825`. They are 17.21 arcseconds apart over 4.92 hours on 3 December 2024. The CFHT orbit misses them by about 2.7 arcseconds, well within its formal uncertainty at that date. Many orbits could pass that test.

## Where was GCT0495 in 2020?

I fitted the CFHT and Subaru measurements together and then examined all four selected [DECam exposures](https://astroarchive.noirlab.edu/). Two images on 3 January and two on 24 October show a source within 0.16 arcseconds of the predicted position. Older Pan-STARRS1 stacks show no comparable peak there in either r or i. The combined image response exceeds all 80 displaced tracks. That comparison measures local background structure and does not account for the wider search.

When I left Subaru out of the fit, CFHT and DECam predicted both Subaru positions within 0.0963 arcseconds at the adopted 0.30 arcsecond weights. The largest error ranges from 0.074 to 0.121 arcseconds when the assumed uncertainty changes from 0.60 to 0.15 arcseconds. With either 2020 night alone added to CFHT, the largest error stays below 0.19 arcseconds at the adopted weights.

## What remains uncertain

The Subaru match helped select the fields and center the first measurements. I repeated the centroid search around the CFHT-only predictions. Each frame contained one qualifying local peak within four arcseconds. The resulting orbit again predicts both Subaru positions within 0.10 arcseconds. The search radius and peak rule were chosen after inspecting the images. A bright neighbor affects the October field.

If the association holds, the observation arc spans 20.07 years. That duration describes the interval between measurements. The original discovery belongs to the GCT survey. The proposed linkage awaits an independently selected observation and an official identification. The archive search cannot establish priority.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
