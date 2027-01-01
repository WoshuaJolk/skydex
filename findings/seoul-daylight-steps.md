---
id: seoul-daylight-steps
name: "One correction reproduces all 91 whole steps in Seoul’s daylight table"
short_description: "One change to Li Liang’s Seoul daylight formula raises exact matches from 8 to 91."
claim: "In Li Liang’s 2021 reconstruction, replacing 541.5 with 543.50 gives 91/91 exact whole-step matches instead of 8/91 under identical rounding. The fractional step still misses by 0.01 fen."
claim_type: correction
kind: historical astronomy
moving: false
discoverer: "Joshua Wicoff (@jowicoff)"
discovered_date: "2026-12-21"
viewer: figure
images:
  figure: findings/assets/seoul-daylight-steps/comparison.png
  figure_caption: "Filled circles mark matching whole steps, read across rows from 0 to 90 du. Both panels round each change to the nearest 0.01 fen."
coords: null
identifiers: ["Goryeosa 51", "GK00067_00", "GK00894_00 vol. 2", "Li 2021 Table 8"]
summary_rows:
  - {label: "Printed scale", value: "8/91"}
  - {label: "Corrected scale", value: "91/91"}
  - {label: "Final partial step", value: "2.56 vs 2.57 fen"}
viewer_data: {}
reproduce:
  command: "python3 findings/code/seoul-daylight-steps/check.py"
  files:
    - {path: findings/code/seoul-daylight-steps/check.py, label: "Exact integer and fraction checks"}
    - {path: findings/code/seoul-daylight-steps/steps.csv, label: "93 positions with image keys"}
    - {path: findings/code/seoul-daylight-steps/table8-check.csv, label: "19 printed recomputations"}
    - {path: findings/code/seoul-daylight-steps/README.md, label: "Units, source keys and controls"}
    - {path: findings/code/seoul-daylight-steps/LICENSE.txt, label: "Rights and MIT notice"}
    - {path: findings/code/seoul-daylight-steps/SHA256SUMS.txt, label: "Original file checksums"}
  data_inputs: "https://joshuawicoff.com/seoul-daylight/Korea-Daylight-01-Methods-v1.0.zip"
credit:
  observed_by: "Historical computational tables preserved in Goryeosa 51 and Kyujanggak GK67 and GK894."
  measured_by: "Li Liang proposed scaling and accumulation. Hahn and Lee previously gave 543.50. OpenAI ChatGPT agents transcribed and checked the selected readings."
  found_by: "Joshua Wicoff (Independent Researcher, ORCID 0009-0004-8884-2305) directed the study. OpenAI ChatGPT agents located sources, proposed and tested explanations, wrote and ran code, drafted text and figures and performed internal checks."
data:
  survey: "Korean History Database and Seoul National University Kyujanggak"
  release: "Open Inquiry v1.0, 2026-12-22"
  usage_rules: "Original analysis, compilation and figure CC BY 4.0, code MIT. Source materials retain their own terms. No scans included."
known_check:
  date: "2026-12-22"
  sources: ["Li 2021, p. 281, Table 8", "Hahn and Lee 2012, p. 267, Table 4", "Skydex findings, follow-ups and pull requests"]
  result: "The method and endpoint have precedents. The contribution is their full-sequence comparison. No equivalent Skydex entry located. Priority remains open."
reported_to: "Open Inquiry, 2026-12-22, https://joshuawicoff.com/seoul-daylight/"
---

## Plain-language summary

Two Korean books tabulate how the length of daylight changes as the Sun moves along its annual path. In [Joshua Wicoff’s reconstruction test](https://joshuawicoff.com/seoul-daylight/), correcting one number in a modern formula raises agreement from eight to all 91 full steps, leaving a small discrepancy at the end.

## Introduction

[Li Liang (2021, Table 8)](https://publikationen.badw.de/de/048385459/048385459%5BCC%20BY-NC-ND%5D.pdf#page=291) proposed scaling Beijing’s successive changes in half-day length and adding them up for Seoul. His printed ratio, 541.5 / 592.04, reproduces all 19 nonzero recalculations shown there.

## Methods

Subtract each winter-solstice half-day from the equinoctial 2,500 fen, where one time fen equals 8.64 seconds. Beijing gives 2,500 − 1,907.96 = 592.04 and Seoul gives 2,500 − 1,956.50 = 543.50, a value already given by [Hahn and Lee (2012, Table 4)](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART001701755). Multiply each outgoing [Goryeosa 51](https://db.history.go.kr/goryeo/itemLevelKrList.do?parentId=kr_051_0010_0010_0060&types=o) change by each ratio in turn, round to the nearest 0.01 fen and compare with [GK67](https://kyudb.snu.ac.kr/book/view.do?book_cd=GK00067_00) and [GK894](https://kyudb.snu.ac.kr/book/view.do?book_cd=GK00894_00).

## Results

At angular position 50 du, the Beijing change of 8.26 fen (image 1094) gives 8.26 × 543.50 / 592.04 ≈ 7.58 fen, matching GK67 (042b) and GK894 (037b). Truncating the corrected products matches just 55 of 91 whole steps. After adding the rounded steps, the final interval from 91 to 91.31 du needs 2.57 fen to reach 2,500, while scaling gives 2.56.

## Discussion

The two-fen correction applies to the numerator alone. The books may share a source, and even 0.918 reproduces every whole step, so agreement leaves the historical procedure open. An independent witness with unrounded intermediate products could distinguish these scales.

## Corrections

- 2027-01-01 — Named Li Liang’s reconstruction in the short description. The analysis and conclusions are unchanged.
