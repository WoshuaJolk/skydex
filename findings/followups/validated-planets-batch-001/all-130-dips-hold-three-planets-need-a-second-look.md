---
parent: validated-planets-batch-001
id: all-130-dips-hold-three-planets-need-a-second-look
title: "All 130 validated planets checked: every dip is real and the periods hold, but three need a second look"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We tested all 130 planets of the six pages in other light curves and in Gaia DR4. All dips are there, and seven periods that differ from ExoFOP are right. Two transits last too long for their star, and one period is still open."
reproduce:
  command: cd findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/run.sh
      label: "Runs every test"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/tap.py
      label: "Client of the Gaia archive"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/gq.py
      label: "Gaia DR4 tables"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/load.py
      label: "Reads the six catalogs"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/lst2.py
      label: "Lists the light curves"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/dl2.py
      label: "Downloads QLP light curves"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/lc.py
      label: "Light curve tools"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/fop.py
      label: "Comparison with ExoFOP"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/fop.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/conf.py
      label: "Seven period conflicts"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/conf.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/drift.py
      label: "How far ExoFOP times are off"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/drift.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/all.py
      label: "Strength of all 130 dips"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/all.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/all.csv
      label: "All values"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/alias.py
      label: "Odd and even, half phase, durations"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/alias.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/alias.csv
      label: "All values"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/alias2.py
      label: "Alias test"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/alias2.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/alias2.csv
      label: "All values"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/plant.py
      label: "Planted planets"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/plant.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/dl3.py
      label: "Downloads SPOC light curves"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/second.py
      label: "Alias test in SPOC data"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/second.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/durs.py
      label: "Longest possible durations"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/durs.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/dur2.py
      label: "Durations in unbinned data"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/dur2.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/boot.py
      label: "Errors of the durations"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/boot.txt
      label: "Its output"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/p_all.csv
      label: "Plot: depths"
    - path: findings/followups/validated-planets-batch-001/code/all-130-dips-hold-three-planets-need-a-second-look/p_one.csv
      label: "Plot: equal depths"
  data_inputs: "QLP, SPOC and TESS-SPOC light curves (MAST); catalogs of the six entries; ExoFOP lists of 29 Dec 2026; Gaia DR4 (ESA archive); Gaia DR3 neighbours (VizieR)"
