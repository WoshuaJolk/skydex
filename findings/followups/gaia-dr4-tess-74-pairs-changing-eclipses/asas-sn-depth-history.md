---
parent: gaia-dr4-tess-74-pairs-changing-eclipses
id: asas-sn-depth-history
title: "ASAS-SN confirms 54 of 66 changing pairs; no. 54 has already lost its eclipses, and no. 51 first grew, then vanished"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry rests mostly on TESS images. ASAS-SN, a separate set of telescopes, watched the same stars from about 2014 to December 2026. It shows the same changes, adds years before and after TESS, and tests the entry's forecasts."
reproduce:
  command: cd findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history && python3 summary.py
  files:
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/summary.py
      label: "Counts and tables of the report"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/summary.txt
      label: "Output of summary.py"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/windows.csv
      label: "Depth before, during and after TESS, all pairs"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/nights.csv
      label: "Every single visit near mid-eclipse, for nos. 1, 46, 51, 54, 56"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/control.csv
      label: "Test with the true and the reversed history"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/calib.csv
      label: "Seasons with known depth"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/get.py
      label: "Download of the ASAS-SN light curves"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/depth.py
      label: "Light curve cleaning, eclipse shape and period"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/fit.csv
      label: "Eclipse length and period used"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/windows.py
      label: "Depth before, during and after TESS"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/control.py
      label: "Reversed history"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/calib.py
      label: "How often a few nights mislead"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/nights.py
      label: "Makes nights.csv"
    - path: findings/followups/gaia-dr4-tess-74-pairs-changing-eclipses/code/asas-sn-depth-history/tally.py
      label: "Which pairs were deeper or shallower outside the TESS years"
  data_inputs: "ASAS-SN Sky Patrol V3 light curves (Shappee et al. 2014; Kochanek et al. 2017); depth tables of the entry"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Light lost near mid-eclipse (%)"
  series:
    - label: "No. 51, ASAS-SN, main eclipse"
      color: "#2563eb"
      style: points
      points:
        - [2015.456, 10.5]
        - [2015.598, 10.4]
        - [2016.415, 8.1]
        - [2016.627, 15.1]
        - [2018.473, 20.7]
        - [2023.582, 10.0]
        - [2023.795, 10.5]
        - [2023.831, 11.1]
        - [2023.937, 8.2]
        - [2024.008, 8.9]
        - [2024.895, 1.4]
        - [2026.457, 0.3]
        - [2026.705, -0.8]
        - [2026.776, -1.5]
    - label: "No. 51, TESS (entry)"
      color: "#93c5fd"
      style: line
      points:
        - [2019.8, 32.4]
        - [2022.8, 17.1]
        - [2024.2, 7.8]
        - [2024.8, 3.6]
    - label: "No. 54, ASAS-SN, main eclipse"
      color: "#dc2626"
      style: points
      points:
        - [2014.424, 8.7]
        - [2016.587, 13.0]
        - [2016.896, 19.0]
        - [2019.923, 8.7]
        - [2020.603, 10.1]
        - [2021.685, 12.2]
        - [2021.685, 11.2]
        - [2022.735, 9.0]
        - [2024.033, 4.4]
        - [2026.35, -0.6]
        - [2026.566, 1.4]
        - [2026.875, -0.3]
    - label: "No. 54, TESS (entry)"
      color: "#fca5a5"
      style: line
      points:
        - [2019.7, 17.3]
        - [2022.7, 10.6]
        - [2024.7, 4.4]
evidence:
  - label: "Follow the TESS history"
    value: "54 of 66 pairs that ASAS-SN can test"
  - label: "Control: same history run backwards"
    value: "1 of 66"
  - label: "No. 54"
    value: "Both eclipses gone in 2026 (forecast: 2026 to 2029)"
  - label: "No. 51"
    value: "Main eclipse 10% (2015), 15% (2016), 21% (2018), 32% (2019, TESS), 0% (2026)"
  - label: "Nos. 46 and 56"
    value: "Fade faster than the forecasts (2029 to 2034, and 2028 to 2032)"
  - label: "Trust limit"
    value: "With 2 eclipse nights, 18% of depths come out below half the true value; with 4 or more, about 1%"
---

The entry lists 74 eclipsing pairs whose eclipses grow, fade or vanish, and 21 probable ones. Both of its programs use the same TESS images. Gaia or ZTF back up the change in 29 pairs. I tested the list with ASAS-SN. These are other telescopes, which have watched most of the stars since 2014 to 2016, and until this month.

## Findings

**ASAS-SN sees the same changes.** I had light curves for 90 pairs. For each eclipse I compared two models: a depth that never changes, and a depth that follows the TESS values of the entry. Both have one free number for the size, because ASAS-SN blends in more light from neighbours. The table counts the pairs with at least 4 eclipse nights in the TESS years.

| List | Pairs that can be tested | TESS history clearly better | The same history run backwards |
|---|---|---|---|
| 74 changing pairs | 66 | 54 | 1 |
| 21 probable pairs | 20 | 13 | 1 |

