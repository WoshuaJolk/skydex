---
id: hipparcos-orbits-against-gaia-dr4
name: "Orbits Taken From Hipparcos, Checked with Gaia DR4"
short_description: "Gaia DR4 finds the same period for 150 of 195 old Hipparcos orbits, but long ones in the 1997 list mostly fail"
claim: "Two lists give orbits of unseen companions worked out from Hipparcos positions: 101 stars by Goldin and Makarov (2006, 2007) and 115 in the Hipparcos catalogue (1997) with no reference to an earlier orbit. Gaia DR4 has an orbit for 195 of these 216 stars, and the periods agree within 15 percent for 78 of 92 and 72 of 103. For stars without an earlier velocity orbit the counts are 63 of 76 and 67 of 97, where shuffled periods give 15 and 17. Where the DR4 period is above 1,200 days, the 1997 list is right for only 2 of 24 stars, against 14 of 22 for Goldin and Makarov."
claim_type: catalog-check
kind: astrometric-binaries
uat:
  - "Astrometric binary stars"
  - "Orbit determination"
  - "Astrometry"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Hipparcos Double and Multiple Systems Annex, part O"
  - "Goldin and Makarov (2006, 2007)"
summary_rows:
  - label: "Goldin and Makarov, same period in DR4"
    value: "78 of 92"
    dim: "within 15 percent; 9 more stars have no DR4 orbit"
  - label: "Hipparcos catalogue, same period in DR4"
    value: "72 of 103"
    dim: "within 15 percent; 12 more stars have no DR4 orbit"
  - label: "DR4 period above 1,200 days"
    value: "14 of 22, and 2 of 24"
    dim: "Goldin and Makarov, and the Hipparcos catalogue"
  - label: "Same direction of turning on the sky"
    value: "144 of 149"
    dim: "stars with matching periods; 74 if shuffled"
reproduce:
  command: "python3 findings/code/hipparcos-orbits-against-gaia-dr4/check.py"
  files:
    - path: findings/code/hipparcos-orbits-against-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/hipparcos-orbits-against-gaia-dr4/check.py
      label: "Recomputes every count (plain Python, a few seconds)"
    - path: findings/code/hipparcos-orbits-against-gaia-dr4/orbits.csv
      label: "All 216 stars: old orbit, DR4 orbit and latest velocity orbit"
  data_inputs: "Gaia DR4 two-body and multiple-orbit tables and the supplement of each, VizieR I/239 (hip_dm_o), the tables of arXiv:astro-ph/0606293 and arXiv:0706.0361, and the SB9 catalogue of velocity orbits. They are public and not attached."
credit:
  observed_by: "ESA Hipparcos and ESA Gaia"
  measured_by: "ESA (1997), Goldin and Makarov (2006, 2007) and the Gaia DR4 binary star processing"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia, Hipparcos"
  release: "Gaia DR4"
  usage_rules: "This work has made use of data from the ESA mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC)."
