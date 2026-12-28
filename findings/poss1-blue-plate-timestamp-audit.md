---
id: poss1-blue-plate-timestamp-audit
name: "An audit of timestamps on 933 blue plates from the first Palomar sky survey"
batch_count: 933
short_description: "Palomar’s catalogue places 707 blue exposures one day after the STScI dates. Original logs resolve several outliers."
claim: "Across 933 blue POSS-I archive rows, 707 Palomar catalogue dates are one day later, 220 agree and six differ by more than a day. Handwritten blue-plate logs identify several additional date errors and a repeat pointing."
claim_type: correction
kind: correction
hunt: misdated-historical-images
uat:
  - Astronomy databases
  - Photographic astrometry
  - Sky surveys
moving: false
discoverer: "@krisengeman, with OpenAI Codex"
discovered_date: "2026-12-28"
status: candidate
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Clock reading (0 = literal minutes, 1 = hundredths of an hour)"
    y_label: "Matches within two minutes (of 573)"
    series:
      - label: "Agreement with Palomar exposure times"
        points: [[0, 56], [1, 562]]
identifiers:
  - POSS-I O plate timestamp audit
  - POSS-I O1079
  - POSS-I O1425
  - POSS-I O1011
summary_rows:
  - label: Blue plate rows compared
    value: "933"
  - label: Catalogue date one day later
    value: "707"
  - label: Catalogue dates agree
    value: "220"
  - label: Catalogue dates differ by more than a day
    value: "6"
reproduce:
  command: "python3 findings/code/poss1-blue-plate-timestamp-audit/audit_poss1_blue.py --fetch --input-dir poss1-inputs --output poss1-reproduced.csv"
  files:
    - path: findings/code/poss1-blue-plate-timestamp-audit/audit_poss1_blue.py
      label: Catalogue matching, timestamp decoding and controls
    - path: findings/code/poss1-blue-plate-timestamp-audit/poss1_blue_audit.csv
      label: Archive values and plate-level comparison, evidence and status
  data_inputs: "STScI SurveyPlateList.txt, CDS VizieR VI/25, and Hill’s public red-plate date corrections."
credit:
  observed_by: "Palomar Observatory"
  measured_by: "OpenAI Codex, directed by the submitting GitHub account"
  found_by: "The time encoding and widespread one-day error were previously reported by Omps and Hill on POSS-I. This audit focuses on the blue plate series."
data:
  survey: "First Palomar Observatory Sky Survey, blue 103a-O plates"
  release: "STScI SurveyPlateList.txt as served on 2026-12-28"
  usage_rules: "Derived metadata comparison. Source plate images and log scans stay with their archives."
known_check:
  date: "2026-12-28"
  sources:
    - https://skydex.org/llms.txt
    - https://skydex.org/poss2-plate-dates-and-times
    - https://doi.org/10.5281/zenodo.23405424
    - https://doi.org/10.5281/zenodo.23549537
    - https://arxiv.org/abs/2104.11177
    - https://arxiv.org/abs/2611.02371
  result: "The clock format and one-day error are established for POSS-I. Prior detailed timing sweeps cover the VASCO red series. O1619 already has a published blue-plate asteroid timing and serves as a benchmark."
reported_to: "not yet"
---

## Plain-language summary

The Palomar catalogue puts 707 of 933 blue plates one day later than the dates listed by STScI. The discrepancy matters when searching these photographs for moving objects, where a one-day shift can put the object outside the search area.

## Introduction

Prior studies corrected dates and times for red POSS-I plates used in the VASCO analysis. Palomar’s catalogue records a separate start time for each blue exposure. We used those times to audit STScI’s blue plate list.

## Methods

We matched 931 rows by sky position within 1.2°, requiring the match to be at least 0.4° closer than the next field. We matched the two polar rows by plate label and checked both entries in the [August 1952 log](https://authors.library.caltech.edu/records/wff84-kz726/files/Volume_1.pdf?download=1#page=234). We converted Pacific Standard Time to UT and compared literal minutes with hundredths of an hour. In 15 within-month date rotations, 198–232 of 923 rows agreed within the expected zero- or one-day difference, versus 917 in the real associations. This control tests the associations as a group.

## Results

On the 573 clock fields that allow both readings, 562 agree with Palomar within two minutes when read as hundredths of an hour, and 56 agree when read as literal minutes. The other 360 fields display values of 60 or higher. The published O1619 asteroid midpoint implies a start near 09:49:30 UT on 1958 December 11. Our decoded archive clock is 09:49:12 after applying the date offset.

The original blue logs put O933–O935 on 1954 January 1, O1011 on 1954 March 27, O1079 on 1954 June 1 and O1425 on 1955 May 17. The March 1955 date for O1425 in the printed catalogue conflicts with the original blue log and the independently read red plate label. [New Year plates](https://authors.library.caltech.edu/records/yq9hz-y6423/files/volume_2.pdf?download=1#page=40) · [O1011](https://authors.library.caltech.edu/records/yq9hz-y6423/files/volume_2.pdf?download=1#page=57) · [O1079](https://authors.library.caltech.edu/records/yq9hz-y6423/files/volume_2.pdf?download=1#page=69) · [O1425](https://authors.library.caltech.edu/records/yq9hz-y6423/files/volume_2.pdf?download=1#page=136)

## Discussion

The CSV preserves original archive values, catalogue time estimates, log-supported nights and conflicting evidence. A repeat pointing prevents identifying the XO864 scan from its sky position alone. A handwritten observing night can establish a date without resolving the exposure start to the minute. The batch remains a candidate catalogue audit. Exact blue exposure times beyond the published asteroid benchmark were not independently measured from plate pixels.
