---
parent: j162109-394632-red-giant-at-1600-km-per-s-hendrik
id: giant-census-gaia-dr4-and-virac2
title: "Is J162109 alone? A Gaia DR4 and VIRAC2 census of 325 high-velocity star candidates"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk), with OpenAI Codex"
date: "2027-01-01"
summary: "I found no second giant with a comparable spectrum. Of 42 earlier speed estimates above 1,000 km/s, three still cross that mark in an infrared fit. All three depend on distance and on which years enter the fit."
evidence:
  - label: "Earlier estimates above 1,000 km/s"
    value: "32 transverse, 7 Galactic totals, 3 nuclear speeds"
  - label: "Gaia DR4 coverage"
    value: "248 adopted IDs, 202 catalog radial velocities"
  - label: "Luna 2024 above 1,000 km/s"
    value: "25 published, 16 in the basic refit of those 25, 3 after adjustment"
  - label: "Above 1,000 in every year test"
    value: "0 of 69 infrared targets at the published distances"
reproduce:
  command: "uv run findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/audit.py"
  files:
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/census.csv
      label: "Full census of J162109 and 325 comparisons, with source links and assessments"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/methods.md
      label: "Sample selection, measurements, assumptions and data credits"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/motions.csv
      label: "Published and refitted transverse speeds for all 69 chart points"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/audit.py
      label: "Run the census checks and rebuild the chart data"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/view.py
      label: "Generate a searchable offline HTML table from the census"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/gaia.py
      label: "Check Gaia identifiers and recompute speeds"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/ir.py
      label: "Match infrared sources and repeat the fits with each year omitted"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/queries.csv
      label: "Public ESA and ESO archive queries"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/dr4.csv
      label: "DR4 measurements for 248 comparisons and J162109"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/links.csv
      label: "DR2 to DR3 and DR3 to DR4 neighborhood records"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/ir_fields.csv
      label: "Paper positions and VIRAC2 and Gaia field sources"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/ir_frames.csv
      label: "Dates, brightness, seeing and positional fit statistics"
    - path: findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/ir_positions.csv
      label: "Infrared position offsets and uncertainties for 8,829 detections"
  data_inputs: "Gaia DR4 (ESA and DPAC), VIRAC2 (VVV and VVVX at ESO Paranal), SDSS DR17 and the studies linked in the census. See methods.md for selection, credits and units."
viewer_data:
  plot:
    made_from: {"file": "findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/motions.csv", "x": "reported", "y": ["others", "B32", "G02", "B31"], "line": ["unchanged"]}
    mode: "scatter"
    x_label: "Published transverse speed (km/s)"
    y_label: "Adjusted transverse speed (km/s)"
    series:
      - label: "Other 66"
        style: points
        points:
          [[727.1, 730.3], [733.4, 725], [752.9, 722.5], [753.8, 765.5], [754.2, 762.4], [766.6, 766.4], [769.7, 576], [770.2, 751.9],
           [774.6, 689.3], [775, 447.4], [784.8, 784.5], [788.1, 644.5], [791.9, 555.4], [794.3, 793], [800.3, 760.3], [800.3, 378.1],
           [803.9, 628.2], [807.7, 632.5], [823.6, 550.5], [830.8, 598.4], [836.1, 683.8], [839.4, 387.6], [848.9, 224.4], [851, 770.6],
           [853.4, 819.7], [856.8, 496.2], [863.3, 439.9], [872, 610.6], [885.1, 215.8], [893.5, 842.7], [898.4, 346.6], [900, 718.8],
           [900.5, 779.3], [906.6, 613.2], [917.7, 596.4], [925.8, 603], [929.7, 564.6], [938.5, 912.7], [947.9, 540], [960.7, 870],
           [978.1, 444.4], [979.6, 970.6], [983, 790.4], [983.8, 684.9], [1011.3, 427.7], [1021.4, 532.1], [1022.5, 503.6], [1024.8, 805.2],
           [1036.4, 152.4], [1041.1, 876.3], [1045, 901], [1072.9, 557.9], [1073.2, 592.7], [1080, 524.8], [1112.4, 757.8], [1127.7, 624.5],
           [1129, 211.2], [1234.9, 722.4], [1274.3, 771.3], [1325.3, 423.5], [1372.1, 105.3], [1413.5, 933], [1418.3, 475.3], [1521, 180.1],
           [1683.2, 279.6], [1875.1, 50.8]]
      - label: "B32"
        style: points
        points:
          [[1576, 1522.9]]
      - label: "G02"
        style: points
        points:
          [[1147.2, 1142.2]]
      - label: "B31"
        style: points
        points:
          [[1240.1, 1012.4]]
      - label: "Unchanged"
        style: line
        points:
          [[727.1, 727.1], [1875.1, 1875.1]]
