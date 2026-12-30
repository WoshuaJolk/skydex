---
parent: validated-planets-batch-007-part-3
id: toi-7822-neighbor-check
title: "Could the close neighbor cause the dips of TOI-7822.01?"
kind: follow-up
author: "David Hodge (@davidhodge)"
date: "2026-12-30"
summary: "The neighbor 5.1 arcsec away would have to lose about 81% to 86% of its TESS light. A clean Gaia visit eight minutes from predicted center found it within 1% of its usual brightness. That weighs against a deep eclipse of this star."
coords:
  ra_deg: 158.467982
  dec_deg: -42.699489
evidence:
  - label: "TESS aperture loss"
    value: "1,536 and 1,572 ppm in Sectors 100 and 110"
  - label: "Neighbor’s share of the light"
    value: "0.190% and 0.182% estimated"
  - label: "Gaia near predicted center"
    value: "0.60% fainter, typical scatter 1.70%"
reproduce:
  command: "python3 -B findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/verify.py"
  files:
    - path: findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/gaia-core.csv
      label: The numbers in the chart
    - path: findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/README.md
      label: "Method, assumptions, limitations and credits"
    - path: findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/verify.py
      label: "Repeat the main comparisons offline"
    - path: findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/inputs.csv
      label: "Public product links and SHA-256 hashes"
    - path: findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/visits.csv
      label: "Gaia timing, magnitude offsets and quality flags"
    - path: findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/field.csv
      label: "Light contributions from 38 catalog stars"
    - path: findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/events.csv
      label: "Individual dips and aperture sums"
    - path: findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/pixels.csv
      label: "Mean loss of light and two candidate profiles per pixel"
    - path: findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/sensitivity.csv
      label: "Timing window, pointing and response checks"
    - path: findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/FILES.sha256
      label: "Checksums of the reduced tables and script"
  data_inputs: "Standard Python 3.9 or newer. Reduced measurements from TESS SPOC, the TESS Input Catalog and Gaia DR4."
viewer_data:
  plot:
    made_from: {"file": "findings/followups/validated-planets-batch-007-part-3/code/toi-7822-neighbor-check/gaia-core.csv", "x": "hours", "y": ["loss_pct"], "err": "formal_pct"}
    mode: "scatter"
    x_label: "Hours from predicted mid-dip"
    y_label: "Neighbor G light lost (%)"
    highlight_x: [-0.9, 0.9]
    series:
      - label: "Neighbor G light lost (%)"
        style: points
        points:
          [[-9.847, -0.454, 0.699], [-8.549, 0.573, 1.316], [-8.072, -0.806, 1.224], [-7.918, 1.093, 0.701], [-7.206, -0.215, 1.17], [-6.772, -1.431, 1.027], [-6.141, -1.156, 1.244], [-5.178, 2.957, 1.294],
           [-3.843, 0.461, 1.04], [-2.729, -2.351, 0.785], [-2.067, -0.027, 1.462], [-1.913, -0.489, 0.604], [-0.137, 0.514, 0.519], [0.592, 2.771, 2.303], [3.93, -1.789, 1.065], [4.82, 0.118, 0.84],
           [5.051, -4.997, 2.421], [9.523, -3.059, 0.89]]
---

## A test of one possible source

Could TIC 146320239, just 5.1 arcsec from the listed target TIC 146320244, account for the dips? The [Santa Cruz Carrión screening catalog](https://doi.org/10.5281/zenodo.25446210) identifies this star as the leading alternative. Gaia measured the two stars separately. TESS collects light from both in the same aperture.

I used the [parent catalog’s times](https://github.com/WoshuaJolk/skydex/blob/a61ee2b552809cf75796445a7b0e54a9d67da09a/findings/code/validated-planets-batch-007-part-3/catalog.csv) to look for a deep fade of the neighbor. The chart shows all 18 of its Gaia G visits within ten hours of predicted center. Positive values mean fainter. Both points in the shaded interval lie close to the usual brightness.

| Minutes from center | Loss of G light | Formal flux error | Stricter screen |
| ---: | ---: | ---: | --- |
| −8.2 | 0.51% | 0.52% | Pass |
| +35.5 | 2.77% | 2.30% | Fail |

Recomputing the baseline from 57 cleaner comparison visits gives a **0.60% loss** at the first visit. The typical scatter is 1.70%. The other visit has a flagged detector. None of the bright target’s own measurements pass this stricter screen.

## How deep would an eclipse have to be?

I measured the central 1.8 hours of four dips in Sector 100 and five in Sector 110. I modeled how much light from each of 38 catalog stars falls in the selected pixels.

| TESS sector | Median aperture loss | Light from neighbor | Required loss from neighbor |
| --- | ---: | ---: | ---: |
| 100 | 0.154% | 0.190% | 81% |
| 110 | 0.157% | 0.182% | 86% |

Even counting all the neighbor’s light and ignoring other contaminants gives required losses of roughly 47% and 49% at these catalog magnitudes. In both sectors the average image of missing light fits the listed target better, although the difference is small in Sector 100.

A stable eclipse that deep in both bands is hard to reconcile with the Gaia visit. The two instruments cover different wavelengths and the Gaia observations came years earlier. Timing variations, blending and the assumed light contributions matter. This test cannot exclude an unresolved source, identify the host uniquely or establish that the object is a planet.

Analysis by David Hodge with Skyhunt and OpenAI Codex, using public ESA Gaia DR4 and NASA TESS observations. Credit to [Salinas et al.](https://doi.org/10.1093/mnras/staf347) for the earlier detection and Anton Wilhelm Doos for the published timing fit.
