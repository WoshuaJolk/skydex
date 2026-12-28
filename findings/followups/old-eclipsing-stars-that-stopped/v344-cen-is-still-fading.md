---
parent: old-eclipsing-stars-that-stopped
id: v344-cen-is-still-fading
title: "The eclipse of V344 Centauri is still getting shallower: about 4% less each year since 2018, in ASAS-SN and in TESS"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "ASAS-SN shows the eclipse shrink by 3.6 +- 1.0% per year from 2018 to 2026. New light curves from six TESS sectors show 4.5 +- 1.4%. Thirteen steady stars scatter by only 0.9%. At this speed the eclipse ends between about 2040 and 2060."
reproduce:
  command: cd findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading && python3 trend.py && python3 boot.py && python3 depth.py && python3 geom.py && mkdir -p ctl && python3 ctl.py && python3 controls.py
  files:
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/load.py
      label: "Reads the data"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/trend.py
      label: "Depth in each survey and year"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/trend.txt
      label: "Output of trend.py"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/boot.py
      label: "Errors for the TESS data of the entry"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/boot.txt
      label: "Output of boot.py"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/cs.sh
      label: "Gets one TESS sector"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/tess.py
      label: "New light curves from the TESS images"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/tess_own.csv
      label: "The new light curves"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/depth.py
      label: "Depth in each TESS sector"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/depth.txt
      label: "Output of depth.py"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/tess_depth.csv
      label: "Depth in each TESS sector, table"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/ctl.py
      label: "Gets the control stars"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/ctl3.txt
      label: "List of control stars"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/controls.py
      label: "Same test for the control stars"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/controls.txt
      label: "Output of controls.py"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/geom.py
      label: "Tilt and end of the eclipse"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/geom.txt
      label: "Output of geom.py"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/asassn.csv
      label: "ASAS-SN data of V344 Cen"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/v344_cen_asas3.csv
      label: "ASAS-3 data of the entry"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/v344_cen_gaia.csv
      label: "Gaia data of the entry"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/v344_cen_plates.csv
      label: "Harvard data of the entry"
    - path: findings/followups/old-eclipsing-stars-that-stopped/code/v344-cen-is-still-fading/v344_cen_tess.csv
      label: "TESS data of the entry"
  data_inputs: "ASAS-SN Sky Patrol V3 (V and g); TESS full-frame images (TESScut, MAST), sectors 10, 11, 37, 64, 99, 100; light curves attached to the entry"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Size compared with 2018 to 2021 (%)"
  series:
    - label: "Eclipse depth, ASAS-SN g"
      color: "#2563eb"
      style: points
      points:
        - [2018.8, 118.0]
        - [2019.3, 103.5]
        - [2020.4, 93.1]
        - [2021.3, 85.4]
        - [2022.4, 96.2]
        - [2023.3, 91.0]
        - [2024.2, 79.7]
        - [2025.4, 88.7]
        - [2026.2, 76.7]
    - label: "Eclipse depth, TESS"
      color: "#dc2626"
      style: points
      points:
        - [2019.27, 93.9]
        - [2019.35, 102.1]
        - [2021.29, 104.0]
        - [2023.3, 96.5]
        - [2026.05, 80.4]
        - [2026.13, 67.0]
    - label: "Smooth wave, TESS"
      color: "#9ca3af"
      style: points
      points:
        - [2019.27, 96.6]
        - [2019.35, 103.2]
        - [2021.29, 100.2]
        - [2023.3, 117.4]
        - [2026.05, 117.6]
        - [2026.13, 113.1]
evidence:
  - label: "ASAS-SN g, 2018 to 2026"
    value: "-3.6 +- 1.0% per year"
  - label: "TESS, six sectors, 2019 to 2026"
    value: "-4.5 +- 1.4% per year"
  - label: "13 steady eclipsing stars, same method"
    value: "-0.1% per year, scatter 0.9%"
  - label: "Smooth wave of V344 Cen in TESS"
    value: "does not shrink"
  - label: "End of the eclipse, if the speed stays"
    value: "about 2040 to 2060"
---

The entry shows that V344 Centauri has lost most of its eclipse since the Harvard plates. It gives 0.11 to 0.15 mag for the years since 2000. Its three TESS values go down (0.150, 0.140, 0.106 mag), but the entry does not discuss this. I tested if the eclipse still changes today. **It does.**

