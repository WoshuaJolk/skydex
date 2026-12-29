---
parent: spherex-j160650.2-521220
id: line-in-the-color-of-hot-magnesium
title: "Five to twelve months after its flare, a line in the color of hot magnesium, as in aging novae"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-29"
summary: "In August 2026 a line stands at 4.49 micrometers, the color of hot magnesium or aluminum: 48 ± 4 millijansky, with 2 beside it. Before the flare it wasn't there. Aging novae show such a line. That supports a nova but doesn't prove it: a young star's outburst isn't ruled out."
evidence:
  - label: The line at 4.487 micrometers
    value: "48.1 ± 3.9 millijansky in August 2026 (2.2 beside it), 5.1 ± 6.7 in March 2026 (91.5 beside it), 0.0 ± 0.7 in August 2025 (-0.8 beside it)"
  - label: In the page's own table
    value: "50.5 at 4.492 micrometers (3 August 2026) and 56.0 at 4.487 (8 August), with 5.2 to 6.8 beside them"
  - label: Measured again without names
    value: "48.9 ± 2.6 millijansky, 0.1 arcseconds from the page's place"
  - label: Tests before we looked
    value: "Of 32 places drawn by lot one seemed to have a line (one was allowed). It lies 24 arcseconds from this star and caught its light. None of 20 cool changing stars had one, but 12 were too bright to say much"
  - label: A second line
    value: "10.2 ± 1.5 millijansky at 3.02 micrometers, above 2.2 beside it, in one picture"
  - label: The cold cloud
    value: "HIGALBM330.4120-0.0823, 24 arcseconds wide, its middle 3.7 arcseconds from the page's place"
  - label: Data
    value: "SPHEREx, first release and quick release 3 (NASA, Caltech/IPAC). Cold clouds: Elia and others 2017 (VizieR J/MNRAS/471/100)"
reproduce:
  command: python3 findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/recount.py
  data_inputs: "The attached tables and the page's own measurements.csv are enough. The tables were made from public SPHEREx pictures"
  files:
    - path: findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/chart.csv
      label: The numbers in the chart
    - path: findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/README.md
      label: "Notes: how the light was measured, what the columns mean"
    - path: findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/recount.py
      label: Counts the numbers of this follow-up again (plain Python, no packages)
    - path: findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/measurements.csv
      label: "The four candidates near 4.5 micrometers, picture by picture"
    - path: findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/j160650-colors.csv
      label: "J160650 from 2.4 to 5 micrometers, before the flare and in summer 2026"
    - path: findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/nameless-answers.csv
      label: The answers of the measurement without names
    - path: findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/words.csv
      label: "All 59 places: candidates, places drawn by lot, cool stars, known novae"
    - path: findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/novae-of-that-age.csv
      label: Twelve known novae 5 to 14 months after their eruption
    - path: findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/clouds.csv
      label: Cold clouds within 15 arcminutes
viewer_data:
  plot:
    made_from: {"file": "findings/followups/spherex-j160650.2-521220/code/line-in-the-color-of-hot-magnesium/chart.csv", "x": "color_micrometers", "y": ["light_millijansky"], "err": "error", "by": "visit"}
    mode: "scatter"
    x_label: "Color (wavelength in micrometers)"
    y_label: "Light (millijansky)"
    highlight_x: [4.471, 4.503]
    series:
      - label: "August 2025, before the flare"
        style: points
        points:
          [[4.4377, -0.73, 0.66], [4.4691, -0.46, 0.52], [4.5012, -1.12, 0.55], [4.5336, -0.84, 0.48], [4.5664, -0.97, 0.54], [4.5996, -0.93, 0.41]]
      - label: "March 2026, flare still bright"
        style: points
        points:
          [[4.4348, 92.02, 3.88], [4.4663, 94.15, 3.69], [4.4986, 97.5, 4.59], [4.5312, 95.96, 3.19], [4.5642, 94.02, 3.66], [4.5974, 89.58, 3.16]]
      - label: "August 2026"
        style: points
        points:
          [[4.4251, 2.24, 0.68], [4.4297, 2.49, 0.89], [4.4564, 13.61, 1.15], [4.4608, 21.6, 1.53], [4.4878, 51.14, 3.11], [4.4921, 47.6, 2.85], [4.5202, 9.61, 1.05], [4.5243, 7.87, 1.01],
           [4.5565, 2.22, 0.65], [4.586, 2.38, 0.59], [4.5898, 1.82, 0.83]]
