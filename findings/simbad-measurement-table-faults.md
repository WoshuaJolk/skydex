---
id: simbad-measurement-table-faults
name: "SIMBAD Measurement Tables: Wrong Columns or Units for Ten References"
short_description: "Proper motions 1000 times too small, lost minus signs, swapped columns and errors stored as values"
claim: "As read on the IDIA mirror on 2027-01-01, SIMBAD's measurement tables hold a wrong column, unit or sign for ten references, and 10 objects have a main proper motion 1000 times too small as a result. In each case the value differs from what the field is for."
claim_type: correction
kind: correction
batch_count: 1088
uat:
  - "Astronomy databases"
  - "Catalogs"
  - "Proper motions"
  - "Stellar properties"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "2012A&A...542A.105L"
  - "2007MNRAS.374..372L"
  - "2016A&A...592A.156D"
  - "2011ApJ...743..140B"
  - "2019MNRAS.483.1125J"
  - "2019AJ....157...63K"
  - "2014A&A...566A..66G"
  - "2017AJ....154..102U"
  - "2012MNRAS.425.2840D"
  - "2019MNRAS.489.1533L"
summary_rows:
  - label: "Main proper motion"
    value: "10 objects"
    dim: "1000 times too small"
  - label: "References affected"
    value: "10"
    dim: "three measurement tables"
  - label: "Pattern in 20 random references"
    value: "0 proper motions, 0 Fe/H or log g"
    dim: "v sin i equal to error in 0.8%"
reproduce:
  command: "python3 findings/code/simbad-measurement-table-faults/check.py"
  files:
    - path: findings/code/simbad-measurement-table-faults/affected_rows.csv
      label: "Every row compared, with the right value where known"
    - path: findings/code/simbad-measurement-table-faults/control_rows.csv
      label: "Control counts"
    - path: findings/code/simbad-measurement-table-faults/check.py
      label: "Recomputes the counts (Python, no extra packages)"
    - path: findings/code/simbad-measurement-table-faults/chart.csv
      label: "The numbers in the chart"
  data_inputs: "SIMBAD mesPM, mesFe_h, mesRot and basic tables from the IDIA mirror; VizieR tables; arXiv sources of the papers."
credit:
  observed_by: "The authors of the ten references"
  measured_by: "The same authors"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "SIMBAD"
  release: "As read on the IDIA mirror on 2027-01-01"
  usage_rules: "SIMBAD and VizieR are services of the CDS, Strasbourg."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex list of findings"
    - "arXiv search for SIMBAD with errors, erroneous or wrong"
    - "Zenodo search for SIMBAD errors and for four of the bibcodes"
    - "DataCite and Crossref"
  result: "We found no report of these rows. Skydex has a related entry on SIMBAD velocities, simbad-velocity-table-faults. NASA ADS and CDS correction pages were not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/simbad-measurement-table-faults/chart.csv", "x": "paper", "y": ["simbad"]}
    mode: "scatter"
    x_label: "[Fe/H] in the paper"
    y_label: "Value in SIMBAD"
    series:
      - label: "Value in SIMBAD"
        style: points
        points:
          [[0.057, 57], [-0.02, 20], [-0.048, 48], [0.016, 16], [-0.07, 70], [0.057, 57], [0.044, 44], [-0.034, 34],
           [-0.067, 67], [-0.022, 22], [0.128, 128], [0.03, 30], [-0.077, 77], [-0.017, 17], [-0.08, 80], [-0.087, 87],
           [0.003, 3], [0.058, 58], [-0.076, 76], [-0.068, 68], [0.036, 36], [-0.133, 133], [-0.089, 89], [-0.068, 68],
           [0.028, 28], [0.106, 106], [-0.059, 59], [-0.022, 22], [0.043, 43], [0.083, 83], [0.088, 88], [-0.023, 23],
           [-0.014, 14], [0.088, 88], [0.065, 65], [0.004, 4], [0.036, 36], [0.057, 57], [0, 0], [0.067, 67],
           [-0.111, 111], [-0.115, 115], [0.03, 30], [-0.007, 7], [-0.051, 51], [0.037, 37], [-0.096, 96], [-0.018, 18],
           [-0.093, 93], [0.045, 45], [-0.002, 2], [0.01, 10], [-0.099, 99], [-0.128, 128], [-0.011, 11], [-0.103, 103],
           [-0.117, 117], [-0.021, 21], [0.138, 138], [0.058, 58], [0.043, 43], [-0.064, 64], [0.118, 118], [-0.068, 68],
           [-0.03, 30], [-0.066, 66], [-0.045, 45], [0.082, 82], [0.077, 77], [0.095, 95], [-0.037, 37], [-0.006, 6],
           [0.056, 56], [-0.041, 41], [-0.086, 86], [0.015, 15], [-0.096, 96], [0, 0], [0.009, 9], [0.023, 23],
           [-0.053, 53]]
