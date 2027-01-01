---
parent: tic-362841715
id: gaia-dr4-catalogue-star-2412
title: "A 21.2343-day eclipse cycle and a possible third star in the December catalogue"
kind: follow-up
author: "Fabian Juenemann (@fabian-juenemann)"
date: "2027-01-01"
summary: "My catalogue reports the same 21.2343-day cycle and discusses a possible third star associated with the much longer Gaia orbit. The match concerns the interpretation as well as the timing."
repo: "https://doi.org/10.5281/zenodo.25637048"
evidence:
  - label: Catalogue star
    value: "2412 (Gaia DR4 5946634872788140416)"
  - label: December catalogue
    value: "21.2343 days"
  - label: Tim Lehmann, 31 December
    value: "21.2343 days"
---

## Findings

TIC 362841715 was among the [1,914 stars screened in December](https://doi.org/10.5281/zenodo.25324447). The [23 December release](https://doi.org/10.5281/zenodo.25581101) gives 21.2343 days for star 2412. The [25 December catalogue](https://doi.org/10.5281/zenodo.25637048) retains that value.

The formal period error in the report is 0.0001 days. A separate search found 21.23467 days in ASAS-SN alone. My report suggested a pair of near twins, with a possible third star on the 1,296-day orbit already published by Gaia.

The [Kostov et al. sample](https://doi.org/10.3847/1538-4365/ade2d8) already flagged a candidate. Tim Lehmann tested the eclipse location and Avi Agola added a spectroscopic and orbital analysis. The third body remains an interpretation.

## How to check

In [stars.csv](https://zenodo.org/records/25637048/files/stars.csv), match `source_id` as text to `5946634872788140416`. Compare `report_period_d` with `recalc_period_d`. Both the catalogue analysis and this comparison used AI assistance.
