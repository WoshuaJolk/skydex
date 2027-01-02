---
id: wrong-star-rows-in-three-orbit-catalogues
name: "73 Wrong Star Numbers or Positions in ORB6, the MSC, and SB9 as Served by VizieR"
short_description: "Rows of three double-star catalogues that carry the number or position of another star"
claim: "In three catalogues as read on 2027-01-01, 73 rows carry a star number that belongs to another star or a position away from their star: 36 in the Sixth Catalog of Orbits of Visual Binary Stars (ORB6), 29 in the SB9 catalogue of spectroscopic binary orbits as served by VizieR, and 8 in the Multiple Star Catalog (MSC). Twelve of the SB9 positions follow one slip, a lost leading zero in the seconds."
claim_type: audit
kind: literature-correction
batch_count: 69
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Visual binary stars"
  - "Spectroscopic binary stars"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "AI Phe"
  - "WDS 01096-4616"
  - "SB9 4060"
  - "WDS 02363+4012"
summary_rows:
  - label: "ORB6"
    value: "36 rows"
    dim: "35 with a wrong number, 1 with a wrong position"
  - label: "SB9 (VizieR copy)"
    value: "29 systems"
    dim: "18 with a wrong number, 13 with a wrong position, 2 of them with both"
  - label: "MSC"
    value: "8 components"
    dim: "wrong number, still on the live pages"
  - label: "All other rows"
    value: "about 99 per cent agree"
    dim: "ORB6 3566 of 3611, SB9 3013 of 3042, MSC 4102 of 4116"
  - label: "Control"
    value: "49, 50 and 50 of 50"
    dim: "random ORB6, SB9 and MSC rows that agree"
reproduce:
  command: "python3 findings/code/wrong-star-rows-in-three-orbit-catalogues/check.py"
  files:
    - path: findings/code/wrong-star-rows-in-three-orbit-catalogues/rows.csv
      label: "The flagged rows, with the number in the row and the one that fits"
    - path: findings/code/wrong-star-rows-in-three-orbit-catalogues/check.py
      label: "Recomputes the numbers in the text (Python, standard library only)"
    - path: findings/code/wrong-star-rows-in-three-orbit-catalogues/orb6_numbers.csv
      label: "Every ORB6 star number with both positions"
    - path: findings/code/wrong-star-rows-in-three-orbit-catalogues/sb9_numbers.csv
      label: "Every SB9 HD and HIP number with both positions"
    - path: findings/code/wrong-star-rows-in-three-orbit-catalogues/msc_numbers.csv
      label: "Every MSC HD and HIP number with both positions"
    - path: findings/code/wrong-star-rows-in-three-orbit-catalogues/msc_not_counted.csv
      label: "MSC disagreements left out, and why"
    - path: findings/code/wrong-star-rows-in-three-orbit-catalogues/versions.txt
      label: "The dated copies of ORB6 that were compared"
    - path: findings/code/wrong-star-rows-in-three-orbit-catalogues/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/wrong-star-rows-in-three-orbit-catalogues/build.py
      label: "How the csv files were made (needs downloads)"
  data_inputs: "ORB6 orbit file; SB9 (VizieR B/sb9); MSC (VizieR J/ApJS/235/6 and its live pages); Hipparcos (I/239); HD (III/135A); SIMBAD; WDS (B/wds)"
credit:
  observed_by: "The observers of each orbit; Hipparcos"
  measured_by: "The authors of the orbits; the compilers of ORB6 and SB9"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below. ORB6 is kept by the Washington Double Star team; SB9 is by Pourbaix et al. (2004); the MSC is by A. Tokovinin."