---
## Plain-language summary
SIMBAD is a database that astronomers use to look up objects. Some numbers copied into its measurement tables sit in the wrong column or unit. We compared each with the table in its source paper.

## Methods
We screened the proper motion, stellar parameter and rotation tables for references that disagree with other references in a regular way. We then compared each affected row with the paper's arXiv source, and with VizieR where it holds the table. Rows were matched by star name or position, separately from the values. SIMBAD's field descriptions give mas/yr, the logarithm of surface gravity in cm/s² and metallicity relative to the Sun, so none of the ten follows from a SIMBAD convention.

## Results
| Reference | Quantity | What SIMBAD holds | Rows matching | What to do |
|---|---|---|---|---|
| 2012A&A...542A.105L | proper motion | arcsec/yr in mas/yr fields | 30/30 (arXiv) | use Gaia; see below |
| 2007MNRAS.374..372L | proper motion | value times 10,000, sign lost | 129/147 RA, 137/147 Dec; the other 28 values are correct (both) | use the paper |
| 2016A&A...592A.156D | [Fe/H] | times 1000, sign lost | 108/108, 81 stars (both) | use the paper |
| 2011ApJ...743..140B | log g, [Fe/H] | swapped | 117/117 (both) | swap back |
| 2019MNRAS.483.1125J | v sin i | its error | 216/216 (VizieR; 6 sample rows in arXiv); in 68 the error equals the value | use the paper |
| 2019AJ....157...63K | log g | log L/Lsun | 87/87 (both) | ignore |
| 2014A&A...566A..66G | log g | H-alpha index | 271/271 (both) | ignore |
| 2017AJ....154..102U | log g | flux-weighted gravity | 67/67 (arXiv; 23 also VizieR) | add 4 log(Teff/10,000) |
| 2012MNRAS.425.2840D | log g | heliocentric velocity | 38/38 (arXiv) | use the paper's log g |
| 2019MNRAS.489.1533L | [Fe/H] | stellar mass | 51/51 (arXiv) | use the paper |

The 10 objects with a wrong main proper motion are those in the first reference whose `basic` entry cites it. Gaia DR4 lists no source within 5 arcsec of any of them. The other 20 have a main proper motion from Gaia or later work. After multiplying by 1000, the total sizes agree with it (median ratio 0.98), and the directions do not (median difference 287 mas/yr). We did not settle why, so the row should not be used for a direction.

Where VizieR was compared it agrees with the paper.

Two further references, 2011AJ....142..136L and 2014A&A...565A.100M, give iron as a logarithmic abundance near 7.5. SIMBAD copies the numbers correctly into its [Fe/H] field, which elsewhere is relative to the Sun.

## Control and limits
Across 20 random references per table, no row showed the proper motion, swap or scaling patterns; v sin i equalled its error in 135 of 16,922 rows. This control compares SIMBAD rows with each other and with SIMBAD's main values, not with papers. The acceptance rule (80% of at least 20 rows, under 30% when shuffled) was written after the first screens. Only the mirror was read: the main SIMBAD site was unavailable to us, so we cannot say whether it shows the same rows. For 2012A&A...542A.105L, 2012MNRAS.425.2840D and 2019MNRAS.489.1533L we read the arXiv version only, which may differ from the journal. Large references were skipped, and other faults may remain.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 1088, the number of objects that carry the finding. Nothing else changed.
