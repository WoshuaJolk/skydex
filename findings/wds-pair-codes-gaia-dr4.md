---
id: wds-pair-codes-gaia-dr4
name: "Gaia DR4: 25 Bright Double Stars Listed as Physical Pairs Are Not Together"
short_description: "Pairs coded physical in the Washington Double Star Catalog whose two stars Gaia DR4 places apart"
claim: "The Washington Double Star Catalog gives many pairs a code for physical or non-physical. Of 550 bright pairs coded physical, with clean Gaia DR4 fits for both stars, 518 share distance and motion and 25 do not: 23 are at different distances and 2 move apart far too fast. Two more differ in distance only and are left open, and 5 are unclear. Pairs coded from parallax alone fail most often, 15 of 46 against 10 of 504. Of 420 pairs coded non-physical, 41 share distance and motion, but our written rule expects about 29 such cases by chance, so they are no part of the result."
claim_type: audit
kind: catalogue-test
batch_count: 24
uat:
  - "Visual binary stars"
  - "Optical double stars"
  - "Proper motions"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "WDS 18540-4716"
  - "WDS 22313+4113"
  - "WDS 12584+5822"
  - "WDS 15589+2147"
  - "WDS 04477+1307"
summary_rows:
  - label: "Coded physical"
    value: "25 of 550 are not together"
    dim: "518 share, 7 open or unclear"
  - label: "Coded from parallax alone"
    value: "15 of 46 are not together"
    dim: "other physical codes: 10 of 504"
  - label: "Pairs with a computed orbit"
    value: "50 of 51 share"
    dim: "1 unclear"
  - label: "Field stars near the same stars"
    value: "59 of 799 share"
    dim: "49 of them beyond 500 parsecs"
  - label: "Coded non-physical (side result)"
    value: "41 of 420 share"
    dim: "about 29 expected by chance"
reproduce:
  command: "python3 findings/code/wds-pair-codes-gaia-dr4/check.py"
  files:
    - path: findings/code/wds-pair-codes-gaia-dr4/pairs.csv
      label: "1,278 tested pairs and 51 with orbits: catalogue code, Gaia values, earlier lists"
    - path: findings/code/wds-pair-codes-gaia-dr4/field_stars.csv
      label: "799 field stars near the same first stars"
    - path: findings/code/wds-pair-codes-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/wds-pair-codes-gaia-dr4/check.py
      label: "Recomputes the verdicts and counts (standard Python, a few seconds)"
  data_inputs: "Washington Double Star Catalog: copy at VizieR (B/wds, 2026-10-19) and the Naval Observatory's file of 2026-12-10, both read on 2027-01-01, with its format and notes files; Gaia DR4 source table (ESA Gaia archive); Sixth Catalog of Orbits of Visual Binary Stars"
credit:
  observed_by: "ESA Gaia"
  measured_by: "ESA Gaia DPAC"
  found_by: "The pairs and their codes are those of the Washington Double Star Catalog, kept by the U.S. Naval Observatory from two centuries of observers. Test by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4"
  release: "Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC. This research used the Washington Double Star Catalog maintained at the U.S. Naval Observatory."
