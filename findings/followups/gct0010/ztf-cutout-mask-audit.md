---
parent: gct0010
id: ztf-cutout-mask-audit
title: "Missing pixels in 48 of 90 ZTF difference cutouts change the GCT0010 comparison"
kind: follow-up
author: "Christian Bolivar (@cbolivarmedia-source)"
date: "2026-12-31"
summary: "Full ZTF quadrants mark 138,110 pixels as missing that appear numeric in the cutouts. Applying the same quality rules retains 68 exposures. The target beats all controls (4.69 vs 2.59) but falls short of the study’s threshold of 5."
evidence:
  - label: Matched data
    value: "All 180 cutout hashes match the earlier study. All 1,709,167 finite difference pixels match the full images exactly."
  - label: Change in exposure selection
    value: "21 exposures exceed the bad area limit and one more fails grid coverage. Using just the remaining 68 original cutouts gives 4.68."
  - label: Northern and southern controls
    value: "The negative counts change from 126 and 56 to 66 and 66, out of 126 per strip."
reproduce:
  command: python3 findings/followups/gct0010/code/ztf-cutout-mask-audit/audit.py
  files:
    - path: findings/followups/gct0010/code/ztf-cutout-mask-audit/audit.py
      label: Offline replay with optional one-pair and all-image checks
    - path: findings/followups/gct0010/code/ztf-cutout-mask-audit/checks.csv
      label: Archive hashes, footprint offsets, pixel counts and exposure decisions
    - path: findings/followups/gct0010/code/ztf-cutout-mask-audit/parent.csv
      label: Remeasured target and control responses on retained exposures
    - path: findings/followups/gct0010/code/ztf-cutout-mask-audit/summary.csv
      label: Pooled scores and date, filter and field tests
    - path: findings/followups/gct0010/code/ztf-cutout-mask-audit/paths.csv
      label: Target and 436 comparison paths in grid order
    - path: findings/followups/gct0010/code/ztf-cutout-mask-audit/profiles.csv
      label: Median control score by northward offset
  data_inputs: "Li's neighboring gct0010-ztf-90-exposures tables and receipts at e1bf91a. With --images, NASA/IPAC IRSA ZTF science and difference cutouts plus full difference quadrants. Dependencies and file checksums are in audit.py."
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gct0010/code/ztf-cutout-mask-audit/profiles.csv", "x": "north_arcsec", "line": ["cutout", "common", "parent"]}
    mode: "scatter"
    x_label: "Offset north (arcsec)"
    y_label: "Median signed control score"
    series:
      - label: "Original 90 cutouts"
        style: line
        points:
          [[-45, 0.012], [-40.5, 0.313], [-36, 0.258], [-31.5, 0.218], [-27, 0.065], [-22.5, 0.016], [-18, 0.483], [-13.5, -0.096],
           [-9, 0.266], [-4.5, 0.429], [0, -0.053], [4.5, 0.512], [9, 0.092], [13.5, 0.41], [18, -0.314], [22.5, -1.804],
           [27, -1.933], [31.5, -3.44], [36, -3.769], [40.5, -4.823], [45, -4.839]]
      - label: "Retained 68 cutouts"
        style: line
        points:
          [[-45, -0.525], [-40.5, 0.067], [-36, -0.105], [-31.5, -0.171], [-27, -0.365], [-22.5, -0.146], [-18, 0.42], [-13.5, -0.183],
           [-9, -0.113], [-4.5, 0.418], [0, -0.417], [4.5, 0.352], [9, -0.471], [13.5, 0.265], [18, -0.055], [22.5, -0.417],
           [27, 0.272], [31.5, -0.386], [36, -0.212], [40.5, -0.62], [45, -0.093]]
      - label: "Full images, same 68"
        style: line
        points:
          [[-45, -0.558], [-40.5, 0.033], [-36, -0.124], [-31.5, -0.214], [-27, -0.377], [-22.5, -0.16], [-18, 0.396], [-13.5, -0.172],
           [-9, -0.101], [-4.5, 0.391], [0, -0.451], [4.5, 0.312], [9, -0.504], [13.5, 0.226], [18, -0.116], [22.5, -0.364],
           [27, 0.508], [31.5, -0.027], [36, -0.18], [40.5, -0.514], [45, 0.158]]
---

## Findings

In [Wentao Li’s 90-exposure study](https://skydex.org/gct0010#followup-gct0010-ztf-90-exposures), four comparison paths beat the GCT0010 prediction in absolute difference-image score. All four are negative and 36–45 arcsec north of the prediction. A wider strip at 22.5–45 arcsec north has 126 negative scores out of 126, versus 56 in the mirror strip south. These strips were chosen after inspecting the map.

All 90 science cutouts and 90 reference-subtracted cutouts match Li’s SHA-256 receipts. Repeating the fixed-track calculation reproduces the target and control responses. The comparison uses the same footprint in each full compressed difference quadrant. The FITS reference pixels locate each crop. All 437 sky positions agree within 0.0001 pixel. Astropy and fitsio agree on the extracted arrays.

Across 48 cutouts, **138,110** positions marked missing in the full files have finite negative values in the cutouts. All pass the absolute-value limit of 100,000. The remaining 1,709,167 pixels agree exactly. For instance, in exposure `20260816468241`, 8,929 of 20,592 positions change from missing to near −11,767. This comparison identifies a difference between products without locating its cause.

## What changes the score?

Keeping the published rules, 21 full-image footprints exceed 10% invalid area and one more falls below 80% grid coverage after masking. Ten exclusions are in field 604 and twelve in 605.

| Difference input | Exposures | UTC dates | Target | Largest absolute control | Negative north / south |
|---|---:|---:|---:|---:|---:|
| Original cutouts | 90 | 43 | 5.70 | 6.40 | 126 / 56 |
| Same cutouts restricted to retained exposures | 68 | 39 | 4.68 | 3.08 | 73 / 66 |
| Full images on the retained footprints | 68 | 39 | 4.69 | 2.59 | 66 / 66 |

Most of the change in target score comes from which exposures survive. The chart shows row medians excluding the target. All 436 controls remain in the pooled comparisons. The tables also show results by filter, by field and with each month omitted in turn. Among 23 original pairs matched on date and filter, 1 control in field 604 and 97 in field 605 equal or exceed the absolute target score.

Li’s screen requires at least eight dates, 70% positive dates, a score above 5 and a win over every absolute control. The full-image result wins on rank with 32 positive dates out of 39 but misses the score threshold. The science result remains 6.18 against 3.41. Both reductions share exposures. These scores are descriptive and establish no independent recovery or new orbit.

## Reproduction and credit

The default command checks the tables offline. Append `--example` to verify the August pair or `--images` for the full image replay. Use full quadrant masks when testing new epochs.

Gioele Cerati reported GCT0010. This audit builds on [Li’s code and tables](https://github.com/dexes-org/skydex/tree/e1bf91a2a091330a5988f96dfca46217796e5e19/findings/followups/gct0010/code/gct0010-ztf-90-exposures) and Zwicky Transient Facility data from [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html). OpenAI Codex performed the analysis and drafted this follow-up at Christian Bolivar’s request. New text and tables are licensed under CC BY 4.0 and code under MIT.
