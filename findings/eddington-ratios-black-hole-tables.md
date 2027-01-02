---
id: eddington-ratios-black-hole-tables
name: "Mismatched Values in Three Tables of Early Black Holes"
short_description: "Twelve quasars carry the ratios of 12 others, eight ratios are 4 to 5 times above their rows, one mass is 8 times low"
claim: "Three published tables of black holes in the early universe each contain some cells that do not fit their own rows. In Table 1 of XQR-30 (Mazzucchelli et al. 2023), the last 12 quasars carry the Eddington ratios of the first 12. In the X-shooter/ALMA paper (Farina et al. 2022), eight ratios from the C IV line, in four quasars, are 4.3 to 5.5 times higher than the table's own luminosity and mass give. In the JADES census (Juodzbalis et al. 2026), the mass of GN-11836 is printed as 10^6.06 Suns, but its own row gives 10^6.97. Every other ratio in the tables agrees. Figures in the first and third papers show the right values, and the median of the second does not change."
claim_type: audit
kind: literature-correction
batch_count: 17
uat:
  - "Quasars"
  - "Supermassive black holes"
  - "Active galactic nuclei"
  - "Astronomy databases"
moving: false
coords:
  ra_deg: 15.054258
  dec_deg: 28.040511
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "SDSS J0100+2802"
  - "ATLAS J025-33"
  - "CFHQS J1509-1749"
  - "PSO J009-10"
  - "PSO J065-26"
  - "PSO J065-19"
  - "CFHQS J2100-1715"
  - "GN-11836"
summary_rows:
  - label: "XQR-30, Table 1"
    value: "24 cells in 12 rows"
    dim: "rows 31 to 42; the 60 ratios in rows 1 to 30 agree"
  - label: "X-shooter/ALMA"
    value: "8 of 129 ratios"
    dim: "C IV columns of four quasars, 4.3 to 5.5 times above the value from their row"
  - label: "JADES"
    value: "1 of 34 masses"
    dim: "GN-11836: 10^6.06 printed, 10^6.97 from its own ratio"
  - label: "Control"
    value: "214 ratios agree"
    dim: "all within 0.06 dex (16 per cent); all 140 masses that could be recomputed also agree"
reproduce:
  command: "python3 findings/code/eddington-ratios-black-hole-tables/check.py"
  files:
    - path: findings/code/eddington-ratios-black-hole-tables/chart.csv
      label: The numbers in the chart
    - path: findings/code/eddington-ratios-black-hole-tables/check.py
      label: "Recomputes every ratio and mass (Python, no extra packages, one second)"
    - path: findings/code/eddington-ratios-black-hole-tables/tables.csv
      label: "247 printed ratios with their luminosities, masses and line widths; XQR-30 rows numbered as printed"
    - path: findings/code/eddington-ratios-black-hole-tables/figures.csv
      label: "Positions of eight points read from the papers' own figures"
  data_inputs: "Tables in the arXiv source files of 2306.16474, 2207.05113v1 and 2504.03551v2; the mismatched cells were also read in the published versions."
credit:
  observed_by: "ESO Very Large Telescope (X-shooter); JWST (JADES)"
  measured_by: "Mazzucchelli et al. (2023); Farina et al. (2022); Juodzbalis et al. (2026)"
  found_by: "Comparison of the printed columns by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "XQR-30; X-shooter/ALMA quasars; JADES"
  release: "A&A 676, A71; ApJ 941, 106; MNRAS 546, stag086"
  usage_rules: "Numbers quoted from published tables with credit."
