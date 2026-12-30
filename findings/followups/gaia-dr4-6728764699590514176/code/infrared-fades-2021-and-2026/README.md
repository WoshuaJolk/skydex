# How deep are this star's fades in infrared light?

`python3 check.py` counts the numbers of the follow-up again from the tables here and says whether each is the one in the text. Plain Python, no network, a second or two.

## Files

| File | What it holds |
|---|---|
| `spherex-pictures.csv` | The star and its neighbor C1 in each SPHEREx picture: light in millijansky, error, and the light that Gaia's brightness and color foretell at this wavelength. `look` says which of the three looks it belongs to |
| `colors.csv` | The page's table, with one more digit |
| `chart.csv` | The numbers in the chart: one row for each day and detector of spring 2026, then the two curves |
| `wise.csv` | All 21 visits of WISE from 2014 to 2024, light at 3.4 and 4.6 micrometers (1 = steady). The visible light beside it is Montague's, from the page's `results.json` |
| `nameless.csv` | The nameless second measurement: what was laid in, what was found |

## Method

- **Pictures.** 319 from SPHEREx: 4 to 14 September 2025, 25 March to 5 April 2026, 31 August to 14 September 2026. From WISE 263 exposures at 3.4 micrometers. In each picture the star, C1 and the faint neighbors were fitted together at Gaia's places. The shape of a star in the picture comes from lonely stars (WISE) or from the archive's own table (SPHEREx).
- **Light left.** The star's light over the light foretold from Gaia, averaged for a detector and a look, then divided by the same for September 2026. Pictures more than four errors off are left out. No error is smaller than the scatter of 26 practice pairs in that detector: 0.03, 0.032, 0.04, 0.065, 0.10 and 0.20.
- **Limits.** Two errors above nothing: 0.060 of the light at 0.9 micrometers, 0.064 at 1.35. That is more than 3.0 and more than 2.9 magnitudes.
- **The curve.** Fade in magnitudes = A × (wavelength / 0.93)^-steepness, for all six colors. Steepness 1.75 (1.3 to 1.95), A 7.95 (at least 5.0), chi square 2.5. (Chi square says how badly a curve misses, in squared errors.) Dust between the stars has 1.6 to 1.8. Detectors 1 and 4 alone, which look in the same second, give 1.9 (1.05 to 2.2), detectors 1 to 3 alone 1.75 (0.65 to 2.15). A was allowed up to 8, and the upper ends hang on that.
- **WISE.** Loss against the mean of eight steady visits. The error of one visit is 6 in 100. At 4.6 micrometers it is 15, too much to say anything.

## The words and their marks, fixed before the look

| Word | SPHEREx: range of the steepness | WISE: loss at 3.4 micrometers |
|---|---|---|
| weaker | above 0.9 for all six, above 0.85 for detectors 1 and 4 | loss + 2 errors below 0.45 |
| alike | below 0.35 for all six, and the best value of 1 and 4, too | loss - 2 errors above 0.65 |
| between | within 0.1 to 1.5 for all six, below 1.5 for 1 and 4 | within 0.3 to 0.8 |
| not thin fine dust | below 0.9 for all six, below 1.5 for 1 and 4 | loss - 2 errors above 0.4 |
| can't tell | everything else | everything else |

"Weaker" stood for this sentence: "What hides the star lets most of the infrared light through. Dust with grains mostly smaller than about half a micrometer does that; coarse grains or a solid body don't." Three additions were fixed, too. Two apply: "or glowing dust fills in", if detectors 1 to 3 alone don't give a range above 0.9, and "the star was changing meanwhile", see "The rule that struck" below. The third doesn't: "or a red neighbor or companion shines in", if the star in quiet light, against C1 and each after its Gaia color, is more than 1.25 times as bright in detector 2, 3 or 4 as in detector 1. In September 2026 it was 0.94, 0.86 and 0.79 times.

The nameless measurement had marks as well, and met them: at least 33 of the 39 known values within 0.12, this star within 0.12 of our values (0.15 at 3 micrometers).

September 2021 carried the word for WISE. March 2021 was only to be told. By the same marks it would also be "weaker". So "weaker" doesn't mean that fine dust explains everything.

## Kinds of dust against the values of 2021

Worked out after the look, so take it as a hint and not as a measured grain size. Stone balls (refractive index 1.7 + 0.03i, at 3.4 micrometers 1.66 + 0.03i), Mie's formulas, number of grains falling as size^-3.5. "Far red" is DECam's i band at 0.78 micrometers. March 2021 is foretold from green light on 23 March, far red light on 14 March and far red light on 4 May.

| Dust | Far red over 0.91 | Lost at 3.4 µm, September 2021 | Green over far red | Lost at 3.4 µm, March 2021 |
|---|---|---|---|---|
| **found** | **1.16** | **17 ± 6** | **1.75** | **31 ± 6** |
| the curve (steepness 1.75) | 1.31 | 14 | 2.3 | 7, 8, 16 |
| sizes up to 0.25 micrometers | 1.5 | 5 | 2.6 | 3, 3, 6 |
| up to 0.5 | 1.2 | 6 | 1.5 | 5, 3, 7 |
| up to 0.7 | 1.1 | 11 | 1.5 | 9, 6, 13 |
| up to 1 | 1.1 | 21 | 1.4 | 18, 13, 25 |
| up to 2 | 1.1 | 44 | 1.3 | 40, 28, 50 |
| cloud, 3 magnitudes thick in far red light, leaves 9 in 100 of the star uncovered | 1.19 | 18 | | |
| cloud, 4 magnitudes thick, leaves 12 in 100 uncovered | 1.11 | 23 | | |
| cloud, 4 magnitudes thick in green light | | | 1.72 | 11 |

