---
id: sb9-grades-against-gaia-dr4
name: "Periods in the SB9 Orbit Catalogue Tested with Gaia DR4, Grade by Grade"
short_description: "Periods of grade 1 and 2 orbits agree with Gaia in 64 per cent of cases, grades 3 to 5 in 96 to 98"
claim: "Among orbits of the SB9 catalogue with periods of 20 to 2000 days for which Gaia DR4 also gives an orbit, the two periods agree within 5 per cent for 64 +/- 6 per cent of grade 1 and 2 orbits (39 of 61), 95.5 +/- 2.3 per cent of grade 3 (85 of 89) and 97.9 +/- 0.7 per cent of grades 4 and 5 (426 of 435). Orbits with no grade agree in 94.9 +/- 0.9 per cent (632 of 666). One SB9 orbit, number 685, belongs to the star V346 Cen and is filed under HIP 57173, 47 degrees away."
claim_type: audit
kind: literature-correction
uat:
  - "Spectroscopic binary stars"
  - "Astronomy databases"
  - "Catalogs"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "HIP 57173"
  - "V346 Cen"
  - "Gaia DR4 3572539679255763200"
summary_rows:
  - label: "Grades 1 and 2"
    value: "64 +/- 6 per cent"
    dim: "39 of 61 periods agree with Gaia DR4"
  - label: "Grade 3"
    value: "95.5 +/- 2.3 per cent"
    dim: "85 of 89"
  - label: "Grades 4 and 5"
    value: "97.9 +/- 0.7 per cent"
    dim: "426 of 435"
  - label: "Control"
    value: "2.6 per cent"
    dim: "agreement after shuffling the SB9 periods"
reproduce:
  command: "python3 findings/code/sb9-grades-against-gaia-dr4/check.py"
  files:
    - path: findings/code/sb9-grades-against-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/sb9-grades-against-gaia-dr4/check.py
      label: "Recomputes the numbers in the text (Python with numpy and pandas, under a minute)"
    - path: findings/code/sb9-grades-against-gaia-dr4/systems.csv
      label: "2227 SB9 systems with their grade, period and Gaia DR4 periods"
    - path: findings/code/sb9-grades-against-gaia-dr4/wrong_star.csv
      label: "The records showing whose orbit SB9 685 is"
    - path: findings/code/sb9-grades-against-gaia-dr4/positions.csv
      label: "Four SB9 positions that are far from the star"
    - path: findings/code/sb9-grades-against-gaia-dr4/build.py
      label: "How systems.csv was made from the catalogues (needs downloads)"
  data_inputs: "SB9 (VizieR B/sb9); Gaia DR4 nss_two_body_orbit and rvs_two_body_orbit; identifiers and positions from SIMBAD; SB8 (VizieR V/64); VSX"
credit:
  observed_by: "ESA Gaia; the observers of each SB9 orbit"
  measured_by: "The authors of the SB9 orbits; ESA Gaia DPAC"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below. The catalogue is by Pourbaix et al. (2004). Merle et al. (arXiv:2602.17870) compared it with Gaia DR3."
