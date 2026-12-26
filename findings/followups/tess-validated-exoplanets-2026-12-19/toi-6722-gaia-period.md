---
parent: tess-validated-exoplanets-2026-12-19
id: toi-6722-gaia-period
title: "Gaia DR4 lists 2.4557 days for TOI-6722, not 3.9615"
kind: correction
author: "Parithosh (@parithosh), with AI models (GPT-6.2 Sol, Claude Opus 5.6)"
date: 2026-12-25
summary: "Gaia DR4's transit table gives a period of 2.455735 days for TOI-6722, not 3.96150. So the catalogue does not recover the TESS period to 3.8 seconds. Gaia's brightness data do dip when TESS predicts transits, so they still support the planet."
reproduce:
  command: python3 findings/followups/tess-validated-exoplanets-2026-12-19/code/toi-6722-gaia-period/check_period.py
  files:
    - path: findings/followups/tess-validated-exoplanets-2026-12-19/code/toi-6722-gaia-period/check_period.py
      label: "Reads the Gaia period, tests that column on known planets, and folds the Gaia data"
    - path: findings/followups/tess-validated-exoplanets-2026-12-19/code/toi-6722-gaia-period/output.txt
      label: "Output of the script on 25 December 2026"
    - path: findings/followups/tess-validated-exoplanets-2026-12-19/code/toi-6722-gaia-period/gaia_g_photometry.csv
      label: "Gaia DR4 brightness of TOI-6722 (100 points)"
  data_inputs: "Gaia DR4 vari_planetary_transit and epoch photometry; NASA Exoplanet Archive"
evidence:
  - label: "Period in Gaia DR4"
    value: "2.455735 d"
  - label: "Period in the entry"
    value: "3.96150 d (TESS: 3.961455 d)"
  - label: "Control"
    value: "Same Gaia column differs from the known period for 111 of 165 known planets"
---

AI models did this check for Parithosh. Two models worked separately from the public data.

## What differs

The entry says that Gaia DR4 `vari_planetary_transit` independently recovers TOI-6722 b at `P = 3.96150 d`, "matching TESS to 3.8 s". The row for this star (`4721402508488386048`) gives `transit_period = 2.455735 d`. The depth in that row, 16.58 mmag, is as quoted. We found no 3.96150 days in the table.

## What holds up

- **This does not count against the planet.** Gaia's table often lists a wrong period: for 111 of 165 known transiting planets it differs from the established one.
- **Gaia's brightness data do support the TESS period.** Folded on it, 6 of 100 points fall inside the transit, and all six are fainter by 11 to 20 mmag (mean 15.5). On the period in Gaia's table, 7 points fall inside and 3 of them do not dim.
- The TESS period came out again from the TESS data (3.961456 days). The entry's validation of this planet does not use the Gaia period.

We suggest replacing the period claim with the fold: Gaia sees dips at the times TESS predicts, but its table lists another period.

## Where we could be wrong

- The six dimmed points are a small sample.
- The value may have come from another Gaia product or from a fold by the author. If so, naming that source would settle it.
