---
parent: harvard-plate-colours
id: tycho-scan-audit
title: A direct scan check supports the colour response of 99 Harvard plates
kind: follow-up
author: "@citizenlee"
date: 2027-01-02
summary: "Of 329 open cases, 99 scans support Chen’s broad colour estimate under conservative checks. In 51 of them the earlier Gaia test was inconclusive. Eight glass inscriptions clearly conflict with the archive ID."
evidence:
  - label: Provisional
    value: "53 of 166 retained"
  - label: Disputed
    value: "46 of 163 retained"
  - label: Scan response
    value: "52 blue-like and 47 sensitive to longer wavelengths"
  - label: Shifted positions
    value: "0 of 325 reached the correlation threshold"
  - label: Historical filter
    value: "Unresolved in every case"
reproduce:
  command: python3 findings/followups/harvard-plate-colours/code/tycho-scan-audit/audit.py
  data_inputs: "StarGlass default 16x mosaics and plate photos, PHaEDRA, Tycho-2 via HEASARC and Chen’s published tables, checked 2027-01-02. See README.md for the full pixel rerun."
  files:
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/audit.py
      label: Offline checks and per-plate decisions
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/response.py
      label: Aperture and matched-pair photometry
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/repeat.py
      label: Public scan retrieval and measurement verification
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/targets.csv
      label: All 329 cases and exclusion reasons
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/controls.csv
      label: Comparison outcomes
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/measurements.csv
      label: Spatial, aperture and shifted-position tests
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/inputs.csv
      label: Sample, dates and scan checksums
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/notebooks.csv
      label: PHaEDRA page index
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/glass.csv
      label: Glass inscriptions and source photographs
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/response-chart.csv
      label: Chart values by plate
    - path: findings/followups/harvard-plate-colours/code/tycho-scan-audit/README.md
      label: Methods, limitations and instructions
viewer_data:
  plot:
    made_from: {"file": "findings/followups/harvard-plate-colours/code/tycho-scan-audit/response-chart.csv", "x": "k", "y": ["blue_pct"], "by": "set"}
    mode: "scatter"
    x_label: "Colour coefficient k"
    y_label: "Bluer star stronger (%)"
    series:
      - label: "Held open"
        style: points
        points:
          [[1.35, 48.4], [1.05, 76.1], [-0.15, 9.4], [0.45, 47.8], [-0.25, 16], [-0.05, 16.1], [-0.05, 18.4], [-0.1, 33.3],
           [0, 15.3], [-0.05, 17.6], [-0.15, 18.2], [-0.1, 13], [0.1, 15.1], [-0.1, 13.2], [0.95, 77.8], [0.9, 90.2],
           [0.05, 5.7], [1.1, 83.5], [0, 1.8], [0.85, 81], [0, 14.8], [-0.1, 11.1], [-0.05, 14.9], [-0.2, 12],
           [0, 20.8], [0.8, 81.6], [0.9, 78.2], [0.9, 86.5], [0.9, 77], [-0.15, 19], [0.65, 68.3], [0.65, 70.5],
           [0.65, 69.3], [0.6, 75.4], [1.3, 77.9], [1.4, 67.8], [1.55, 76.9], [1.2, 81.3], [0.6, 53.3], [0.9, 85.1],
           [0, 20.2], [0.35, 27.7], [0.4, 30.8], [0.75, 78.3], [0.35, 21.5], [0.8, 80.1], [1, 75.5], [0.5, 43],
           [0.45, 46.4], [0.55, 59.7], [0.6, 68.5], [0.45, 49.4], [0.9, 84.3], [-0.35, 9.1], [0.1, 13.5], [-0.25, 8.9],
           [0.05, 6.6], [0.9, 82.1], [0.85, 81.8], [0.8, 79], [0.85, 81.3], [0.75, 73.6], [0.8, 83], [0.8, 73.9],
           [0.8, 84.4], [0.95, 77.1], [0.85, 74.7], [0.75, 78.2], [0.7, 75.5], [0.75, 76.7], [0.9, 80.8], [0.85, 77.8],
           [0.85, 80.8], [0.95, 84.3], [1.1, 92.1], [0.95, 79], [0.85, 75.6], [0.75, 71.5], [1.05, 83.8], [0.65, 70.9],
           [0.85, 69.5]]
      - label: "Blue-like"
        style: points
        points:
          [[1.2, 70.2], [1.15, 78.1], [1.25, 78.4], [0.8, 77.8], [0.85, 69.9], [1.3, 96.8], [1.15, 90.1], [0.8, 83.9],
           [0.8, 85.2], [0.85, 77.3], [0.85, 77], [0.8, 78.5], [0.85, 84.4], [0.7, 81], [0.9, 77.8], [0.8, 73.9],
           [0.7, 70.9], [0.75, 73.5], [0.75, 74], [0.7, 70.2], [0.75, 69.5], [0.8, 76.6], [0.85, 69.8], [0.75, 64],
           [0.9, 73], [1.15, 87.1], [0.8, 85.1], [0.75, 72.8], [0.7, 80.7], [1, 69.8], [0.8, 78.2], [0.85, 89.7],
           [0.9, 90], [0.95, 87.4], [0.9, 83.1], [1.45, 98.4], [1.3, 87.4], [1, 85.3], [0.95, 87.4], [0.95, 82.7],
           [0.9, 79.6], [0.95, 81.9], [0.95, 75.7], [0.9, 77.6], [0.85, 78.3], [0.85, 81.8], [0.8, 76.8], [0.85, 73.3],
           [0.7, 74.3], [0.8, 84.3], [0.75, 70.4], [0.8, 71.4]]
      - label: "Longer wavelengths"
        style: points
        points:
          [[-0.35, 20], [-0.1, 17.4], [-0.05, 14.6], [0.1, 19.9], [0.15, 19.6], [0.1, 17.6], [-0.15, 10.7], [-0.05, 8.1],
           [-0.2, 7.3], [0.05, 10.2], [-0.05, 14.8], [-0.05, 16.2], [-0.05, 16.2], [-0.05, 11], [-0.05, 19.4], [0.05, 13.5],
           [-0.05, 10.6], [-0.1, 15], [-0.2, 14.8], [-0.1, 13.5], [-0.05, 18.3], [-0.15, 13.6], [-0.2, 14.7], [-0.05, 15.4],
           [-0.1, 13.5], [-0.15, 12.2], [-0.15, 13.5], [-0.05, 14.1], [0, 14.2], [0, 14.8], [0.05, 17.2], [-0.05, 16],
           [0.25, 18.2], [0.15, 18.5], [-0.5, 15.3], [-0.5, 14.3], [-0.45, 13.5], [-0.5, 14.2], [-0.45, 14.3], [-0.45, 14.5],
           [-0.25, 14.9], [-0.05, 3.2], [0.1, 7.5], [0.05, 4.4], [0, 3.9], [0.05, 12.3], [-0.35, 7.9]]
