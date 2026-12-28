---
parent: gaia-dr4-4310876271511486208-eclipsing-1291d
id: wise-confirms-the-second-eclipse
title: "Gaia DR4 4310876271511486208: WISE saw the weak second eclipse in 2019 and in 2023"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The second eclipse of this 1,291-day pair rested on four faint ZTF nights and one Gaia visit. WISE looked twice at the right time, and the star was 0.13 and 0.14 mag too faint. In 19 other visits it was never fainter than 0.03. The light also moved away from it, as it should."
reproduce:
  command: cd findings/followups/gaia-dr4-4310876271511486208-eclipsing-1291d/code/wise-confirms-the-second-eclipse && python3 w1291.py
  files:
    - path: findings/followups/gaia-dr4-4310876271511486208-eclipsing-1291d/code/wise-confirms-the-second-eclipse/w1291.py
      label: "WISE brightness and place of the light, visit by visit"
    - path: findings/followups/gaia-dr4-4310876271511486208-eclipsing-1291d/code/wise-confirms-the-second-eclipse/w1291.txt
      label: "Output"
    - path: findings/followups/gaia-dr4-4310876271511486208-eclipsing-1291d/code/wise-confirms-the-second-eclipse/wise.tbl
      label: "WISE measurements"
    - path: findings/followups/gaia-dr4-4310876271511486208-eclipsing-1291d/code/wise-confirms-the-second-eclipse/plot.json
      label: "Plot data"
  data_inputs: "NEOWISE single exposures and 2MASS (IRSA); times of the eclipses from the entry (ZTF, Gaia)"
plot:
  mode: scatter
  x_label: "MJD"
  y_label: "Fading in WISE, mean of 3.4 and 4.6 microns (mag)"
  series:
    - label: "WISE visits, normal"
      color: "#9ca3af"
      style: points
      points:
        - [56938.8, -0.033]
        - [57118.4, -0.003]
        - [57297.8, -0.017]
        - [57485.4, -0.045]
        - [57656.8, -0.003]
        - [57849.6, -0.001]
        - [58017.4, 0.014]
        - [58214.9, 0.029]
        - [58377.9, 0.001]
        - [58380.9, 0.009]
        - [58580.9, -0.0]
        - [58945.1, 0.026]
        - [59109.2, 0.009]
        - [59312.1, 0.002]
        - [59476.4, 0.005]
        - [59676.4, -0.006]
        - [59840.5, 0.002]
        - [60205.1, -0.019]
        - [60407.7, 0.012]
    - label: "WISE visits in the second eclipse"
      color: "#dc2626"
      style: points
      points:
        - [58745.0, 0.128]
        - [60040.7, 0.142]
evidence:
  - label: "WISE fade, September 2019"
    value: "0.123 +- 0.025 (3.4 microns), 0.133 +- 0.017 mag (4.6 microns)"
  - label: "WISE fade, April 2023"
    value: "0.124 +- 0.025 (3.4 microns), 0.159 +- 0.026 mag (4.6 microns)"
  - label: "19 other WISE visits"
    value: "Scatter 0.018 mag, largest fade 0.029"
  - label: "Fade of the star alone, without its neighbour"
    value: "0.23 to 0.31 mag (about 0.2 in r)"
---

The entry finds two main eclipses 1,291 days apart, and a weaker second eclipse at phase 0.73. It says itself that the second one is the weak point: it has only a few faint points, and a brighter star is 4.6 arcsec away. I tested it with the space telescope WISE, which the entry does not use.

## Findings

**WISE saw the second eclipse twice.** WISE visits this field about every six months. Two of the 21 visits fall into a second eclipse. Both are faint, and no other visit is:

| WISE visit | 3.4 microns | 4.6 microns |
|---|---|---|
| **19 September 2019** | **0.123 +- 0.025 mag** | **0.133 +- 0.017 mag** |
| **6 April 2023** | **0.124 +- 0.025 mag** | **0.159 +- 0.026 mag** |
| 19 other visits, mean of both bands | scatter 0.018 | largest fade 0.029 |

So the second eclipse is real, and it repeats. The two visits are 1,295.6 days apart.

**The right star fades.** WISE cannot separate the star from its neighbour 4.6 arcsec to the south. It sees one spot of light between them. If the target fades, this spot must move to the south:

| Visit | Place of the spot, north of the target | Move seen | Move expected |
|---|---|---|---|
| 19 normal visits | -1.85 arcsec (scatter 0.06) | | |
| September 2019 | -2.00 +- 0.11 | -0.15 | -0.26 |
| April 2023 | -2.09 +- 0.07 | -0.25 | -0.29 |

Both visits move to the south, and they are the two most southern of all 21. Gaia, which separates the two stars, also saw the target itself faint in March 2016, by 0.119 mag in G and 0.103 in RP.

**The second eclipse is about as deep in the infrared as in red light.** The target gives about 55% of the light in the WISE spot (from the 2MASS brightness of both stars). Without the neighbour, the star itself fades by 0.23 to 0.31 mag. In r it is about 0.2. So the two stars do not differ much in temperature, as far as these rough numbers can tell.

## Controls

- The 19 normal visits show how much WISE scatters for this star: 0.018 mag. The two eclipse visits are 7 times further out.
- One normal visit came 13 days after a main eclipse (September 2020). It is not faint, as expected: in r the star was then almost back to normal.

## Limits

- WISE did not look during the deep part of a main eclipse. So I cannot compare the two eclipses in the infrared.
- The share of 55% comes from one 2MASS date in 1999, at 2.2 microns. An error of 5% changes the fade of the star by about 0.03 mag.
- The place test alone is weak in 2019 (about 2 times the scatter). It is better in 2023 (4 times).
- The shape of the second eclipse is still poorly known.

## Next steps

- The entry expects the next main eclipse near MJD 61680, in October 2027. Images in several colours with good sharpness would show the shape of the eclipse and the temperatures.
- A second eclipse passed around the middle of October 2026. New ZTF data may show it. The next one comes around the end of April 2030.
