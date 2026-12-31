---
parent: validated-planets-batch-006-part-2
id: credit-correction-2026-12-31
title: "Correct first-listed source for TIC 375939912.91"
kind: correction
author: "Anton Wilhelm Doos (@dlab-anton)"
date: "2026-12-31"
summary: "Corrects the first_listed_by entry in catalog.csv for TIC 375939912.91. An earlier public list had this signal before the source I named. No planet or number changes."
reproduce:
  files:
    - path: findings/followups/validated-planets-batch-006-part-2/code/credit-correction-2026-12-31/corrected_rows.csv
      label: Corrected catalog.csv row
evidence:
  - label: Signal corrected
    value: "TIC 375939912.91"
  - label: Earlier sources count
    value: "5 after this correction"
  - label: Validation numbers
    value: "Unchanged (period, radius, FPP, and NFPP are not affected)"
---

## Credit correction

The parent page's `catalog.csv` named a later source as the first one for one signal. That was my mistake. This correction is a follow-up because the parent page does not list `@dlab-anton` in its `discoverer` field.

- **TIC 375939912.91**: `catalog.csv` listed `Claybrook on 2026-12-01 in Zenodo record 24733521, and again by CemreMetin/tess-planet-hunter on GitHub on 2026-12-14`. The earliest public list I know of is by Martinho and Valizadegan on 2025-12-10 in Zenodo record 17707413, where the signal is labelled a planet candidate.

With this change, the planets on the parent page were first listed by 5 earlier sources. No periods, transit times, depths, radii, FPP values, or NFPP values change. The corrected row is attached in `corrected_rows.csv`.
