---
parent: validated-planets-batch-003
id: credit-correction-2026-12-31
title: "Correct first-listed sources for TOI-7727.01 and TOI-7739.01"
kind: correction
author: "Anton Wilhelm Doos (@dlab-anton)"
date: "2026-12-31"
summary: "Corrects the first_listed_by entries in catalog.csv for TOI-7727.01 and TOI-7739.01. Earlier public lists had these signals before the sources I named. No planet or number changes."
reproduce:
  files:
    - path: findings/followups/validated-planets-batch-003/code/credit-correction-2026-12-31/corrected_rows.csv
      label: Corrected catalog.csv rows
evidence:
  - label: Signals corrected
    value: "TOI-7727.01 and TOI-7739.01"
  - label: Earlier sources count
    value: "5 after this correction"
  - label: Validation numbers
    value: "Unchanged (period, radius, FPP, and NFPP are not affected)"
---

## Credit correction

The parent page's `catalog.csv` named a later source as the first one for two signals. That was my mistake. This correction is a follow-up because the parent page does not list `@dlab-anton` in its `discoverer` field.

- **TOI-7727.01**: `catalog.csv` listed `TESS project (qlp-s89-faintsearch)`. The earliest public list I know of is Lafarga and co-authors in Zenodo record 19661443 (nsfp09_table.csv, published 2026-03-25).
- **TOI-7739.01**: `catalog.csv` listed `TESS project (qlp-s89-faintsearch)`. The earliest public list I know of is Lafarga and co-authors in Zenodo record 19661443 (nsfp09_table.csv, published 2026-03-25).

With this change, the planets on the parent page that had been listed before were first listed by 5 earlier sources. No periods, transit times, depths, radii, FPP values, or NFPP values change. The corrected rows are attached in `corrected_rows.csv`.
