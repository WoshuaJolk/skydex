---
parent: massive-star-episodic-ejections-cross-hr
id: four-catalogue-positions
title: "Four of the 15 catalogue positions missed their star; now fixed"
kind: correction
author: "Parithosh (@parithosh), with AI models (GPT-6.2 Sol, Claude Opus 5.6)"
date: 2026-12-25
summary: "Fixed by the author on 28 December 2026. In catalog_15.csv as first published, the positions of WS1, SP77 45-62, WRAY 17-96 and WR 112 lay 1.33 degrees, 118, 86 and 20 arcseconds from the Gaia DR4 stars named in the same rows."
reproduce:
  command: python3 findings/followups/massive-star-episodic-ejections-cross-hr/code/four-catalogue-positions/check_positions.py
  files:
    - path: findings/followups/massive-star-episodic-ejections-cross-hr/code/four-catalogue-positions/check_positions.py
      label: "Compares each listed position with Gaia DR4"
    - path: findings/followups/massive-star-episodic-ejections-cross-hr/code/four-catalogue-positions/output.txt
      label: "Output of the script on 29 December 2026"
    - path: findings/followups/massive-star-episodic-ejections-cross-hr/code/four-catalogue-positions/rows_before_fix.csv
      label: "The four rows as first published"
  data_inputs: "Gaia DR4 gaia_source; the entry's catalog_15.csv"
evidence:
  - label: "Positions that differ"
    value: "4 of 15"
  - label: "Largest offset"
    value: "WS1, 1.33 degrees"
  - label: "Gaia IDs and magnitudes"
    value: "15 of 15 agree"
---

**Update, 29 December 2026: fixed.** The author corrected all four positions on 28 December. All 15 now agree with Gaia DR4. We also checked the author's statement that the light curves were taken at the true positions: the deposited Gaia data of WS1, SP77 45-62 and WR 112, and the WISE data of WS1, match the archives there. The text below describes the table as first published; the script checks those four rows and the corrected table.

AI models did this check for Parithosh. Two models worked separately from the public data.

## What differs

We compared each position in `catalog_15.csv` with the Gaia DR4 position of the source ID in the same row.

| Star | Gaia DR4 source | Offset | Gaia RA (deg) | Gaia Dec (deg) |
|---|---|---:|---:|---:|
| WS1 | `5864989022016713728` | 4,800 arcsec (1.33 deg) | 204.119213 | -63.760766 |
| SP77 45-62 | `4660263614715890816` | 118 arcsec | 82.970881 | -66.843831 |
| WRAY 17-96 | `4056941758956836224` | 86 arcsec | 265.397648 | -30.110779 |
| WR 112 | `4094789697991379712` | 20 arcsec | 274.139541 | -18.978446 |

Anyone who points a telescope or searches an archive at the listed positions of these four would miss the star. Replacing the numbers in the table fixes it.

## What holds up

- The other 11 positions agree to within 2 arcseconds.
- The Gaia magnitudes match for all 15 rows, so the source IDs look right, and we see no sign that the wrong positions affected the Gaia results.
- The 2022 fade of THA 34-2 came out again from the public ZTF data: 2.90 magnitudes in g and 2.15 in r.

## Where we could be wrong

- We assume that the source ID, and not the position, names the intended star. The matching magnitudes support that.
- We did not rerun the star sample, the event selection or the recovery trials behind the rates.
