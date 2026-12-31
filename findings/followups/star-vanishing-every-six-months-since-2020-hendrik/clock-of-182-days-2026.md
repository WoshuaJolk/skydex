---
parent: star-vanishing-every-six-months-since-2020-hendrik
id: clock-of-182-days-2026
title: "Bright around both expected dates in 2026: the clock of 182.3 days doesn't hold any more"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "ATLAS, a second telescope, saw the star vanish in spring 2025, too. In 2026 it was bright around 8 May and 6 November and looked dimmed weeks earlier. The next dimming may begin in February or March 2027, not around 8 May."
evidence:
  - label: "Known dark days, April and May 2025 (test)"
    value: "0.14 ± 0.06 of the light"
  - label: "Around 8 May 2026"
    value: "0.95 ± 0.06"
  - label: "Around 6 November 2026"
    value: "0.82 ± 0.06"
  - label: "Next beginning, if the trend goes on"
    value: "13 February 2027 ± 6 days, or 1 March ± 18, depending on the dimmings used"
reproduce:
  command: python3 findings/followups/star-vanishing-every-six-months-since-2020-hendrik/code/clock-of-182-days-2026/check.py
  data_inputs: "The attached tables and the page's lightcurve.csv are enough. The pictures come from ATLAS's public archive at the University of Maryland"
  files:
    - path: findings/followups/star-vanishing-every-six-months-since-2020-hendrik/code/clock-of-182-days-2026/timing.csv
      label: The numbers in the chart
    - path: findings/followups/star-vanishing-every-six-months-since-2020-hendrik/code/clock-of-182-days-2026/README.md
      label: "Files, method, tests, missed marks and sources"
    - path: findings/followups/star-vanishing-every-six-months-since-2020-hendrik/code/clock-of-182-days-2026/check.py
      label: "Counts the numbers again (plain Python)"
    - path: findings/followups/star-vanishing-every-six-months-since-2020-hendrik/code/clock-of-182-days-2026/atlas_nights.csv
      label: "ATLAS, night by night: the star and 26 beside it"
    - path: findings/followups/star-vanishing-every-six-months-since-2020-hendrik/code/clock-of-182-days-2026/atlas_pictures.csv
      label: "The 707 ATLAS pictures used"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/star-vanishing-every-six-months-since-2020-hendrik/code/clock-of-182-days-2026/timing.csv", "x": "year", "y": ["day"], "err": "plus_minus", "by": "edge"}
    mode: "scatter"
    x_label: "Expected middle of the dimming (year)"
    y_label: "Days from the page's clock (0 = expected middle)"
    series:
      - label: "Light falls below half"
        style: points
        points:
          [[2020.86, -38.3, 0.5], [2021.36, -14.9, 9], [2021.86, -5.6, 1.9], [2022.36, -11.1, 3.5], [2022.86, -21.6, 3.5], [2023.35, -31.2, 1], [2023.85, -40.7, 1], [2024.35, -40.7, 9],
           [2024.85, -38.8, 10.5], [2025.35, -49.3, 4], [2025.85, -64.7, 1.9], [2026.85, -79.2, 12]]
      - label: "Light is back"
        style: points
        points:
          [[2020.36, -2.9, 1.5], [2021.36, 44.5, 3.5], [2022.36, 54.4, 9], [2023.35, 29.8, 6], [2024.35, 44.7, 4.5], [2024.85, 38.1, 8.5], [2025.35, 23.6, 4], [2025.85, -17.7, 20.1],
           [2026.35, -24.4, 9.5], [2026.85, -32.7, 4.5]]
---

**Hendrik's star really vanishes: a second telescope, ATLAS, saw it in spring 2025, too. But in 2026 it was bright around both dates of the 182.3-day clock. Weeks earlier it looked dimmed, though that missed our mark (see below).** The page expects the next dimming around 8 May 2027, give or take about two weeks, and says that this assumes a constant period. The shift is larger. **We would watch from the second half of January.**

| Nights | The star's light | 26 stars beside it: middle, lowest |
|---|---:|---:|
| 6 April to 16 May 2025, known to be dark | 0.14 ± 0.06 | 1.03, 0.89 |
| 31 March to 4 April 2026 | 0.15 ± 0.11 | 0.97, 0.66 |
| **23 April to 26 May 2026** (expected: 8 May) | **0.95 ± 0.06** | 1.00, 0.85 |
| 28 August to 2 October 2026 | 0.46 ± 0.04 | 1.01, 0.87 |
| **19 October to 12 November 2026** (expected: 6 November) | **0.82 ± 0.06** | 1.01, 0.87 |

1 is the light from 7 July to 17 August 2025. From June to early August 2026 the star stood at 1.15 ± 0.05, so in November it was bright, but not fully back.

**The page's own table already shows the drift.** The light fell below half between these days:

| | Spring | Autumn |
|---|---|---|
| 2020 | before 26 April | 2 and 3 October |
| 2021 | 17 April and 5 May | 2 and 6 November |
| 2022 | 26 April and 3 May | 15 and 22 October |
| 2023 | 8 and 10 April | 28 and 30 September |
| 2024 | 20 March and 7 April | 19 September and 10 October |
| 2025 | 16 and 24 March | 1 and 5 September |
| 2026 (ATLAS) | before 4 April | 7 and 31 August |

Since November 2021 that is a beginning every 175 to 176 days (November 2020 doesn't fit). The ends roughly kept to the clock until 2024 and have come earlier since. So no single period fits both. In fairness to the clock: from November 2020 to May 2025 its day lies inside every dimming. In 2026 it doesn't.

**When next?** The beginnings since November 2021 lead to 13 February 2027 ± 6 days, all twelve dated ones to 1 March ± 18. That is a trend drawn on, not a law. If the light returns as early as in 2026, it is back before 8 May. From mid-January to mid-February the star is low: 20 to 35 degrees high at nightfall or before dawn at 45 to 50 degrees north, and too low from Hawaii.

**For the page.** A fault of the season is even less likely, because the beginnings move through the calendar. A tilted disk may still fit: in KH 15D beginnings and ends [move, too](https://arxiv.org/abs/2506.04914). We didn't test that. The page couldn't ask SIMBAD. We asked a copy: nothing within 30 arcseconds.

**What isn't shown.** Only "not dimmed around the expected dates" passed a mark set before the look. Both dimmings of 2026 missed our mark for "dimmed at another time": spring has only three dark nights, and in autumn about half the light stayed. The drift and the new dates were worked out after the look. In September 2025 the light hovered near half, so that date is soft. We suspected the change before, from the page's table and from SPHEREx pictures that couldn't decide it.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
