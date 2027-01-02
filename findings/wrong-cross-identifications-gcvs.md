---
id: wrong-cross-identifications-gcvs
name: "44 Names in the Variable Star Catalogue GCVS That Belong to Another Part of the Sky"
short_description: "Names in the GCVS identification file whose own position is over 1 degree from their variable"
claim: "In the identification file of the General Catalogue of Variable Stars (GCVS) as read on 2027-01-01, 44 names listed for 41 variables belong more than 1 degree away. In 15, a southern star has a BD number with a plus sign."
claim_type: audit
kind: literature-correction
batch_count: 41
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Variable stars"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "DZ Pyx"
  - "V5815 Sgr"
  - "BD-19 2531"
  - "V0628 Car"
summary_rows:
  - label: "Rows counted"
    value: "44"
    dim: "on 41 variables, out of 232524 identifications in the file"
  - label: "Sign slips"
    value: "13"
    dim: "12 BD numbers, one ASAS name"
  - label: "One character or a swap"
    value: "10"
    dim: "a fitting name is shown for each"
  - label: "Plus sign, no name shown"
    value: "3"
    dim: "BD numbers on southern stars"
  - label: "Other"
    value: "18"
    dim: "no name one slip away found; five are also listed for another known variable"
  - label: "Left open"
    value: "22, and 2 borderline"
    dim: "not counted"
reproduce:
  command: "python3 findings/code/wrong-cross-identifications-gcvs/check.py"
  files:
    - path: findings/code/wrong-cross-identifications-gcvs/rows.csv
      label: "Every flagged row: written name, where it lies, fitting name, evidence, status"
    - path: findings/code/wrong-cross-identifications-gcvs/check.py
      label: "Recomputes the numbers in the text (Python, standard library only)"
    - path: findings/code/wrong-cross-identifications-gcvs/control.csv
      label: "How many names of each class were checked and agree"
    - path: findings/code/wrong-cross-identifications-gcvs/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/wrong-cross-identifications-gcvs/build.py
      label: "How rows were flagged (needs downloads and SIMBAD)"
    - path: findings/code/wrong-cross-identifications-gcvs/supports.py
      label: "Lists the supports of each row and sets its status (needs SIMBAD)"
  data_inputs: "GCVS gcvs5.txt and crossid.txt (sai.msu.su); NSV positions (VizieR B/gcvs); Hipparcos (I/239); HD (III/135A); SAO (I/131A); Bright Star Catalogue (V/50); SIMBAD"
credit:
  observed_by: "The observers behind the catalogues compared"
  measured_by: "Samus et al. and the GCVS team, who compile the catalogue and its identification file"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "GCVS 5.1; SIMBAD; Hipparcos; HD; SAO"
  release: "gcvs5.txt and crossid.txt as read on 2027-01-01"
  usage_rules: "Public catalogues."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex index, 2027-01-01"
    - "The GCVS remarks file"
    - "Zenodo and Crossref searches and one arXiv query, 2027-01-01"
  result: "We found no list of these rows. The remarks file has no note on these identifications. Not opened: the GCVS news page (no answer) and NASA ADS."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/wrong-cross-identifications-gcvs/chart.csv", "x": "x", "y": ["y"], "by": "kind", "log": "y"}
    mode: "scatter"
    x_label: "Declination of the variable (deg)"
    y_label: "Distance of the written name (deg)"
    y_log: true
    series:
      - label: "One character or a swap"
        style: points
        points:
          [[-58.16, 15.8], [26.11, 92.77], [23.75, 11.97], [-75.11, 3.85], [53.5, 57.4], [9.16, 3.33], [27.75, 35.78], [57.52, 62.74],
           [5.27, 80.13], [-4.1, 74.38]]
      - label: "Other"
        style: points
        points:
          [[-32.02, 2.33], [13.11, 9.84], [-64.32, 104.43], [22.37, 6.93], [-13.62, 34.47], [-46.65, 2.93], [86.58, 140.58], [12.83, 4.83],
           [9.41, 69.98], [-50.45, 65.57], [-54.95, 56.14], [-69.79, 2.44], [5.16, 14.04], [5.16, 14.04], [-73.6, 30.01], [-73.6, 29.27],
           [-73.6, 29.27], [-20.09, 3.38], [-2.76, 6.32], [-2.59, 42.91], [-1.75, 4.22]]
      - label: "Sign slip"
        style: points
        points:
          [[-20.43, 62.83], [-11.11, 23.76], [-12.13, 24.91], [-18.87, 40.93], [-1.84, 13.09], [13.85, 27.7], [-7.94, 16.67], [-14.98, 98.69],
           [-15.11, 30.24], [-1.38, 12.18], [-21.11, 85.01], [-22.58, 44.86], [-18.57, 36.89]]
---

## Plain-language summary

The variable star catalogue lists other names for each star. Some point elsewhere in the sky, so searching by them can find the wrong star.

## Introduction

The file links GCVS names to Hipparcos, HD, BD, IRAS, GSC and survey names.

## Methods

Where a name has its own position (Hipparcos, HD, SAO or Bright Star catalogue, coordinates in the name, declination zone, SIMBAD, or the median place of a GSC region), it was compared with the variable's position. Names more than 1 degree away were flagged.

A flagged row is counted only with at least two independent supports that the name, and not the variable's position, is at fault:

- SIMBAD has a name one character or one swap away at the variable.
- The brightness there fits the GCVS range, and the named star's does not.
- The written name belongs to another known variable.
- Another catalogue's name in the same GCVS rows falls on the variable in SIMBAD. Each catalogue counts once.

This rule was written after we had seen the flagged names.

## Results

44 rows are counted, on 41 variables. Six of the written names also stand in the file under the variable they fit: BD +19 2531, for example, is listed for both DZ Pyx and LV Com. V0628 Car carries three names of V0412 Vel. SIMBAD itself ties one written name to the variable, 1RXS J004408.1-320117 (CF Scl).

SIMBAD shows the minus number at the variable for 12 BD sign slips. The six farthest:

| Variable | In the file | Degrees off | Fits |
|---|---|---|---|
| V591 Hya | BD +14 3136 | 98.7 | BD-14 3136 |
| V5815 Sgr | BD +21 4897 | 85.0 | BD-21 4897 |
| DZ Pyx | BD +19 2531 | 62.8 | BD-19 2531 |
| V5837 Sgr | BD +22 5076 | 44.9 | BD-22 5076 |
| NW Eri | BD +19 0857 | 40.9 | BD-19 857 |
| V5844 Sgr | BD +18 5422 | 36.9 | BD-18 5422 |

V365 Aqr, V1890 Aql and V1894 Aql also carry a plus sign. The data file lists every row.

BD numbers with a plus sign were given north of the 1855 equator. Precession since then moves a star by less than 1 degree in declination. The 15 southern stars lay between 1.5 and 23 degrees south of that equator.

## Discussion

### Limits

Of BD names that SIMBAD knows, 11146 of 11162 agree, and 50 of 50 random ones. Flagged rows with fewer than two supports stay open (22), and two near 1 degree are left out. Names whose region or zone could hide a fault were not tested. The history of GCVS position corrections and light curves were not checked.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 41, the number of objects that carry the finding. Nothing else changed.