known_check:
  date: "2027-01-01"
  sources:
    - "Published versions of the three papers (repository copies at Leiden and Oxford)"
    - "Crossref records of the three papers, for linked corrections"
    - "VizieR mirror (vizier.idia.ac.za) under the three journal references"
    - "OpenAlex lists of citing works (407 records, sifted by title); text of 25 searched for the affected objects"
    - "arXiv, the Skydex list of findings, and topic searches in Zenodo and OpenAlex (works since June 2024)"
  result: "No correction and no earlier note on these cells found. VizieR holds only the paper of Farina et al., without the affected table. ADS was not searched, and most citing papers were not opened."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/eddington-ratios-black-hole-tables/chart.csv", "x": "recomputed", "y": ["printed"], "by": "group", "log": "xy"}
    mode: "scatter"
    x_label: "Ratio from the row's own luminosity and mass"
    y_label: "Printed Eddington ratio"
    x_log: true
    y_log: true
    series:
      - label: "Agrees"
        style: points
        points:
          [[0.702, 0.71], [0.131, 0.13], [0.883, 0.88], [0.212, 0.21], [0.702, 0.7], [0.67, 0.68], [0.508, 0.51], [0.655, 0.66],
           [0.625, 0.63], [1.087, 1.1], [0.395, 0.4], [0.611, 0.6], [1.368, 1.36], [1.722, 1.72], [0.485, 0.48], [1.014, 1.01],
           [0.557, 0.55], [0.584, 0.57], [0.67, 0.67], [0.474, 0.48], [6.547, 6.63], [0.306, 0.31], [2.925, 2.94], [0.769, 0.77],
           [0.735, 0.74], [0.718, 0.72], [0.686, 0.68], [0.686, 0.68], [1.932, 1.92], [0.946, 0.95], [0.843, 0.85], [1.368, 1.37],
           [0.625, 0.62], [0.474, 0.48], [1.138, 1.13], [1.191, 1.19], [0.404, 0.41], [1.337, 1.34], [0.464, 0.46], [1.306, 1.3],
           [0.805, 0.79], [0.532, 0.53], [1.803, 1.78], [0.485, 0.48], [0.464, 0.46], [0.843, 0.83], [0.344, 0.34], [0.433, 0.43],
           [0.313, 0.32], [1.4, 1.4], [0.787, 0.78], [1.722, 1.73], [1.138, 1.15], [1.062, 1.06], [0.217, 0.22], [0.464, 0.46],
           [0.67, 0.67], [0.508, 0.51], [0.904, 0.9], [1.535, 1.53], [0.863, 0.77], [0.584, 0.68], [0.485, 0.48], [0.57, 0.55],
           [0.805, 0.71], [0.366, 0.36], [0.837, 0.84], [1.097, 1.08], [0.705, 0.7], [0.291, 0.29], [0.684, 0.68], [1.422, 1.42],
           [1.022, 1.02], [0.292, 0.29], [1.521, 1.52], [1.814, 1.8], [1.296, 1.3], [1.254, 1.25], [0.633, 0.63], [0.551, 0.55],
           [0.4, 0.4], [0.228, 0.23], [1.275, 1.27], [0.531, 0.53], [0.333, 0.33], [0.101, 0.1], [0.717, 0.72], [1.388, 1.39],
           [0.973, 0.98], [0.181, 0.18], [0.261, 0.26], [0.878, 0.87], [0.606, 0.61], [1.277, 1.28], [0.375, 0.38], [0.24, 0.24],
           [0.732, 0.73], [0.474, 0.47], [0.94, 0.94], [0.607, 0.61], [0.37, 0.37], [0.856, 0.85], [0.988, 0.99], [0.623, 0.62],
           [0.72, 0.71], [0.684, 0.68], [2.188, 2.18], [1.269, 1.27], [0.466, 0.46], [0.748, 0.75], [0.461, 0.46], [0.301, 0.3],
           [0.584, 0.57], [1.05, 1.03], [0.339, 0.34], [0.616, 0.61], [0.367, 0.37], [0.255, 0.26], [0.283, 0.28], [0.565, 0.57],
           [0.425, 0.42], [0.28, 0.28], [0.429, 0.43], [1.127, 1.11], [0.595, 0.59], [0.378, 0.38], [0.179, 0.18], [1.182, 1.18],
           [0.71, 0.71], [0.462, 0.46], [0.472, 0.46], [0.64, 0.63], [0.744, 0.75], [0.488, 0.49], [0.144, 0.14], [0.491, 0.49],
           [0.071, 0.07], [0.785, 0.79], [0.753, 0.76], [0.473, 0.47], [0.618, 0.61], [0.802, 0.8], [0.438, 0.43], [0.278, 0.28],
           [1.055, 1.05], [0.648, 0.65], [1.327, 1.3], [1.03, 1.03], [0.657, 0.66], [0.297, 0.29], [0.833, 0.82], [0.665, 0.66],
           [0.453, 0.45], [0.096, 0.1], [0.513, 0.51], [0.085, 0.08], [0.065, 0.06], [1.411, 1.42], [0.911, 0.92], [1.155, 1.14],
           [0.696, 0.69], [0.624, 0.63], [0.384, 0.38], [1.074, 1.05], [2.129, 2.1], [7.585, 7.71], [1.488, 1.49], [1.006, 1.01],
           [3.643, 3.71], [1.79, 1.78], [1.422, 1.42], [0.846, 0.85], [0.063, 0.06], [0.415, 0.41], [0.797, 0.79], [0.533, 0.53],
           [0.299, 0.3], [0.596, 0.59], [0.254, 0.25], [0.184, 0.18], [0.506, 0.5], [0.879, 0.87], [0.865, 0.86], [0.54, 0.54],
           [1.512, 1.49], [1.546, 1.52], [0.107, 0.11], [0.056, 0.055], [0.06, 0.057], [0.026, 0.027], [0.155, 0.16], [0.039, 0.04],
           [0.052, 0.05], [0.389, 0.38], [0.346, 0.35], [0.245, 0.24], [0.195, 0.2], [0.148, 0.15], [0.174, 0.18], [0.072, 0.07],
           [0.115, 0.115], [0.123, 0.12], [0.015, 0.015], [0.098, 0.11], [0.129, 0.129], [0.105, 0.11], [0.141, 0.15], [0.141, 0.14],
           [0.186, 0.18], [0.068, 0.07], [0.057, 0.06], [0.12, 0.12], [0.234, 0.23], [0.219, 0.23], [0.019, 0.02], [0.054, 0.051],
           [0.083, 0.08], [0.03, 0.03], [0.047, 0.045]]
      - label: "XQR-30"
        style: points
        points:
          [[1.645, 2.94], [1.087, 0.88], [1.5, 0.21], [1.306, 0.7], [0.686, 0.51], [0.904, 0.66], [2.793, 0.63], [3.134, 1.1],
           [0.787, 0.4], [0.485, 0.6], [0.386, 1.36], [1.4, 1.72], [0.718, 1.01], [0.863, 0.57], [0.423, 0.67], [0.686, 0.48],
           [0.453, 0.13], [0.611, 6.63], [0.904, 0.31]]
      - label: "X-shooter/ALMA"
        style: points
        points:
          [[0.083, 0.36], [0.654, 2.81], [0.24, 1.23], [1.918, 9.85], [0.619, 2.66], [1.336, 5.77], [0.187, 1], [0.15, 0.82]]
      - label: "JADES"
        style: points
        points:
          [[0.89, 0.11]]
