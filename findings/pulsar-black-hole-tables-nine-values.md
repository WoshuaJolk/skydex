---
id: pulsar-black-hole-tables-nine-values
name: "Nine Values to Correct in Tables of Pulsars and Black Holes"
short_description: "Three hand-kept tables agree with each other or their sources nearly everywhere; nine values do not match"
claim: "On 2027-01-01, two values in Paulo Freire's list of pulsars in globular clusters, four in the ATNF Pulsar Catalogue 2.9.0 and three in the black hole catalogue BlackCAT did not match the papers they come from. Six slips began in the tables (B1620-26, J1835-3259B, J0514-4002E, V4641 Sgr, and two for Swift J1753.5-0127). Three began in the papers and were copied faithfully (J1641+3627A, J1748-2446aw, J1701-3006E)."
claim_type: audit
kind: literature-correction
batch_count: 8
uat:
  - "Millisecond pulsars"
  - "Globular star clusters"
  - "Stellar mass black holes"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "PSR B1620-26"
  - "PSR J1835-3259B"
  - "PSR J0514-4002E"
  - "PSR J1641+3627A"
  - "PSR J1748-2446aw"
  - "PSR J1701-3006E"
  - "V4641 Sgr"
  - "Swift J1753.5-0127"
summary_rows:
  - label: "Values the two pulsar tables share"
    value: "584 of 598 agree"
    dim: "spin period, its change, orbital period, orbit size"
  - label: "Values to correct"
    value: "9"
    dim: "2 in Freire's list, 4 in ATNF, 3 in BlackCAT"
  - label: "Slips that began in a paper"
    value: "3"
    dim: "the table copied what was printed"
reproduce:
  command: "python3 findings/code/pulsar-black-hole-tables-nine-values/check.py"
  files:
    - path: findings/code/pulsar-black-hole-tables-nine-values/chart.csv
      label: The numbers in the chart
    - path: findings/code/pulsar-black-hole-tables-nine-values/check.py
      label: "Agreement counts and the recalculations (no extra packages)"
    - path: findings/code/pulsar-black-hole-tables-nine-values/cells.csv
      label: "The nine values, the corrected values and their basis"
    - path: findings/code/pulsar-black-hole-tables-nine-values/pairs.csv
      label: "All 598 pulsar pairs compared"
    - path: findings/code/pulsar-black-hole-tables-nine-values/blackcat.csv
      label: "The BlackCAT values read against their papers"
  data_inputs: "Freire's list (GCpsr.html) and the ATNF catalogue 2.9.0 (query page and download), and object pages of BlackCAT, all read 2027-01-01; tables of the cited papers in their latest arXiv versions."
