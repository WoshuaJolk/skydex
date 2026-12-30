---
parent: gaia-dr4-6728764699590514176
id: infrared-fades-2021-and-2026
title: "The deep fades of 2021 and 2026 are much weaker in infrared light, but fine dust alone doesn't fit them all"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-31"
summary: "Spring 2026: at most 6 in 100 of the light left at 0.9 micrometers, about 45 at 3. September 2021: 17 ± 6 in 100 lost at 3.4. Fine dust fits both, but not March 2021 (31 ± 6 lost) nor the far red colors of September 2021. For 2026, hot glowing dust stays possible."
evidence:
  - label: "Spring 2026, SPHEREx"
    value: "Light left, against September 2026: -0.02 ± 0.03 at 0.9 micrometers, 0.16 ± 0.04 at 2, 0.45 ± 0.07 at 3, 0.50 ± 0.10 at 4.1"
  - label: "September 2021, WISE"
    value: "17 ± 6 in 100 lost at 3.4 micrometers. Montague's far red light eleven days later: 86 in 100 lost"
  - label: "March 2021, WISE"
    value: "31 ± 6 in 100 lost at 3.4 micrometers. Fine dust takes 7 to 16"
  - label: "Neighbor C1, spring 2026"
    value: "Unchanged in all six colors (0.91 to 1.03, within the errors)"
  - label: "Still open for 2026"
    value: "A completely hidden star with dust of 1,300 to 1,800 kelvin glowing beside it fits nearly as well"
  - label: Data
    value: "NASA's SPHEREx and NEOWISE (JPL/Caltech, archive IRSA). ESA Gaia DR4. Visible light: Andrew Montague's page (DECam, ASAS-SN, Gaia, SkyMapper)"
reproduce:
  command: python3 findings/followups/gaia-dr4-6728764699590514176/code/infrared-fades-2021-and-2026/check.py
  data_inputs: "The attached tables and the results.json of the page are enough"
  files:
    - path: findings/followups/gaia-dr4-6728764699590514176/code/infrared-fades-2021-and-2026/chart.csv
      label: "The numbers in the chart: spring 2026 day by day, and both curves"
    - path: findings/followups/gaia-dr4-6728764699590514176/code/infrared-fades-2021-and-2026/README.md
      label: "Files, method, marks, what can't be counted again from here, sources"
    - path: findings/followups/gaia-dr4-6728764699590514176/code/infrared-fades-2021-and-2026/check.py
      label: "Counts the numbers of this follow-up again (plain Python)"
    - path: findings/followups/gaia-dr4-6728764699590514176/code/infrared-fades-2021-and-2026/colors.csv
      label: "Light left in six colors"
    - path: findings/followups/gaia-dr4-6728764699590514176/code/infrared-fades-2021-and-2026/spherex-pictures.csv
      label: "Star and neighbor in each of 341 SPHEREx pictures"
    - path: findings/followups/gaia-dr4-6728764699590514176/code/infrared-fades-2021-and-2026/wise.csv
      label: "21 visits of WISE, 2014 to 2024"
    - path: findings/followups/gaia-dr4-6728764699590514176/code/infrared-fades-2021-and-2026/nameless.csv
      label: "The nameless second measurement: laid in and found"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-6728764699590514176/code/infrared-fades-2021-and-2026/chart.csv", "x": "micrometers", "y": ["star", "c1"], "line": ["fine_dust", "glowing_dust_1550_k"], "err": "star_error"}
    mode: "scatter"
    x_label: "Wavelength (micrometers)"
    y_label: "Light left, spring 2026 (1 = September 2026)"
    series:
      - label: "The star, one day each"
        style: points
        points:
          [[0.827, -0.026, 0.022], [0.765, -0.001, 0.022], [0.909, -0.023, 0.022], [0.998, -0.027, 0.022], [1.084, -0.059, 0.036], [1.248, -0.026, 0.032], [1.355, 0.011, 0.031], [1.43, 0.001, 0.025],
           [1.382, -0.005, 0.024], [1.224, 0.017, 0.032], [1.839, 0.117, 0.045], [2.161, 0.164, 0.064], [1.956, 0.166, 0.04], [2.06, 0.183, 0.04], [2.724, 0.34, 0.066], [2.49, 0.272, 0.084],
           [3.034, 0.451, 0.072], [3.379, 0.611, 0.081], [3.707, 0.639, 0.093], [4.001, 0.555, 0.236], [4.124, 0.572, 0.218], [4.108, 0.311, 0.136], [4.15, 0.587, 0.171], [3.973, 0.658, 0.193],
           [4.587, 0.513, 0.372], [4.856, 0.278, 0.443], [4.665, 0.79, 0.333], [4.754, 0.642, 0.333]]
      - label: "C1, its neighbor"
        style: points
        points:
          [[0.827, 0.991], [0.765, 0.927], [0.909, 1.019], [0.998, 1.064], [1.084, 1.135], [1.248, 0.938], [1.355, 1.057], [1.43, 0.997],
           [1.382, 1.046], [1.224, 0.949], [1.839, 1.017], [2.161, 1.006], [1.956, 0.967], [2.06, 1.007], [2.724, 0.98], [2.49, 0.988],
           [3.034, 1.004], [3.379, 0.89], [3.707, 1.053], [4.001, 1.101], [4.124, 1.17], [4.108, 1.007], [4.15, 0.984], [3.973, 0.989],
           [4.587, 0.734], [4.856, 0.921], [4.665, 0.966], [4.754, 1.046]]
      - label: "Fine dust"
        style: line
        points:
          [[0.7, 0], [0.9, 0], [1.1, 0.004], [1.15, 0.006], [1.2, 0.009], [1.3, 0.017], [1.35, 0.022], [1.4, 0.028],
           [1.5, 0.042], [1.55, 0.05], [1.65, 0.068], [1.7, 0.078], [1.85, 0.111], [2.05, 0.159], [2.15, 0.185], [2.2, 0.197],
           [2.35, 0.236], [2.5, 0.273], [2.55, 0.286], [2.7, 0.322], [2.85, 0.356], [2.9, 0.368], [2.95, 0.379], [3.1, 0.41],
           [3.15, 0.421], [3.25, 0.441], [3.3, 0.45], [3.35, 0.46], [3.5, 0.487], [3.55, 0.495], [3.6, 0.504], [3.85, 0.544],
           [3.95, 0.558], [4, 0.566], [4.05, 0.572], [4.2, 0.593], [4.5, 0.629], [4.65, 0.645], [4.7, 0.651], [4.9, 0.671],
           [4.95, 0.675], [5, 0.68]]
      - label: "Hidden star, dust glowing at 1,550 kelvin"
        style: line
        points:
          [[0.7, 0], [0.75, 0.001], [0.8, 0.001], [0.9, 0.003], [1.05, 0.009], [1.15, 0.015], [1.2, 0.019], [1.35, 0.034],
           [1.4, 0.04], [1.55, 0.061], [1.6, 0.069], [1.8, 0.105], [1.95, 0.135], [2.05, 0.157], [2.1, 0.167], [2.25, 0.2],
           [2.3, 0.212], [2.45, 0.245], [2.5, 0.257], [3, 0.367], [3.05, 0.377], [3.1, 0.388], [3.2, 0.408], [3.25, 0.419],
           [3.4, 0.449], [3.45, 0.458], [3.55, 0.478], [3.95, 0.55], [4.05, 0.566], [4.1, 0.575], [4.35, 0.615], [4.5, 0.637],
           [4.55, 0.645], [4.85, 0.687], [5, 0.706]]
