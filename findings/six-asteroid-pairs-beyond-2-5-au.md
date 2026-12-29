---
id: six-asteroid-pairs-beyond-2-5-au
name: "Six close asteroid pairs beyond 2.5 au, one of which may have split about 19,000 years ago"
batch_count: 6
short_description: "Six asteroid pairs on nearly identical orbits. One of them may have parted about 19,000 years ago."
claim: "Six pairs of asteroids between 2.60 and 3.01 au move on orbits that differ by less than 1 m/s and stand in none of the pair lists we checked. Pairs this close are rare by chance: scrambled catalogs give 0.15 below the cut of 1e-9 on average, the real catalog 39, most of them already listed. For (75764) 2000 AX179 and 2017 FL221, 288 of 300 orbit variants pass each other slowly and closely, mostly 16,000 to 24,000 years ago, and none does in the next 60,000 years. All six are candidates."
claim_type: candidate
kind: asteroid pairs
uat:
- Asteroids
- Main belt asteroids
- Asteroid dynamics
moving: true
discoverer: "jobiweiss (@jobiweiss)"
discovered_date: "2026-12-29"
status: candidate
viewer: data-plot
images:
  cutout: null
identifiers:
- "(75764) 2000 AX179 and 2017 FL221"
- "(532679) 2013 VG25 and 2015 SK59"
- "(356540) 2011 SO158 and 2007 UM159"
- "(143057) 2002 WO8 and 2018 CS33"
- "(37665) 1994 RH17 and 2013 TY251"
- "(148426) 2000 WB126 and 2005 TJ227"
summary_rows:
- label: Pairs below the cut
  value: "39 in the real catalog"
  dim: "0.15 on average in 20 scrambled catalogs; 30 of the 39 stand in one of four lists"
- label: Best case
  value: "75764 and 2017 FL221: slow close passage in 288 of 300 variants"
  dim: "median 19.6 kyr ago, 95% range 16.3 to 24.4; none in the next 60 kyr"
- label: Chance of such a passage
  value: "9 of 400 artificial partners"
  dim: "equally similar orbits, random position, past 25 kyr"
- label: Test that failed
  value: "128 unlisted pairs as a group: 19 meet in the past, 10 in the future"
  dim: "not enough for a claim about the group"
reproduce:
  command: python3 findings/code/six-asteroid-pairs-beyond-2-5-au/search.py . && python3 findings/code/six-asteroid-pairs-beyond-2-5-au/encounters.py .
  files:
  - path: findings/code/six-asteroid-pairs-beyond-2-5-au/chance-counts.csv
    label: The numbers in the chart
  - path: findings/code/six-asteroid-pairs-beyond-2-5-au/pairs-6.csv
    label: The six pairs
  - path: findings/code/six-asteroid-pairs-beyond-2-5-au/pairs-283.csv
    label: All 283 close pairs, listed or not, with the 300 kyr test where it was run
  - path: findings/code/six-asteroid-pairs-beyond-2-5-au/search.py
    label: Catalog, averaged orbits, pair search and scrambled catalogs
  - path: findings/code/six-asteroid-pairs-beyond-2-5-au/encounters.py
    label: Close passages of orbit variants, past and future
  - path: findings/code/six-asteroid-pairs-beyond-2-5-au/encounters-output.txt
    label: Output of encounters.py quoted here
  - path: findings/code/six-asteroid-pairs-beyond-2-5-au/orbits.py
    label: Planets and orbital elements used by both
  data_inputs: "JPL Small-Body Database, orbits at epoch JD 2461200.5 and covariances, queried 29 December 2026; JPL DE421"
credit:
  observed_by: "The observers who report to the Minor Planet Center"
  measured_by: "JPL Small-Body Database (orbits and uncertainties)"
  found_by: "jobiweiss (@jobiweiss), with Claude (Anthropic)"
data:
  survey: "JPL Small-Body Database"
  release: "Queried 29 December 2026"
  usage_rules: "Public"
known_check:
  date: "2026-12-29"
  sources:
  - "Eliška Honsová, master's thesis, Brno 2025 (6,875 pairs)"
  - "Johnston's Archive, asteroid pairs and clusters"
  - "Erich Hixson's 1,700 close matches on Skydex (alemran-2019-sr228-and-2000-qv28-2025-pt25)"
  - "AstDyS, list of close neighbors among numbered asteroids"
  - "Nesvorný and others: arXiv 2407.18221, 2508.00753 and 2602.20382"
  - "Alessandro Odasso's blog; Skydex texts and tables; web search by name"
  result: "None of the six is listed as a pair in these sources. (356540) and 2007 UM159 appear together in one loose group of six in a comparison table of Eric Zhong's entry brundibar-six-asteroid-association, without a claim. Not checked: Kuznetsov and others 2020, and lists published without names."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/six-asteroid-pairs-beyond-2-5-au/chance-counts.csv", "x": "log10_chance_number", "y": ["real_catalog", "scrambled_mean"], "log": "y"}
    mode: "scatter"
    x_label: "Chance number (power of ten)"
    y_label: "Pairs below the cut"
    y_log: true
    series:
      - label: "Real catalog"
        style: points
        points:
          [[-6, 160], [-6.5, 129], [-7, 101], [-7.5, 78], [-8, 62], [-8.5, 46], [-9, 39], [-9.5, 35],
           [-10, 32]]
      - label: "Scrambled catalogs, mean of 20"
        style: points
        points:
          [[-6, 15.35], [-6.5, 8.3], [-7, 4.45], [-7.5, 2.1], [-8, 0.75], [-8.5, 0.3], [-9, 0.15], [-9.5, 0.05],
           [-10, 0.05]]
