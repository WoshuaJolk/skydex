---
id: skiff-name-position-disagreements
name: "Name and Position Disagree in 60 Rows of the Skiff Spectral Type Catalogue (VizieR B/mk)"
short_description: "Rows whose position is that of a star with a number one character away from the printed one"
claim: "In VizieR B/mk/mktypes as read on 2027-01-01, the star name and the position disagree in 60 rows (56 names): the position is that of a star whose HD or BD number is one slip from the printed one, and the listed magnitude, the listed type or another row agrees."
claim_type: audit
kind: literature-correction
batch_count: 56
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Stellar spectral types"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "HD 38292"
  - "HD 38392"
  - "HD 24212"
  - "BD+30 3197"
summary_rows:
  - label: "Agreement"
    value: "99.96 per cent"
    dim: "288,888 of 288,997 rows looked up by name"
  - label: "Counted"
    value: "60 rows"
    dim: "56 names; a one-slip star at the position and at least one more support"
  - label: "Open"
    value: "24 rows"
    dim: "no further support, stars under 15 arcmin apart, or a remark that disputes it"
  - label: "Unexplained"
    value: "25 rows"
    dim: "no star with a similar number at the position"
reproduce:
  command: "python3 findings/code/skiff-name-position-disagreements/check.py"
  files:
    - path: findings/code/skiff-name-position-disagreements/rows.csv
      label: "The 126 rows over the limit, with both stars"
    - path: findings/code/skiff-name-position-disagreements/status.csv
      label: "Status and supports of each row"
    - path: findings/code/skiff-name-position-disagreements/counts.csv
      label: "Totals of the first pass"
    - path: findings/code/skiff-name-position-disagreements/check.py
      label: "Recomputes distances, supports and every count; its header lists the steps that made rows.csv (Python, standard library, offline)"
    - path: findings/code/skiff-name-position-disagreements/chart.csv
      label: "The numbers in the chart"
  data_inputs: "VizieR B/mk/mktypes (IDIA mirror); HD (III/135A); Hipparcos (I/239); Tycho-HD (IV/25); SIMBAD"
credit:
  observed_by: "The observers of each spectrum"
  measured_by: "The authors of each spectral type; B. A. Skiff, who compiles the catalogue"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Catalogue of Stellar Spectral Classifications (Skiff, 2009- ), VizieR B/mk"
  release: "VizieR copy read 2027-01-01: 1,058,791 rows, first published there 2022-05-13; date of the last update not seen"
  usage_rules: "Public catalogues."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex index and full text of the findings in a copy of the repository"
    - "arXiv, DataCite, Crossref and Zenodo searches"
    - "The catalogue's remark field for the rows listed"
  result: "We found no list of these rows. Some rows carry a remark; where it disputes our reading the row is open. Not opened: the catalogue's ReadMe and any errata (not reachable for us), the sources of the spectral types, and NASA ADS."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/skiff-name-position-disagreements/chart.csv", "x": "dec_deg", "y": ["distance_arcmin"], "by": "group", "log": "y"}
    mode: "scatter"
    x_label: "Declination of the row (deg)"
    y_label: "Distance to the named star (arcmin)"
    y_log: true
    series:
      - label: "counted"
        style: points
        points:
          [[65.14, 1357.75], [25.16, 6284.89], [30.92, 439.19], [-22.42, 1063.56], [-26.78, 5459.65], [-2.7, 1403.95], [-36.32, 1899.27], [-68.47, 3554.69],
           [-60.33, 7651.36], [89.57, 8426.32], [4.53, 527.43], [-69.19, 5923.65], [-69.19, 5923.52], [-60.01, 721.69], [-60.01, 721.69], [-27.26, 1695.1],
           [-29.98, 102.61], [75.2, 4324.26], [35.76, 5186.02], [-54.99, 6951.32], [-24.21, 1668.92], [-32.17, 1775.96], [-32.17, 1775.96], [-32.17, 1775.96],
           [2.92, 2819.41], [14.45, 512.11], [51.35, 3565.35], [10.99, 3538.07], [26.54, 3584.82], [-48.76, 2801.95], [-40.84, 513.13], [-44.28, 38.09],
           [8.44, 1172.32], [-23.43, 424.46], [-23.43, 424.46], [22.59, 4826.36], [33.34, 334.95], [0.87, 2780.54], [-83.24, 7835.43], [0.47, 3027.42],
           [-14.82, 1539.33], [-55.74, 1236.72], [15.6, 1048.55], [-12.93, 4031.48], [58.93, 2660.22], [11.92, 3998.43], [59.1, 814.03], [36.29, 218.78],
           [-49.08, 220.28], [-35.34, 62.79], [-12.23, 457.24], [-9.4, 184.2], [39.17, 131.4], [39.53, 45.23], [38.91, 22.36], [36.85, 156.55],
           [39.34, 147.31], [31.35, 1864.55], [50.77, 1824.57], [74.42, 19.74]]
      - label: "open"
        style: points
        points:
          [[43.9, 359.88], [31.94, 30.7], [4.74, 6371.63], [14.86, 11.27], [-11.19, 929.35], [-72.56, 2524.82], [-72.56, 2524.82], [26.54, 3584.8],
           [-45.98, 69.03], [-45.98, 69.03], [-23.01, 11.37], [-49.63, 3456.88], [-13.8, 456.96], [24.18, 90.32], [43.12, 80.53], [40.05, 79.48],
           [40.05, 79.48], [29.15, 11.32], [66.64, 2916.7], [49.23, 12.47], [49.23, 12.47], [49.23, 12.47], [49.05, 12.47], [76.86, 44.63]]
      - label: "no one-slip star"
        style: points
        points:
          [[-64.75, 59.61], [21.75, 11.38], [23.62, 10.39], [12.49, 46.29], [29.92, 58.49], [23.94, 37.62], [4.8, 17.71], [10.34, 33.67],
           [-2.02, 60], [37.53, 804.78], [37.53, 804.78], [37.53, 804.78], [-58.64, 4307.83], [-47.76, 1829.59], [-22.81, 11.04], [-48.42, 1836.73],
           [17.57, 79.53], [33.8, 493.57], [40.19, 4079.95], [58.51, 20.43], [-9.59, 27.64], [-3.97, 19.61], [-21.71, 4991.27], [34, 19.12],
           [57.6, 37.69]]
