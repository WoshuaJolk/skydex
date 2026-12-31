---
id: canucs-dr1-tangential-magnification
name: CANUCS DR1 repeats radial values in two tangential lensing columns
short_description: "For 101,897 entries, the lower estimate of a galaxy's stretch exceeds the reported median."
claim: "In all 121,261 rows of ten CANUCS DR1 v1 photometry tables, MU_TAN_50 and MU_TAN_84 repeat their radial counterparts byte for byte. The 16th percentile exceeds the median in 101,897 of 119,232 finite rows, indicating a candidate catalog error."
claim_type: catalog audit
kind: catalog audit
uat:
  - Strong gravitational lensing
  - Galaxy clusters
moving: false
discoverer: "@Hickorychips"
discovered_date: "2026-12-31"
viewer: data-plot
identifiers:
  - "CANUCS DR1 v1 photometry"
  - "10.17909/18nv-np70"
summary_rows:
  - label: Duplicate pairs
    value: "121,261 / 121,261 rows"
  - label: Lower above median
    value: "101,897 / 119,232"
  - label: Radial or total inversions
    value: "0 / 119,232"
  - label: Above 2 in every map pairing
    value: "287 / 1,022"
    dim: "selected spectra, listed median below 2"
viewer_data:
  plot:
    made_from: {"file": "findings/code/canucs-dr1-tangential-magnification/thresholds.csv", "x": "stretch", "y": ["p16", "p50"], "log": "y"}
    mode: "scatter"
    x_label: "Tangential stretch threshold"
    y_label: "Entries above threshold"
    y_log: true
    series:
      - label: "Listed 16th percentile"
        style: points
        points:
          [[1, 101594], [1.05, 77687], [1.1, 54005], [1.15, 42192], [1.2, 34625], [1.25, 29244], [1.3, 25772], [1.35, 23267],
           [1.4, 20980], [1.45, 19038], [1.5, 17438], [1.55, 16104], [1.6, 14995], [1.65, 14019], [1.7, 13121], [1.75, 12279],
           [1.8, 11567], [1.85, 10888], [1.9, 10357], [1.95, 9834], [2, 9362], [2.05, 8960], [2.1, 8537], [2.15, 8187],
           [2.2, 7812], [2.25, 7515], [2.3, 7224], [2.35, 6933], [2.4, 6690], [2.45, 6445], [2.5, 6203], [2.55, 6010],
           [2.6, 5809], [2.65, 5609], [2.7, 5429], [2.75, 5248], [2.8, 5089], [2.85, 4948], [2.9, 4808], [2.95, 4662],
           [3, 4551], [3.05, 4425], [3.1, 4305], [3.15, 4205], [3.2, 4089], [3.25, 3992], [3.3, 3915], [3.35, 3838],
           [3.4, 3753], [3.45, 3671], [3.5, 3595], [3.55, 3511], [3.6, 3428], [3.65, 3365], [3.7, 3284], [3.75, 3217],
           [3.8, 3165], [3.85, 3116], [3.9, 3059], [3.95, 2991], [4, 2939]]
      - label: "Listed median"
        style: points
        points:
          [[1, 22830], [1.05, 15550], [1.1, 11713], [1.15, 8861], [1.2, 6848], [1.25, 5492], [1.3, 4497], [1.35, 3793],
           [1.4, 3227], [1.45, 2740], [1.5, 2328], [1.55, 2000], [1.6, 1686], [1.65, 1424], [1.7, 1231], [1.75, 1062],
           [1.8, 931], [1.85, 793], [1.9, 706], [1.95, 632], [2, 571], [2.05, 517], [2.1, 457], [2.15, 406],
           [2.2, 356], [2.25, 323], [2.3, 287], [2.35, 254], [2.4, 228], [2.45, 207], [2.5, 186], [2.55, 172],
           [2.6, 159], [2.65, 145], [2.7, 131], [2.75, 123], [2.8, 115], [2.85, 113], [2.9, 104], [2.95, 99],
           [3, 95], [3.05, 90], [3.1, 81], [3.15, 77], [3.2, 74], [3.25, 67], [3.3, 65], [3.35, 62],
           [3.4, 60], [3.45, 55], [3.5, 52], [3.55, 50], [3.6, 49], [3.65, 49], [3.7, 48], [3.75, 43],
           [3.8, 40], [3.85, 38], [3.9, 36], [3.95, 34], [4, 33]]
