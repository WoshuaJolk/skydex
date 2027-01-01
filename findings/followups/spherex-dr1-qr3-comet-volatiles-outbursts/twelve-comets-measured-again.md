---
parent: spherex-dr1-qr3-comet-volatiles-outbursts
id: twelve-comets-measured-again
title: "Twelve comets measured again: most amounts hold, the two lowest carbon dioxide ratios come from the edge of the band"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "With another program most of the atlas's water and carbon dioxide amounts hold. 235P's ratio is probably four times higher or more by our measurement, and that of C/2026 A1 can't be known from these pictures. Whether long-period comets are richer in carbon dioxide stays open."
evidence:
  - label: "Water"
    value: "Stays at 12 of 12 comets when the stars' light is taken away. Within a factor of 1.5 of the atlas at 10"
  - label: "Carbon dioxide for each water molecule"
    value: "5 of 6 ratios within a factor of 1.5 of the atlas. Added: 220P 0.007, 499P 0.032, C/2026 A2 0.062"
  - label: "235P"
    value: "0.03 to 0.2 by our measurement (atlas: 0.007). Its nearest picture is at 4.301 micrometers, at the edge of the band"
  - label: "C/2026 A1"
    value: "Can't tell (atlas: 0.0035). Its nearest picture is at 4.321 micrometers"
  - label: "Long-period and new against Jupiter-family comets"
    value: "Chance gives such a difference in 1 of 4 to 1 of 12 cases, depending on how one counts"
reproduce:
  command: python3 findings/followups/spherex-dr1-qr3-comet-volatiles-outbursts/code/twelve-comets-measured-again/check.py
  data_inputs: "The attached tables and the atlas's comet_atlas_catalog.csv are enough. The pictures are NASA SPHEREx's public Level-2 images (QR3, doi:10.26131/IRSA662, and DR1, doi:10.26131/IRSA678) at IRSA"
  files:
    - path: findings/followups/spherex-dr1-qr3-comet-volatiles-outbursts/code/twelve-comets-measured-again/comets.csv
      label: The numbers in the chart
    - path: findings/followups/spherex-dr1-qr3-comet-volatiles-outbursts/code/twelve-comets-measured-again/README.md
      label: "Files, method, tests, second count, order of the steps, sources"
    - path: findings/followups/spherex-dr1-qr3-comet-volatiles-outbursts/code/twelve-comets-measured-again/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/spherex-dr1-qr3-comet-volatiles-outbursts/code/twelve-comets-measured-again/light.csv
      label: "Light of each comet in each of the 378 pictures"
    - path: findings/followups/spherex-dr1-qr3-comet-volatiles-outbursts/code/twelve-comets-measured-again/edge.csv
      label: "235P and C/2026 A1: the pictures at the edge of the band"
    - path: findings/followups/spherex-dr1-qr3-comet-volatiles-outbursts/code/twelve-comets-measured-again/bands.csv
      label: "Shape of the two bands as SPHEREx sees them"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/spherex-dr1-qr3-comet-volatiles-outbursts/code/twelve-comets-measured-again/comets.csv", "x": "sun_au", "y": ["ratio"], "err": "error", "by": "group", "log": "y"}
    mode: "scatter"
    x_label: "Distance from the Sun (au)"
    y_label: "Carbon dioxide for each water molecule"
    y_log: true
    series:
      - label: "Jupiter family, our ratio"
        style: points
        points:
          [[1.6, 0.007, 0.0005], [1.33, 0.032, 0.007], [2.15, 0.042, 0.005], [2.39, 0.238, 0.04]]
      - label: "Long period or new, our ratio"
        style: points
        points:
          [[2.2, 0.058, 0.015], [1.99, 0.062, 0.02], [2.26, 0.464, 0.064], [3.91, 0.61, 0.183]]
      - label: "Interstellar, our ratio"
        style: points
        points:
          [[1.98, 0.259, 0.007]]
      - label: "Atlas ratio, not measured by us"
        style: points
        points:
          [[2.16, 0.1147, 0.0104], [3.57, 0.226, 0.0365], [2.12, 0.8473, 0.0424]]
      - label: "Atlas ratio, from the edge of the band"
        style: points
        points:
          [[2.06, 0.007, 0.0005], [1.67, 0.0035, 0.0007]]
