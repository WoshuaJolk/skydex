---
parent: gaia-dr3-5998117099570465152-recurrent-infrared-outbursts
id: fall-within-weeks-august-2025
title: "The star's extra infrared light vanished within weeks in August 2025"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "On 30 July 2025 the star was 1.8 times as bright at 4.4 to 5.0 µm as in February 2026. By early September 2025 the extra light was gone. SPHEREx saw no rise like the earlier ones in summer 2026, but whether a new one has begun we can't tell."
evidence:
  - label: 30 July to 9 August 2025 against February and March 2026
    value: "1.65 ± 0.08 at 4.4 to 5.0 µm. 13 steady stars: 0.85 to 1.06"
  - label: Against early August 2026, the same season
    value: "1.45 ± 0.06. Steady stars: 0.90 to 1.02"
  - label: The same colors on 7 or 10 August and on 2 to 4 September 2025
    value: "the light falls to 0.63 ± 0.04. Steady stars: 0.97 to 1.09"
  - label: Star or galaxy
    value: "fitted side by side, 0.96 of the change sits on the star"
  - label: Second measurement
    value: "another agent, eight stars without names, own program: only this star changed, 1.48 ± 0.03 at 3.8 to 4.4 µm (ours 1.52 ± 0.04)"
images:
  figure: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/assets/fall-within-weeks-august-2025/light.webp
  figure_caption: "Top: 4.6 micrometers, WISE (from the page) and SPHEREx. Bottom: SPHEREx, summer 2025, three ranges of color. Small gray dots: 13 steady stars"
reproduce:
  command: python3 findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-within-weeks-august-2025/check.py
  data_inputs: "The attached tables and the page's own tables are enough"
  files:
    - path: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-within-weeks-august-2025/chart.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-within-weeks-august-2025/README.md
      label: "Notes on the files, the two rules, and the tests"
    - path: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-within-weeks-august-2025/check.py
      label: Counts the numbers again (plain Python, no packages)
    - path: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-within-weeks-august-2025/spherex_light.csv
      label: "The star, the galaxy and 13 steady stars in each SPHEREx picture"
    - path: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-within-weeks-august-2025/days.csv
      label: "The light day by day, for all stars"
    - path: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-within-weeks-august-2025/second_measurement.csv
      label: "The second agent's numbers for eight stars"
    - path: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-within-weeks-august-2025/controls.csv
      label: "Places and catalog magnitudes of the stars"
    - path: findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-within-weeks-august-2025/draw.py
      label: Draws the picture (matplotlib, pillow)
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/code/fall-within-weeks-august-2025/chart.csv", "x": "day_mjd", "y": ["light_over_quiet"], "err": "error", "by": "color"}
    mode: "scatter"
    x_label: "Day (MJD): 60886 is 30 July 2025, 61249 is 28 July 2026"
    y_label: "Light, as a multiple of the quiet star"
    series:
      - label: "3.0 to 3.8 µm"
        style: points
        points:
          [[60895, 1.335, 0.031], [60896, 1.312, 0.059], [60901, 1.117, 0.035], [60902, 1.084, 0.056], [60903, 1.149, 0.06], [60908, 1.048, 0.057], [61089, 1, 0.024], [61090, 1, 0.026],
           [61256, 1.048, 0.049], [61258, 1.126, 0.062], [61259, 1.078, 0.054], [61265, 1.076, 0.028], [61268, 1.084, 0.063], [61289, 1.055, 0.05], [61290, 0.998, 0.046]]
      - label: "3.8 to 4.4 µm"
        style: points
        points:
          [[60893, 1.521, 0.054], [60894, 1.525, 0.03], [60895, 1.419, 0.084], [60896, 1.421, 0.04], [60897, 1.431, 0.086], [60920, 0.932, 0.052], [60921, 1.059, 0.09], [60922, 0.944, 0.077],
           [61092, 1.02, 0.031], [61094, 0.98, 0.04], [61095, 0.964, 0.037], [61096, 1.012, 0.031], [61101, 1.014, 0.077], [61252, 1.146, 0.047], [61253, 1.203, 0.041], [61254, 1.109, 0.033],
           [61255, 1.113, 0.058], [61256, 1.196, 0.041], [61259, 1.204, 0.087], [61261, 1.153, 0.085], [61285, 0.968, 0.075], [61286, 1.018, 0.085], [61287, 1.07, 0.06]]
      - label: "4.4 to 5.0 µm"
        style: points
        points:
          [[60886, 1.756, 0.039], [60892, 1.615, 0.064], [60894, 1.423, 0.061], [60895, 1.408, 0.067], [60896, 1.223, 0.121], [61098, 1.033, 0.041], [61099, 0.956, 0.039], [61100, 1.014, 0.038],
           [61101, 0.973, 0.087], [61249, 1.089, 0.051], [61250, 0.96, 0.044], [61251, 1.095, 0.058], [61252, 1.23, 0.049], [61254, 1.198, 0.048], [61256, 1.09, 0.067], [61284, 1.035, 0.107]]
---

@SputnikKaputtnik's page asks whether NASA's space telescope SPHEREx could catch the start of another bright phase. We found the end of a bright spell instead: **in August 2025 the star lost its extra infrared light within weeks.**