Both colors "found" are Montague's values brought to the same moment: 0.91 micrometers between 18 and 21 September, far red light carried on by two days from 14 to 16 March. For March 2021 the grains that take enough infrared light (up to 1 to 2 micrometers) give the wrong color in visible light, and the clouds that give the right color take too little infrared light.

## Other things worth knowing

- **Glowing dust.** Dust of one temperature beside a completely hidden star, two free numbers like the curve: chi square 8.3 at 1,200 kelvin, 6.0 at 1,300, 3.8 at 1,550, 5.9 at 1,800, 9.9 at 2,000. It sends out 3.0 to 4.0 in 100 of the star's light between 1,300 and 1,800 kelvin.
- **C1's part of ASAS-SN's light.** ASAS-SN mixes star and C1. In March 2026 the mixed light was at 20 in 100 while SPHEREx had at most 6 in 100 of the star. So C1's part is 15 to 20 in 100 of the normal mixed light. The mixed light was at 81 in August 2026 and at 93 in September, which leaves 76 to 92 for the star alone.
- **The color shows within one detector, too.** Detector 4, light left: 0.27 at 2.5 micrometers, 0.34 at 2.7, 0.45 at 3.0, 0.61 at 3.4, 0.64 at 3.7. On the same five days detector 1 shows nothing left.
- **The rule that struck.** Detector 4 rose by 3.8 errors more than steady pairs do, and 3 were allowed. 26 March, the darkest day, is the one with the shortest wavelength. `check.py` lets an unchanging star behind the curve pass through the same days and wavelengths 4,000 times. More than 3 errors come out in about 30 of 100, 3.8 or more in about 10. All this was worked out after the look.
- **March 2015.** WISE has 16 ± 6 in 100 lost, when Gaia had 65 in 100 lost. The curve wants about 5.
- **June 2015.** Montague's page has 0.64 magnitudes lost at 1.25 micrometers. That is less than in green light around that day, so the infrared fade is the weaker one there, too. The green light is a monthly mean with C1 mixed in, so we don't compare it with dust.
- **22 pictures not used.** The archive also has 8 pictures of 2 and 8 October 2025, 8 of 9 to 11 May 2026 and 6 of 4 and 5 October 2026. The plan named only the three looks, and we noticed the others after the look. They are in `spherex-pictures.csv` as "not used" and no word hangs on them.
- **May 2026, inside the fade.** Counted later by a reader, with no mark fixed before. The four pictures of detector 3 (1.78 to 1.90 micrometers) have 0.44 ± 0.04 left, and C1 1.03 ± 0.04. On 2 April the star had 0.12 ± 0.04 at the same wavelengths. The four pictures of detector 6 are too uncertain to say anything (0.29 ± 0.32). The mixed green light had risen from 20 to 25 in 100, which gives the star alone 5 to 11. Fine dust that leaves 0.44 at 1.84 micrometers would leave 0.02 in 100 of the green light with steepness 1.75, and 0.9 with 1.3. So the curve of spring doesn't fit May.

## Numbers that can't be counted again from these files

| Number | Where it comes from |
|---|---|
| 52 of 52 tries with fine dust got "weaker" | Pictures of real stars, dimmed with steepness 1.7 by 1.8 and by 2.5 magnitudes, laid 8.9 arcseconds beside 26 real stars. At least 23 of 26 were needed at each depth |
| Gray dimming never got "weaker" | The same, 52 tries: "alike" 38, "not thin fine dust" 14. Half-gray dimming (steepness 0.5) never got it either |
| 43 of 52 if the star also changes | Fading from 1.8 to 1.0 magnitudes during the look 26 of 26, the other way round 17 of 26, "can't tell" 9 |
| C1's light doesn't spill into the star | Gray dimming with 0.10 of the light left was found as 0.09, 0.08, 0.08, 0.06, 0.03 and -0.01 in detectors 1 to 6 (middle of 26) |
| WISE: 26 of 26 | Fine dust laid in with a loss of 0.17, found as 0.18 ± 0.04 |
| Steady pairs change by -0.019 of their light a day in detector 4, scatter 0.027 | 26 practice pairs. Each day has another wavelength, so even steady stars seem to change |

The programs that fetch and fit the pictures need star shapes and cuts that are too large for this folder.

## Asked on 30 December 2026

Skydex, SIMBAD, VizieR and the web had nothing else on this star than Montague's page and the list by Frostbyrne that it names. The new catalog of the WISE Transients Project wasn't checked.

## Sources

- SPHEREx and NEOWISE are NASA missions run by JPL/Caltech. Pictures from the NASA/IPAC Infrared Science Archive (IRSA).
- Star places, brightness and colors: ESA's mission Gaia, DR4 (https://www.cosmos.esa.int/gaia), Gaia Data Processing and Analysis Consortium.
- Visible light: Andrew Montague's page and its `results.json` (DECam, ASAS-SN, Gaia, SkyMapper).

Made with AI agents. No journal has reviewed it.