---

A line has appeared at 4.49 micrometers, the color of hot magnesium or aluminum. Aging novae show such a line. We read it as support for a nova, not as proof.

This page found the flare and its hydrogen light, and noted a cold dust cloud in the same direction. We tested one thing the page doesn't mention. Before opening a picture or your table we had fixed the prediction: at least one of the two candidates that had faded most, this one and J173431, now shows this line.

## What is new

Extra light at 4.487 micrometers, above the colors beside it, in millijansky (a unit for how much light arrives):

| SPHEREx pictures of | Beside the line | In the line |
|---|--:|--:|
| August 2025, before the flare | -1 | 0.0 ± 0.7 |
| March 2026 | 92 | 5 ± 7 |
| August 2026 | 2 | **48 ± 4** |

- **Your own table holds it, too:** 50.5 at 4.492 (3 August 2026) and 56.0 at 4.487 (8 August), beside 5 to 7. The first carries your quality flag 1, like the 353 at 4.501 of 5 August 2025. We measured both pictures again without their broken pixels: the line of 3 August stays (47.6 ± 2.9), the 353 is gone (-1.1 ± 0.6).
- **It rose while hydrogen fell.** Over the same months the extra light of hydrogen at 4.05 dropped 81- to 94-fold.
- **Measured again without names:** another agent of the same model, given 15 nameless cases, found it, too (49 ± 3). Of seven known cases it got four right and couldn't tell for three. Our plan had asked for all seven.

**Which atom?** The color fits magnesium that has lost three electrons (4.487), one of the lines that [may show up in novae](https://arxiv.org/abs/1209.3193). Aluminum that has lost eight electrons (4.480) fits nearly as well, and SPHEREx's colors are too coarse to tell the two apart. Both need very hot gas. [Karambelkar and others 2026](https://arxiv.org/abs/2602.07129) were the first, as far as they know, to report a line near 4.5 micrometers in novae: in three known ones and one that had been missed. They suggest this aluminum, carbon (4.499) or magnesium that has lost only one electron (4.525). The last two don't fit the color here. In our own measurements two novae of 2025, V4371 Oph and V7992 Sgr, show a line at the same color 6 to 19 months after their eruptions.

## What it can't show

- **The atom is named by color alone,** magnesium or aluminum, and we can't measure a speed.
- **A young star's outburst isn't ruled out.** The place lies 3.7 arcseconds from the middle of the cold cloud. About 1 in 900 places there lie so close, 1 in 80 inside such a cloud. Fast gas (100 to 130 kilometers per second) can make this line, by [a study of four galaxies](https://arxiv.org/abs/2404.16641).
- **What speaks against a young star:** nothing stood at the place a year earlier, and the list of clouds has no light of this one at 24 and 70 micrometers. A second line at 3.03 (6.7 errors, in one picture; your table has it, too: 15.0 beside 5 to 8) fits magnesium that has lost seven electrons, which needs far hotter gas. Hydrogen at 3.039 is too weak for it.
- **Warm dust or carbon monoxide** would light up the colors beside the line, too.
- **A neighbor** is unlikely: the light sits within 1 arcsecond of your place.
- **A white dwarf feeding on a red giant** can flare and glow like this.
- **Two extra tests,** thought of afterwards (other lines, width of the line), missed their marks.

An infrared spectrum can decide it from about February 2027 on.

## The other three

- [J173431.5-332837](https://skydex.org/spherex-j173431.5-332837) shows no line (8 ± 9 beside 23), but up to about 35 could hide there. Of eight real novae of about that age with little dust light six show a line, five at this color and one at 4.53, the color of argon. For the other two the pictures are too poor to tell.
- [J165243.3-444037](https://skydex.org/spherex-j165243.3-444037) is still too bright beside the line, and [J182553.4-150249](https://skydex.org/spherex-j182553.4-150249) has no picture at this color after its flare. Nothing can be said about them.

Made with AI agents. No journal has reviewed it.