known_check:
  date: "2027-01-01"
  sources:
    - "OpenAlex: full text by seven topics since June 2024, titles since 2022, and papers since 2018 that cite either Goldin and Makarov paper"
    - "Zenodo by seven topics since 2022, and DataCite"
    - "arXiv by four topics"
    - "Full text of the DR4 binary paper (arXiv:2612.04623), the DR4 paper on substellar companions (arXiv:2612.06171, searched for Hipparcos), three DR3 papers on binaries (arXiv:2206.05595, 2206.05726, 2206.05439), arXiv:2502.20553 and Zenodo 25754778"
    - "Skydex full text"
  result: "We found no paper that scores either list against Gaia. Baacke (29 December 2026, Zenodo 25754778) tests DR4 orbits with the Hipparcos motion, which is the reverse question. NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hipparcos-orbits-against-gaia-dr4/chart.csv", "x": "dr4", "y": ["goldin_makarov", "annex"], "line": ["equal"], "log": "xy"}
    mode: "scatter"
    x_label: "Period in Gaia DR4 (days)"
    y_label: "Period from Hipparcos (days)"
    x_log: true
    y_log: true
    series:
      - label: "Goldin and Makarov"
        style: points
        points:
          [[146.1, 147], [243.7, 246], [285.4, 284], [293.4, 302], [362, 356], [380.2, 381.5], [418.6, 427], [442.2, 452],
           [448.6, 441.96], [453.4, 455], [454.5, 483], [463.4, 483], [553.4, 547], [560.1, 526], [562, 536], [581.7, 572],
           [611.4, 643], [613.5, 574.93], [625.1, 744], [630.9, 636], [670.4, 631], [684.5, 709], [687.9, 699], [693.8, 717.37],
           [705.3, 730], [714.4, 664], [729.5, 695], [738.5, 743], [750.3, 680], [770.7, 775.28], [788.3, 713.49], [794, 606],
           [796.8, 796], [802.9, 901], [824.6, 841], [826.4, 815], [835.1, 225], [841.3, 889], [841.3, 927], [859.3, 864],
           [872.3, 893], [876.8, 862], [883.4, 808], [883.6, 889], [890.6, 950], [893, 1019.41], [895, 845.34], [899.5, 925],
           [903.1, 928], [906, 1546], [906.6, 920], [912.2, 919], [913.8, 798], [924.6, 1003.2], [930.3, 878], [946.8, 1167],
           [955.5, 1255], [998.2, 1001], [1010.8, 1093], [1042.5, 996.27], [1052.1, 1021], [1061.9, 1051], [1097, 1037], [1098.9, 1102],
           [1138.9, 1030], [1142.6, 1008], [1153.3, 1267], [1160, 1150], [1168.9, 1098], [1183, 1191], [1241.1, 1160], [1253.3, 1297],
           [1287.2, 1366], [1303.4, 1572.36], [1308.3, 1061.92], [1328.4, 1448], [1344.7, 1230.1], [1352.1, 1437], [1528.9, 1592], [1550.8, 1295],
           [1567.1, 1803], [1585, 1590], [1595.2, 2772], [1618.3, 1574], [1653.4, 1282], [1698.9, 2445.91], [1715.7, 1684], [1801.5, 1552],
           [1844.6, 1748], [2946, 2852], [3504.8, 2471], [4628.1, 2942.99]]
      - label: "Hipparcos catalogue"
        style: points
        points:
          [[6, 114.02], [83.7, 83.88], [178.8, 179.73], [204.7, 199.66], [205.8, 204.38], [216.4, 231.23], [226.2, 223.18], [273.7, 270.21],
           [278.1, 278.1], [291, 290.66], [297.7, 290], [353.3, 325.03], [388.3, 69.28], [389.7, 399.16], [418.7, 407.18], [423.5, 422.03],
           [453.9, 428.49], [465.8, 452.5], [474.7, 482.64], [491.2, 463.54], [493.4, 503.39], [502.1, 504.39], [507.5, 494.2], [516.4, 512.07],
           [543.1, 482.51], [547.6, 544.88], [553.7, 521.61], [577.1, 499.8], [579.2, 611.49], [582.9, 581.73], [586.8, 574.63], [606.1, 605.96],
           [619.3, 616.15], [632.4, 641.69], [636.9, 603.88], [661.8, 661.68], [665.4, 692.96], [667.6, 651.06], [672.5, 717.11], [688.8, 721.33],
           [696.6, 685.18], [709.1, 736.85], [713.7, 691.05], [717.7, 706.56], [721.6, 700.98], [723.6, 740.6], [745.1, 716.49], [780, 737.87],
           [787.4, 829.98], [797.4, 832], [807.8, 804.93], [816, 703.7], [823.4, 799.12], [823.9, 825.31], [828.1, 816.44], [841, 800.59],
           [841.9, 852.71], [853.8, 833.31], [878.9, 898.62], [881.2, 860.7], [889.4, 883.01], [926.6, 780.93], [939.3, 890.18], [952.8, 980.51],
           [964.1, 98.03], [967.1, 831.18], [998.2, 905.56], [999.6, 667.71], [1005.7, 1043.3], [1013, 896.88], [1028, 1060.61], [1029.5, 1000.68],
           [1052.3, 919.86], [1057.2, 1243.84], [1078.8, 1136.13], [1080.5, 1086.21], [1081.9, 1350.06], [1110.4, 1005.49], [1123.8, 877.65], [1205.6, 1616.27],
           [1280.6, 1277.42], [1308.2, 819.9], [1311.7, 1002.36], [1335.6, 1006.21], [1348.2, 1318.2], [1382.1, 755.2], [1480.2, 1122.39], [1488.8, 963.99],
           [1491.8, 672.22], [1507, 1131.51], [1525.5, 1041.03], [1562.1, 1251.36], [1642.8, 1137.91], [1655.9, 1134.44], [1677.3, 1044.96], [1707.7, 1144.46],
           [1743, 1004.57], [1774.2, 706.5], [1789.5, 1044.21], [2413.2, 893.9], [2444.6, 1031.86], [2802.6, 1173.16], [3796.3, 564.69]]
      - label: "Same period"
        style: line
        points:
          [[6, 6], [4628.1, 4628.1]]
