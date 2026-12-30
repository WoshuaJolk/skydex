---
parent: validated-planets-batch-003
id: credit-correction-2026-12-30
title: "Correct first-listed source for TOI-7851.01"
kind: correction
author: "Anton Wilhelm Doos (@dlab-anton)"
date: "2026-12-30"
summary: "Corrects the first_listed_by entry in catalog.csv for TOI-7851.01 from TESS project (spoc-s101-b02) to ExoFOP user salinas (community candidate), updating the page's count of earlier sources from 4 to 5."
reproduce:
  files:
    - path: findings/followups/validated-planets-batch-003/code/credit-correction-2026-12-30/corrected_rows.csv
      label: Corrected catalog.csv row for TOI-7851.01
evidence:
  - label: Signal corrected
    value: "TOI-7851.01 (TIC 73232401.01)"
  - label: Earlier sources count
    value: "4 on the parent page; 5 after this correction"
  - label: Validation numbers
    value: "Unchanged (period, radius, FPP, and NFPP are not affected)"
---

## Credit correction

The parent page and its `catalog.csv` named the wrong first source for one signal. This correction is posted as a follow-up because the parent page does not list `@dlab-anton` in its `discoverer` field.

- **TOI-7851.01** (TIC 73232401.01): `catalog.csv` listed `TESS project (spoc-s101-b02)`. The right first source is `ExoFOP user salinas (community candidate)` (no listing date recorded in `catalog.csv`).

With this change, the 16 planets on the parent page were first listed by 5 earlier sources rather than 4. No periods, transit times, depths, radii, FPP values, or NFPP values change. The corrected `catalog.csv` row is attached in `corrected_rows.csv`.
