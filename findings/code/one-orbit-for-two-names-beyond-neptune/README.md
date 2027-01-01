# One orbit for two names: how it was tested

- `python3 check.py` recounts this entry in about a second: plain Python, no packages, no network. It carries each given orbit through the years and compares it with every night of both names.
- `python3 join.py` finds the orbits from the nights alone (needs numpy, about ten seconds).

## The rule

1. **The list:** Lowell Observatory's orbits of 30 December 2026. It holds 8,936 bodies beyond Neptune, 4,227 of them followed for less than 250 days: 1,306 found from 1994 to 2024 ("old"), 2,921 in 2025 and 2026 ("new").
2. **Rough pass:** place, speed, distance and brightness (within 2 magnitudes) by the listed orbits. 1,003 pairs of names were left.
3. **Exact pass:** one orbit through all published nights of both names, with the Sun and eight planets pulling. A pair fits if no night misses by more than 4 errors and the sum of squared misses isn't larger than true pairs give in 1 of 1,000 cases. 89 pairs fit. One night may be left out, but such pairs are kept apart.
4. **Room:** a number for how far the two orbits could be bent to fit, from the errors alone. Few nights and large errors leave much room, and then nearly anything fits. Only pairs below a limit count. The plan's rule: the largest whole or half number that leaves fewer than 0.1 chance pairs in the whole list, with every night kept, with one night left out, and both together.

The plan was written and locked before any two bodies were compared. It also said: if the exam misses a mark, the study ends before the look.

## What joining costs

The sum of squared misses of the common orbit, less the sums when each name has an orbit of its own. For one body this follows chi-square with 6 numbers (4 if a name has only two nights). Looked at after the result.

- **2015 KY178 with 2025 MZ391: 19.6 for 6,** true pairs cost that much in 3 of 1,000 cases. Both arcs slope against the common orbit, by about 0.1 to 0.2 arcseconds in a month. With three times the error for the nights of 2015 the sum is still 20.4. So either measurements of 2025 are a little worse than thought, or these are two neighbors. Nothing independent speaks for this pair, and since 1 January 2027 it is off the list by our own rule: a picture of 1 May 2017 shows no light in the circle where the common orbit wants one, only one just beside it. That doesn't settle it (see the follow-up on old pictures). In the near copies below each of its two names met a stranger once. It was the same body both times, one seen on two nights only, which is easy to match. Where that body really stands it fits neither.
- **2016 FY59 with 2026 EK124: 17.7 for 6,** 7 of 1,000. The three nights of 2016 scatter: among bound orbits between 28 and 90 au the best one misses them by 12.2. About 5 is left for the joining itself. A third place speaks for this pair (below).
- **All 12 together: 84.6 for 70,** as true pairs give in 11 of 100 cases.

## Chance, counted twice

**Before the look:** the bodies were moved by 20 to 90 days or by 4 to 20 degrees and the whole search was repeated, 100 times each way. That gave 0 and 0.016 chance pairs in one search, so the limit of room was set at -5.

