---
id: wrong-limb-darkened-diameters-jmdc-vizier
name: "74 Wrong Limb-Darkened Diameters in VizieR's Copy of the JMDC"
short_description: "A diameter column that holds the limb-darkening factor for one survey of supergiants"
claim: "In the JMMC Measured Stellar Diameters Catalogue as served by the IDIA mirror of VizieR (II/345), read on 2027-01-01, the limb-darkened diameter of 74 stars from one paper holds the correction factor (1.017 to 1.030). The paper and the current JMDC file give 1.046 to 3.970 mas. The JMDC page itself held the factor in 2021 and 2022."
claim_type: audit
kind: literature-correction
batch_count: 74
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Stellar radii"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "II/345"
  - "HD 216946"
  - "HD 4817"
  - "2009MNRAS.394.1925V"
summary_rows:
  - label: "Rows affected"
    value: "74"
    dim: "every row of bibcode 2009MNRAS.394.1925V"
  - label: "More than 10% low"
    value: "71"
    dim: "34 of them by more than a factor of 2"
  - label: "Largest factor"
    value: "3.86"
    dim: "3.970 mas served as 1.029"
  - label: "Second slip"
    value: "11"
    dim: "rows of RS Puppis hold an uncertainty, also in the current JMDC"
reproduce:
  command: "python3 findings/code/wrong-limb-darkened-diameters-jmdc-vizier/check.py"
  files:
    - path: findings/code/wrong-limb-darkened-diameters-jmdc-vizier/rows.csv
      label: "Each row: VizieR value, current JMDC value, paper value"
    - path: findings/code/wrong-limb-darkened-diameters-jmdc-vizier/check.py
      label: "Recomputes the numbers in the text (Python, standard library only)"
    - path: findings/code/wrong-limb-darkened-diameters-jmdc-vizier/older.csv
      label: "The 74 rows in archived copies of the JMDC page, 2021 to 2025"
    - path: findings/code/wrong-limb-darkened-diameters-jmdc-vizier/rs_pup.csv
      label: "The 11 rows of RS Puppis with the paper's uncertainties"
    - path: findings/code/wrong-limb-darkened-diameters-jmdc-vizier/older.py
      label: "How older.csv was made (needs the network)"
    - path: findings/code/wrong-limb-darkened-diameters-jmdc-vizier/totals.csv
      label: "How the two copies of the catalogue compare as a whole"
    - path: findings/code/wrong-limb-darkened-diameters-jmdc-vizier/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/wrong-limb-darkened-diameters-jmdc-vizier/build.py
      label: "How rows.csv was made (needs the network and pdftotext)"
  data_inputs: "VizieR II/345 (IDIA mirror); jmdc.jmmc.fr export; archived copies of jmdc.jmmc.fr at the Internet Archive; arXiv:0811.4239 tables 6 and 7; arXiv:1701.05192 table 2"
