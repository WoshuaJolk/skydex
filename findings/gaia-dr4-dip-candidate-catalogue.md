---
id: gaia-dr4-dip-candidate-catalogue
name: "Gaia DR4 dip candidate catalogue"
batch_count: 46337
short_description: "Two rounds of checks on 4,104 stars from a search for sudden brightness changes"
claim: "Of 46,337 Gaia DR4 sources in the candidate catalogue, 4,104 received individual review in at least one of two rounds. The published level 1 subset contains 541 candidates."
claim_type: "catalogue study"
kind: variable-star
uat: ["Variable stars", "Light curves", "Eclipsing binary stars"]
moving: false
discoverer: "Fabian Juenemann (@fabian-juenemann)"
discovered_date: "2026-12-17"
identifiers: ["doi:10.5281/zenodo.25637048"]
viewer: data-plot
summary_rows:
  - label: All catalogue sources
    value: "46,337"
    dim: "41,374 labelled as dips"
  - label: Individually reviewed
    value: "4,104 distinct stars"
    dim: "1,914 in round one, 2,649 in round two, 459 in both"
  - label: Strongest evidence
    value: "541 candidates"
    dim: "Level 1 in version 2.1.0"
reproduce:
  command: "python3 findings/code/gaia-dr4-dip-candidate-catalogue/count.py"
  files:
    - path: findings/code/gaia-dr4-dip-candidate-catalogue/count.py
      label: "Check source IDs and count both rounds"
    - path: findings/code/gaia-dr4-dip-candidate-catalogue/coverage.csv
      label: "Counts by minimum number of flagged Gaia transits"
  repo: "https://github.com/fabian-juenemann/gaia-dr4-dip-candidates/tree/8182170f55becaae86a2e346cdc27331f64145a6"
  data_inputs: "Download candidates_46337.csv, stars.csv and correction.csv from https://doi.org/10.5281/zenodo.25637048 into the working directory. Run the command from the Skydex repository root."
credit:
  observed_by: "ESA Gaia, ASAS-SN, ZTF, NASA TESS and the other surveys listed in DATA_SOURCES.md"
  measured_by: "Gaia DPAC and the respective survey teams. Catalogue analysis by Fabian Juenemann with AI assistance."
  found_by: "Fabian Juenemann (catalogue and review). Earlier reports are credited per source in the catalogue. AI-assisted preparation of this entry."
data:
  survey: "Gaia, ASAS-SN, ZTF, TESS and supporting archives"
  release: "Gaia DR4 dip candidate catalogue v2.1.0, 25 December 2026"
  usage_rules: "New summary and counts here. The original catalogue remains on Zenodo under CC BY-NC 4.0. Survey data have their own terms. No raw photometry is attached."
known_check:
  date: "2027-01-01"
  sources:
    - "Published per-star checks in earlier_reports.csv and works_compared.csv, December 2026"
    - "Skydex entries by Gaia DR4 ID, including star-reddened-twice-fine-dust and TIC 270778428, 461757698, 362841715 and 467407928"
    - "Zenodo, arXiv, OpenAlex and ExoFOP spot checks for the four TIC systems. SIMBAD and VSX endpoints unavailable in this check."
  result: "Known variables and previously published candidates are included. This is a summary of the existing Zenodo catalogue. No claim of priority for the full sample or of a new literature search on every star."
reported_to: "Zenodo, 17 December 2026 (first release), 23 December (v2.0.0), 25 December (v2.1.0), https://doi.org/10.5281/zenodo.25637048"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-dip-candidate-catalogue/coverage.csv", "x": "minimum_marked_transits", "line": ["all_sources", "reviewed_either_round"], "log": "y"}
    mode: "scatter"
    x_label: "Minimum flagged Gaia observations"
    y_label: "Number of stars"
    y_log: true
    series:
      - label: "Full catalogue"
        style: line
        points:
          [[0, 46337], [1, 45569], [2, 43101], [3, 15532], [4, 10168], [5, 6960], [6, 5346], [7, 4269],
           [8, 3450], [9, 2839], [11, 2013], [12, 1731], [13, 1465], [14, 1261], [15, 1113], [17, 859],
           [18, 760], [19, 652], [20, 576]]
      - label: "Individually reviewed"
        style: line
        points:
          [[0, 4104], [1, 4103], [2, 3675], [3, 1914], [4, 1524], [5, 1298], [6, 1044], [7, 832],
           [8, 674], [9, 548], [11, 390], [12, 337], [13, 284], [14, 250], [15, 221], [16, 201],
           [17, 178], [18, 164], [19, 147], [20, 131]]
---

## Plain-language summary

A star can briefly fade when a companion crosses in front of it. The [full catalogue of 46,337 sources](https://doi.org/10.5281/zenodo.25637048) lets observers look up a Gaia number, see what was checked and find targets for another observation.

## Introduction

The search began with 67.5 million Gaia light curves and included sources from earlier lists. The [complete table](https://zenodo.org/records/25637048/files/candidates_46337.csv) labels 41,374 sources as dips and 4,195 as brightenings. Another 105 have a dynamical label and 663 have no event label.

## Methods

Two AI models screened light-curve plots for [1,914 stars in the first round](https://doi.org/10.5281/zenodo.25324447). The [second round](https://doi.org/10.5281/zenodo.25581101) used individual AI-assisted analyses of 2,649 sources with additional surveys where available. Separate programs checked periods, evidence from a second telescope and whether a listed neighbour could explain the dip.

## Results

Matching Gaia source IDs gives 459 stars in both rounds, 1,455 only in the first and 2,190 only in the second. The [correction table](https://zenodo.org/records/25637048/files/correction.csv) accounts for all 1,914 first-round stars. The [detailed table](https://zenodo.org/records/25637048/files/stars.csv) covers 18,585 sources.

| Coverage in version 2.1.0 | Sources |
| --- | ---: |
| Individual second-round analysis, level 1 | 541 |
| Individual second-round analysis, levels 2 to 5 | 2,108 |
| Guide without individual second-round analysis | 15,936 |
| Outside the detailed table | 27,752 |

The chart counts sources with at least the indicated number of flagged Gaia observations. Several observations can catch a single event.

## Discussion

The 541 level 1 candidates passed all three checks, but some stars or periods were known before. Selection favoured strong or unusual signals and the overall false-positive rate is unknown. A timed observation that separates the target from nearby stars can test the [predictions](https://zenodo.org/records/25637048/files/observing_list.csv).
