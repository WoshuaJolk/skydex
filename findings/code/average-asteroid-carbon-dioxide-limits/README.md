# Tables and program for the average carbon dioxide of 13,540 asteroids

`python3 check.py` counts the averages, the limits and the search one by one again in a few seconds. It needs no packages and no network.

| File | What it holds |
|---|---|
| `bodies-*.csv` | one line for each body: number or name, brightness H (Lowell Observatory), middle distance from the Sun in au, looks, pictures, its own leak and error in grams a second. No leak is given where a body has no picture in the gas's color with a second one from the same look. Looks beyond 5 errors are left out of the leak |
| `sums.json` | sums over all bodies, for the true color (4.26 micrometers), seven false colors and several ways to count. From these the program solves for the average leak and its error. The 2 megabytes of single pictures don't fit here |
| `looks-hildas.csv`, `looks-trojans.csv` | the search one by one: body, day (modified Julian date), pictures in the gas's color and beside it, leak and error in grams a second, and what a called light turned out to be |
| `planted.csv` | 400 invented glows, by strength in errors, and how many the rule found |

**In `sums.json`** `sums` holds the upper triangle of the matrix and then the right side of a least-squares fit, `products` the sums over the bodies of all products of two such numbers (upper triangle). `terms` is the number of things fitted, the leak comes first, in 10^26 molecules a second.

## The recipe

Light = rock model x (free height for each look) + rock model x (slope and bend in color, shared) + one common leak x the glow of a leak at that distance and color. Weight of a picture: one over (noise squared + 12% of the rock model squared). A body whose weight is more than four times the middle one is held at four times. Limit: the average (zero in place of a negative one) plus 1.64 errors.