plot:
  mode: scatter
  x_label: "Depth in the entry (ppm)"
  y_label: "Depth in QLP light curves (ppm)"
  series:
    - label: "128 planets (two deeper ones not shown)"
      color: "#2855A7"
      style: points
      points:
        - [521.0, 406.0]
        - [1749.0, 1459.0]
        - [676.0, 529.0]
        - [1657.0, 1131.0]
        - [1282.0, 1013.0]
        - [1428.0, 974.0]
        - [1713.0, 1382.0]
        - [2131.0, 1695.0]
        - [561.0, 431.0]
        - [751.0, 602.0]
        - [745.0, 566.0]
        - [2463.0, 2033.0]
        - [1263.0, 882.0]
        - [621.0, 640.0]
        - [171.0, 136.0]
        - [2604.0, 2079.0]
        - [2138.0, 1965.0]
        - [621.0, 472.0]
        - [635.0, 549.0]
        - [2206.0, 1846.0]
        - [798.0, 820.0]
        - [872.0, 614.0]
        - [1480.0, 1146.0]
        - [1077.0, 884.0]
        - [686.0, 608.0]
        - [1586.0, 1350.0]
        - [916.0, 683.0]
        - [912.0, 731.0]
        - [573.0, 427.0]
        - [2848.0, 2415.0]
        - [2688.0, 2075.0]
        - [1323.0, 869.0]
        - [1426.0, 1046.0]
        - [3328.0, 2645.0]
        - [897.0, 789.0]
        - [3439.0, 2850.0]
        - [2027.0, 1725.0]
        - [509.0, 405.0]
        - [874.0, 761.0]
        - [922.0, 737.0]
        - [649.0, 532.0]
        - [2764.0, 2136.0]
        - [760.0, 1904.0]
        - [1786.0, 2038.0]
        - [956.0, 726.0]
        - [663.0, 499.0]
        - [923.0, 782.0]
        - [926.0, 657.0]
        - [523.0, 427.0]
        - [630.0, 511.0]
        - [1037.0, 664.0]
        - [1066.0, 978.0]
        - [2368.0, 1598.0]
        - [788.0, 579.0]
        - [1160.0, 837.0]
        - [1281.0, 1317.0]
        - [1460.0, 1212.0]
        - [1505.0, 1224.0]
        - [1536.0, 1519.0]
        - [2095.0, 1628.0]
        - [4450.0, 3115.0]
        - [1433.0, 1187.0]
        - [1056.0, 816.0]
        - [1929.0, 1513.0]
        - [3235.0, 2484.0]
        - [2786.0, 2528.0]
        - [1002.0, 688.0]
        - [670.0, 597.0]
        - [1145.0, 917.0]
        - [474.0, 416.0]
        - [420.0, 311.0]
        - [1151.0, 883.0]
        - [779.0, 536.0]
        - [1325.0, 872.0]
        - [847.0, 637.0]
        - [692.0, 632.0]
        - [898.0, 652.0]
        - [657.0, 547.0]
        - [730.0, 482.0]
        - [751.0, 511.0]
        - [963.0, 661.0]
        - [2078.0, 1500.0]
        - [524.0, 402.0]
        - [560.0, 496.0]
        - [1947.0, 1403.0]
        - [1169.0, 819.0]
        - [1678.0, 1360.0]
        - [795.0, 699.0]
        - [1244.0, 872.0]
        - [355.0, 157.0]
        - [1319.0, 1022.0]
        - [751.0, 547.0]
        - [402.0, 451.0]
        - [2562.0, 2117.0]
        - [1846.0, 1438.0]
        - [3331.0, 2140.0]
        - [551.0, 479.0]
        - [1713.0, 1769.0]
        - [1525.0, 947.0]
        - [563.0, 450.0]
        - [643.0, 726.0]
        - [524.0, 442.0]
        - [982.0, 651.0]
        - [936.0, 780.0]
        - [2025.0, 976.0]
        - [767.0, 1017.0]
        - [646.0, 291.0]
        - [632.0, 473.0]
        - [1094.0, 854.0]
        - [2621.0, 2017.0]
        - [1750.0, 1166.0]
        - [355.0, 195.0]
        - [858.0, 660.0]
        - [789.0, 608.0]
        - [1249.0, 946.0]
        - [465.0, 476.0]
        - [613.0, 559.0]
        - [530.0, 399.0]
        - [486.0, 473.0]
        - [1200.0, 857.0]
        - [338.0, 228.0]
        - [944.0, 870.0]
        - [1314.0, 1106.0]
        - [352.0, 288.0]
        - [370.0, 182.0]
        - [564.0, 424.0]
        - [203.0, 163.0]
        - [197.0, 122.0]
    - label: "Equal depth"
      color: "#7C7C7C"
      style: line
      points:
        - [0.0, 0.0]
        - [4500.0, 4500.0]
evidence:
  - label: "Dips present in QLP light curves"
    value: "130 of 130, at 3.5 sigma or more"
  - label: "Periods that differ from ExoFOP"
    value: "7; the light curves support the entry in all of them"
  - label: "An alias fits better"
    value: "4 of 130 real planets, 15 of 130 planted ones"
  - label: "Hosts in Gaia DR4 binary tables"
    value: "0 of 116"
  - label: "Transits too long for a circular orbit"
    value: "TOI-4172.01 (3.0 h, limit 2.54) and TOI-7047.01 (3.4 h, limit 2.74)"
  - label: "Period still open"
    value: "TIC 363779498.91: 9.24042 or 9.24166 days"
---

## Findings

**We checked all 130 planets of the six "validated planets" pages (this one and batch 2, parts 1 to 5). Every dip is there in light curves from other pipelines, and the periods hold. Three planets need a second look: two transits last too long for their star, and one period is still open.**

| Test | Result for 130 planets around 116 stars |
|---|---|
| Dip present in QLP light curves | All: 110 above 5 sigma, 20 between 3.5 and 5 |
| Still above 3 sigma without the deepest transit | All |
| Odd and even transits differ by more than 3 sigma | None |
| Second dip at half phase (3.5 sigma) | None |
| Host star in the Gaia DR4 tables of binaries, accelerations or eclipsing stars | None |
| Gaia RUWE above 1.25 | None (highest 1.12) |
| Listed as false positive on ExoFOP | None |

**1. The periods are right where ExoFOP differs.** For seven planets the entry gives another period than ExoFOP. We folded the light curves on both.

