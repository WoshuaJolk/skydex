---
id: ned-d-distance-column-65-rows
name: "NED-D: 25 Distances Follow Redshift, and 65 Miss a Factor of One Plus Redshift"
short_description: "A list of distances found without redshift has 25 rows that equal redshift values, and 65 with a slip in megaparsecs"
claim: "In NED-D release 17.1.2, the 25 distance moduli credited to Terlevich et al. (2015) lie within 0.011 mag of a standard redshift curve, while the moduli computed from that paper's own table scatter about it by 0.91 mag. These 25 rows and 40 others also have a value in column D (metric distance, Mpc) that differs by a factor of 1+z from the list's own definition: 51 are too small (by up to 3.3 times) and 14 too large. For 7 of the 65 we did not settle whether column D or the modulus is at fault."
claim_type: audit
kind: literature-correction
batch_count: 56
uat:
  - "Galaxy distances"
  - "Astronomy databases"
  - "Catalogs"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "NED-D"
  - "SN 1992bp"
  - "SN 1995K"
summary_rows:
  - label: "Moduli equal to redshift values"
    value: "25 rows"
    dim: "within 0.011 mag; one source paper"
  - label: "Distances that differ"
    value: "65 rows"
    dim: "51 divided by 1+z twice, 14 not divided"
  - label: "Size of the error"
    value: "up to 3.3 times"
    dim: "redshifts 0.04 to 2.3 in the 51 rows"
  - label: "Unflagged rows"
    value: "98.3% within 0.022 mag"
    dim: "15,833 rows with a redshift"
reproduce:
  command: "python3 findings/code/ned-d-distance-column-65-rows/check.py"
  files:
    - path: findings/code/ned-d-distance-column-65-rows/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/ned-d-distance-column-65-rows/flagged.csv
      label: "Every row the comparison flagged"
    - path: findings/code/ned-d-distance-column-65-rows/terlevich.csv
      label: "The 25 Terlevich et al. rows beside the numbers in the paper's table"
    - path: findings/code/ned-d-distance-column-65-rows/sources_z01.csv
      label: "How closely 46 source papers follow a redshift curve"
    - path: findings/code/ned-d-distance-column-65-rows/paper_moduli.csv
      label: "The modulus in each source paper"
    - path: findings/code/ned-d-distance-column-65-rows/paper_totals.csv
      label: "Rows per source paper"
    - path: findings/code/ned-d-distance-column-65-rows/releases.csv
      label: "The same comparison on 21 releases"
    - path: findings/code/ned-d-distance-column-65-rows/unaffected_with_z.csv
      label: "The 15,833 unflagged rows with a redshift"
    - path: findings/code/ned-d-distance-column-65-rows/counts.csv
      label: "Row totals"
    - path: findings/code/ned-d-distance-column-65-rows/check.py
      label: "Recomputes the numbers in the text (Python standard library, a few seconds)"
    - path: findings/code/ned-d-distance-column-65-rows/redshift_curve.py
      label: "Compares each source paper with a redshift curve (standard library, about a minute)"
    - path: findings/code/ned-d-distance-column-65-rows/scan_table.py
      label: "Builds the tables from the NED-D files (standard library, about a minute)"
  data_inputs: "NED-D comma-separated files, release 17.1.2 (2020-04-15) and 20 earlier releases, from https://ned.ipac.caltech.edu/Archive/Distances/, downloaded 2027-01-01; they are not attached."
