---
parent: kondojiro-carbon-dioxide-june-2025
id: all-colors-and-forecast-2027
title: "Kondojiro in every color: no carbon monoxide or water gas in sight, and a forecast for June 2027"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "SPHEREx's other colors show neither carbon monoxide (below about 2.6 molecules for each of carbon dioxide) nor water gas (below about 4). The limits are loose. SPHEREx should pass the body again from 22 May to 1 July 2027. What each brightness would mean is written down here."
evidence:
  - label: "Carbon monoxide, 4.63 to 4.715 µm"
    value: "0.05 ± 0.68 mJy in June 2025, 0.06 ± 0.18 in April 2026. Together 0.2 ± 0.8 molecules for each of carbon dioxide, below 2.6 (value plus 3 errors)"
  - label: "Water gas, 2.60 to 2.74 µm"
    value: "0.09 ± 0.12 mJy in April 2026, below about 4 molecules for each of carbon dioxide (gas of 100 kelvin; 3.5 at 60, 3.1 at 30), from one picture. June 2025: can't tell"
  - label: "Ice at 3 µm"
    value: "can't tell. The test on asteroid Themis, known for ice, failed twice"
  - label: "Known answer"
    value: "comet 3I/ATLAS: 0.56 carbon monoxide and 0.22 carbon dioxide for each molecule of water (water of 60 kelvin). Lisse and others 2026: 0.55 and 0.23"
  - label: "Forecast, 22 May to 1 July 2027, about 4.78 au from the Sun"
    value: "at 4.275 µm: 1.77 mJy if the leak stays as in April 2026, 0.97 if it falls with the square of the distance from then on, 0.78 if it is as in June 2025"
  - label: "Data"
    value: "NASA SPHEREx, 407 public pictures of the body, 401 measured, 252 clean enough"
images:
  figure: findings/followups/kondojiro-carbon-dioxide-june-2025/assets/all-colors-and-forecast-2027/spectrum.webp
  figure_caption: "Light of Kondojiro in every color, June 2025 and April 2026. Each point is one picture. Dashed: sunlight and warm rock, a guide for the eye. Gray: where the three gases glow"
reproduce:
  command: python3 findings/followups/kondojiro-carbon-dioxide-june-2025/code/all-colors-and-forecast-2027/check.py
  data_inputs: "The attached tables are enough (plain Python 3, no packages). The tables: SPHEREx level 2 images, public at Amazon (nasa-irsa-spherex)"
  files:
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/all-colors-and-forecast-2027/check.py
      label: "Counts the limits and the forecast again, with an own model of rock and gas"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/all-colors-and-forecast-2027/kondojiro-light.csv
      label: "Light of Kondojiro in 401 pictures, 0.75 to 5 µm"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/all-colors-and-forecast-2027/quiet-asteroids-light.csv
      label: "Light of 20 quiet asteroids around both bands"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/all-colors-and-forecast-2027/atlas3i-light.csv
      label: "Light of comet 3I/ATLAS, December 2025"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/all-colors-and-forecast-2027/water-band.csv
      label: "Where water gas glows around 2.68 µm, calculated from its energy levels"
    - path: findings/followups/kondojiro-carbon-dioxide-june-2025/code/all-colors-and-forecast-2027/README.md
      label: "Columns, method, and what the program doesn't count again"
---

**The leaking asteroid shows carbon dioxide, but neither carbon monoxide nor water gas. The limits are loose: there could still be twice as much monoxide or three times as much water, so which gas leads stays open.**

This time we measured all of SPHEREx's colors, 0.75 to 5 micrometers.

| | June 2025, 3.06 au | April 2026, 3.54 au | For each molecule of carbon dioxide |
|---|--:|--:|--:|
| Carbon monoxide (mJy) | 0.05 ± 0.68 | 0.06 ± 0.18 | below 2.6 |
| Water gas (mJy) | can't tell | 0.09 ± 0.12 | below about 4 |

*"±" is the random error, "below" the value plus three. Molecules are good to a factor of two.*