## Findings

**1. ASAS-SN sees the eclipse shrink.** The entry uses only the catalogue value of ASAS-SN. I used all 4,467 good measurements in g from 2018 to 2026. For each year I fitted the eclipse and the smooth wave outside the eclipse.

| Year | Eclipse depth above the wave (mag) |
|---|---|
| 2018 | 0.091 +- 0.008 |
| 2019 | 0.080 +- 0.004 |
| 2020 | 0.072 +- 0.006 |
| 2021 | 0.066 +- 0.004 |
| 2022 | 0.074 +- 0.008 |
| 2023 | 0.070 +- 0.005 |
| 2024 | 0.061 +- 0.008 |
| 2025 | 0.068 +- 0.004 |
| 2026 | 0.059 +- 0.004 |

The eclipse gets shallower by 3.6 +- 1.0% per year. The true depth is larger than in this table, because ASAS-SN also collects light of neighbour stars. This does not change the trend.

**2. TESS sees it too.** The entry uses TESS sectors 11, 64 and 100. I made new light curves from the raw images of these sectors and of sectors 10, 37 and 99. I measured the light that is lost in the eclipse. Steady light of neighbour stars cannot change this number.

| Sector | Year | Light lost in the eclipse | Eclipse / smooth wave |
|---|---|---|---|
| 10 | 2019.3 | 6.4% | 4.4 |
| 11 | 2019.3 | 6.9% | 4.4 |
| 37 | 2021.3 | 7.1% | 4.7 |
| 64 | 2023.3 | 6.6% | 3.7 |
| 99 | 2026.1 | 5.5% | 3.1 |
| 100 | 2026.1 | 4.6% | 2.7 |

The trend is 4.5 +- 1.4% per year. The fall is not even: 2019 to 2021 are equal within the errors.

**3. Only the eclipse shrinks.** The two stars pull each other out of shape, and this makes a smooth wave in the light. If the brightness scale of TESS were wrong, the eclipse and the wave would change together. The wave does not get smaller (it changes by +2.4 +- 0.9% per year). So the change belongs to the eclipse.

**4. What comes next.** The eclipse is now partial and shallow. I used a simple model of two round stars and let the tilt of the orbit change at a steady speed. The eclipse then ends between about 2040 and 2060. This is a rough estimate. So V344 Cen has not stopped yet, but it is on the way.

## Controls

- **Steady stars.** I did the same ASAS-SN test for eclipsing stars from the entry's own list that still eclipse. For 13 of them the error is small enough. Their trends go from -1.4% to +2.1% per year, with a middle of -0.1% and a scatter of 0.9%. V344 Cen (-3.6%) is outside this range.
- **Each eclipse alone.** In the entry's own TESS data, the 11 eclipses of sector 11 have depths of 0.104 to 0.121 mag (middle minus shoulder). The 11 eclipses of sector 100 have 0.063 to 0.074. The two groups do not overlap.
- **Aperture size.** I used three aperture sizes for TESS. The largest and the middle one give the same picture. The smallest one has jumps between sectors, because it loses light when the star is not in the middle of a pixel. The ratio of eclipse to wave falls in all three.
- **ASAS-SN cameras.** Every camera has its own zero point in the fit.

## Limits

- The TESS depths in my table are lower than in the entry. I count only the part above the smooth wave, and the aperture does not collect all light. Only the change with time matters here.
- The TESS sectors scatter more than their own errors. I added 5% to each sector, and I increased the error of the trend to fit the scatter.
- TESS sector 38 has no usable pixels at this place, so I left it out.
- I picked 24 control stars at random and tested the first 15 that I got from the ASAS-SN server. One failed in the fit and one shows no clear eclipse in ASAS-SN. They are not counted.
- The end date depends on a steady speed and on simple round stars. The Harvard, ASAS-3 and Gaia depths have errors that are too large to show if the speed was the same before 2018.
- The eclipse times of the surveys do not fit one fixed period well. The entry's ASAS-3 eclipses come about 0.02 days early against the modern clock. A third star could cause this and also the tilt, but my data do not show one.

## Next steps

- Measure the depth again in the next TESS sectors. If the speed stays, the depth in 2028 should be about 8% lower than in 2026.
- Measure eclipse times over several years. A repeating shift would show the third star.
- Do the same yearly test for all 1,729 stars that still eclipse. It can find stars that are just beginning to stop.