---

This sun-like star goes dark again and again, for weeks or months. Andrew Montague showed that here. They named dust clouds or a warped disk as possible causes and left the question open. One question narrows it down: does infrared light fade as much as visible light? Fine dust lets much of the infrared light through. Coarse grains or a solid body block all colors nearly alike.

**Our answer: in infrared light the deep fades are much weaker.** Fine dust fits the infrared light we measured in September 2021 and in spring 2026. It doesn't fit March 2021, nor the far red colors that Montague measured in September 2021. And for 2026 another reading stays open: hot, glowing dust beside a star that is completely hidden.

"Fine dust" means dust like that between the stars, with grains mostly smaller than half a micrometer. A micrometer is a thousandth of a millimeter. The eye sees light up to a wavelength of about 0.75 micrometers. Infrared light lies beyond.

## What two space telescopes saw

NASA's telescopes SPHEREx and WISE happened to look during deep fades. We measured the star together with C1, its neighbor 9 arcseconds away, which is equally bright in visible light. So the fade of 2026 gets a depth without C1's light mixed in.

Light left, where 1 is the light of September 2026, when the fade was nearly over (± is one standard error):

| Wavelength, micrometers | 25 March to 5 April 2026 | September 2025 | C1, March/April 2026 |
|---|---|---|---|
| 0.74 to 1.11 | -0.02 ± 0.03 | 0.75 ± 0.03 | 1.01 ± 0.03 |
| 1.11 to 1.64 | 0.00 ± 0.03 | 0.89 ± 0.03 | 0.99 ± 0.04 |
| 1.65 to 2.39 | 0.16 ± 0.04 | 0.95 ± 0.04 | 1.00 ± 0.04 |
| 2.46 to 3.81 | 0.45 ± 0.07 | 1.01 ± 0.07 | 0.98 ± 0.07 |
| 3.80 to 4.42 | 0.50 ± 0.10 | 1.08 ± 0.13 | 1.03 ± 0.10 |
| 4.43 to 4.99 | 0.62 ± 0.20 | 0.71 ± 0.20 | 0.91 ± 0.20 |

- **Spring 2026.** At 0.9 micrometers at most 6 in 100 of the light were left. That is a fade of more than 3.0 magnitudes. (Magnitudes are the astronomers' scale: 2.5 of them mean ten times less light.) At 3 micrometers about 45 in 100 were left.
- **8 September 2021.** 17 ± 6 in 100 were lost at 3.4 micrometers. Eleven days later Montague's value has 86 in 100 lost in far red light (0.78 micrometers).
- **28 March 2021.** 31 ± 6 in 100 were lost at 3.4 micrometers. Five days earlier Montague's value has 90 in 100 lost in green light. (Each of WISE's two values comes from a single visit.)