---

**With another program, most amounts in Brian Jordan's comet atlas hold. Its two lowest carbon dioxide ratios, 235P and C/2026 A1, rest on pictures at the edge of the band, the colors in which this gas glows. By our measurement 235P's ratio is probably four times higher or more, and that of C/2026 A1 can't be known from these pictures.** For three comets we add a ratio.

The ratio counts carbon dioxide molecules for each water molecule. Distances are from the Sun (1 au: Earth's).

| Comet | Kind in the atlas | Distance, au | Ratio, atlas | Ratio, ours |
|---|---|--:|--:|--:|
| 220P | Jupiter family | 1.6 | below 0.0185 | **0.007 ± 0.001** |
| 499P | Jupiter family | 1.3 | below 0.039 | **0.032 ± 0.007** |
| P/2018 VN2 | Jupiter family | 2.1 | 0.031 | 0.042 ± 0.005 |
| 486P | Jupiter family | 2.4 | 0.22 | 0.24 ± 0.04 |
| C/2025 R1 | long period | 2.2 | 0.034 | 0.06 ± 0.015 |
| C/2026 A2 | long period | 2.0 | none | **0.062** (0.05 to 0.09) |
| C/2025 R2 | long period | 2.3 | 0.66 | 0.46 ± 0.06 |
| C/2024 J3 | new | 3.9 | 0.48 | 0.6 ± 0.2 |
| 3I/ATLAS | interstellar | 2.0 | 0.22 to 0.24 | 0.26 |
| 235P | Jupiter family | 2.0 | 0.007 | roughly 0.03 to 0.2 |
| C/2026 A1 | new | 1.6 | 0.0035 | can't tell |

**What holds.** SPHEREx takes each color at another time, so a star may lie under a comet in the water pictures alone. We took away the light of the same places on other days. Water stayed at all 12 comets: at ten it is 5 or more times its error, at 499P and C/2024 J3 3 to 5 times. Ten water amounts and five of six ratios are within a factor of 1.5 of the atlas. C/2026 A2 has half the atlas's water (stars lie under two of three pictures), C/2025 L1 three times as much (from one picture). Three more comets had too few clean pictures.

**The edge of the band.** Its middle lies at 4.26 micrometers, 235P's nearest picture at 4.301, C/2026 A1's at 4.321. At other comets, pictures near 4.30 caught 6 to 35 in 100 of the middle's light, near 4.32 4 and 23 (one poor value each left out). That gives the range for 235P. At C/2026 A1 the light is only 2.5 to 3 errors above the dust: 0.13 fits as well as none. Taken as if from the middle, the two would give 0.010 and 0.005, not far from the atlas. How the atlas treats such pictures we can't see. Our own rules had left both out; we looked afterwards.

**The two kinds of comets.** More carbon dioxide in long-period and new comets is possible, but not shown. Chance gives such a difference in 1 of 4 to 1 of 12 cases, depending on the count. The 1 in 12 leaves out the two edge cases, and we knew they were the lowest when we wrote that rule. Distance alone could do it, as water ice hardly evaporates far out: inside 2.4 au it is 1 in 5 at best. In the atlas 3I/ATLAS itself goes from 3 or more to 0.24 within four months.

**Tests.** 697 of 769 stars vanish this way (9 of 10 asked). 3I/ATLAS gives 0.26, the SPHEREx team has [0.23](https://arxiv.org/abs/2601.06759). At 91 empty places the program finds nothing beyond 4 errors and three cases beyond 3.

**Limits.** One circle of 12.3 arcseconds, gas at 100 kelvin. Water and carbon dioxide were photographed 1 to 15 days apart, and comets change. Any ratio may be off by a factor of 1.5.

**Earlier work.** [Varun Mathur's spectra](https://skydex.org/spherex-spectra-761-solar-system-bodies) have 220P as a candidate for carbon dioxide. [A record in the open archive ag8/sci-archive](https://github.com/ag8/sci-archive/tree/main/sci/publications/92/92c228e186bac92ac9f96a893b2d8627714a3a206da24a69c97d7646b871024e), which names no author, has C/2026 A2 farther out. C/2026 A1 is a [Kreutz sungrazer](https://arxiv.org/abs/2602.17626), a piece of an old comet, not a new one.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
