---
parent: tic-461757698
id: gaia-dr4-catalogue-star-4830
title: "The December catalogue also gives 33.0528 days"
kind: follow-up
author: "Fabian Juenemann (@fabian-juenemann)"
date: "2027-01-01"
summary: "The catalogue and this entry give the same eclipse cycle to the printed precision. The catalogue also suggested two similar stars on an elongated orbit."
repo: "https://doi.org/10.5281/zenodo.25637048"
evidence:
  - label: Catalogue star
    value: "4830 (Gaia DR4 5998833190887565952)"
  - label: December catalogue
    value: "33.0528 days"
  - label: Tim Lehmann, 31 December
    value: "33.0528 days"
---

## Findings

TIC 461757698 was among the [1,914 stars screened in December](https://doi.org/10.5281/zenodo.25324447). The [23 December release](https://doi.org/10.5281/zenodo.25581101) gives 33.0528 days for star 4830. The [25 December catalogue](https://doi.org/10.5281/zenodo.25637048) retains that value.

The report gives no formal error for this period. A separate search returned 33.05483 days and found support in two surveys. The catalogue analysis included Gaia, TESS and ASAS-SN, so the data overlap with the work here.

The candidate appeared in the earlier [Kostov et al. sample](https://doi.org/10.3847/1538-4365/ade2d8). Tim Lehmann measured the two eclipse durations. The later fits and the additional TESS eclipses reported by Tharindu Jayasinghe address the orbit and stellar properties beyond this period comparison.

## How to check

In [stars.csv](https://zenodo.org/records/25637048/files/stars.csv), match `source_id` as text to `5998833190887565952`. Compare `report_period_d` with `recalc_period_d`. Both the catalogue analysis and this comparison used AI assistance.