- **What it means.** Kondojiro isn't like comet 29P, with [at least 83 times as much monoxide as dioxide](https://arxiv.org/abs/2309.11486). 39P/Oterma looks much the same: Webb saw dioxide, at most 2.03 of monoxide and 1.7 of water for each.
- **What would have escaped us.** To be seen (5 errors) it takes about 20 molecules of monoxide in June, 4 in April, or 5 of water in April.
- **Older pictures.** The older telescope WISE saw light around it in May 2014, February and August 2015, as a leak of about 6 kilograms a second would give, if it was carbon dioxide (6.4 ± 1.3). It can't tell this gas from carbon monoxide, or from dust that is very dark and warm or very fine and hot. Our first exam for these pictures was missed, a second one passed; without August 2015 it is only a hint ([more](https://skydex.org/kondojiro-carbon-dioxide-june-2025#followup-wise-saw-a-glow-in-2014-and-2015)). Before the second exam it said here that we had left them closed. On deep survey photographs of 7 March 1984 and 22 December 1954 Kondojiro shows no coat of dust; in 1984 one with half of its light would very probably have shown, in 1954 only a big outburst. This says nothing about gas.
- **Tests.** Comet 3I/ATLAS showed both gases, in about the [published amounts](https://arxiv.org/abs/2601.06759). One of 20 quiet asteroids, (1542), came close to a false alarm for monoxide: 4.6 errors, the mark was 5. Planted monoxide passed only after a repair, the test for ice failed twice.
- **Weak points.** Water rests on one picture. The pictures lie days apart, so we assume a steady leak. At 4.311 micrometers, the edge of the band, June's picture is 1 to 3 errors fainter than rock plus gas of 100 kelvin.
- **Two wrong curves, corrected before this went online.** Our programs weighted the lines of dioxide and monoxide as gas swallows light, not as it glows, and took the band of water too narrow. 1.9 and 2.5 stood here. The page's own program had the first mistake, too, until 1 January 2027; with the right lines no amount there moves by more than 15 in 100.
- **Counted again.** A second AI agent measured the decisive pictures, always within one error; a third worked out the curves. Warmth matters: monoxide below 1.5 to 2.8 (70 to 110 kelvin), water below 3.1 to 4 (30 to 100).

**Is it rare?** See [our search of 5,093 more asteroids](https://skydex.org/kondojiro-carbon-dioxide-june-2025#followup-how-rare-are-such-leaks).

## Forecast for June 2027

SPHEREx photographs Kondojiro only 86 to 123 degrees from the Sun: next from **22 May to 1 July 2027** (4.78 au), then 16 October to 23 November (5.17). The survey [runs to October 2028](https://spherex.caltech.edu/news/spherex-survey-extended-for-another-16-months). We expect one to three usable pictures in the band, each good to 0.2 mJy. April 2026 showed 1.9 to 2.7 times June's gas; the leak needn't have grown, the body turns.

| Light at 4.275 micrometers | We will read it as | Expected here |
|---|---|---|
| above 2.2 mJy | more gas than in April 2026 | |
| 1.4 to 2.2 | the leak doesn't care about the distance: gas from below the surface | 1.77 if as in April 2026 |
| 0.5 to 1.4 | less than in April 2026: ice in sunlight, or an outburst in April | 0.97 if it falls with the square of the distance from April on, 0.78 if as in June 2025 |
| below 0.5 | weak or asleep, can't tell which | 0.32 if it falls from June 2025 on |

- **Color counts.** The same gas gives 1.1 times as much light at 4.255 micrometers and 0.64 times at 4.29 (100 kelvin). So each picture is first converted to 4.275.
- **What it can decide.** 1.77 and 0.97 lie three errors apart, even with one picture; 0.97 and 0.78 can't be told apart. September 2026's gas would give 2.0 to 2.2, so just above 2.2 means little.
- **What it can't.** No row proves a cause: ice that turns into or out of the sunlight with the seasons fits any. Above 1.4 speaks against the simplest guess, ice lying open in the Sun. No row takes back the find. As much extra light at 4.35 to 4.5 micrometers as in the band would: carbon dioxide hardly glows there (1 in 100).

Written down on 31 December 2026, corrected by 1 January 2027 (days, colors, lines, first row).

**To point a telescope:** mid-June 2027, RA 22h 36m, Dec -12.0°, about magnitude 19.

**Earlier work.** We know of no other spectrum beyond 2.5 micrometers. Not named on the page: [Di Martino and others (1998)](https://ui.adsabs.harvard.edu/abs/1998A%26A...329.1145D) found the body as red as three comet cores.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