---

## What would count as a second case?

J162109 is the only candidate in this review with convincing evidence from a stellar spectrum alone for a line-of-sight speed above 1,000 km/s. The [SDSS calcium lines](https://github.com/dexes-org/skydex/pull/6540) give +1,599 km/s from four exposures on one night. We still need another night of spectroscopy.

The [full census](https://github.com/dexes-org/skydex/blob/main/findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/census.csv) lists J162109 separately from 325 published comparison entries. These include proposed giants, uncertain classifications and broader high-velocity samples. I used 1,000 km/s to find extreme estimates. A star can escape the Galaxy at a lower speed.

## What happened to the 42 earlier estimates?

All 42 have an updated estimate. The 33 entries without updated speeds fall outside this group. None of the 42 original estimates came from a line-of-sight velocity alone.

| Study | Earlier estimates above 1,000 km/s | Updated result for those stars |
|---|---:|---|
| [Luna 2019](https://arxiv.org/abs/1912.02129) | 7 | 61–353 km/s across the sky from DR4 motions at the original distances. [OGLE](https://arxiv.org/abs/2403.03311) also found no extreme motion in these seven. |
| [de la Fuente Marcos 2019](https://arxiv.org/abs/1906.05227) | 7 | 143–261 km/s in total using corrected DR4 parallaxes |
| [Paine & Darling 2022](https://doi.org/10.3847/1538-4357/ac3a87) | 3 | 31–138 km/s near the Galactic center with [Hubble motions](https://doi.org/10.3847/2041-8213/ae4740) |
| [Luna 2024](https://arxiv.org/abs/2401.05630) | 25 | Three still exceed 1,000 km/s in the adjusted infrared fit |

## Three targets for new imaging

The chart compares all 69 tabulated Luna 2024 candidates at their published distances. The diagonal marks unchanged transverse speed. I refit 8,824 infrared positions, allowing the measured position to shift with brightness and image blur. This improved predictions for omitted years in 24 of the 25 extreme cases, though it can absorb real motion.

| Target | Published → adjusted (km/s) | Omit one year (km/s) | Gaia DR4 |
|---|---:|---:|---|
| B32 | 1,576 → 1,523 | 601–1,809 | Nearest source 3.39″ away |
| G02 | 1,147 → 1,142 | 680–1,265 | [Brighter neighbor](https://github.com/dexes-org/skydex/pull/6545) 0.99″ away |
| B31 | 1,240 → 1,012 | 871–1,143 | No source within 5″ |

The ranges show how much the result changes when each year is left out in turn. B31 has the highest minimum. Fixing its parallax to the assumed distance gives 999 km/s. None has a secure Gaia counterpart. All three need independent positions and distances.

## Can we infer how rare this is?

Only 202 of the 325 comparisons have a DR4 catalog radial velocity. [Gaia invalidates single-star velocities outside ±1,000 km/s](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_all--source_catalogues/ssec_dm_all_source_rvs.html). J162109 itself has no DR4 radial velocity. One spectroscopic candidate in this [targeted review](https://github.com/dexes-org/skydex/blob/main/findings/followups/j162109-394632-red-giant-at-1600-km-per-s-hendrik/code/giant-census-gaia-dr4-and-virac2/methods.md) leaves the size of the population open.