reproduce:
  command: "python3 findings/code/canucs-dr1-tangential-magnification/audit.py --download"
  files:
    - path: findings/code/canucs-dr1-tangential-magnification/README.md
      label: "Methods, assumptions, checks and data credits"
    - path: findings/code/canucs-dr1-tangential-magnification/prior-art.md
      label: "Prior reports and release checks"
    - path: findings/code/canucs-dr1-tangential-magnification/audit.py
      label: "Catalog audit, absolute stretch bounds and chart"
    - path: findings/code/canucs-dr1-tangential-magnification/catalog.py
      label: "Checked downloads and independent FITS byte reader"
    - path: findings/code/canucs-dr1-tangential-magnification/inputs.csv
      label: "Public photometry URLs, sizes and checksums"
    - path: findings/code/canucs-dr1-tangential-magnification/fields.csv
      label: "Byte offsets, duplicate counts and controls by field"
    - path: findings/code/canucs-dr1-tangential-magnification/counts.csv
      label: "Row counts and sample definitions by field"
    - path: findings/code/canucs-dr1-tangential-magnification/thresholds.csv
      label: "Selection counts for the interactive chart"
    - path: findings/code/canucs-dr1-tangential-magnification/example.csv
      label: "Published magnifications for three worked cases"
    - path: findings/code/canucs-dr1-tangential-magnification/bound_selection.csv
      label: "High-quality spectroscopic entries meeting the conditional bound"
    - path: findings/code/canucs-dr1-tangential-magnification/crosscheck.py
      label: "Independent readback with Astropy and CFITSIO"
    - path: findings/code/canucs-dr1-tangential-magnification/models.py
      label: "Fixed-redshift lensing tests"
    - path: findings/code/canucs-dr1-tangential-magnification/sample_maps.py
      label: "Stream and interpolate public model maps"
    - path: findings/code/canucs-dr1-tangential-magnification/ranks.py
      label: "Bounds for every matching of convergence and shear samples"
    - path: findings/code/canucs-dr1-tangential-magnification/maps.csv
      label: "Pinned 600 mas maps for five clusters and finer maps for MACS0417 and MACS1423"
    - path: findings/code/canucs-dr1-tangential-magnification/map_controls.csv
      label: "Reconstruction errors for both sample orderings"
    - path: findings/code/canucs-dr1-tangential-magnification/map_counts.csv
      label: "Pairing-independent tests by cluster and sample"
    - path: findings/code/canucs-dr1-tangential-magnification/map_selection.csv
      label: "Spectroscopic threshold test, including failures"
    - path: findings/code/canucs-dr1-tangential-magnification/map_examples.csv
      label: "Reconstructed stretches for the three worked cases"
    - path: findings/code/canucs-dr1-tangential-magnification/sampled_values.csv
      label: "Interpolated values and file dates for three cases"
    - path: findings/code/canucs-dr1-tangential-magnification/replay.py
      label: "Offline checks of the selection counts and three examples with standard Python"
    - path: findings/code/canucs-dr1-tangential-magnification/resolution.py
      label: "Matched 200 and 600 mas tests in MACS0417 and MACS1423"
    - path: findings/code/canucs-dr1-tangential-magnification/resolution.csv
      label: "Paired resolution results including negative controls"
    - path: findings/code/canucs-dr1-tangential-magnification/grid_check.py
      label: "Tests of map coverage, redshift precision and image parity"
    - path: findings/code/canucs-dr1-tangential-magnification/grid_check.csv
      label: "Control and tangential agreement, including changes of sign"
  data_inputs: "CANUCS DR1 v1, DOI 10.17909/18nv-np70. Ten CLU and NCF photometry tables at MAST and CANFAR. Optional public convergence and scalar shear maps at MAST. Direct links and SHA256 checksums in inputs.csv and maps.csv."