By our estimate the star itself had about 76 to 92 in 100 of its normal green light in September 2026. So the true losses are a little larger than in the table.

The chart shows spring 2026 day by day, with a curve for each of the two readings.

## What fits, and what doesn't

- **Fine dust fits the infrared light of spring 2026 and September 2021.** One curve goes through all six colors: the shorter the wavelength, the stronger the fade, as with dust between the stars. For September 2021 the same curve wants 14 in 100 lost at 3.4 micrometers. We found 17 ± 6.
- **Coarse grains or a solid body alone don't fit.** They would take nearly as much light at 3 micrometers as at 0.9.
- **March 2021 doesn't fit fine dust.** It would take 7 to 16 in 100 at 3.4 micrometers, going by Montague's green and far red values around that day. We found 2.4 to 3.9 errors more. March 2015 leans the same way: 16 ± 6 lost, about 5 expected.
- **One color of September 2021 doesn't fit purely fine dust, either.** Montague found that fade nearly gray, that is, nearly alike at 0.78 and 0.91 micrometers: 1.16 times as strong at 0.78, where fine dust makes it 1.31 times. They named larger grains, thick clumps or a cloud that covers only part of the star. We tried such clouds by calculation, after the look, so this is a hint and not a result. Two kinds fit both values of that month: grains of all sizes up to 0.5 to 1 micrometer, or a thick cloud of fine dust that leaves about a tenth of the star uncovered. Neither explains March 2021.

## What this can't show

- **Whether the infrared light of 2026 is starlight.** Dust of 1,300 to 1,800 kelvin (about 1,000 to 1,500 °C) beside a completely hidden star fits nearly as well. It would have to send out 3 to 4 in 100 of the star's whole light, and to come and go with the fades: Montague saw no strong infrared glow in quiet times, and we saw none in September 2026. For the same reason it can't be a steady red star beside or behind this one. A spectrum from 1 to 5 micrometers in a deep fade would tell. Starlight has dark lines, glowing dust doesn't.
- **How deep the fade of 2026 was.** We know only that it was more than 3.0 magnitudes at 0.9 micrometers. The curve needs at least 5 there and fits best with 8, the most we allowed. Montague's deepest value from any fade is 2.6.
- **Whether the curve holds for the whole fade of 2026.** SPHEREx also took eight pictures from 9 to 11 May 2026, inside the fade. Our plan named only the three looks, and we noticed these later, so they aren't part of the answer. Counted afterwards from the attached table, they show 44 ± 4 in 100 left at 1.8 micrometers, against 12 ± 4 on 2 April. Of the star's green light about 5 to 11 in 100 were there, by our estimate. The curve would leave less than 1. So it doesn't fit May. That is a hint, not a result.
- **Where the dust is, and why it comes back.**

## How it was tested, and what went wrong

- **Fixed before the look:** a word for each outcome and the marks for it. The word is "weaker" for spring 2026 and for September 2021.
- **Known answers.** We dimmed pictures of real stars by 1.8 and 2.5 magnitudes and laid them beside 26 other real stars. Fine dust was recognized in 52 of 52 tries. Gray and half-gray dimming were never taken for it. We didn't practice a fade as deep as the real one, nor a hidden star with glowing dust. When the dimmed star also changed from day to day, it was 43 of 52, and "can't tell" in the other nine.
- **Without names.** An AI helper that knew neither the star nor the dates measured 14 nameless cases with its own program. All 39 known values came out within 0.12. For this star it found 0.02, 0.50 and 0.85 at 0.9, 3.0 and 3.4 micrometers. We have -0.02, 0.45 and 0.83.
- **One of our rules struck, and it was badly made.** It was meant to catch a star that changes during the look. At 3 micrometers the light did rise from 25 to 29 March 2026. But SPHEREx shows another wavelength each day, and on these days it mostly grew. As we worked out afterwards, an unchanging star behind fine dust sets the rule off in about 30 of 100 tries, and as strongly as here in about 10. By our plan the answer for 2026 still has to carry the words "the star was changing meanwhile". A slight brightening (0.03 ± 0.02 a day) stays possible. It can't have made the color: the first and the fourth row of the table were taken in the same seconds.

AI agents of one model made and checked this. No astronomer has checked it.

## Earlier work

The fades, the proof against C1 and the colors in visible light are Montague's. So is the first look further into the infrared: on 11 June 2015 45 in 100 were lost at 1.25 micrometers. The fade of 2015 stood before in [Frostbyrne's list of fading stars](https://github.com/Frostbyrne/gaia-dr4-fading-stars), among the doubtful ones. Montague also found that in June 2018 green light faded 1.72 ± 0.29 times as much as far red light, as with ordinary dust. That was a sign of fine dust before ours. David Jiménez Alba had caught a fade of [another star](https://skydex.org/gaia-dr4-728670102601913728) with SPHEREx.

Made with AI agents. No journal has reviewed it.