| Planet | Entry (days) | Sigma | ExoFOP (days) | Sigma | ExoFOP off on 1 Jan 2027 |
|---|---|---|---|---|---|
| TIC 141160020.01 | 12.94412 | 9.4 | 12.93742 | 2.9 | 22 h |
| TIC 148835042.01 | 2.45579 | 6.5 | 2.45823 | 3.5 | 1 h |
| TIC 15853568.01 | 3.80338 | 5.8 | 3.80553 | 2.6 | 26 h |
| TIC 241175657.01 | 5.00171 | 6.8 | 5.00508 | 3.1 | 41 h |
| TIC 331459722.01 | 7.77137 | 5.3 | 7.78219 | 0.3 | 89 h |
| TIC 464308305.01 | 13.90739 | 8.8 | 13.90012 | −0.7 | 34 h |
| TOI-7070.01 | 4.42963 | 6.6 | 4.45638 | 6.1 | 18 h |

The last one is close in QLP data. In the light curves of the SPOC and TESS-SPOC pipelines the period of the entry wins clearly (gain in chi-square 47). Anyone who plans to observe these seven should use the entry.

**2. The other periods hold too.** TESS sees most stars in short runs with long gaps, so the number of orbits in a gap can be miscounted. We compared each period with all its aliases.

| Sample | Alias fits better | By more than 5 in chi-square |
|---|---|---|
| 130 validated planets | 4 | 1 |
| 130 planted planets with known period, same light curves | 15 | 8 |

The real planets do better than planted ones, so there is no sign of wrong periods. We checked the 16 least certain ones with SPOC and TESS-SPOC light curves. For 13 of them the entry wins by 14 or more. TIC 138934602.01 and TIC 211302379.02 are less certain (gains 6 and 5).

## What needs a second look

**TIC 363779498.91: the period is not settled.** The entry gives 9.24042 days. 9.24166 days fits slightly better in TESS-SPOC data (by 3.4), and 9.24082 in QLP data (by 1.2). The dip itself is real (5 sigma).

**TOI-4172.01 and TOI-7047.01: the transits last too long.** We compared durations with the longest possible one, a central transit on a circular orbit, with the star data of ExoFOP.

| Planet | Entry (h) | Ours, box (h, 95%) | Longest possible (h) |
|---|---|---|---|
| TOI-4172.01 | 3.41 | 3.0 (3.0 to 3.3) | 2.54 |
| TOI-7047.01 | 3.74 | 3.4 (3.0 to 3.6) | 2.74 |

Our box is a little shorter than the full duration, so the real excess is larger. For a planet, this needs an orbit with eccentricity of at least about 0.2 to 0.3, seen near its far point. With periods of 4.2 and 5.3 days, tides usually make orbits round. The other way is a larger star: the dip may come from a hidden star, or the listed star size is wrong. ExoFOP notes "possible stellar variability" for the first and "some depth aperture correlation" for the second. The second note can point to light from another star. We do not claim that they are false. We suggest to hold the word "validated" until this is explained.

## On the word "validated"

- With public TRICERATOPS alone, 25 of the 130 planets are below the limit of 1.5% in the catalogs of the entry. The other 105 need the author's own limits from pixels or from Gaia. The pages say this openly.
- The public values add up to 4.9 expected false positives among 130, and the values of the entry to 0.66. Our tests cannot tell these two apart. They show that the dips are real, periodic and on schedule. They do not show that each one is a planet.
- Seven stars have a faint Gaia neighbour within 5 arcseconds. Six of them have a magnitude. These six are too faint: even a total eclipse of the neighbour could not make the dip.

## Controls

- **Wrong periods.** For each planet we searched about 950 wrong periods. In the weak cases some wrong periods reach the same strength, mostly because of glitches. So QLP data alone would not discover all 130. They confirm a period and a time that are already known.
- **Glitches.** TIC 18068144.01, TIC 18942729.02 and TOI-5709.01 first looked like eclipsing binaries, with very unequal transits. In each case one transit falls on scattered light at the start of a data segment. Without it, all three are normal.
- **A mistake of ours.** Our first alias test let a rival period take any phase. That finds noise, and it marked 45 periods as unclear. The test above keeps the transits of one run in place.

## Limits

- QLP, SPOC and TESS-SPOC use the same TESS pixels as the entry. They are other reductions, not new observations. A dip from a neighbour on the same pixels would pass our tests.
- The QLP depths are 22% below those of the entry (median). Part of this comes from our filter and 30-minute bins.
- The duration test uses listed star sizes. An error of 10% in the density changes the longest duration by 3%, much less than the excess.
- We did not repeat the TRICERATOPS runs.

## Next steps

- A sharp image and two spectra of TOI-7047 and TOI-4172 would show whether another star is involved.
- One more transit of TIC 363779498.91 at a known time fixes its period.
- Send the seven corrected periods to ExoFOP.