credit:
  observed_by: "The observers of the supernovae, galaxies and gamma-ray bursts in the papers cited in the text"
  measured_by: "The authors of the papers cited in the text; NED-D is compiled by I. Steer, B. Madore and the NED team"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "NASA/IPAC Extragalactic Database of Distances (NED-D)"
  release: "17.1.2, 2020-04-15"
  usage_rules: "Public NASA/IPAC data."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex: index, and a text search of the findings in a copy of the repository for NED-D, 2027-01-01"
    - "NED-D documentation: the Distances library page and the introduction to redshift-independent distances, 2027-01-01"
    - "Steer et al. (2017), arXiv:1612.09263, the NED-D paper"
    - "arXiv search for NED-D with error, errors or inconsistencies, and with angular diameter distance, 2027-01-01"
    - "Zenodo search for NED-D and redshift-independent distances with error, correction or audit, 2027-01-01"
    - "Chaparro-Molano et al. (2018), arXiv:1805.02578, and arXiv:2503.13658, searched in the text"
  result: "We found no report of these rows. arXiv:2503.13658 names the Terlevich et al. method among those it leaves out. NED's per-object pages answered with an error, so any note there was not read. The two papers on consistency within NED-D work with distance moduli, and we saw no mention of these rows in the passages searched. ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/ned-d-distance-column-65-rows/chart.csv", "x": "z", "y": ["ratio"], "by": "group", "log": "y"}
    mode: "scatter"
    x_label: "Redshift"
    y_label: "Column D over the definition"
    y_log: true
    series:
      - label: "200 other rows drawn at random"
        style: points
        points:
          [[0.468, 0.9996], [0.365, 0.9998], [0.255, 1.0021], [0.061, 1.0031], [0.285, 1.0008], [0.015, 0.998], [0.582, 1.0019], [0.036, 0.9983],
           [0.369, 1.0029], [0.78, 1.0003], [0.316, 0.999], [0.025, 1.0005], [0.613, 0.9986], [0.32, 1.0013], [0.147, 0.9998], [0.201, 0.9978],
           [0.756, 0.9979], [0.296, 1.0017], [0.842, 1.001], [0.071, 1.0011], [0.608, 1.0031], [0.223, 0.9985], [0.276, 0.9986], [0.5, 1.0019],
           [0.239, 0.9984], [0.25, 0.9975], [0.87, 1.0014], [0.496, 0.9989], [0.12, 0.9991], [0.222, 1.0033], [0.27, 1.0015], [0.329, 1.0016],
           [0.027, 1.0018], [0.283, 1.0033], [0.011, 0.9999], [0.304, 1.0019], [0.265, 1.0002], [0.058, 1.003], [0.285, 0.9976], [0.022, 1.0032],
           [0.264, 1.0022], [0.425, 0.9975], [0.37, 0.9981], [0.568, 0.9983], [0.019, 0.9982], [0.85, 0.999], [0.45, 1.0011], [0.036, 0.9988],
           [0.024, 1.0007], [0.95, 1.0009], [1.234, 1.0002], [0.365, 1.0029], [0.139, 0.9994], [0.859, 0.9999], [0.424, 1.0005], [0.171, 1.0001],
           [0.009, 1.0009], [0.063, 1.0005], [0.05, 1.0525], [0.24, 1.0011], [0.335, 1.0018], [0.03, 0.9996], [0.164, 0.9991], [0.953, 1.0007],
           [0.524, 1.0006], [0.808, 1.0022], [0.02, 0.9991], [0.282, 1.0016], [0.193, 1.0016], [0.239, 1.0051], [0.423, 0.9984], [0.31, 1.0016],
           [0.813, 0.9972], [0.234, 1.0003], [0.718, 1.0018], [0.268, 0.9986], [0.839, 1.0026], [0.069, 0.9987], [0.188, 1.0031], [0.026, 1.0224],
           [0.138, 1], [0.152, 0.9977], [0.08, 1.0009], [0.038, 1.0015], [0.069, 0.9991], [0.072, 1.0006], [0.119, 1.0007], [0.45, 0.9995],
           [0.412, 0.9982], [0.407, 1.0003], [0.56, 0.999], [0.85, 1.0035], [0.464, 0.9995], [0.508, 0.9989], [0.34, 1.0019], [0.217, 1.0001],
           [0.71, 0.9996], [0.64, 1.0002], [0.179, 1.0009], [0.71, 1.0003], [0.504, 0.9992], [0.027, 1.0048], [0.037, 0.9984], [0.331, 1.0021],
           [0.504, 1.0037], [0.5, 1.0028], [0.023, 0.9987], [0.034, 1.0015], [0.34, 0.9987], [0.368, 0.9959], [0.24, 0.9975], [0.419, 1.0001],
           [0.64, 0.996], [0.985, 1.0018], [0.347, 1.0035], [0.522, 0.9998], [0.034, 1.0009], [0.033, 0.998], [0.581, 0.9995], [0.039, 1.0004],
           [0.063, 1.0012], [0.015, 1.0011], [0.27, 1.0024], [0.003, 0.9987], [0.162, 1.0039], [0.249, 0.9998], [0.415, 1.002], [0.237, 1.0016],
           [0.261, 1.0009], [0.152, 1.0005], [0.84, 0.9981], [0.077, 0.9984], [0.015, 0.9988], [0.49, 0.9954], [0.044, 0.9994], [0.268, 1.0024],
           [0.643, 0.9987], [0.4, 1.0019], [0.045, 0.9977], [0.55, 1.0004], [0.78, 1.0005], [0.975, 1.0006], [0.125, 0.9984], [0.017, 1.0003],
           [0.444, 1.002], [1.619, 1.0009], [0.701, 0.9995], [0.336, 1.0037], [0.229, 1.0022], [0.027, 0.9999], [0.269, 0.9972], [5.11, 0.9978],
           [0.26, 0.9983], [0.866, 0.9971], [0.83, 0.9996], [0.33, 0.9987], [0.026, 0.9996], [0.177, 1.0002], [0.209, 1.001], [0.025, 0.9995],
           [0.07, 1.0006], [0.537, 0.9975], [0.79, 0.9977], [0.183, 1.0001], [0.173, 1.001], [0.036, 0.9658], [0.265, 0.9957], [0.453, 1.0017],
           [0.31, 0.9996], [0.068, 0.9975], [0.332, 1.0016], [1.1, 1.0005], [0.27, 0.9978], [0.22, 0.9989], [0.426, 1.0017], [0.341, 1.0038],
           [0.463, 1.0012], [0.052, 0.9999], [0.397, 0.9965], [0.64, 0.9976], [0.054, 1.001], [0.679, 0.9993], [0.05, 0.9962], [0.532, 1.004],
           [0.07, 0.9999], [0.587, 0.9983], [0.64, 0.9987], [0.023, 1.0006], [0.155, 0.9982], [0.332, 1.0014], [0.84, 1.0026], [0.43, 1.0011],
           [0.388, 0.9964], [0.333, 0.9983], [0.97, 0.9994], [0.296, 1.0041], [0.961, 0.999], [0.389, 0.9982], [0.392, 1.0001], [0.43, 1.0025]]
      - label: "divided by 1+z twice"
        style: points
        points:
          [[0.044, 0.9598], [1.444, 0.4102], [2.167, 0.3158], [2.234, 0.3104], [0.052, 0.9515], [0.207, 0.8287], [0.156, 0.8661], [0.681, 0.5948],
           [0.04, 0.9641], [0.079, 0.9285], [2.215, 0.3114], [1.543, 0.3928], [0.054, 0.948], [1.412, 0.4161], [0.071, 0.9335], [2.315, 0.3019],
           [0.478, 0.6765], [0.478, 0.6785], [0.478, 0.6754], [0.478, 0.6754], [0.04, 0.9576], [2.191, 0.3134], [0.5, 0.6654], [0.5, 0.6644],
           [2.271, 0.3049], [0.052, 0.9502], [2.177, 0.3154], [1.61, 0.3833], [0.13, 0.886], [2.158, 0.3164], [2.264, 0.3075], [2.181, 0.3158],
           [2.182, 0.3139], [0.97, 0.5072], [0.97, 0.507], [0.44, 0.6944], [0.44, 0.6971], [0.054, 0.9493], [1.3, 0.4338], [0.048, 0.9543],
           [0.133, 0.8832], [1.504, 0.3995], [0.057, 0.9471], [0.101, 0.9082], [0.636, 0.6106], [0.851, 0.5426], [1.477, 0.4044], [2.305, 0.3024],
           [2.174, 0.3165], [2.03, 0.3303], [2.266, 0.3077]]
      - label: "not divided by 1+z"
        style: points
        points:
          [[0.14, 1.1401], [0.074, 1.0737], [0.143, 1.1434], [0.103, 1.1022], [0.14, 1.1393], [0.156, 1.1553], [0.128, 1.1285], [0.06, 1.0596],
           [0.34, 1.3424], [0.078, 1.0778], [0.054, 1.0447], [0.12, 1.1205], [0.133, 1.1332], [0.19, 1.1897]]