credit:
  observed_by: "The teams of the cited timing papers"
  measured_by: "The cited papers; compiled by P. C. C. Freire (MPIfR), the ATNF Pulsar Catalogue team (CSIRO) and the BlackCAT team (J. M. Corral-Santana and colleagues)"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Pulsars in Globular Clusters (Freire); ATNF Pulsar Catalogue; BlackCAT"
  release: "List as served on 2027-01-01; ATNF 2.9.0; BlackCAT pages of 2027-01-01"
  usage_rules: "Public tables, cited as their keepers ask."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex: index and text of all findings"
    - "Update notes of Freire's list and release history of the ATNF catalogue"
    - "Crossref: no erratum listed for the papers of Thorsett, Gautam, Barr, Wang, Padmanabh and Vleeschower"
    - "arXiv, Zenodo and OpenAlex (works since June 2024), searched by topic for corrections to the tables"
    - "DataCite and Zenodo by pulsar name; Sullivan (2026), Zenodo 23298486, a list of corrections sent to the ATNF catalogue, full text"
    - "Published versions of Padmanabh et al. (2024) and Vleeschower et al. (2024), copies at pure.mpg.de"
  result: "We found no report of these nine values. Sullivan (2026) lists other corrections sent to the ATNF catalogue and none of these. Skydex already has a finding by Aaron Ng on the ATNF position of J0514-4002E; it does not cover the spin values. The slips for J1748-2446aw and J1701-3006E stand in the published papers too. The other papers were read in their arXiv versions only, so the slip for J1641+3627A could be absent from the journal. ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/pulsar-black-hole-tables-nine-values/chart.csv", "x": "atnf", "y": ["list"], "by": "group", "log": "xy"}
    mode: "scatter"
    x_label: "ATNF catalogue: size of the period's rate of change (1e-20)"
    y_label: "Freire's list: the same (1e-20)"
    x_log: true
    y_log: true
    series:
      - label: "The tables agree"
        style: points
        points:
          [[0.3422, 0.3429], [6.45, 6.45], [4.216, 4.215], [0.1829, 0.183], [4.587, 4.587], [12.2, 12.21], [2.186, 2.187], [3.035, 3.035],
           [3.401, 3.402], [14.84, 14.84], [12.05, 12.05], [29.38, 29.37], [8.655, 8.655], [3.517, 3.517], [0.982, 0.9844], [1.746, 1.746],
           [5.264, 5.26], [2.262, 2.26], [0.7573, 0.758], [1.017, 1.017], [1.869, 1.869], [2.806, 2.08], [0.1048, 0.105], [3.122, 3.122],
           [4.13, 4.13], [0.3308, 0.3308], [2.608, 2.608], [2.218, 2.218], [1.794, 1.794], [2.212, 2.21], [1.247, 1.247], [6.154, 6.1],
           [0.1233, 0.1578], [2.353, 2.331], [1.744, 1.775], [1.398, 1.481], [0.6632, 0.654], [226.6, 226.8], [13.17, 13.17], [34.96, 34.96],
           [6.333, 6.332], [13.56, 13.56], [30.74, 30.74], [22.08, 22.08], [11.46, 11.46], [3.788, 3.789], [33.73, 33.73], [6.118, 6.119],
           [2.724, 2.724], [9.556, 9.53], [0.6028, 0.6], [60.6, 60.6], [14.12, 14.12], [8.849, 8.85], [13.68, 13.68], [15.57, 15.57],
           [8.698, 8.698], [30.7, 30.7], [71.62, 71.62], [26.47, 26.48], [25.6, 25.6], [5.9, 5.9], [10.68, 10.68], [4.25, 4.25],
           [0.955, 0.955], [32.91, 32.91], [5.983, 5.984], [58.68, 58.68], [31.24, 31.24], [1.055, 1.055], [15.95, 15.95], [19, 19],
           [1.919, 1.92], [99.6, 99.6], [49.28, 49.28], [50.99, 50.99], [220.3, 220.3], [6.298, 6.298], [0.7522, 0.752], [103.6, 103.6],
           [267.1, 267.1], [10.67, 10.7], [3.432, 3.431], [1.641, 1.642], [81.8, 81.8], [3.379, 3.38], [48.59, 48.59], [53.15, 53.15],
           [13.14, 12.14], [3.999, 4], [69.72, 69.73], [46.71, 47], [0.4335, 0.4335], [337.5, 338.5], [2990, 3150], [22400, 22400],
           [1.781, 1.8], [161.9, 155], [12.28, 12.28], [15.92, 15.92], [0.2318, 0.2318], [0.048, 0.048], [0.2402, 0.2402], [79.04, 79.9],
           [96.43, 96.3], [43.44, 43.7], [74.12, 74.12], [0.2, 0.2], [4.86, 4.85], [100.7, 100.7], [4.035, 4.04], [8.008, 8],
           [2.217, 2.217], [2099, 2099], [954.6, 954.6], [498.9, 498.9], [107, 107], [18.55, 18.55], [2.711, 2.711], [163.4, 163.4],
           [2.138, 2.138], [20.41, 20.41], [118000, 118000], [23.69, 23.69], [5.18, 5.181]]
      - label: "Apart for other or open reasons"
        style: points
        points:
          [[0.06974, 2.354], [0.01494, 0.02719], [1.765, 2.9], [8738000, 87400]]
      - label: "Five of the values here"
        style: points
        points:
          [[2.286e-10, 19.33], [67.09, 5.469], [7.269, 0.7742], [1306, 130.6], [4.342, 6.65]]
