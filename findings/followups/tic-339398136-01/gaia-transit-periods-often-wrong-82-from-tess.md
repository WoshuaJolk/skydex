---
parent: tic-339398136-01
id: gaia-transit-periods-often-wrong-82-from-tess
title: "The 9.0-day period holds, and Gaia DR4 transit periods are often wrong: 82 candidates with a period from TESS"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "A blind TESS search confirms 9.0 days. For stars with confirmed planets, the Gaia transit table has the right period in only 29%. We give 82 periods for Gaia candidates, each supported by TESS and by the faint points of Gaia itself. 47 differ from the Gaia table."
reproduce:
  command: cd findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/periods.csv
      label: "All 94 stars with a TESS period: times, depths, classes, earlier listings"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/tap.py
      label: "Client of the Gaia archive"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/match.py
      label: "Gaia periods against known periods"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/match.txt
      label: "Its output"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/when.py
      label: "When the Gaia period is right"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/when.txt
      label: "Its output"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/tic2.py
      label: "TESS numbers and light curves of the candidates"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/tic3.py
      label: "The same for known planets"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/dl.py
      label: "Downloads light curves"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/dlK.py
      label: "The same for known planets"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/bls.py
      label: "Blind transit search"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/epo3.py
      label: "Downloads Gaia measurements"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/prior.py
      label: "Earlier listings"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/known.py
      label: "VSX and Skydex listings"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/judge.py
      label: "Pass rules and the Gaia test"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/final.py
      label: "Final table and control"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/final.txt
      label: "Its output"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/p_same.csv
      label: "Plot: right periods"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/p_diff.csv
      label: "Plot: other periods"
    - path: findings/followups/tic-339398136-01/code/gaia-transit-periods-often-wrong-82-from-tess/p_line.csv
      label: "Plot: equal periods"
  data_inputs: "Gaia DR4 transit table and epoch photometry (ESA archive); QLP light curves (MAST); NASA Exoplanet Archive; ExoFOP TOI and CTOI lists; TIC 8.2 and VSX (VizieR); source tables of arXiv:2612.03385"
plot:
  mode: scatter
  x_label: "Period from TESS (days)"
  y_label: "Period in the Gaia DR4 table (days)"
  series:
    - label: "Same period (35)"
      color: "#2855A7"
      style: points
      points:
        - [6.00494, 6.00709]
        - [10.45148, 10.45151]
        - [3.15694, 3.15706]
        - [4.15694, 4.15697]
        - [1.2031, 1.20309]
        - [2.41514, 2.41511]
        - [4.84905, 4.84896]
        - [6.32652, 6.32671]
        - [2.13473, 2.13475]
        - [1.69254, 1.69248]
        - [2.12388, 2.12386]
        - [2.42902, 2.42901]
        - [0.96367, 0.96367]
        - [2.20829, 2.20829]
        - [1.6155, 1.61559]
        - [5.8109, 5.81091]
        - [8.14345, 8.14332]
        - [1.74287, 1.74292]
        - [5.43296, 5.43242]
        - [4.01254, 4.01236]
        - [1.21867, 1.21871]
        - [3.94858, 3.94851]
        - [3.03014, 3.03021]
        - [2.70028, 2.70029]
        - [4.18744, 4.18725]
        - [9.69306, 9.69368]
        - [0.98118, 0.98119]
        - [0.92114, 0.92115]
        - [2.41724, 2.41721]
        - [1.43532, 1.43534]
        - [1.75598, 1.75599]
        - [2.12531, 2.12535]
        - [3.43704, 3.43702]
        - [3.00104, 3.00057]
        - [5.63705, 5.6373]
    - label: "Different period (47)"
      color: "#C2410C"
      style: points
      points:
        - [13.22715, 1.07954]
        - [3.6498, 3.70069]
        - [6.03106, 1.36646]
        - [2.17427, 6.52316]
        - [1.3065, 4.92781]
        - [2.71974, 0.94189]
        - [2.6726, 3.33689]
        - [0.88708, 0.61773]
        - [2.3396, 0.85061]
        - [2.13131, 0.85451]
        - [10.60437, 31.81674]
        - [15.0433, 0.55329]
        - [4.04321, 2.72272]
        - [7.45725, 0.86812]
        - [4.66312, 5.70418]
        - [3.07222, 0.55099]
        - [6.53123, 1.13679]
        - [2.38742, 4.31332]
        - [9.72872, 2.01033]
        - [1.0454, 0.5227]
        - [1.49817, 2.24729]
        - [5.31345, 4.89141]
        - [3.01534, 28.08989]
        - [13.29631, 26.59574]
        - [15.99817, 5.33248]
        - [2.74751, 4.08563]
        - [3.38329, 1.24665]
        - [3.80408, 3.8549]
        - [4.26769, 2.14238]
        - [0.56749, 1.41872]
        - [6.48698, 6.09979]
        - [8.99921, 5.88685]
        - [2.48794, 3.07967]
        - [4.01172, 0.61714]
        - [6.13691, 2.56502]
        - [3.99757, 7.44546]
        - [5.71588, 6.46956]
        - [2.01989, 1.7953]
        - [5.02164, 1.42096]
        - [6.7383, 4.49156]
        - [5.02494, 1.38196]
        - [3.00579, 0.60115]
        - [4.59183, 1.53055]
        - [10.21571, 1.11423]
        - [8.14435, 2.82638]
        - [3.21724, 3.07815]
        - [9.31096, 4.1198]
    - label: "Equal periods"
      color: "#7C7C7C"
      style: line
      points:
        - [0.0, 0.0]
        - [20.0, 20.0]