data:
  survey: "SB9; Gaia DR4"
  release: "SB9 as served by VizieR on 2027-01-01; Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex index and the text of all findings and follow-ups in a copy of the repository, 2027-01-01"
    - "Merle et al. (arXiv:2602.17870), full text and the matched table in its source files"
    - "Gaia DR4 orbit papers arXiv:2612.06191, 2612.04293, 2612.06171 and 2612.02782, and 59 pages of the DR4 online documentation"
    - "Pourbaix et al. (2004, astro-ph/0406573) on the meaning of the grades"
    - "arXiv and Zenodo searches, 2027-01-01"
    - "SIMBAD paper lists for HD 101897 and V346 Cen, 2027-01-01"
  result: "We found no comparison of SB9 with Gaia split by grade, and no note that SB9 685 is filed under another star. The matched table of Merle et al. still joins SB9 685 to HIP 57173, without a remark. Gaia DR4 documentation compares its orbits with SBX, the successor of SB9, without using grades. Not opened: the SB9 web page; Hernandez and Sahade (1978), of which only the title was read; and 2006A&A...446.1071V, which SIMBAD lists for HD 101897."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/sb9-grades-against-gaia-dr4/chart.csv", "x": "grade", "y": ["percent"], "err": "err", "by": "group"}
    mode: "scatter"
    x_label: "SB9 grade (6 = no grade)"
    y_label: "Periods agreeing with Gaia DR4 (per cent)"
    series:
      - label: "graded"
        style: points
        points:
          [[1, 47.4, 11.5], [2, 71.4, 7], [3, 95.5, 2.3], [4, 96.5, 1.6], [5, 98.6, 0.7]]
      - label: "no grade"
        style: points
        points:
          [[6, 94.9, 0.9]]
---

## Plain-language summary

SB9 is the main catalogue of double-star orbits measured from changing speed. Many orbits carry a grade from 0 (poor) to 5 (definitive). For grades 3 to 5 the periods nearly always agree with the new Gaia results; for grades 1 and 2 they differ about one time in three. One orbit is listed under the wrong star.

## Introduction

The SB9 paper (Pourbaix et al. 2004) says that the grades rest on the judgement of the compilers. Merle et al. (arXiv:2602.17870) found that SB9 and Gaia DR3 periods differ for 21 per cent of 827 common systems. We found no split by grade.

## Methods

One SB9 orbit per system was taken (highest grade, then newest) and matched to Gaia DR4 through SIMBAD. A system agrees if any DR4 two-body orbit of that source has a period within 5 per cent of the SB9 period. Orbits that Gaia marks as poorly constrained were left out. The pass rule was written before the count; Gaia's table of orbits from speeds alone was added after a first run.

With the SB9 periods shuffled, 2.6 per cent agree by chance. A second count with separate code, matched by position, gave 69 per cent for grades 1 and 2 and 99 for grades 4 and 5.

## Results

Periods of 20 to 2000 days:

| SB9 grade | Agree | Per cent |
|---|---|---|
| 1 | 9 of 19 | 47 +/- 12 |
| 2 | 30 of 42 | 71 +/- 7 |
| 3 | 85 of 89 | 95.5 +/- 2.3 |
| 4 | 139 of 144 | 96.5 +/- 1.6 |
| 5 | 287 of 291 | 98.6 +/- 0.7 |
| none | 632 of 666 | 94.9 +/- 0.9 |

"None" means that SB9 gives no grade. With a limit of 20 per cent instead of 5, grades 1 and 2 reach 75 per cent and grades 3 to 5 reach 98. The gap also appears among bright and faint stars, short and long periods, and older and newer orbits.

### One orbit under the wrong star

SB9 685 has a period of 6.322 days and comes from Hernandez and Sahade (1978), "The spectroscopic orbit of V346 Centauri". SB9 lists it under HD 101897 (HIP 57173, VZ Crt), with the position and Gaia number of that star. V346 Cen is HD 101837, 47 degrees away; its eclipse period in VSX is 6.321843 days. The earlier catalogue SB8 gives entry 685 the name and sky position of V346 Cen but the number HD 101897, so a digit seems to have been mistyped there. Gaia DR4 gives HIP 57173 an orbit of 54.72 days.

Three further SB9 positions, for GK Per, SS Cyg and T Aur, are 0.3 to 0.5 degrees from the star.

### Limits

- Agreement is not proof that a period is right, and a difference does not say which one is wrong. In a triple star, Gaia may have measured the other pair: 9 of the 22 differing orbits of grades 1 and 2 are more than a factor of 5 apart. Without such cases the share for grades 1 and 2 is 75 per cent.
- Only stars for which Gaia found an orbit are counted, so the shares need not hold for all of SB9.
- Grades 1 and 2 rest on 61 systems.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