---

## Plain-language summary

Astronomers look up pulsars and black holes in tables that a few people fill in by hand from papers. We checked three such tables against each other and against their sources. They agree nearly everywhere. Nine values need a correction, and three of those were already in the paper they were copied from.

## Introduction

[Freire's list](https://www3.mpifr-bonn.mpg.de/staff/pfreire/GCpsr.html) and the [ATNF catalogue](https://www.atnf.csiro.au/research/pulsar/psrcat/) both cover pulsars in globular clusters. [BlackCAT](https://www.astro.puc.cl/BlackCAT/) covers black holes that feed on a companion star.

## Methods

For the pulsars we compared spin period, its rate of change, orbital period and orbit size, without Omega Centauri and M2. They agree in 584 of 598 places. With one table shifted by a row, 589 of 598 pairs were flagged. In BlackCAT we read 47 values for seven objects in the named papers, and 42 agree.

## Results

**Slips that began in a table**

| Object | Table | Shows | Should be | What happened |
|---|---|---:|---:|---|
| J0514-4002E | ATNF | 7.3e-26 | -6.173e-15 | [Second derivative](https://arxiv.org/abs/2401.09872) in the field of the first |
| B1620-26 | Freire | -5.4693 | 67.09 | [Frequency change](https://arxiv.org/abs/astro-ph/9903227) in the period column |
| J1835-3259B | Freire | 6.65 | 4.34 | [Upper limit](https://arxiv.org/abs/2205.15274) on the intrinsic value |
| V4641 Sgr, mass ratio | BlackCAT | 0.63 to 0.70 | 0.45 | The [named paper](https://arxiv.org/abs/1401.4190) has 1/2.2; the range fits [an older one](https://arxiv.org/abs/astro-ph/0103045) |
| Swift J1753.5-0127, companion speed | BlackCAT | 692 ± 36 | at least 692 ± 20 | [Lower limit](https://arxiv.org/abs/1608.04969); the 36 belongs to [the line above](https://arxiv.org/abs/2501.12463) |
| Swift J1753.5-0127, black hole mass | BlackCAT | 7.4 ± 1.2 | above 7.4 ± 1.2 | The same paper's lower limit |

**Slips that began in a paper**

| Pulsar | Table | Shows | Should be | What the paper's other numbers say |
|---|---|---:|---:|---|
| J1641+3627A | ATNF | 6.75e-16 | 7.19e-17 | [Its period derivative](https://arxiv.org/abs/2002.05938) is ten times smaller; [new timing](https://arxiv.org/abs/2612.37356) agrees |
| J1748-2446aw | ATNF | -7.67e-14 | -7.67e-15 | [Its period derivative and orbital drift](https://arxiv.org/abs/2403.17799) fit only the smaller value |
| J1701-3006E | ATNF | 0.057345 | 0.07015 | [Its mass function](https://arxiv.org/abs/2403.12137) needs 0.07015; the printed size is that of M62 F |

Freire's column is in units of 1e-20. ATNF's are in hertz per second, and light-seconds for J1701-3006E. Freire's list has the right value for all four ATNF cases.

## Discussion

The other eight pulsar differences are newer measurements, rounding, or cases we could not settle, such as M15 L, where two papers differ a hundredfold. We read only part of BlackCAT against its papers.

J0514-4002E, whose partner may be a light black hole, has no age or magnetic field in ATNF because of its slip. The fixes are small, and the counts show how carefully these tables are kept.

*AI assistance: Claude (Anthropic) compared the tables, read the papers, wrote the checks and drafted this text.*

## Corrections

- 1 January 2027: Added batch_count: 8, the number of objects that carry the finding. Nothing else changed.