evidence:
  - label: "Period of the entry, blind search"
    value: "8.99921 d (entry 8.99923); transit times within 3 minutes"
  - label: "Gaia period right for confirmed planets"
    value: "66 of 231 (29%)"
  - label: "With fewer than 10 Gaia points in transit"
    value: "1 of 78 right"
  - label: "With 13 or more points"
    value: "50 of 86 right (58%)"
  - label: "Candidates with a period from TESS and Gaia"
    value: "82; the Gaia table differs for 47"
  - label: "Control: known planets that pass both tests"
    value: "46 of 46 have a true period"
---

## Findings

**The entry is right: TIC 339398136.01 has a period of 9.0 days, and the 5.89 days in Gaia DR4 are wrong. This is a common problem. For stars with confirmed planets, the Gaia transit table gives the right period in only 29% of cases. We searched TESS data for the Gaia candidates without a known planet, and give 82 periods that both TESS and Gaia support. In 47 of them the Gaia table has another period.**

The Gaia team already wrote that many periods are wrong (arXiv:2612.03385): 35% of their periods agree with TESS for known sources. They also found repeated TESS dips for 155 new candidates, but did not list them. The new part here is the list, a check with Gaia's own measurements, and a simple rule of when to trust the table.

**1. The entry holds.** Our search did not use any earlier period.

| | Entry | Our search |
|---|---|---|
| Period (days) | 8.99923 ± 0.00002 | 8.99921 |
| Transits | 17 | 16 |
| Difference in transit time | | 3 minutes |
| Odd against even transits | agree | agree (1.8 sigma) |

Three Gaia measurements fall into the transits that TESS predicts. They are 1.06% fainter on average. None of 2000 random shifts of the transit times does as well.

**2. When can the Gaia period be trusted?** 231 stars in the Gaia transit table have a confirmed planet. The table gives the number of Gaia points in transit.

| Gaia points in transit | Stars | Gaia period right |
|---|---|---|
| fewer than 10 | 78 | 1 (1%) |
| 10 to 12 | 67 | 15 (22%) |
| 13 or more | 86 | 50 (58%) |
| All | 231 | 66 (29%) |