---

## Plain-language summary
A star with an unseen companion wobbles on the sky. In the 1990s the Hipparcos satellite measured such wobbles, and astronomers worked out orbits from them. Gaia has now measured most of these stars far better. About three in four of the old orbits had the right period, but the slow ones in the 1997 catalogue were mostly wrong.

## Introduction
The Hipparcos catalogue lists orbits for 235 stars, 115 of them with no reference to an earlier orbit. Goldin and Makarov later fitted stars that Hipparcos had left without a good solution, and published orbits for 101. All used about three years of data.

## Methods
We matched the stars to Gaia DR4 by position. Two periods agree if they differ by no more than 15 percent (0.15 in the natural logarithm). Where DR4 gives several orbits we took one by a fixed order (main table first, then smallest error), without looking at the old period. Where the 2006 paper gives two fits for a star, we used their mean. Stars with a velocity orbit published before the Hipparcos fit are also scored apart. The two DR4 papers we read on these orbits (arXiv:2612.04623 and 2612.06171) describe period searches in the Gaia data alone.

As a control we shuffled the DR4 periods within each list. A stricter control, set beforehand, swapped periods only among about ten stars with similar old periods. It gave 54 and 59 matches, too close to the real 63 and 67 to count as passed. Such neighbours often lie within 15 percent of each other, so it says little about single stars; the orbit tilts below are the evidence for those. DR4 itself agrees with the latest velocity orbit in the SB9 catalogue for 52 of 53 stars, among them all 8 with DR4 periods above 1,200 days.

## Results

| | Goldin and Makarov | Hipparcos catalogue |
|---|---|---|
| Stars | 101 | 115 |
| With a DR4 orbit | 92 | 103 |
| Same period | 78 | 72 |
| Same, no earlier velocity orbit | 63 of 76 | 67 of 97 |
| Shuffled, for those stars | 15 | 17 |
| Same, DR4 period below 1,200 days | 64 of 70 | 70 of 79 |
| Same, DR4 period above 1,200 days | 14 of 22 | 2 of 24 |

The tilt of the orbit played no part in the match, and it agrees too: for stars with matching periods, 144 of 149 turn in the same direction on the sky, where shuffled tilts give 74.

In the 1997 list, 64 of 78 old periods below 1,000 days hold, but only 8 of 25 above.

## Discussion
Both splits by period were chosen after seeing the data. 1,200 days is close to the length of the Hipparcos mission. Of the 22 long orbits that the 1997 list missed, 21 were given too short a period, as expected if part of a slow orbit was taken for straight motion.

DR4 can be wrong as well. Baacke (2026) finds that 55 percent of the DR4 orbits of 1,500 to 2,200 days in that study conflict with the Hipparcos motion, and that many of those periods are probably too short. Longer true periods would put the 1997 values further off. Counting a star as a match only if every DR4 period for it agrees lowers the total from 150 to 144.

The counts hold for stars with a DR4 orbit. A missing DR4 orbit does not show that the old one is false: 9 of the 21 stars without one are brighter than magnitude 6, a range Gaia was not designed for. Counting all 21 as misses would still leave 69 percent correct. Goldin and Makarov removed many automatic solutions by hand, so the score is for their published list and says little about the fitting method alone.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
