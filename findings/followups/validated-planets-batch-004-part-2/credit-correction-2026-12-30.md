---
parent: validated-planets-batch-004-part-2
id: credit-correction-2026-12-30
title: "Correct first-listed sources for five planets in batch 4 (part 2)"
kind: correction
author: "Anton Wilhelm Doos (@dlab-anton)"
date: "2026-12-30"
summary: "Corrects first_listed_by in catalog.csv for TOI-5504.91, TOI-5655.01, TOI-5819.01, TOI-6059.01, and TOI-6648.01 (Bayesian Exoplanets catalogue on 2026-05-19 and ExoFOP users holstkristiansen, wzhou, and rrodrigues), raising earlier sources from 3 to 6."
reproduce:
  files:
    - path: findings/followups/validated-planets-batch-004-part-2/code/credit-correction-2026-12-30/corrected_rows.csv
      label: Corrected catalog.csv rows for TOI-5504.91, TOI-5655.01, TOI-5819.01, TOI-6059.01, and TOI-6648.01
evidence:
  - label: Signals corrected
    value: "TOI-5504.91, TOI-5655.01, TOI-5819.01, TOI-6059.01, TOI-6648.01"
  - label: Earlier sources count
    value: "3 on the parent page; 6 after this correction"
  - label: Validation numbers
    value: "Unchanged (period, radius, FPP, and NFPP are not affected)"
---

## Credit correction

The parent page and its `catalog.csv` named the wrong first source for five signals. This correction is posted as a follow-up because the parent page does not list `@dlab-anton` in its `discoverer` field.

- **TOI-5504.91** (TIC 95079513.91): `catalog.csv` listed `Brown on 2026-10-12 in Zenodo record 23297362, as too weak, and by Daniel on 2026-12-14 in Zenodo record 25210788, as possible`. The right first source is `the Bayesian Exoplanets catalogue (Robnik, Seljak and colleagues) on 2026-05-19, and by Brown on 2026-10-12 in Zenodo record 23297362, as too weak`.
- **TOI-5655.01** (TIC 282940781.01): `catalog.csv` listed `TESS project (qlp-s50-faintsearch)`. The right first source is `ExoFOP user holstkristiansen (community candidate)` (no listing date recorded in `catalog.csv`).
- **TOI-5819.01** (TIC 330218897.01): `catalog.csv` listed `TESS project (spoc-s55-b02)`. The right first source is `ExoFOP user wzhou (community candidate)` (no listing date recorded in `catalog.csv`).
- **TOI-6059.01** (TIC 321578632.01): `catalog.csv` listed `TESS project (qlp-s59-ffi)`. The right first source is `ExoFOP user wzhou (community candidate)` (no listing date recorded in `catalog.csv`).
- **TOI-6648.01** (TIC 440150441.01): `catalog.csv` listed `TESS project (qlp-s57-ffi)`. The right first source is `ExoFOP user rrodrigues (community candidate)` (no listing date recorded in `catalog.csv`).

With these changes, the 24 planets on the parent page were first listed by 6 earlier sources rather than 3. No periods, transit times, depths, radii, FPP values, or NFPP values change. The five corrected `catalog.csv` rows are attached in `corrected_rows.csv`.