known_check:
  date: "2027-01-01"
  sources:
    - "Kervella, Arenou and Thevenin (2022, arXiv:2109.10912), companions of Hipparcos stars, VizieR J/A+A/657/A7, matched to our pairs"
    - "Multiple Star Catalog, December 2023 (Tokovinin 2018, VizieR J/ApJS/235/6), matched"
    - "El-Badry, Rix and Heintz (2021, arXiv:2101.05282): published cuts applied to DR3 values of our pairs; the catalogue itself was not opened"
    - "Washington Double Star Supplement, file of 2026-12-10, matched"
    - "Gonzalez-Payo et al. (2023, arXiv:2301.01722), pairs wider than 1,000 arcsec; arXiv:2310.06558, neglected pairs"
    - "Skydex: double-stars-1985-gaia-dr4 (I 1592, one of the 25, and the first star of two others tested here) and shaya-olling-2011-wide-companions-gaia-dr4 (BU 1236, coded non-physical)"
    - "Gonzalez-Payo thesis (2025, arXiv:2511.05248), which uses the U code for wide pairs; searched for the codes, not read in full"
    - "arXiv, DataCite (covers Zenodo), Crossref, three web searches and the Skydex index, 2027-01-01"
  result: "We found no Gaia test of these codes. None of the 25 is a companion in Kervella et al. (2022) or stands in the Multiple Star Catalog, and none has a code in the Supplement. One, I 1592, is already in our test of a 1985 list, so batch_count is 24. Gaia DR3 parallaxes show the same distances, and anyone could have worked them out. Of the 41 sharing pairs most are already in lists made from Gaia. Not opened: a 2026 poster, 'A Statistical View of the Washington Double Star Catalog using Gaia DR3' (ResearchGate), which may overlap, and NASA ADS. The Journal of Double Star Observations was not searched in full."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/wds-pair-codes-gaia-dr4/chart.csv", "x": "parallax_first_star", "y": ["parallax_second_star"], "by": "outcome", "log": "xy"}
    mode: "scatter"
    x_label: "Parallax of the first star (mas)"
    y_label: "Parallax of the second star (mas)"
    x_log: true
    y_log: true
    series:
      - label: "listed physical, not together"
        style: points
        points:
          [[2.88, 2.275], [3.414, 1.075], [6.406, 3.023], [5.559, 2.613], [7.256, 4.428], [6.227, 3.565], [6.646, 4.79], [3.213, 2.516],
           [4.381, 3.374], [4.486, 2.363], [12.796, 3.626], [6.372, 1.48], [2.057, 3.865], [6.186, 1.561], [5.71, 1.14], [2.031, 4.947],
           [3.789, 4.436], [14.476, 6.159], [2.374, 2.316], [2.849, 2.798], [5.675, 2.146], [2.356, 0.631], [3.384, 3.047], [2.337, 1.847],
           [2.299, 7.391]]
      - label: "with a computed orbit (control)"
        style: points
        points:
          [[6.766, 6.746], [44.919, 44.932], [89.274, 89.295], [65.35, 65.379], [25.478, 25.479], [22.223, 22.217], [23.41, 23.441], [114.242, 114.257],
           [58.553, 58.553], [54.14, 53.991], [33.223, 33.241], [27.081, 27.091], [18.143, 18.173], [48.649, 48.652], [13.99, 13.982], [17.529, 17.545],
           [69.097, 69.1], [42.266, 42.288], [28.186, 28.19], [22.012, 22], [13.657, 13.668], [28.91, 28.887], [25.343, 25.377], [39.967, 39.974],
           [47.041, 47.031], [6.08, 6.073], [17.214, 17.193], [39.577, 39.575], [47.77, 47.707], [21.328, 21.343], [28.086, 28.098], [21.501, 21.556],
           [15.757, 15.756], [16.359, 16.38]]
---

## Plain-language summary
Two stars that look close together in the sky may be a real pair, or one may lie far behind the other. The Washington Double Star Catalog is the world's main list of double stars, and for many of them it says which kind they are. Some of those marks date from before Gaia measured how far away the stars are and how they move. For bright pairs marked as real the catalogue holds up well: 518 of 550 pass. We list 25 whose stars are not together.

## Methods
The catalogue's notes column uses six letters, explained in its format file. V means that motion or another technique shows a pair to be physical, and T that the parallaxes agree within the errors and the motions are similar. Z rests on parallax alone: the two values agree within their errors. U, S and Y are the non-physical counterparts. The Observatory's text page says that Y and Z came from a comparison of parallaxes made in 2005, and that the Z pairs "could be physical". Z is therefore the weakest of the three, though the catalogue's total of physical pairs includes it. The other codes carry no date.