---

## Plain-language summary

Sometimes an asteroid breaks in two, and both pieces keep circling the Sun on almost the same path. We found six such look-alike pairs in the middle and outer asteroid belt that we couldn't find in earlier lists. **One pair, 75764 and 2017 FL221, may have parted about 19,000 years ago.**

## Introduction

Such pairs show how small asteroids break up, and the youngest are the most useful. A [recent Skydex search](https://skydex.org/asteroid-pairs-paths-meet-in-the-past) covered that inner belt and made no statement beyond it. We looked there.

## Methods

We took 896,824 asteroids between 2.5 and 3.6 au with good JPL orbits and averaged each path over 120 years with the giant planets. For every mutual nearest pair we estimated a chance number from the 30 nearest neighbors. To calibrate it, we shifted the orientation of every orbit at random by up to 10 degrees and searched again, 20 times.

For the closest unlisted pairs we made 30 variants of each orbit from JPL's uncertainties and a random drift from uneven heating, and compared them in 300 combinations. We followed them 60,000 years back and forward with the Sun and all planets, Mercury's mass being added to the Sun. A passage counts if two variants come within 10 Hill radii at less than 4 escape speeds. For 75764 that is about 7,700 km and 7.5 m/s.

## Results

| Asteroid | Partner | Distance from the Sun, au | Orbits differ by, m/s | Chance number | Passages in the past, of 300 | In the future, of 300 |
|---|---|--:|--:|--:|--:|--:|
| **75764** | **2017 FL221** | 2.603 | 0.71 | 5e-11 | **288** | 0 |
| 532679 | 2015 SK59 | 2.709 | 0.28 | 3e-12 | 0 | 0 |
| 356540 | 2007 UM159 | 2.712 | 0.33 | 2e-12 | 0 | 29 |
| 143057 | 2018 CS33 | 2.783 | 0.52 | 5e-12 | 1 | 41 |
| 37665 | 2013 TY251 | 2.897 | 0.38 | 5e-12 | 0 | 0 |
| 148426 | 2005 TJ227 | 3.012 | 0.79 | 1e-10 | 32 | 0 |

**Closeness.** Below a chance number of 1e-9 the real catalog has 39 pairs and a scrambled one 0.15 on average. Of the 39, 30 stand in one of the four lists we compared by name. Two more touch known groups, around 20674 and 384028. A third, 2022 UH87 with 2017 BK259, missed the cut when we added the inner planets. The six are what remains.

**75764 and 2017 FL221.** The passages lie 16,300 to 24,400 years ago (95% range), with a median of 19,600. The best-fit orbits pass about 6,300 km apart at about 0.2 m/s, 19,200 years ago. If both reflect 15% of the light, they are about 3.5 and 0.7 km wide. That small a partner fits a body that spun too fast and shed a piece.

## Discussion

**What speaks against it**

- **A passage alone is no proof.** We made 400 artificial partners for 75764 with equally similar orbits. Nine of them also pass that closely in the past 25,000 years, and 20 in the next 25,000. That is 2.3%, and we tested seven pairs, so the odds of at least one such case by luck are about 15%. The date is therefore tentative.
- **Two of the six pass each other mostly in the future instead,** in 29 and 41 of 300 variants. For the other five pairs we give no age. They may be older than 60,000 years.
- **Our group test failed.** Before the runs we fixed a rule for all 128 unlisted pairs with a chance number below 1e-5. Over 300,000 years, 19 met in the past and 10 in the future, against 26 and 5 for 70 listed pairs. That isn't enough, so we claim nothing about the 128.
- **The cut of 1e-9 was set after we saw the scrambled catalogs.**
- **The inner planets matter.** Without them the passage of 75764 came out at 14,000 years. We left out Ceres and Vesta.
- **2017 FL221 has a thin record:** 23 observations over 8 years.

**What would settle it.** Colors or spectra of both bodies, which should match, and new positions of 2017 FL221 to narrow the date.

Made with AI help. No journal has reviewed it.