**After the result:** such copies leave the crowded field in which a survey looked, and there are fewer neighbors outside. So the search was repeated with every body moved by only 0.5 to 3 degrees along the ecliptic (the Earth's path in the sky) and up to 0.5 degrees across it: 121 times by one agent and 100 times by another, with random numbers of their own. The table counts as the plan does. In brackets: the range that holds 95 of 100 cases, from the number of chance pairs seen.

| Room below | Every night kept | One night left out | Both together |
|---|--:|--:|--:|
| -5 | 0.07 (0.04 to 0.13) | 0.14 (0.09 to 0.21) | **0.22** (0.15 to 0.30) |
| -5.5 | 0.05 (0.02 to 0.09) | 0.08 (0.04 to 0.13) | **0.12** (0.08 to 0.19) |
| -6 | 0.02 (0.01 to 0.06) | 0.04 (0.02 to 0.09) | **0.07** (0.03 to 0.12) |

- **By the plan's own rule the limit is -6, not -5.** Then 12 pairs count instead of 14, and six of them are new candidates instead of eight. (Since the old pictures it is 11 and five.)
- **With -6 the exam misses both its marks:** 15 of 31 pairs with both names followed 1.5 days or longer (48 in 100, asked: 60), and 8 of 20 that lie eight or more years apart (40, asked: 50). With -5 it was 22 of 31 and 11 of 20. So no share, no number of bodies in all and no "none" can be taken from this search.
- **For a reader the number is 0.015** (0.004 to 0.04): every night kept, room below -6, two old names counted once. A copy tries two old names twice, the real list only once.
- With bodies moved by 0.5 to 3 degrees in any direction (100 copies) it is 0.15, 0.07 and 0.03 for both kinds together. Many of these bodies leave the crowded belt, so this way sees too few.
- 2019 GR140 is easy to match: it met three different strangers in the 321 near copies. That is one reason why its pair stands among the weaker ones.
- `chance.csv` lists every chance fit with room below -3. `weight` corrects for names whose nights weren't loaded, `pair` numbers the different pairs.

## Third places

Places that neither name of a pair knows. None of this was planned; it was found after the result. We didn't look at the pictures. `third-places.csv` holds the places for two of our candidates:

- **2015 FP561 with 2016 GZ390.** F. M. Giorgi's catalog of bodies beyond Neptune has a track, HSC0242, that carries the one name 2016 GZ390: 17 places from February 2016 to May 2019, measured in pictures of the Subaru Telescope. An orbit from these and the nights of 2016 GZ390, without 2015 FP561, passes the four nights of 2015 FP561 at 0.08 to 0.20 arcseconds. They lie 320 to 331 days before the first of its own nights. The forecast's own error is 0.2. The half axis is then 77.12 au.
- **2016 FY59 with 2026 EK124.** The Minor Planet Center's file of loose measurements has a track, S009577: three measurements within 3.3 hours on 26 March 2014. The common orbit, which doesn't know them, passes them at 0.4 arcseconds (its own error there is 0.7) and moves as fast as they do, to 0.1 arcseconds an hour. Slow loose tracks are rare there: one other within 2 degrees that night. An orbit from the track and 2026 EK124 passes the three nights of 2016 FY59 at 0.17 to 0.44 arcseconds. With the errors we assume for these nights (0.06) the misses add up to 28 for 6 numbers, too much. With 0.2 for them and the track it is 3. So the track speaks for the pair and against our errors, and larger errors would also explain most of the high joining costs above.

We looked for all 16 pairs, in Giorgi's 30,267 places and in about 300,000 slow loose tracks. Our other candidates have nothing on their path, and neither have two of the weaker ones. Each orbit was also shown at 40 wrong days: the orbit of 2016 FY59 met nothing, that of 2015 FP561 met one track once.

For three of the six known pairs Gioele Cerati measured seven third places, found from the newer nights alone. With them in the fit the sums are 21.4 for 22 numbers (2016 FH59), 12.1 for 20 (2003 GM53) and 40.4 for 18 (2022 GN14). In the last one the three old nights all lie 0.5 to 0.8 arcseconds to the same side of an orbit made without them. Errors of 0.2 don't explain that, and we don't know what does. Cerati calls this pair sure.

## Brightness

Absolute brightness from the common orbit, one usual color for all: the two names of each of the 14 pairs with every night are at most 0.58 magnitudes apart (`brightness.csv`). Looked at after the result.

## Four weaker candidates, not counted

- 2019 GR140 with 2026 EV125 (room -5.56) and 2013 NF83 with 2025 OT736 (room -5.28) pass only the first limit.
- 2025 HM110 with 2026 DN91 (without the night of 3 May 2025) and 2025 HL110 with 2026 DS88 (without 29 April 2025). With every night the sums are 46 for 14 numbers and 71 for 12. The exam had no pair of this kind. In eight copies of the whole search no name of 2025 came close enough to one of 2026 to be compared, and the real list holds just these two.

## Files

| File | What it holds |
|---|---|
| `pairs.csv` | The 16 pairs and their group: arcs, common orbits, misses, joining costs, room, how far the listed orbits are off (arcseconds) |
| `nights.csv` | One row for each night: mean place (degrees, J2000), error (arcseconds), and where the observer stood (au from the Solar System's center of mass). `day` counts from 1 January 2000, 12:00 (TDB) |
| `orbits.csv` | Place (au) and speed (au a day) on one day: the common orbit, one for each name alone, and two made without the older name, with the third places |
| `third-places.csv` | The third places for two pairs. Error: 0.1 arcseconds added to the one given |
| `chance.csv`, `exam.csv`, `brightness.csv` | See above. `exam.csv`: 69 pairs that the Minor Planet Center had joined itself; 21 have an arc of a single night and don't count |
| `planets.csv` | Sun and planets every 10 days (JPL DE440). `EarthMoon` is the common center of mass of Earth and Moon, not the Earth's own center |
| `chart.py` | Draws the picture (matplotlib, pillow) |

`check.py` doesn't recount the rough pass, the room, and the runs behind `chance.csv` and `exam.csv`.

## Credit

This research has made use of data and/or services provided by the International Astronomical Union's Minor Planet Center. The measurements belong to the observers named there. Orbits: astorb, Lowell Observatory (Edward Bowell; NASA grant NAG5-4741 and the Lowell Observatory endowment). Track HSC0242 in `third-places.csv`: F. M. Giorgi 2026, [Zenodo 25157200](https://doi.org/10.5281/zenodo.25157200), CC BY 4.0. Our tables and text: CC BY 4.0. Our programs: Apache 2.0.