We took pairs with one of these codes, a first star of magnitude 9 or brighter, a second of 13 or brighter, and a separation of 3 to 120 arcsec. Pairs with a computed orbit and pairs discovered by Hipparcos were left out. Both stars had to match one pair of DR4 sources in position and brightness.

The rule was written and saved before any DR4 parallax or motion of these stars was fetched. A pair shares distance and motion if the parallaxes agree within 3 errors and the speeds across the sky differ by less than 2 km/s plus the escape speed at their separation, with an allowance for errors. It does not if the parallaxes differ by more than 5 errors and 5 per cent, or if the speed is over that limit by a further 5 km/s. The rest is unclear. Errors were multiplied by RUWE where that is above 1. The main counts use pairs with RUWE of 1.4 or less for both stars.

Two controls used the same rule. Of 51 pairs with a computed orbit, 50 share and 1 is unclear. Of 799 field stars like the second star and near the same first stars, 59 share (7.4 per cent).

## Results

| Code | Meaning | Tested | Share | Do not | Unclear |
|---|---|---|---|---|---|
| V | physical, motion or other | 248 | 235 | 11 | 2 |
| T | physical, parallax and motion | 256 | 252 | 1 | 3 |
| Z | physical, parallax alone | 46 | 31 | 15 | 0 |
| U | non-physical, motion or other | 240 | 23 | 216 | 1 |
| S | non-physical, parallax and motion | 120 | 2 | 117 | 1 |
| Y | non-physical, parallax alone | 60 | 16 | 44 | 0 |

With less clean fits included, 32 of 745 pairs coded physical do not share.

**Coded physical, not together (25).** The table has 27. We set two aside, BPM 553 AB and AG 224: their distances differ but they move almost alike, and the Multiple Star Catalog keeps BPM 553 as real. In 23 of the other 25 the distances differ. DUN 224 A and C have parallaxes of 14.48 and 6.16 mas, so C is more than twice as far away. STF 2916 A and B have 2.30 and 7.39, and HJ 2628 has 6.37 and 1.48. STFA 44 and STT 404 AB are at similar distances, but their stars pass each other at 24 and 19 km/s, far above escape speed.

**Two checks that played no part in the rule.** Gaia's radial velocities are known for both stars in 23 of the 25. Only one pair agrees within 5 km/s, and 18 differ by more than 10. That one is GWP 1857, at 12.80 and 3.63 mas. The oldest positions in the catalogue go back to 1783. Run back to those dates, DR4 gives the recorded position in 22 of the 25, so the stars tested are the ones the observers measured, and in 8 of them the change since then is clear.

**Coded non-physical, sharing (41): a side result.** The rule asks how many would share by chance, given the field stars around each pair. The answer is about 29 of the 41, so as a group they show little. After seeing this we looked at where the field stars that share sit: 49 of 59 are around first stars beyond 500 parsecs, more than half of all around only four stars. Within 500 parsecs 31 coded pairs share and about 5 are expected. That cut was chosen after the result, so we do not count these pairs. Several look sound one by one: S 500 has 24.03 and 24.02 mas, STF 1616 AB 19.48 and 19.49, and the catalogue's own notes already call S 500 a pair with common motion.

**What the catalogue does.** It is updated nightly from published measures, and some of its notes already cite Gaia for the nature of a pair. Its Supplement grows mostly from Gaia. A code like these can simply wait until somebody publishes on the pair. The codes are in use: a 2025 thesis on wide pairs compares its own verdicts with the U code.

## Limits
- We do not know the true nature of the 518: sharing a distance and a motion does not show that two stars orbit each other.
- A hidden companion can shift a star's motion or parallax even where the fit looks clean.
- The test covers bright pairs with small Gaia errors. Pairs without a Gaia parallax or RUWE, and those with more than one possible match, were left out, so the rates need not hold for the whole catalogue.
- We could not tell when each V or T was assigned.
- The codes of all 25 pairs were the same in the Observatory's file of 2026-12-10. Some may have changed since.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