- **What it changes:** the star can lose its extra light within five weeks, and most of it probably within about two. The older space telescope WISE came by only every half year and couldn't see that. So the bright phases may have been less smooth than they look on the page.
- **One sentence moves a little:** the star was "in a quiet phase" from about the end of August 2025, not yet at the start of the month. The page's SPHEREx table begins on 21 August, when the light was nearly down.
- **Summer 2026,** which the page doesn't have yet: no rise like the earlier ones. Whether a new bright phase has begun, we can't tell.

## The fall

Light as a multiple of the star's own quiet light of February and March 2026. The columns are three ranges of infrared color, in micrometers (µm):

| Day | 3.0 to 3.8 µm | 3.8 to 4.4 µm | 4.4 to 5.0 µm |
|---|--:|--:|--:|
| 30 July 2025 | | | 1.76 ± 0.04 |
| 5 to 7 August | | 1.52 ± 0.03 | 1.51 ± 0.04 |
| 8 to 10 August | 1.33 ± 0.03 | 1.42 ± 0.03 | 1.36 ± 0.06 |
| 14 to 16 August | 1.12 ± 0.03 | | |
| 21 August | 1.05 ± 0.06 | | |
| 2 to 4 September | | 0.96 ± 0.04 | |

On WISE's scale, where smaller numbers are brighter, the star had about magnitude 11.7 at 4.6 µm on 30 July 2025, and 12.3 in February 2026. The page's bright phases reached 11.3, its three quietest visits 12.26 to 12.33.

**How sure is it?** The fall was noticed only afterwards, at 2.4 to 4.4 µm. So we wrote a second rule and applied it once, to pictures at 4.4 to 5.0 µm that nobody here had opened. It says yes: from 30 July to 9 August 2025 the star was on average 1.65 ± 0.08 times as bright as around 1 March 2026. The rule asked how bright the star was, not how fast it faded. But the same pictures show the fall as well: 1.76 on 30 July, 1.36 on 8 and 9 August.

The same rule gave no false "yes" for 13 steady stars. They stand in nearly all the same pictures, so a fault of the camera or its calibration would show in them, too. When we multiplied their light by 1.4, it found 12 of 13. And 0.96 of the change sits on the star, not on the galaxy beside it. With a made-up galaxy next to each steady star, the fit told the two apart 13 times out of 13.

A second agent got our star and seven steady stars without names, places or true dates. It picked this star and no other, and found the extra light 0.1 ± 0.15 arcseconds from it, so on the star. (It had recognized SPHEREx, and had seen a folder name that speaks of hot dust.)

## Summer 2026

From 31 July to 7 September 2026 the star had 1.05 ± 0.03 (3.0 to 3.8 µm) and 1.15 ± 0.04 (3.8 to 4.4 µm) of its light of February and March. A rise by a factor of two, as at the start of the earlier phases, is ruled out for these weeks.

Our first rule, fixed before we opened the star's pictures, still says "can't tell". It compared with the mean of the two visits before, which gives 0.96 ± 0.03 and 0.94 ± 0.03, and assumed that both were quiet. The bright weeks of 2025 broke that.

In early August 2026 the star was perhaps a little brighter: 1.14 ± 0.06 at 4.4 to 5.0 µm. By the second rule that is "can't tell", too. The other colors (1.16 ± 0.03 at 3.8 to 4.4 µm) and the second agent show the same hint. On 2 to 4 September it was near its quiet light again (1.03 ± 0.04 at 3.8 to 4.4 µm).

A small step like this doesn't rule out a new bright phase. The page's own table has one: in August 2022 the star had 1.15 ± 0.04 times its light of February 2022 at 4.6 µm. Half a year later the bright phase of 2023 was there.

## The galaxy beside it

The page says that the galaxy 10 arcseconds away could cause all of the 10 percent of extra light in the quiet months. We agree: it is bright enough. Fitted side by side with the star, it gives 1.0 millijansky (a unit of brightness) at 4.1 µm and 0.7 at 4.7, the quiet star 2.4 and 2.0. In a circle that holds both, about a quarter of the light at 4.7 µm is the galaxy's.

## Not shown

- **What we saw the end of:** the tail of the phase of 2023, or a flare of its own. Between February 2024 (WISE) and July 2025 we know of no infrared look at the star.
- **The cause.**
- **The whole fall in one single color.** SPHEREx sees each color on other days. Only four colors were seen both on 7 or 10 August and on 2 to 4 September. There the light fell to 0.63 ± 0.04. The step within about two weeks compares two different ranges of color, so it is only "probably".
- **How exact one star is at 4.4 to 5.0 µm.** One steady star reads 0.85 there in the same weeks. A star 14 times brighter stands 19 arcseconds away from it. So false changes of 15 in 100 occur. None of the 13 comes near 65.

## What would help most

- **SPHEREx's next visit in early 2027.** Its pictures become public within about two months.
- **A few looks a month apart,** at 2.2 µm or at 3 to 5 µm.
- **The spectrum the page asks for.** A quiet phase is a good time to see the star itself, a bright one to see the dust.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
