---
parent: galactic-plane-obscured-clbv-episodic-outbursts
id: spectra-of-2010-and-mn39-again
title: "MN90, MN39 and MN47 have near-infrared spectra from 2010, and MN39 has brightened again"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "MN90, MN39 and MN47 have near-infrared spectra from 2010 that show hot gas. SPHEREx sees hot hydrogen in MN90, MN47 and MN81 in 2025 and 2026. In August 2025 MN39 was about three times as bright as in the page's last data."
evidence:
  - label: Spectra of 2010
    value: "MN90 (as WMD 51), MN47 (as WMD 19) and MN39 have the preliminary class B[e]/LBV in Wachter et al. 2011. MN90's spectrum is drawn there, the other two in Gvaramadze & Kniazev 2016"
  - label: Hydrogen at 4.052 µm, 2025 and 2026
    value: "height over the light beside it: MN47 1.72 ± 0.14, MN90 1.24 ± 0.17, MN81 0.39 ± 0.05. MN39 0.31 ± 0.07: can't tell"
  - label: MN39 at 4.6 µm
    value: "magnitude 7.36 in February 2024, 5.93 in August 2025, 6.33 in August 2026. A second measurement gives 6.1 and 6.4 to 6.5"
  - label: Stars with a known answer
    value: "the line shows in all 8 hot stars that could be judged and in none of 9 cool ones. For 6 of the 9 a weak line can't be ruled out"
  - label: Data
    value: "NASA SPHEREx, the page's own table of WISE and NEOWISE, ESO archive, published papers"
images:
  figure: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/assets/spectra-of-2010-and-mn39-again/mn39-brightness.webp
  figure_caption: "MN39 at 4.6 micrometers, as a multiple of its light in February 2024. Gray: WISE and NEOWISE, from the page. Orange: SPHEREx, measured for this follow-up and read at one color. Averaged over WISE's band the first orange point is 3.0 to 3.3"
reproduce:
  command: python3 findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/check.py
  data_inputs: "The attached tables are enough"
  files:
    - path: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/chart.csv
      label: The numbers in the chart
    - path: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/README.md
      label: "Notes on the files, the rules, the tests, and MN39's ice"
    - path: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/check.py
      label: Judges the hydrogen line and counts the numbers again (plain Python, no packages)
    - path: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/spectra.csv
      label: "The spectra of 2010: names, classes, papers"
    - path: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/light.csv
      label: "The four stars and 19 comparison stars in each SPHEREx picture"
    - path: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/brightness.csv
      label: "Magnitudes at 3.4 and 4.6 µm, 2010 to 2026"
    - path: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/comparison_stars.csv
      label: "Seven hot stars: SPHEREx against WISE"
    - path: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/mn39_second_measurement.csv
      label: "MN39 measured again by another agent, picture by picture"
    - path: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/ice.csv
      label: "MN39 and two red neighbors near the ice bands"
    - path: findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/draw.py
      label: Draws the picture (matplotlib, pillow)
viewer_data:
  plot:
    made_from: {"file": "findings/followups/galactic-plane-obscured-clbv-episodic-outbursts/code/spectra-of-2010-and-mn39-again/chart.csv", "x": "micrometers", "y": ["light_over_level"], "by": "star"}
    mode: "scatter"
    x_label: "Color of the light (micrometers)"
    y_label: "Light against the level beside the line"
    highlight_x: [4.03, 4.075]
    series:
      - label: "MN47"
        style: points
        points:
          [[3.9076, 1.007], [3.9222, 0.962], [3.9416, 0.97], [3.9563, 0.922], [3.9756, 0.993], [4.0256, 1.343], [4.045, 2.625], [4.0607, 2.638],
           [4.1314, 1.038], [4.1514, 1.024], [4.1671, 1.101]]
      - label: "MN90"
        style: points
        points:
          [[3.9013, 0.998], [3.9079, 1.021], [3.9194, 0.953], [3.9226, 0.97], [3.9352, 1.027], [3.9395, 0.998], [3.9536, 0.975], [3.9695, 1.002],
           [3.9738, 1.002], [4.0228, 1.103], [4.039, 2.141], [4.0434, 2.992], [4.0578, 1.739], [4.0742, 1.246], [4.0784, 1.201], [4.1285, 1],
           [4.1452, 0.998], [4.1495, 1.026], [4.1642, 1.044]]
      - label: "MN81"
        style: points
        points:
          [[3.9235, 1.042], [3.9306, 0.99], [3.9399, 1], [3.9577, 1], [3.9648, 1], [3.9742, 0.993], [4.027, 1.028], [4.0343, 1.204],
           [4.0417, 1.385], [4.0441, 1.314], [4.0622, 1.342], [4.077, 1.045], [4.0793, 1.021], [4.1332, 0.987], [4.1483, 1.004], [4.1506, 1],
           [4.1648, 1.028], [4.169, 1]]
      - label: "MN39"
        style: points
        points:
          [[3.904, 0.902], [3.9121, 0.964], [3.9293, 0.936], [3.938, 0.929], [3.9462, 0.98], [3.9465, 1], [3.9634, 0.924], [4.033, 1.224],
           [4.0504, 1.188], [4.0507, 1.525], [4.0683, 1.35], [4.1213, 1.108], [4.1216, 1.092], [4.1393, 1.064], [4.157, 1.02], [4.1573, 1.099],
           [4.1751, 1.139]]
