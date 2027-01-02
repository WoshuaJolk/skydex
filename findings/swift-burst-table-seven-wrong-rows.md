---
id: swift-burst-table-seven-wrong-rows
name: "Seven Rows to Correct in NASA's Swift Gamma-Ray Burst Table"
short_description: "Seven gamma-ray bursts carry a wrong time, position or redshift in a widely used NASA table"
claim: "On 2027-01-01 at least seven of the 2,046 rows of the Swift GRB Table held a value that the burst's own GCN circulars contradict: five times (GRB 081203B, 130606B, 190531B, 220511A, 241229B), two positions (130606B, 250317B) and one redshift (100316D, 0.014 instead of 0.059). Six of the eight cells hold the value of another burst. HEASARC's copy of the table has the same eight values."
claim_type: audit
kind: literature-correction
batch_count: 7
uat:
  - "Gamma-ray bursts"
  - "Astronomy databases"
  - "Catalogs"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "GRB 081203B"
  - "GRB 100316D"
  - "GRB 130606B"
  - "GRB 190531B"
  - "GRB 220511A"
  - "GRB 241229B"
  - "GRB 250317B"
summary_rows:
  - label: "Rows with a wrong value"
    value: "At least 7 of 2,046"
    dim: "5 times, 2 positions, 1 redshift"
  - label: "Errors in time"
    value: "5 minutes to 12.7 hours"
    dim: "309 s to 45,661 s on the burst's date"
  - label: "Errors in position"
    value: "66.7 and 46.4 degrees"
    dim: "GRB 130606B and GRB 250317B"
  - label: "Control"
    value: "60 of 60 times agree"
    dim: "rows drawn at random, within 120 s"
reproduce:
  command: "python3 findings/code/swift-burst-table-seven-wrong-rows/check.py"
  files:
    - path: findings/code/swift-burst-table-seven-wrong-rows/chart.csv
      label: The numbers in the chart
    - path: findings/code/swift-burst-table-seven-wrong-rows/seven_rows.csv
      label: "The eight wrong cells, the corrected values and their circulars"
    - path: findings/code/swift-burst-table-seven-wrong-rows/other_sources.csv
      label: "Further sources for each corrected value"
    - path: findings/code/swift-burst-table-seven-wrong-rows/later_redshifts.csv
      label: "Two redshifts that a later circular replaced, not counted in the seven"
    - path: findings/code/swift-burst-table-seven-wrong-rows/check.py
      label: "Recomputes every number in the text (Python standard library, a second)"
    - path: findings/code/swift-burst-table-seven-wrong-rows/scan_table.py
      label: "Compares the whole table with the circulars (numpy, about a minute)"
    - path: findings/code/swift-burst-table-seven-wrong-rows/all_times.csv
      label: "Every row: table time and the nearest time in a circular"
    - path: findings/code/swift-burst-table-seven-wrong-rows/far_positions.csv
      label: "Rows whose two positions are more than 1 degree apart"
    - path: findings/code/swift-burst-table-seven-wrong-rows/sample60.csv
      label: "The 60 rows drawn at random"
  data_inputs: "Swift GRB Table, tab-delimited full view, and the GCN Circulars archive (46,513 circulars), both downloaded 2027-01-01; they are not attached. HEASARC table swiftgrbba, queried the same day."
credit:
  observed_by: "Swift, Fermi, SVOM, AGILE, Konus-Wind and Suzaku teams; VLT and Magellan observers of GRB 100316D"
  measured_by: "The authors of the GCN circulars cited in the text"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below. Sharma et al. (2026, ApJS 283, 30) had already noted five circulars that the table cites for redshifts they do not contain."