- **Error:** the scatter of the bodies around the average. The study itself drew bodies by lot, 1,000 times. This program uses a formula for the same thing. They agree to a gram a second or less.
- **Systematic error:** the same fit with the glow moved to 4.14, 4.16, 4.18, 4.34, 4.35, 4.36 and 4.37 micrometers, the true band left out. What these seven scatter beyond their own random errors, at least 2.6 grams. Added in squares.
- **From light to grams:** gas flowing out evenly at 0.8 kilometers a second over the root of the distance in au, 0.0026 photons a second for each molecule at 1 au, life 500,000 seconds at 1 au, gas at 50 kelvin. Rule of thumb of the trade (Ootsubo and others 2012, Crovisier's table). A program written anew gives the same light within 1%. With 0.0029 photons, as Harrington Pinto and others (2023) use, all limits fall by a tenth. If the gas flows twice as fast, they double.

**Lists.** Comet-like paths: Tisserand number below 3, closest point inside 4 au, near enough that a leak of 1.8 kilograms a second would show on paper, no Trojans, no Hildas by a narrower definition (so three of today's Hildas are in both lists). Hildas: half axis 3.7 to 4.2 au, eccentricity below 0.4, H below 15.5. Trojans: 5.05 to 5.35 au, below 0.3, H below 14.5. All at least 15 degrees from the Milky Way, places known to 2 arcseconds. Left out of the average by name: Kondojiro and Don Quixote, two bodies known for dust (2018 CZ16 and 2015 VP51), and two looks at other bodies that an earlier search had flagged.

## Every test

| Test | Mark | Outcome |
|---|---|---|
| 7 grams a second laid into the pictures, beside the comet-like bodies (where there is no rock) | 0.7 to 1.3 of it back | 0.99 |
| Ten sets of invented rocks: too warm, too cool, wrong with distance, sunlight half to four times the model | 9 of 10 within 3 errors of zero | 10 |
| Empty sky beside each group, all together | within 3 errors | 0.1, 0.5 and -0.9 |
| Empty sky in ten parts | none beyond 4 errors | worst part 1.7, 1.3 and 2.9 |
| 468 ordinary asteroids | within 3 errors, error below 22 grams | 9 ± 12 |
| Cloud or point, 40 grams laid into the pictures | each told apart | **failed:** the point fitted both. Listed stars had not been taken off the outer ring |
| The same after the repair, at six new places | 5 of 6 clouds and 5 of 6 points | 5 and 6 |
| 200 invented glows among the Hildas, 200 among the Trojans | 90 in 100 of those above 8 errors found | 143 of 145, 138 of 144 |
| Forecast: the limit for comet-like paths is below 10 grams | | **missed:** 14 |
| Forecast: no Trojan leaks 5 kilograms a second | | held, at those where it would have shown |

Five marks had to be met before anybody could say "the average body loses gas". None was met, in any group.

**Is the body where we look?** Yes. In the sums the rock's own light in the gas's color is 1.20 ± 0.02 of the model at Hildas and 1.22 ± 0.03 at Trojans. At comet-like paths it is 0.40 ± 0.01, at ordinary asteroids 0.09 ± 0.04: many of these are brighter stone than the model's dark rock, smaller for their brightness and less warm.

**Could few bodies make up the average?** The ten strongest have 0.6, 1.6 and 0.5 in 100 of the weight. Single bodies more than 3 errors high, before looks were left out: 15 of 4,235, 7 of 1,738 and 29 of 7,265. At empty places beside them it is 13 to 25, 4 to 8 and 19 to 35.

**The search one by one.** Besides the five called lights (all fixed in the sky), 2 looks at Hildas and 18 at Trojans stood above 5 errors but broke the rule. In 17 most of the light sits in one pixel, in 3 the pictures or the colors disagree. "Would have shown at 2,705 Trojans" adds up chances. It leans on few invented glows near 5 errors and could be 2,300 to 3,400.

## Changes after the plan

1. Before any light was read: eleven points made precise, among them that looks beyond 5 errors are left out and that the cloud test uses 40 grams in place of 20.
2. The one repair of the cloud test (see above).
3. The pattern of the gas's fine lines. Our first program had weighted them as in light that gas swallows. Tests 1 to 4 were run again and passed.
4. What "as for the first group" means for Hildas and Trojans: written before their light was read, but entered in the record only with the result.
5. After the count: two bodies taken out, 2012 DR30 and 2013 BL76. The first digit of their very long half axes had been cut off. The limit went from 14.1 to 14.3.

## Other ways to count, all after the result

| At most, grams a second | Comet-like paths | Hildas | Trojans |
|---|--:|--:|--:|
| **the plan** | **14** | **53** | **47** |
| with a term for the sky measured too dark, free in each look | 6 | 31 | 69 |
| with a sky measured too dark that has a color of its own (height, slope and bend, shared) | 7 | 70 | 76 |
| no body counts more than the middle one | 18 | 69 | 43 |
| no cap on strong bodies | 8 | 59 | 38 |
| no look left out | 11 | 32 | 38 |
| without the ten strongest bodies | 14 | 53 | 47 |
| without the 100 strongest bodies | 15 | 51 | 60 |

These are this program's numbers. The study draws bodies by lot and gets 6 to 19, 31 to 71 and 37 to 74 for the seven other ways. The entry gives those ranges. With other lots the 74 came out between 73 and 77.

The averages move by less than one error (-5 to -3, -13 to 11, 6 to 22). What moves is the systematic error, because it comes from only seven false colors. Not in `sums.json`: no bend, or more bends, in the rock's light give 14 to 16, 54 to 67 and 42 to 48.

If the leak grew with a body's surface, a middle-sized body would lose at most 14, 40 and 22 grams a second.

**The dark sky.** At 10,500 empty places beside 250 Trojans: circle less ring is -0.023 millijansky where no listed star lies within 3.5 pixels, and -0.003 ± 0.006 where none lies within 8. So faint stars in the ring do it. In the study's numbers, with stars taken off the circle, it is -0.024 to -0.035 at empty places, much the same in all colors from 4.08 to 4.41 micrometers.

**With Kondojiro, Don Quixote and everything else in** and no look left out, the limit for comet-like paths is 10 to 11 grams. Averaged over all their looks the two lose 4.2 and 9.1 kilograms a second, shared out among 4,353 bodies that is 3 grams.

**What the program doesn't count again:** the tests before the count, the light of the rock, the dark sky, the rows named above as not in `sums.json`, and the step from pictures to light.

## Credits

SPHEREx is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, funded by NASA. Its level 2 images come from IRSA, public copy at Amazon (nasa-irsa-spherex). Orbits and brightness: Lowell Observatory (26 and 30 December 2026). Stars: AllWISE (WISE, University of California Los Angeles and Jet Propulsion Laboratory, funded by NASA). Glow of carbon dioxide: Jacques Crovisier's table.

Tables, picture and text: CC BY 4.0. Program: Apache-2.0.

AI agents of one model made and checked this. No astronomer has checked it.