---

The page calls near-infrared spectra of MN90, MN39 and MN47 "the decisive test". All three stars were observed in 2010, and their spectra show hot gas. That strengthens what the page takes MN90 and MN47 for. MN39 stays more open, and it has brightened again since the page's last data.

## The spectra of 2010

Table 1 of [Gvaramadze & Kniazev 2016](https://arxiv.org/abs/1611.01155) lists all three as candidate luminous blue variables and points to [Wachter et al. 2011](https://popups.uliege.be/0037-9565/index.php?id=2760). They are easy to miss: the 2011 paper calls two of them by other names, and the 2018 paper on MN90's shell didn't know of one either.

| Star | In the 2011 paper | Drawn in | Lines, read off the figure by us |
|---|---|---|---|
| MN90 | WMD 51 | 2011, figure 2 | H I, He I, Fe II (1.688 µm, too), Mg II |
| MN47 | WMD 19 | 2016, figure 1 | H I, strong He I, Mg II |
| MN39 | MN 039 | 2016, figure 1 | H I, Fe II, Mg II, weak He I |

The 2016 paper calls the spectra of MN39 and MN47 "very similar" to those of known luminous blue variables. ESO's archive holds their raw files (ISAAC, program 086.D-0563).

- **Such lines rule out** a single cool giant and a single star wrapped in soot. They don't settle the kind: B[e] supergiants, young stars and some dying stars of lower mass can look alike.
- **Still open** are the exact line shapes, Fe II at 1.688 µm in MN39 and MN47, and a spectrum taken during or after a brightening. By the page's table MN39 and MN47 were brighter in 2010 than in 2024, so these spectra don't show them at rest.

## Hot hydrogen in 2025 and 2026

We measured hydrogen at 4.052 µm (Brackett alpha) in SPHEREx's pictures, by rules fixed before we looked at these four.

| Star | Height over the light beside it | Word |
|---|--:|---|
| MN47 | 1.72 ± 0.14 (two pictures) | line |
| MN90 | 1.24 ± 0.17 (three pictures: 2.1, 1.5, 0.8) | line |
| MN81 | 0.39 ± 0.05 | line |
| MN39 | 0.31 ± 0.07 | can't tell (4.7 errors, we had asked for 5) |

**The overflow mark.** All pictures of MN90 and MN47 on this line are marked OVERFLOW: the pixel got too full before the end. SPHEREx's handbook uses the readings before that and doesn't ask to drop such pictures. Our plan did. We changed that after one comparison star, before any other was measured. By the old rule both stars would be "can't tell".

But pictures without the mark show hot gas in both, too: hydrogen at 4.654 µm (0.60 ± 0.11 and 0.58 ± 0.11, a side look without a vote) and a hump at 4.30 µm, where helium has a line (1.5 and 2.1 times the light beside it, noticed afterwards).

MN90's three pictures, half a year apart, differ by more than their errors. Either the line changes, or the errors are too small. We claim no change.

## MN39 has brightened again

| Magnitudes at 3.4 / 4.6 µm | Early 2024, the page | August, September 2025 | Late February to April 2026 | August, September 2026 |
|---|---|---|---|---|
| **MN39** | 9.17 / 7.36 | 8.05 / 5.93 | 8.02 / 5.98 | 8.42 / 6.33 |
| MN90 | 7.47 / 6.71 | 7.82 / 6.90 | 7.90 / 6.97 | – / 6.71 |

- **MN39** had been quiet from 2019 to early 2024. By August 2025 it gave about three times as much light, and it is fading again. In 2010 it was nearly as bright (8.2 and 6.3). So 2014 wasn't a single event.
- **The change of cameras** (NEOWISE until 2024, then SPHEREx, set to WISE's scale with hot stars that scatter by up to 0.13) doesn't explain that. Read at one color each, the light grew to 2.8 and 3.7 times. Averaged over WISE's wider bands, ice included, both come to 3.0 to 3.5. A second agent, with another method and other stars, got 2.7 and 3.1.
- **Thick ice dims and reddens MN39** (noticed afterwards), most likely in a cold cloud in front: a red star 94 arcseconds away shows it, too. But heavy young stars can have such ice of their own, and they brighten again and again. So a young star isn't ruled out here.
- **MN90** was fainter in 2025 and early 2026 than at any NEOWISE visit, in part perhaps because of the cameras. It has risen by a quarter of a magnitude since, in the same camera. **MN81 and MN47** are about as bright as in 2024.

## Two smaller points

- **"Unreported":** [VarWISE](https://arxiv.org/abs/2605.19059) (May 2026) already lists MN81 and MN39 as variable, in its class "cv" (novae, outbursts of young stars and the like). It doesn't mention the shells.
- **MN90's power** is an assumption in [Arneson et al. 2018](https://arxiv.org/abs/1807.08845), and the 4.8 kpc follow from it. The paper calls the distance "unknown", but an evolved, massive star "highly likely".

**Not shown:** the kind of the stars, their distances, and what made them brighten. AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