Brightness and depth of the dip make little difference. Periods below 1 day are right in 5% of cases, and no period above 8 days is right (32 stars). The star of the entry has 8 points, so a wrong period was to be expected. Shuffled periods agree in 0.2% of cases.

**3. Periods for 82 candidates.** 485 stars of the table have no confirmed planet and no TESS candidate within 6 arcseconds. We searched 366 of them (brighter than G = 14, with QLP light curves). In 94 we found repeated dips of the right depth. For 82 of these, the faint Gaia points fall into the predicted transits (chance below 1%). For 35 the Gaia period is right, for 47 it is not. We found no earlier listing for 57 of the 82. All are in `periods.csv`, with times, depths and earlier listings.

The 12 brightest of the 33 that have a different period and no earlier listing:

| TIC | G | TESS period (days) | Gaia table (days) | Depth (ppt) | TESS transits |
|---|---|---|---|---|---|
| 109061795 | 9.8 | 13.22715 | 1.0795 | 24.6 | 8 |
| 167671107 | 10.1 | 3.64980 | 3.7007 | 21.2 | 27 |
| 120674423 | 10.2 | 6.03106 | 1.3665 | 16.3 | 11 |
| 149601448 | 11.9 | 0.88708 | 0.6177 | 11.4 | 851 |
| 212008312 | 12.0 | 2.13131 | 0.8545 | 10.2 | 28 |
| 409522621 | 12.2 | 15.04330 | 0.5533 | 21.9 | 3 |
| 253094167 | 12.4 | 4.66312 | 5.7042 | 13.5 | 29 |
| 324804580 | 12.5 | 6.53123 | 1.1368 | 21.5 | 22 |
| 197752624 | 12.6 | 1.04540 | 0.5227 | 15.3 | 149 |
| 192654068 | 12.7 | 1.49817 | 2.2473 | 19.6 | 49 |
| 167173349 | 12.8 | 5.31345 | 4.8914 | 9.7 | 20 |
| 99146025 | 12.8 | 3.01534 | 28.0899 | 21.5 | 24 |

The rule from point 2 holds here too. The Gaia period is right for 1 of 19 stars with fewer than 10 points, 6 of 26 with 10 to 12, and 28 of 37 with 13 or more.

## Controls

**Known planets.** We ran the same search on 80 stars of the table with a confirmed planet, without telling it the periods.

| Step | Stars | True period of a planet of the star |
|---|---|---|
| Pass the TESS test | 51 | 49 |
| Pass the TESS test and the Gaia test | 46 | 46 |

The two wrong ones (WASP-107 b and HATS-31 b, both off by less than 0.4%) have miscounted orbits in the gaps between TESS sectors. The Gaia test rejects both. It also rejects three right ones. For TOI-4010 the search found planet c, not the planet that we had looked up.

The Gaia test is fair because the period and the time come from TESS alone. We compare the depth at the predicted times with 2000 random shifts.

## Limits

- **These are periods, not planets.** The dips can come from two stars that eclipse each other, or from a faint star nearby. We made no test of the pixels, of speeds or of the size of each object. Some stars are already known as eclipsing pairs, which the table says.
- 12 of the 94 did not pass the Gaia test, and we do not recommend their periods. Five of them have only one TESS sector.
- 272 stars gave no result that passed. This does not show that their dips are false. Many have few sectors, and our search stops at 20 days.
- 46 of 46 in the control still allows an error rate of up to 6% (95%). A few of the 82 periods may be wrong.
- We looked for earlier listings in the NASA archive, the TOI and CTOI lists, the tables of the Gaia paper, VSX and the Skydex index. SIMBAD was not available. The Gaia team probably has many of the same periods.
- The QLP depths are lower than the true ones where neighbours add light.
- The first Gaia download failed because we asked too fast. We repeated it slowly, and all 98 missing stars arrived.

## Next steps

- Use the TESS period, not the Gaia period, for any candidate with fewer than 13 points in transit.
- The 57 candidates without an earlier listing need the usual tests: position of the dip in the pixels, odd and even transits, and one or two spectra.
