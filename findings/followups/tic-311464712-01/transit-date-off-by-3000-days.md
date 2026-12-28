---
parent: tic-311464712-01
id: transit-date-off-by-3000-days
title: "TIC 311464712.01: the listed transit date is off by exactly 3000 days"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry gives a mid-transit at BJD 2463210.0563, which is in 2031. Its own transit table and TESS images give 2460210.0563. With the listed date every forecast is wrong by 19 hours. The dips themselves are real."
reproduce:
  command: cd findings/followups/tic-311464712-01/code/transit-date-off-by-3000-days && bash fetch311.sh; python3 date311.py
  files:
    - path: findings/followups/tic-311464712-01/code/transit-date-off-by-3000-days/fetch311.sh
      label: "TESS cutouts, sectors 70 and 83"
    - path: findings/followups/tic-311464712-01/code/transit-date-off-by-3000-days/bary.py
      label: "Light-travel correction for the star"
    - path: findings/followups/tic-311464712-01/code/transit-date-off-by-3000-days/date311.py
      label: "Tests both dates"
    - path: findings/followups/tic-311464712-01/code/transit-date-off-by-3000-days/date311.txt
      label: "Its output"
    - path: findings/followups/tic-311464712-01/code/transit-date-off-by-3000-days/table.csv
      label: "Spectra test of all 28 candidates"
  data_inputs: "TESScut sectors 70 and 83; transits.csv of the entry; Gaia DR4 visit spectra"
plot:
  mode: scatter
  x_label: "TESS sector"
  y_label: "Depth of the dip (ppt)"
  series:
    - label: "Correct date"
      color: "#3aa0ff"
      style: points
      points:
        - [70, 11.0]
        - [70, 4.6]
        - [70, 7.6]
        - [70, 11.3]
        - [83, 8.6]
        - [83, 5.5]
        - [83, 3.0]
        - [83, 6.5]
    - label: "Date listed in the entry"
      color: "#ff6b6b"
      style: points
      points:
        - [70, 0]
        - [70, 1.6]
        - [70, -2.2]
        - [70, -0.2]
        - [83, -1.3]
        - [83, -1.3]
        - [83, -2.1]
        - [83, -2.0]
evidence:
  - label: "Date in the entry"
    value: "BJD 2463210.0563 (December 2031)"
  - label: "Correct date"
    value: "BJD 2460210.0563 (September 2023)"
  - label: "Error in any forecast"
    value: "0.79 days (19 hours)"
  - label: "TESS dips on the correct date"
    value: "8.6 ppt (sector 70), 5.9 ppt (sector 83)"
  - label: "TESS dips on the listed date"
    value: "-0.2 and -1.7 ppt"
  - label: "Swing from 32 Gaia spectra"
    value: "13 +- 17 km/s, no use"
---

We wanted to test the mass of this candidate and found that its clock did not work.

## Findings

The results table of the entry says "Mid-transit (BJD_TDB) 2463210.0563 ± 0.001". That is in December 2031. The entry's own file transits.csv has 2460210.0563 for the same transit, number 0. It looks like a typing error in one digit.

The two dates are 3000 days apart. That is not a whole number of orbits (444.88 with the period of 6.743355 days). So a forecast from the listed date misses the transit by 0.79 days.

We tested both dates on fresh TESS images:

| | Sector 70, four dips | Sector 83, four dips |
|---|---|---|
| Correct date | 11.0, 4.6, 7.6, 11.3 ppt | 8.6, 5.5, 3.0, 6.5 ppt |
| Date listed in the entry | 0, 1.6, -2.2, -0.2 | -1.3, -1.3, -2.1, -2.0 |

**The candidate itself is fine.** The dips are there on the correct date. The depths in our simple aperture are lower than the entry's 10 ppt. We did not correct for the light of neighbours, so this is no conflict.

**The mass stays open.** The 32 Gaia spectra show only weak lines, as one expects for a metal-poor star. K is 13 ± 17 km/s, which says nothing.

## Controls

- **Random dates.** Of 400 random dates in sector 83, none gives dips as deep as the correct one. In sector 70, 4% do, because that sector has strong drifts.

## Limits

- We checked two of the five sectors.

## Next steps

- **Correct the entry** to 2460210.0563. Anyone who plans an observation from the listed date would miss the transit.
- All 28 candidates of this author that we tested are in the [report on TIC 325018789](https://skydex.org/tic-325018789-01).