---

## Plain-language summary
The Eddington ratio says how close a feeding black hole is to its maximum steady brightness. In three tables, some values do not fit their own rows.

## Introduction
The ratio is the total luminosity divided by a fixed number times the mass. The tables print all three, so each row can check itself.

## Methods
We recomputed 247 ratios with each paper's own constant. As a control, 90 per cent of the other cells had to agree within 0.08 dex; all 214 do. All 140 masses recomputed from line widths and brightness agree.

## Results
**XQR-30.** Rows 31 to 42 (SDSS J0100+28 to CFHQS J1509-1) print the ratios of rows 12, 2 to 10, 1 and 11, in that order. The C IV errors are repeated too. Five of the 24 happen to lie close to their row. The paper's comparison figure (arXiv source) uses the right values: seven points match ours within 3 per cent.

**X-shooter/ALMA.** The C IV ratios of P009-10, P065-26, P065-19 and J2100-1715 are too high for the printed luminosity. The paper fitted the dimmed light around C IV separately here, so a second luminosity may have entered; we cannot tell. The Mg II ratios, which the paper prefers, are right. P009-10 has only C IV; with 0.08 in place of 0.36, the sample median does not move (0.47 by our count, 0.48 in the paper).

**JADES.** The row of GN-11836 gives a mass of 10^6.97 Suns. The printed mass of 10^6.06 would need a line width of 548 km/s, below the 800 km/s the fit allowed. The first arXiv version printed 10^7.00, and the figure in the second still shows that value.

## Discussion
| Object | Printed (C IV, Mg II) | Recomputed |
|---|---|---|
| SDSSJ0100+28 | 2.94, 0.77 | 1.65, 0.86 |
| ATLASJ025-33 | 0.88, 0.21 | 1.09, 1.50 |
| ULASJ0148+06 | 0.70, 0.68 | 1.31, 0.58 |
| PSOJ036+03 | 0.51, 0.66 | 0.69, 0.90 |
| QSOJ0439+1634 | 0.63, 1.10 | 2.79, 3.13 |
| SDSSJ0818+17 | 0.40, 0.60 | 0.79, 0.48 |
| SDSSJ0836+00 | 1.36, 1.72 | 0.39, 1.40 |
| SDSSJ0927+20 | 0.48, 1.01 | 0.48, 0.72 |
| SDSSJ1030+05 | 0.55, 0.57 | 0.57, 0.86 |
| SDSSJ1306+03 | 0.67, 0.48 | 0.42, 0.69 |
| ULASJ1319+09 | 0.71, 0.13 | 0.81, 0.45 |
| CFHQSJ1509-1 | 6.63, 0.31 | 0.61, 0.90 |
| P009-10 | 0.36, 2.81 | 0.08, 0.65 |
| P065-26 | 1.23, 9.85 | 0.24, 1.92 |
| P065-19 | 2.66, 5.77 | 0.62, 1.34 |
| J2100-1715 | 1.00, 0.82 | 0.19, 0.15 |

The last four rows give two C IV recipes (VP06, Coatman). Tortosa et al. (2024, arXiv:2410.12786) print two of these values, 0.57 for J1030+05 and 0.48 for J1306+03, citing XQR-30. Their own luminosities and masses give 0.56 and 0.51, so their table is hardly affected.

*AI assistance: Claude (Anthropic) did the queries, coding, checks and drafting under the author's direction.*

## Corrections

- 1 January 2027: Added batch_count: 17, the number of objects that carry the finding. Nothing else changed.