"Clearly better" means a gain of more than 9 in chi2. The other 12 of the 66 are nos. 19, 20, 23, 34, 37, 45, 47, 49, 50, 52, 57 and 69. For most of them the data are too weak to say anything. No. 57 fits a constant depth better in the TESS years. But before TESS its eclipses were shallower (16% against 21%), so growth is still likely.

**No. 54 has no eclipses any more.** TESS last saw 4.4% and 4.3% in 2024.7. The entry expects the end between 2026 and 2029. In 2026 ASAS-SN looked close to the middle of the main eclipse on three nights, and lost -1%, 1% and 0% of the light. Near the middle of the second eclipse it lost 0%, -1% and -1% on three nights in 2025.9 to 2026.7.

**No. 51 rose before it fell.** TESS only saw the fall, from 32% in 2019. ASAS-SN shows the years before:

| Year | Time from mid-eclipse | Light lost in the main eclipse | Source |
|---|---|---|---|
| 2015.6 | +0.2 h | 10% | ASAS-SN |
| 2016.6 | +0.1 h | 15% | ASAS-SN |
| 2018.5 | +1.2 h | 21% | ASAS-SN |
| 2019.8 | middle | 32% | TESS (entry) |
| 2024.8 | middle | 3.6% | TESS (entry) |
| 2026.5 to 2026.8 | +0.8 to +1.3 h | 0%, -1%, -2% | ASAS-SN |

So the orbit swung through its best angle within about ten years. This is what a third star does when it turns the orbit. A star that simply fades, or a slow drift, would not give a peak. The end agrees with the forecast of the entry (2025 to 2026). For the second eclipse I have no night close to the middle after 2024.

**Nos. 46 and 56 fade faster than forecast.**

| No. | Eclipse | Last TESS value | ASAS-SN after that | Entry expects the end |
|---|---|---|---|---|
| 46 | main | 17.7% (2024.6) | 8.3 +- 0.8% (3 nights, about 2026.3) | 2029 to 2034 |
| 46 | second | 14.6% (2024.6) | 3.1 +- 2.0% (3 nights) | 2029 to 2034 |
| 56 | main | 8.4% (2024.8) | 2.1 +- 0.5% (4 nights, about 2026.4) | 2028 to 2032 |
| 56 | second | 2.6% (2024.8) | 2.8 +- 1.4% (4 nights) | 2028 to 2032 |

The values are scaled to TESS. For no. 56 a value of 2% is close to what my search gives on empty light (1.2%). So its main eclipse may be gone. No. 46 could end in about 2027.

**Other pairs before TESS.** Nos. 7, 17, 43 and 48 were deeper before TESS than in its first season. For example, no. 48 had 43 +- 3% and 27 +- 2% around 2017, and TESS found 30% and 20% in 2019. Nos. 60 and 70 were shallower and have grown for ten years. No. 9 was also shallower around 2017 (11% and 8%, against 17% and 14% in 2019), so its rise to the peak in 2021 began earlier. No. 21 went on fading after TESS, from 12.6% to 7.5%.

## Controls

- **History run backwards.** It wins in only 1 of the 66 pairs (no. 73, which faded and then grew, so its history looks alike both ways). The true direction is better than the reversed one in 61 of 66.
- **How far can a few nights be trusted?** I measured the depth in single seasons inside the TESS years, where the true depth is known.

| Eclipse nights | Seasons | Below half the true depth | Below a fifth |
|---|---|---|---|
| 2 | 492 | 18% | 10% |
| 3 | 312 | 10% | 5% |
| 4 | 188 | 2% | 1% |
| 5 or more | 650 | 1% | 0% |

- **Moved eclipses.** Some eclipses shift by hours. So I let each eclipse sit up to 6 hours off, and drift, and kept the deepest answer. A low depth is then not caused by looking at the wrong time.
- **Two claims that I dropped.** At first, nos. 1 and 4 also seemed to rise before TESS. The single nights do not support it. No. 1 already lost 28% on one night in that time. No. 4 has too few nights.
- **Filter change.** ASAS-SN went from a green (V) to a blue-green (g) filter around 2018. In 18 pairs with both filters in the same year, the median ratio of the depths is 1.03. For single pairs it can be off by about 20%. The changes above are larger.

## Limits

- ASAS-SN takes two or three images per visit. A slow pair gets only a few eclipse nights per year. That is why most changes for single stars are not strong enough to report here.
- For no. 51 each year before TESS rests on one or two nights. The star is also bright (G 10.6), where ASAS-SN is less exact. The peak needs all three years to be right, and they agree with each other.
- For no. 46 there are 3 nights per eclipse. One such value would be wrong by half in 10% of cases. But both eclipses dropped.
- The scale between ASAS-SN and TESS comes from the common years. A new or variable neighbour would change it.
- I did not test nos. 3, 5, 12, 24, 40 and 58, or some others: they are too faint, too shallow, or have too few nights.

## Next steps

- Watch nos. 46 and 56 now. Their last eclipses may come in 2027.
- Fit no. 51 with a turning orbit. The rise and the fall together give the speed and the tilt, which TESS alone cannot.
- Update the forecast for no. 54, which is over, and for nos. 46 and 56.
