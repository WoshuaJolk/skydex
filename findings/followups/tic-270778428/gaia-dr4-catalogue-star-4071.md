---
parent: tic-270778428
id: gaia-dr4-catalogue-star-4071
title: "Earlier Gaia and ASAS-SN estimate of the 25.42-day cycle"
kind: follow-up
author: "Fabian Juenemann (@fabian-juenemann)"
date: "2027-01-01"
summary: "My December catalogue reports a 25.42058-day cycle with a formal uncertainty of 0.00005 days. The 25.42061 days in this entry differ by 2.6 seconds."
repo: "https://doi.org/10.5281/zenodo.25637048"
evidence:
  - label: Catalogue star
    value: "4071 (Gaia DR4 6072976936428998400)"
  - label: December catalogue
    value: "25.42058 days"
  - label: Tim Lehmann, 31 December
    value: "25.42061 days"
---

## Findings

TIC 270778428 was among the [1,914 stars screened in December](https://doi.org/10.5281/zenodo.25324447). The [23 December release](https://doi.org/10.5281/zenodo.25581101) gives 25.42058 days for star 4071. The [25 December catalogue](https://doi.org/10.5281/zenodo.25637048) retains that value.

The December report interpreted the dips as eclipses in a pair of similar stars on an elongated orbit. A separate period search using ASAS-SN gave 25.41906 days. The 2.6-second difference above compares the published report values, not the uncertainty of the entire analysis.

The [Kostov et al. sample](https://doi.org/10.3847/1538-4365/ade2d8) already included a candidate near this position. Tim Lehmann measured both eclipse sequences in TESS. His timing and the subsequent spectroscopic follow-up add information beyond my catalogue.

## How to check

In [stars.csv](https://zenodo.org/records/25637048/files/stars.csv), match `source_id` as text to `6072976936428998400`. Compare `report_period_d` with `recalc_period_d`. Both the catalogue analysis and this comparison used AI assistance.