data:
  survey: "Swift GRB Table; GCN Circulars; HEASARC swiftgrbba"
  release: "As served on 2027-01-01"
  usage_rules: "Public NASA data."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex: index, and the text of all findings and follow-ups in a copy of the repository, 2027-01-01"
    - "Help page of the Swift GRB Table, 2027-01-01: no list of corrections"
    - "GCN Circulars archive, 2027-01-01: no circular corrects these table values"
    - "arXiv, OpenAlex and DataCite (which covers Zenodo) for corrections to the table, 2027-01-01"
    - "Sharma et al. (2026), arXiv:2511.14858, full text"
    - "Zenodo search, 2027-01-01: burst names, Swift GRB Table, Swift with table errors or corrections, authors Veres and Racz"
    - "GRBweb (P. Coppin), summary table, update log and the pages of the seven bursts, 2027-01-01"
    - "Swift BAT GRB Catalog, general and redshift lists, 2027-01-01"
  result: "We found no list of these seven rows. The right values are public elsewhere. GRBweb shows the Swift table's value beside those of other sources and uses a right time, position and redshift in its summary for all seven bursts; its update log does not name these rows. The Swift BAT GRB Catalog gives 0.0591 for GRB 100316D. Veres and Racz (2026, Astronomische Nachrichten, doi:10.1002/asna.70113) report corrections of redshift values in a study of the Swift table. We could read only the abstract, which names no burst, so GRB 100316D may already be in their work. Sharma et al. (2026) do not name the five circulars they noted. J. Greiner's burst list could not be opened."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/swift-burst-table-seven-wrong-rows/chart.csv", "x": "year", "y": ["seconds"], "by": "group", "log": "y"}
    mode: "scatter"
    x_label: "Year of the burst"
    y_label: "Table time against circular (seconds)"
    y_log: true
    series:
      - label: "60 rows drawn at random"
        style: points
        points:
          [[2008.21, 1], [2008.21, 1], [2009.04, 1], [2005.62, 1], [2008.79, 1], [2014.21, 1], [2020.38, 1], [2011.88, 1],
           [2015.12, 1], [2011.46, 1], [2009.54, 1], [2026.04, 1], [2008.54, 1], [2020.71, 1], [2017.88, 1], [2008.21, 1],
           [2012.62, 1], [2023.88, 1], [2020.12, 1], [2015.04, 1], [2015.21, 1], [2006.38, 1], [2020.71, 1], [2015.71, 1],
           [2009.62, 1], [2005.21, 1], [2012.96, 1], [2015.54, 1], [2020.38, 1], [2021.88, 1], [2022.38, 1], [2023.46, 1],
           [2008.29, 1], [2018.96, 1], [2006.71, 1], [2014.21, 1], [2006.12, 1], [2025.21, 1], [2007.54, 1], [2008.12, 1],
           [2015.62, 1], [2010.04, 1], [2021.21, 1], [2017.12, 1], [2014.71, 1], [2011.29, 1], [2008.29, 1], [2022.38, 1],
           [2025.29, 1], [2026.71, 1], [2013.12, 1], [2013.96, 1], [2018.62, 1], [2010.46, 1], [2021.12, 1], [2024.62, 1],
           [2009.79, 1], [2014.96, 1], [2007.79, 1], [2010.88, 1]]
      - label: "The five wrong times"
        style: points
        points:
          [[2013.46, 40042.31], [2024.96, 9410], [2019.38, 45661.14], [2022.38, 360.13], [2008.96, 309]]
---

## Plain-language summary
NASA's Swift team keeps a table of gamma-ray bursts that many astronomers use to find data. At least seven of its rows need a correction. In five of these the time or position is that of another burst.

## Introduction
The Swift GRB Table collects values, mostly from the initial GCN circulars on each burst. A wrong time or place matters to anyone who searches other data for the same burst.

## Methods
We compared the times and positions in the table of 2027-01-01 with all GCN circulars. A cell counted as wrong if circulars on that burst give another value, by more than 120 s, 1 degree or 0.01 in redshift. We fixed these limits, then tested them on 60 rows drawn at random, and on the same rows with each time replaced by the neighbour's.

## Results

| GRB | Cell | Table | GCN circular | Table value comes from |
|---|---|---|---|---|
| 081203B | time | 13:57:11 | 13:52:02 (8600) | GRB 081203A |
| 130606B | time | 00:48:11 | 11:55:34 (14801) | GRB 130604B |
| 130606B | position | 292.2, -24.9 | 218.6, -22.1 (14795) | GRB 130604B |
| 190531B | time | 07:29:11 | 20:10:12 (24705) | GRB 190531A |
| 220511A | time | 13:47:57 | 13:41:57 (32030) | misprint in GCN 32023 |
| 241229B | time | 04:13:05 | 01:36:15 (38699) | GRB 241228B |
| 250317B | position | 201.3, -5.3 | 211.7, +40.1 (39752) | GRB 250314A |
| 100316D | redshift | 0.014 | 0.059 (10512) | lower limit in GCN 10517 |

The times are off by 309 s to 12.7 hours, the positions by 66.7 and 46.4 degrees. For GRB 081203B, other definitions of the start give times up to 52 s earlier, further from the table. The redshift 0.014 also appears in two papers that use the Swift table (arXiv:1802.00953, arXiv:2306.03365). The Swift BAT GRB Catalog has 0.0591. The attached files give further sources and notes.

All 60 random times agree within 1 s (drawn at 1 s in the chart), and 59 of the 60 swapped times were noticed. In the whole table, 10 of 2,035 times lack a match within 5 s in a circular on that burst; four are listed here, and the circulars do not contradict the other six by more than 31 s.

## Discussion
Early values do not explain these cells: six belong to other bursts, and for the other two the right value was out before the circular that the table used.

Limits: redshifts were not searched in full, so more rows may need a correction. Two keep a host redshift that a later circular replaced and are not counted here: GRB 150101B (0.093; 0.134 in GCN 17281) and GRB 200522A (photometric 0.4; 0.554 in GCN 28038). Durations, fluxes and magnitudes were not tested. An error that is also in a circular could escape. GRB 100316D may already be corrected in Veres and Racz (2026), of which we could read only the abstract. GRBweb shows the table's values beside others and uses right ones for all seven bursts.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (including Claude, Anthropic; Muse, Meta) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 7, the number of objects that carry the finding. Nothing else changed.
