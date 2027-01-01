---
parent: tic-467407928
id: gaia-dr4-catalogue-star-4444
title: "Earlier eclipse interval and a separate 3.43-day signal to check"
kind: follow-up
author: "Fabian Juenemann (@fabian-juenemann)"
date: "2027-01-01"
summary: "The December report gives 32.39116 days and flags a possible second pattern near 3.43 days. The longer signal was already known from IJspeert et al. (2021)."
repo: "https://doi.org/10.5281/zenodo.25637048"
evidence:
  - label: Catalogue star
    value: "4444 (Gaia DR4 5337225742754940288)"
  - label: December catalogue
    value: "32.39116 days"
  - label: Tim Lehmann, 31 December
    value: "32.39117 days"
---

## Findings

TIC 467407928 was among the [1,914 stars screened in December](https://doi.org/10.5281/zenodo.25324447). The [23 December release](https://doi.org/10.5281/zenodo.25581101) gives 32.39116 days for star 4444. The [25 December catalogue](https://doi.org/10.5281/zenodo.25637048) retains that value.

The difference between the quoted intervals is 0.86 seconds. The catalogue report gives a formal error of 0.00001 days. A separate search returned 32.39056 days. The analyses share survey data.

[IJspeert et al. (2021)](https://doi.org/10.1051/0004-6361/202141489) reported the original signal. Tim Lehmann localized it and Avi Agola found a shallow secondary eclipse. My additional suggestion concerns a distinct 3.43-day pattern. Its source is uncertain. Testing whether the shorter signal survives removal of the 32.39-day eclipses in separate sectors would help check it.

## How to check

In [stars.csv](https://zenodo.org/records/25637048/files/stars.csv), match `source_id` as text to `5337225742754940288`. Compare `report_period_d` with `recalc_period_d`. Both the catalogue analysis and this comparison used AI assistance.