---

## Plain-language summary
NED-D lists galaxy distances measured without redshift. In 25 rows the distance is what the redshift alone would give. These and 40 others also have a distance in megaparsecs that does not match the list's own definition, in the worst case three times too small.

## Introduction
NED-D gives each distance as a modulus and, in column D, as a "metric distance": the luminosity distance divided by 1+z (documentation; Steer et al. 2017). The written formula is loose, but both worked examples divide once.

## Methods
We compared D with 10^((m-M-25)/5)/(1+z) for every row of release 17.1.2. A row was flagged if they differ by more than 3% and more than the quoted error, and counted if one factor 1+z explains it to 0.04 mag. We then read the source papers.

## Results
**Moduli that follow redshift.** Terlevich et al. (2015, arXiv:1505.04376) estimate distances of HII galaxies from line width and brightness. NED-D's 25 moduli lie within 0.011 mag of a flat model with H0 = 74.3 km/s/Mpc and matter density 0.3, a curve drawn in the paper. The paper's equations and table give moduli that scatter by 0.91 mag about it. We noticed this during a second check, with no pass line set beforehand. Of 46 sources with five or more rows above z = 0.1, no other follows a redshift curve to 0.02 mag.

**Column D.**

| Source | Rows | D is | Modulus in the paper |
|---|---|---|---|
| Terlevich et al. 2015 | 25 | too small | as above |
| Garnavich et al. 1998 | 8 | too small | 7 match |
| Jha et al. 2007 | 7 | too small | 7 match |
| Folatelli et al. 2013 | 6 | too small | not found |
| Poznanski et al. 2009 | 3 | too small | 3 match |
| Schmidt et al. 1998 | 2 | too small | 2 match |
| de Jaeger et al. 2017 | 13 | too large | 13 match |
| Astier et al. 2006 | 1 | too large | 1 matches |

Of 15,833 unflagged rows with a redshift, 98.3% agree with the definition within 0.022 mag. Where the modulus matches the paper, D is at fault; for the Folatelli rows and one Garnavich row this is open.

The control written beforehand failed: D taken from the next row was flagged only 50% of the time, as neighbouring rows are often the same galaxy. A random row, chosen afterwards, gave 94%. The result rests on the factor 1+z: with shuffled redshifts only 2.6 of 65 rows match.

## Discussion
The 25 moduli cannot serve as tests of cosmology. We do not know how the values arose or which studies used them. NED's object pages could not be opened.

Another 23 rows differ by a factor H0/100, which may be intended, and 42 fit no pattern; neither group is counted.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 56, the number of objects that carry the finding. Nothing else changed.
