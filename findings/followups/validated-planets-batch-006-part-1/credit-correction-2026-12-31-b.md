---
parent: validated-planets-batch-006-part-1
id: credit-correction-2026-12-31-b
title: "Correct first-listed sources for EPIC 201456770.01, EPIC 201512465.01 and EPIC 201717274.01"
kind: correction
author: "Anton Wilhelm Doos (@dlab-anton)"
date: "2026-12-31"
summary: "Corrects the first_listed_by entries in catalog.csv for EPIC 201456770.01, EPIC 201512465.01 and EPIC 201717274.01. Earlier public lists had these signals before the sources I named. No planet or number changes."
reproduce:
  files:
    - path: findings/followups/validated-planets-batch-006-part-1/code/credit-correction-2026-12-31-b/corrected_rows.csv
      label: Corrected catalog.csv rows
evidence:
  - label: Signals corrected
    value: "EPIC 201456770.01, EPIC 201512465.01 and EPIC 201717274.01"
  - label: Earlier sources count
    value: "10 after this correction"
  - label: Validation numbers
    value: "Unchanged (period, radius, FPP, and NFPP are not affected)"
---

## Credit correction

The parent page's `catalog.csv` named a later source as the first one for three more signals. That was my mistake; the first correction of today did not find them. This correction is a follow-up because the parent page does not list `@dlab-anton` in its `discoverer` field.

- **EPIC 201456770.01**: `catalog.csv` listed `Zink et al. 2021`. The earliest public list I know of is Dattilo et al. 2019 (AJ 157, 169, table 3, labelled a planet candidate).
- **EPIC 201512465.01**: `catalog.csv` listed `Crossfield et al. 2016`. The earliest public list I know of is Vanderburg et al. 2016 (ApJS 222, 14, table 1).
- **EPIC 201717274.01**: `catalog.csv` listed `Crossfield et al. 2016`. The earliest public list I know of is Vanderburg et al. 2016 (ApJS 222, 14, table 1).

With this change, the planets on the parent page that had been listed before were first listed by 10 earlier sources. No periods, transit times, depths, radii, FPP values, or NFPP values change. The corrected rows are attached in `corrected_rows.csv`.