credit:
  observed_by: "van Belle, Creech-Eakman and Hart, with the Palomar Testbed Interferometer"
  measured_by: "van Belle, Creech-Eakman and Hart (diameters); Duvert and the JMMC (catalogue)"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "JMDC; VizieR II/345; arXiv:0811.4239"
  release: "as read on 2027-01-01; II/345 publication date 2021-09-14"
  usage_rules: "Public catalogues."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex index, 2027-01-01"
    - "One Zenodo search and one arXiv query, 2027-01-01"
  result: "We found no note of this. The JMDC corrected the 74 rows between June 2022 and July 2025; the VizieR copy is older. Not opened: NASA ADS, the CDS server in Strasbourg, and the ReadMe of II/345 (page not available)."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/wrong-limb-darkened-diameters-jmdc-vizier/chart.csv", "x": "x", "y": ["y"], "by": "kind"}
    mode: "scatter"
    x_label: "Diameter in the paper (mas)"
    y_label: "Diameter in the table (mas)"
    series:
      - label: "Served by VizieR II/345"
        style: points
        points:
          [[2.323, 1.017], [2.643, 1.017], [3.188, 1.017], [1.245, 1.017], [1.448, 1.018], [2.955, 1.018], [1.336, 1.018], [1.046, 1.019],
           [1.525, 1.02], [1.569, 1.02], [2.151, 1.02], [1.788, 1.02], [1.765, 1.021], [2.684, 1.021], [1.976, 1.021], [1.488, 1.021],
           [1.619, 1.021], [1.126, 1.021], [1.118, 1.023], [1.852, 1.023], [3.149, 1.025], [2.373, 1.025], [1.726, 1.025], [2.189, 1.025],
           [2.01, 1.025], [2.662, 1.025], [1.06, 1.025], [1.584, 1.025], [1.618, 1.025], [1.426, 1.025], [1.319, 1.026], [2.822, 1.026],
           [1.648, 1.026], [1.208, 1.026], [1.533, 1.026], [3.007, 1.028], [2.262, 1.028], [1.924, 1.028], [2.803, 1.028], [2.315, 1.028],
           [2.741, 1.028], [1.753, 1.028], [2.798, 1.028], [1.153, 1.028], [2.326, 1.028], [1.448, 1.028], [2.693, 1.028], [1.581, 1.028],
           [1.884, 1.028], [3.97, 1.029], [2.415, 1.029], [2.8, 1.029], [1.191, 1.029], [2.453, 1.029], [2.599, 1.029], [2.9, 1.029],
           [2.16, 1.029], [2.457, 1.029], [2.661, 1.029], [1.356, 1.029], [1.565, 1.029], [1.415, 1.029], [1.556, 1.029], [1.823, 1.029],
           [2.19, 1.03], [2.86, 1.03], [1.862, 1.03], [2.319, 1.03], [2.818, 1.03], [2.893, 1.03], [2.002, 1.03], [1.644, 1.03],
           [2.023, 1.03], [2.913, 1.03]]
      - label: "Current JMDC file"
        style: points
        points:
          [[2.323, 2.323], [2.643, 2.643], [3.188, 3.188], [1.245, 1.245], [1.448, 1.448], [2.955, 2.955], [1.336, 1.336], [1.046, 1.046],
           [1.525, 1.525], [1.569, 1.569], [2.151, 2.151], [1.788, 1.788], [1.765, 1.765], [2.684, 2.684], [1.976, 1.976], [1.488, 1.488],
           [1.619, 1.619], [1.126, 1.126], [1.118, 1.118], [1.852, 1.852], [3.149, 3.149], [2.373, 2.373], [1.726, 1.726], [2.189, 2.189],
           [2.01, 2.01], [2.662, 2.662], [1.06, 1.06], [1.584, 1.584], [1.618, 1.618], [1.426, 1.426], [1.319, 1.319], [2.822, 2.822],
           [1.648, 1.648], [1.208, 1.208], [1.533, 1.533], [3.007, 3.007], [2.262, 2.262], [1.924, 1.924], [2.803, 2.803], [2.315, 2.315],
           [2.741, 2.741], [1.753, 1.753], [2.798, 2.798], [1.153, 1.153], [2.326, 2.326], [1.448, 1.448], [2.693, 2.693], [1.581, 1.581],
           [1.884, 1.884], [3.97, 3.97], [2.415, 2.415], [2.8, 2.8], [1.191, 1.191], [2.453, 2.453], [2.599, 2.599], [2.9, 2.9],
           [2.16, 2.16], [2.457, 2.457], [2.661, 2.661], [1.356, 1.356], [1.565, 1.565], [1.415, 1.415], [1.556, 1.556], [1.823, 1.823],
           [2.19, 2.19], [2.86, 2.86], [1.862, 1.862], [2.319, 2.319], [2.818, 2.818], [2.893, 2.893], [2.002, 2.002], [1.644, 1.644],
           [2.023, 2.023], [2.913, 2.913]]
---

## Plain-language summary

A catalogue of star sizes, as served by the VizieR service, gives the wrong number for 74 large stars. Nearly half of them appear at less than half their measured size. The catalogue's own site has since corrected them.

## Introduction

The JMDC collects published angular diameters. VizieR table II/345 is a copy that programs query, dated 2021-09-14. It describes LDdiam as the limb-darkened disk diameter and mu-lambda as the conversion from uniform to limb-darkened disk.

## Methods

II/345 was read on 2027-01-01 at the IDIA mirror of VizieR in South Africa. The main VizieR site at CDS could not be reached that day. We compared the table with the current JMDC export, with archived copies of the JMDC page, and with Tables 6 and 7 of the source paper (van Belle, Creech-Eakman and Hart, arXiv:0811.4239). We then looked in every row for LDdiam equal to mu-lambda, and for LDdiam far from the uniform-disk diameter.

## Results

### 74 stars of one paper

LDdiam equals mu-lambda. In the paper and the current JMDC file it is the product of that factor and the uniform-disk diameter. The uniform-disk diameters in II/345 are right.

| Star | II/345 | Paper and current JMDC (mas) |
|---|---|---|
| HD 216946 | 1.029 | 3.970 |
| HD 20902 | 1.017 | 3.188 |
| HD 4817 | 1.030 | 2.860 |

The slip was in the JMDC itself: its page held the factor in all 74 rows on 2021-10-17 and 2022-06-22. By 2025-07-12 all 74 held the diameter. The VizieR copy we read still has the older values.

### 11 rows of RS Puppis

These rows (2017A&A...600A.127K) have a uniform-disk diameter of 0.80 to 0.98 mas and an LDdiam of 0.017 to 0.23. In ten, LDdiam equals the sum of the two uncertainties in Table 2 of the paper (arXiv:1701.05192). The eleventh has 0.23 where the sum is 0.023. The current JMDC file has the same values.

No other paper shows either slip.

## Discussion

### Limits

The largest of the 74 errors is a factor of 3.86. Our first rule asked for a factor of 10, which these rows miss; a later comparison of the two diameter columns found them. We had also planned to check, over the whole table, that LDdiam is mu-lambda times the uniform-disk diameter. That check failed as planned, since mu-lambda holds something other than such a factor in 338 rows; where it lies between 1 and 1.2, 131 of 132 rows from other papers agree. Nine single rows from eight other papers have unusual ratios and were not followed up. II/345 was read at one mirror, and the main site may hold a newer version. The fault is in the values, and the JMDC page of 2021 and 2022 shows the same ones, so it did not start at the mirror. 36 of its 2013 rows found no partner in the current file. Both papers were read as preprints.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 74, the number of objects that carry the finding. Nothing else changed.
