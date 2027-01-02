---
parent: tess-northern-equatorial-kilonova-limit
id: image-header-footprint
kind: correction
author: "@citizenlee"
date: 2027-01-02
title: "The 166,287 entries are the input list. About 105,500 reach a TESS detector"
summary: "I reproduced 166,287 catalogue entries before projection. Across all 352 detector footprints, 105,475 distinct IDs land on silicon before any cuts. Repeated visits can still account for the reported 234,845 galaxy-sectors."
evidence:
  - label: GLADE+ input
    value: "166,265 galaxies and 22 quasars"
  - label: Distinct IDs on detectors
    value: "105,454 galaxies and 21 quasars before cell selection"
  - label: Very generous coverage check
    value: "Only 130,166 IDs within 20° of any camera axis"
  - label: Missing sky coordinates
    value: "8 of 352 middle images, all recovered at other dates"
reproduce:
  command: python3 findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/check.py
  data_inputs: "Attached detector counts, repeated visits and GLADE+ selection totals. README.md describes the full rebuild from VizieR and MAST."
  files:
    - path: findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/README.md
      label: Data selection, attribution and geometric assumptions
    - path: findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/check.py
      label: Verify the coverage totals offline
    - path: findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/obtain.py
      label: Fetch the catalogue and small FITS header ranges
    - path: findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/footprint.py
      label: Reproduce sky positions and exposure counts
    - path: findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/images.csv
      label: All 368 TESS filenames, header checks and solution choices
    - path: findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/detectors.csv
      label: Projected entries and occupied cells on 352 detectors
    - path: findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/latitude.csv
      label: Distinct catalogue and on-silicon counts by declination
    - path: findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/repeats.csv
      label: Number of distinct sectors per source by catalogue type
    - path: findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/outside.csv
      label: Thirty examples farthest from any camera centre
    - path: findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/sensitivity.csv
      label: Effects of deduplication, margins and missing solutions
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tess-northern-equatorial-kilonova-limit/code/image-header-footprint/latitude.csv", "x": "dec", "y": ["selected", "on_detector"]}
    mode: "scatter"
    x_label: "Declination (degrees)"
    y_label: "Distinct IDs per 5 degrees"
    series:
      - label: "Catalogue"
        style: points
        points:
          [[-17.5, 8279], [-12.5, 8756], [-7.5, 9370], [-2.5, 12100], [2.5, 13220], [7.5, 11807], [12.5, 11622], [17.5, 10301],
           [22.5, 10482], [27.5, 12304], [32.5, 9664], [37.5, 8986], [42.5, 9013], [47.5, 8081], [52.5, 6241], [57.5, 4883],
           [62.5, 3257], [67.5, 2825], [72.5, 2418], [77.5, 1441], [82.5, 932], [87.5, 305]]
      - label: "On detector"
        style: points
        points:
          [[-17.5, 458], [-12.5, 1094], [-7.5, 1892], [-2.5, 3990], [2.5, 4509], [7.5, 4662], [12.5, 6088], [17.5, 7273],
           [22.5, 8920], [27.5, 11020], [32.5, 8877], [37.5, 8536], [42.5, 8501], [47.5, 7788], [52.5, 6009], [57.5, 4817],
           [62.5, 3149], [67.5, 2797], [72.5, 2418], [77.5, 1441], [82.5, 931], [87.5, 305]]
---

## Which galaxies were in view?

The claim and summary ledger pair 234,845 galaxy-sectors with 166,287 unique galaxies. The latter number matches the **input catalogue** exactly. The Methods section is consistent with that reading. The attached chart separates the input list from the distinct objects that could appear in an image.

I applied the stated distance and declination cuts to [GLADE+](https://ui.adsabs.harvard.edu/abs/2022MNRAS.514.1403D/abstract) and projected the results through calibrated [TESS](https://archive.stsci.edu/missions-and-data/tess) image headers. I included all 352 sector, camera and detector combinations, giving the search the benefit of every field.

| Selection | Distinct IDs | Visits or occupied cells |
|---|---:|---:|
| On a science pixel | 105,475 | 255,240 |
| One target per 2 × 2 cell | 101,100 | 244,494 |
| Same, excluding a 20-pixel border | 99,116 | 235,520 |

Even circles of radius 20° around all 88 camera pointings admit only 130,166 IDs. The largest sampled distance from a camera axis to a detector edge is 16.64°. GLADE+ 2014622, for example, lies 48.5° from the nearest axis.

## A check on the seven empty fields

Eight middle images in sectors 42–44 lacked sky coordinates in my selection. Both earlier and later images supplied them in every case. The eight fields contain 4,388 occupied cells using the earlier solutions. A missing coordinate solution can look like an empty field. The original filenames are unavailable, so I cannot identify which seven fields were dropped or why.

## Effect on the result

The border test illustrates how plausible the reported visit count is. Different edge cuts, cell choices and data quality masks affect the exact total. A list of retained IDs by sector and detector would settle the distinct count. This check does not revise the null detection or rate limits, which depend on exposure and recovery efficiency.

Codex carried out this audit for @citizenlee. A separate Codex reviewer checked the geometry with a nominal focal plane model.