---

## Plain-language summary

A widely used catalogue of stellar spectral types is very consistent: of 288,997 rows looked up by star number, 99.96 per cent lie at that star's place. In 60 rows the name and the position point to two different stars.

## Introduction

Skiff's catalogue collects published spectral types, each with a star name and a position. Where they differ, matching by name and by position give different stars.

## Methods

Rows named by an HD, BD, CD or CPD number were looked up in the HD, Tycho-HD and Hipparcos catalogues. "Agree" means within 10 arcminutes. The others were rechecked in SIMBAD.

A row is counted when a star within 1 arcminute has a number one slip from the printed one (a digit changed, added or removed, or two neighbours exchanged) and one more support holds: the listed magnitude fits that star (within 0.5) and not the named one; the listed type does (within 5 subtypes); or another row puts that number there. A row is open if its remark disputes this, two names are exchanged, or the two stars are under 15 arcminutes apart. The rule was written after the names had been seen.

## Results

First, 288,871 of 288,997 rows (99.956 per cent) agreed and 126 did not. SIMBAD brings 17 of those into agreement, so 288,888 (99.962 per cent) agree. The other 109 are 60 counted, 24 open and 25 with no similar number there. Shuffling the names among the 109 places gives 0.01 one-slip matches on average.

Of the counted rows, 56 put the stars over 1 degree apart. Magnitude supports 43, type 32, another row 29; 32 have two or more of these.

| Printed name | Star at the position | Degrees apart | Listed magnitude | V of named star | V of star at position |
|---|---|---|---|---|---|
| HD 24212 | HD 24213 | 105 | 6.8 | 9.58 | 6.78 |
| HD 44432 | HD 44342 | 91 | 8.46 | 9.31 | 8.46 |
| HD 38292 | HD 38392 | 18 | 6.2 | 7.34 | 6.15 |
| HD 52597 | HD 51597 | 23 | 9.4 | 7.82 | 9.38 |

## Discussion

Either field can be the one that slipped. For HD 52597 the remark gives MWC 832, which is HD 52597 in SIMBAD, so there the name is right. Where the type fits only the star at the position, the name is the likelier slip.

### Limits

Listed magnitudes may have been taken with the position and do not show which field is right. Where a slip arose is not known. Not tested: about 700,000 rows named otherwise, and 1,155 HD and 68,446 BD, CD and CPD rows whose numbers our lists lack. Rows may have changed since our copy.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 56, the number of objects that carry the finding. Nothing else changed.