data:
  survey: "ORB6; SB9; MSC; Hipparcos; HD"
  release: "ORB6, SB9 and MSC as read on 2027-01-01"
  usage_rules: "Public catalogues."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex index and the text of all findings in a copy of the repository, 2027-01-01"
    - "Merle et al. (arXiv:2602.17870), full text"
    - "The notes file and the master file of ORB6"
    - "arXiv, Zenodo, DataCite and Crossref searches, 2027-01-01"
  result: "We found no list of these rows. The ORB6 notes name the fitting number for one pair (05229-4219) and mention none of the others. Two MSC rows from the 2023 copy have since been corrected on its live pages and are not counted. Merle et al. report 15 SB9 systems with wrong coordinates without listing them; some of our SB9 positions may be among theirs. Not opened: the SB9 web page (connection refused, so its rows may differ from the VizieR copy), the ORB6 reference file, any maintainers' errata, and NASA ADS."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/wrong-star-rows-in-three-orbit-catalogues/chart.csv", "x": "x", "y": ["y"], "by": "catalogue", "log": "y"}
    mode: "scatter"
    x_label: "Declination of the row (deg)"
    y_label: "Distance to the star named (deg)"
    y_log: true
    series:
      - label: "ORB6"
        style: points
        points:
          [[-48.26, 19.6386], [-18.22, 28.9481], [43.17, 10.0167], [-57.34, 25.0433], [-21.64, 8.7936], [-24.98, 4.8802], [5.64, 8.069], [5.08, 54.2329],
           [16.51, 38.9517], [17.2, 10.2528], [-3.87, 29.3799], [-42.32, 40.2778], [-24.26, 35.1026], [25.94, 8.1148], [-26.52, 49.6872], [-54.42, 40.4725],
           [-63.98, 70.2077], [-6.03, 66.7373], [-55.62, 130.312], [-36.02, 19.2679], [37.91, 94.1773], [-14.66, 30.9274], [25.09, 81.8193], [-67.24, 4.9841],
           [12.66, 49.3932], [-8.18, 6.7145], [52.38, 60.8519], [43.65, 89.8515], [15.91, 18.4021], [-31.26, 36.8282], [4.29, 40.4967], [4.29, 40.4967],
           [-18.69, 70.4073], [-3.6, 38.0214], [-71.31, 18.0278], [-58.3, 12.0323]]
      - label: "SB9"
        style: points
        points:
          [[15, 0.7098], [41.79, 91.6329], [25.47, 96.3362], [31.26, 41.7673], [9.9, 49.6345], [16.8, 134.2378], [59.93, 6.3147], [38.1, 52.1818],
           [70.02, 133.8242], [45.67, 99.042], [-43.97, 21.5562], [17.9, 81.8354], [-5.4, 133.819], [-71.46, 46.2194], [-71.46, 46.2194], [-71.46, 46.2194],
           [-59.98, 19.908], [-43.02, 69.9122], [3.07, 47.162], [37.23, 0.2842], [10.27, 0.0875], [-45.36, 0.1261], [-59.98, 0.156], [-43.96, 0.0266],
           [-14.82, 0.0544], [-51.91, 0.1755], [-51.34, 0.0167], [-15.8, 0.0249], [-15.8, 0.0249], [-30.92, 0.0167], [-43.02, 0.0192]]
      - label: "MSC"
        style: points
        points:
          [[40.2, 25.572], [-5.39, 64.2876], [15.35, 1.0712], [18.68, 102.3424], [18.68, 102.3327], [30.79, 4.0303], [63.7, 100.5012], [34.56, 72.6196],
           [33.6, 18.4098]]
---

## Plain-language summary

Three catalogues of double and multiple stars give some entries another star's number or position, so joined tables can attach an orbit to the wrong star.

## Introduction

ORB6 lists orbits of pairs seen as two stars, SB9 orbits measured from changing speed, and the MSC systems of three or more stars. All give Hipparcos (HIP) and Henry Draper (HD) numbers.

## Methods

Each of their HIP and HD numbers was looked up in the Hipparcos or HD catalogue and its position compared with the row's. The limits were 60 arcseconds for HIP and 600 for HD, whose positions are coarse. SIMBAD covered other names. A replacement is given only where it falls at the row's position.

## Results

ORB6 has 35 rows with a wrong number and one with a wrong position, SB9 has 29 systems, and the MSC 8 components. Most wrong numbers have one changed or two swapped digits. The 35 ORB6 positions agree with the Washington Double Star catalogue, so the number is at fault. For 16 of these pairs the master file of ORB6 gives the fitting number beside another orbit. The ORB6 row with a wrong position is AI Phe, 12 degrees off, at the place of the next Hipparcos number.

Thirteen SB9 positions are off. In 12, all between systems 4023 and 4072, a leading zero of the seconds was lost: 04.79 seconds became 47.86. With the zero put back, all 12 agree with their star to 2 arcseconds. Systems 4061, 4071 and 4074 show the same slip below our limit and are not counted. The position of SB9 2339 is that of BD+03 2718, 47 degrees away.

The 12 largest distances:

| Catalogue and row | In the row | Should be | Degrees off |
|---|---|---|---|
| SB9 3035 (90 Leo) | HD 4456 | HD 100600 | 134 |
| SB9 3651 (6 Dra) | HD 109951 | HD 109551 | 134 |
| SB9 4041 (EY Cet) | HD 103563 | HD 10353 | 134 |
| ORB6 11170-5537 | HIP 5513 | HIP 55113 | 130 |
| MSC 12575+1842 B | HIP 62239 | HIP 63239 | 102 |
| MSC 18352+6342 A | HD 171323 | HD 172323 | 101 |
| SB9 3657 | HIP 84148 | HIP 84140 | 99 |
| SB9 2639 (56 Peg) | HD 318256 | HD 218356 | 96 |
| ORB6 11499+3754 | HIP 57698 | HIP 57689 | 94 |
| SB9 2587 | HD 218256 | HD 218257 | 92 |
| ORB6 20157+4339 | HIP 13611 | HIP 99862 | 90 |
| SB9 3910 | IY Cam | IY Com | 82 |

## Discussion

The test passes about 99 per cent of all rows, including 49 of 50 random ORB6 rows and 50 of 50 in SB9 and in the MSC. Four more SB9 systems (171, 326, 679 and 1326: GK Per, T Aur, T Leo and SS Cyg) lie 0.3 to 0.5 degrees from their position. They are named after a neighbour, as in "BD +43 740a", and give the position of that neighbour. We read this as a convention and do not count them, but users who match by position should know it.

### Limits

Rows without an HD or HIP number were not tested, nor MSC rows newer than its December 2023 copy. ORB6 offsets under one degree are not counted, since fast-moving stars produce them. We could not reach the SB9 web page, so some SB9 rows may be right there. Two SB9 rows (559 and 2587) hold the right number beside the wrong one. Maintainers may know of some rows.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 69, the number of objects that carry the finding. Nothing else changed.
