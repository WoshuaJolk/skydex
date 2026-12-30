---
parent: validated-planets-batch-004-part-1
id: credit-correction-2026-12-30
title: "Correct first-listed sources for four planets in batch 4 (part 1)"
kind: correction
author: "Anton Wilhelm Doos (@dlab-anton)"
date: "2026-12-30"
summary: "Corrects first_listed_by in catalog.csv for TOI-2082.01, TOI-2286.01, TOI-2289.91, and TOI-4631.01 (ExoFOP user eisner and the Bayesian Exoplanets catalogue on 2026-05-19), updating the earlier-source count from 2 to 3."
reproduce:
  files:
    - path: findings/followups/validated-planets-batch-004-part-1/code/credit-correction-2026-12-30/corrected_rows.csv
      label: Corrected catalog.csv rows for TOI-2082.01, TOI-2286.01, TOI-2289.91, and TOI-4631.01
evidence:
  - label: Signals corrected
    value: "TOI-2082.01, TOI-2286.01, TOI-2289.91, TOI-4631.01"
  - label: Earlier sources count
    value: "2 on the parent page; 3 after this correction"
  - label: Validation numbers
    value: "Unchanged (period, radius, FPP, and NFPP are not affected)"
---

## Credit correction

The parent page and its `catalog.csv` named the wrong first source for four signals. This correction is posted as a follow-up because the parent page does not list `@dlab-anton` in its `discoverer` field.

- **TOI-2082.01** (TIC 160039081.01): `catalog.csv` listed `TESS project (qlp-s78-ffi)`. The right first source is `ExoFOP user eisner (community candidate)` (no listing date recorded in `catalog.csv`).
- **TOI-2286.01** (TIC 237201858.01): `catalog.csv` listed `TESS project (spoc-s14-s60-b0A-PC)`. The right first source is `ExoFOP user eisner (community candidate)` (no listing date recorded in `catalog.csv`).
- **TOI-2289.91** (TIC 82452140.91): `catalog.csv` listed `eumemic/exoplanets on GitHub on 2026-10-07, and as a planet candidate by Barbaste on 2026-11-07 in Zenodo record 24033274`. The right first source is `the Bayesian Exoplanets catalogue (Robnik, Seljak and colleagues) on 2026-05-19, and as a planet candidate by Barbaste on 2026-11-07 in Zenodo record 24033274`.
- **TOI-4631.01** (TIC 313006381.01): `catalog.csv` listed `TESS project (spoc-s14-s78-b0A-PC)`. The right first source is `ExoFOP user eisner (community candidate)` (no listing date recorded in `catalog.csv`).

With these changes, the 24 planets on the parent page were first listed by 3 earlier sources rather than 2. No periods, transit times, depths, radii, FPP values, or NFPP values change. The four corrected `catalog.csv` rows are attached in `corrected_rows.csv`.