credit:
  observed_by: "CANUCS (JWST GTO 1208), JWST in Technicolor (GO 3362), and contributing HST and spectroscopic programs."
  measured_by: "Sarrouh, Asada et al. and the CANUCS team for DR1. Lensing models by Gledhill et al., Rihtaršič et al. and Desprez and collaborators."
  found_by: "@Hickorychips with OpenAI Codex. Codex identified the repeated fields, wrote the audit and ran the checks during a directed search of public data."
data:
  survey: "CANUCS / JWST in Technicolor"
  release: "DR1 v1 photometry and lens model products, DOI 10.17909/18nv-np70"
  usage_rules: "CC BY 4.0. Credit the survey teams, release paper and MAST DOI. Tables and sampled map values here are derived from those public products."
known_check:
  date: "2026-12-31"
  sources:
    - "MAST HLSP CANUCS, CANFAR DR1 and DR2, CANUCS pages and tutorial notebook"
    - "Sarrouh, Asada et al., ApJS 282, 3, Table 6 and MAST catalog dictionary"
    - "Crossref updates, DataCite, OpenAlex, Semantic Scholar, arXiv, Zenodo and targeted full texts"
    - "Skydex findings and follow-ups, open and closed PRs, GitHub issues and code"
  result: "No matching public report or superseding photometry table located in these checks. Earlier work identifies the example sources and models. The claim concerns one catalog issue. Private reports and unindexed material remain possible."
reported_to: "not yet"
---

## Plain-language summary

A cluster of galaxies can stretch the image of a distant galaxy into an arc. Two CANUCS columns meant to describe the stretch along an arc repeat values for the stretch across it, which can change which galaxies a researcher selects.

## Introduction

[The release paper](https://doi.org/10.3847/1538-4365/ae1611) and [catalog dictionary](https://archive.stsci.edu/hlsps/canucs/dr1/webpage/hlsp_canucs_jwst-hst_multi_v1_photometry-cat_readme.txt) define separate radial and tangential percentiles. Any entry above a threshold at the 16th percentile must also clear it at the median.

## Methods

After spotting an inversion in MACS0416, we checked the other nine [MAST tables](https://doi.org/10.17909/18nv-np70) and compared all ten with [CANFAR](https://niriss.github.io/data_release1.html) by source ID. We read the eight-byte cells at distinct offsets and verified them with Astropy and CFITSIO. We also sampled the public lens maps at fixed redshift, testing every possible convergence and shear combination for the twofold cut.

## Results

`MU_TAN_50` and `MU_TAN_84` repeat the bytes of `MU_RAD_50` and `MU_RAD_84` respectively in all 121,261 rows. Among 119,232 rows with all 12 magnification values finite, 101,897 have an inverted tangential interval and none has an inversion in the radial or total percentiles. Restricting the chart to 101,594 rows with positive values and distinct best-fit directions gives 9,362 entries above two at the lower percentile against only 571 at the median.

| [Abell 370](https://doi.org/10.3847/1538-4357/ad684a) source 2125450, z = 5.9386 | 16th | Median | 84th |
| --- | ---: | ---: | ---: |
| Published radial stretch | 1.731 | 1.755 | 1.781 |
| Published tangential stretch | 7.079 | 1.755 | 1.781 |

## Discussion

Of 1,022 entries with clean photometry, high-quality spectroscopic redshifts and listed medians below two, 287 exceed two in all 10,000 combinations of their cluster’s 0.6 arcsec maps, including 53 at z ≥ 5.

In MACS0417 and MACS1423, we paired finer maps by generation time. In 20,744 of 20,757 eligible central-field rows, this reproduces six radial and total percentiles and matches `MU_TAN_16` to the reconstructed median within one part per billion. None match the reconstructed 16th at that precision. The pairing is inferred. Check the original draws before using the three tangential percentiles for selection.