---

## What the scans show

For 99 of Elijah Chen’s 329 provisional or disputed plates, the stars support the proposed broad colour response. The result narrows how to interpret those images. It leaves the physical filter and any catalogue change open.

## Test

I measured star brightness directly on Harvard’s binned scans using [Tycho-2](https://heasarc.gsfc.nasa.gov/W3Browse/star-catalog/tycho2.html). I ranked sky-subtracted signals against a mixture of visual and blue magnitudes. On the chart, k near 1 favours blue and k near 0 favours visual light. The vertical axis shows how often the bluer star in a matched pair has a stronger image. The plot includes scans with rank correlation at least 0.60 and at least 20 pairs.

The primary test required agreement across halves, aperture sizes and spatial resamples. It passed 165 scans. None of 325 shifted-position tests reached the correlation threshold. After inspecting those results, I added neighbour and matched-pair checks and held out uncertain identities, discrepant dates and multiple exposure entries. The two methods share stars and glass.

## Results and limits

All 99 retained scans agree with Chen’s initial direction, including 51 where the Gaia check was inconclusive. The remaining 230 stay open. Of 122 comparison plates and 56 additional envelope-backed corrections, 33 and 23 respectively passed all cuts, with no opposite classifications. These selected samples cannot establish an archive-wide error rate.

The distinction matters for [MC 11037](https://starglass.cfa.harvard.edu/plate/mc11037). Its scan favours blue (k = 0.90, 81 of 90 pairs), yet Hannah S. Locke’s [notebook page](https://static.adsabs.harvard.edu/static/phaedra/phaedra1024/0001024.103.jpg) bears a YELLOW stamp. The observing log could explain what that label meant.

For all nine provisional cases where Chen identified another plate’s jacket, I examined the separate glass photographs with those readings known. Eight show the other number clearly and one is tentative. For [IR 20020](https://starglass.cfa.harvard.edu/plate/ir20020), even the FITS header reads IR 7043. Check the archive associations before assigning a colour to those IDs.

The attached files credit the Harvard College Observatory, DASCH, PHaEDRA and Tycho-2 teams. Codex performed the analysis and a second Codex reviewer tested it with matched pairs.
