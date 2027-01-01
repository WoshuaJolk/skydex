# Old pictures of pairs of names beyond Neptune: tables and programs

- `python3 check.py` counts the numbers of the page again: plain Python 3, no packages, no network, under a second. It uses the entry's own program and its table of nights (folder `findings/code/one-orbit-for-two-names-beyond-neptune/`).

## The rules of the second round

1. **Foretold place:** from the orbit through the published nights of both names, seen from the telescope. The circle is 2.5 times the error of that place, at least 1.5 arcseconds.
2. **Nights:** from the public lists of the Dark Energy Camera and of MegaCam. In each night 120 lights of the brightness the two names foretell were put in beside the place. A night counts if at least half of them come out with 5 times the noise, and if resting stars hide no more than 40 in 100 of the circle. Of these the two best nights were taken.
3. **Pictures:** every exposure was laid onto Gaia's stars, other nights were taken off, resting stars were masked, and the exposures of a night were summed along the foretold path.
4. **Judge:** for each pair the foretold place, two empty places, and one with a light put in, in random order under numbers.
5. **Marks:** a light for at least 4 in 5 of the pairs that count, at most 1 in 10 of the empty places called "light", a light for at least 2 in 3 of the pairs the Minor Planet Center had joined itself and of the lights we had put in. "Can't tell" counts as no light. If all three unclear empty places of the second round had been lights, that mark would have been missed (3 of 26; at most 2).
6. **If nothing is in the circle:** the pair leaves the list if at least 9 in 10 true bodies would have come out there. Otherwise "can't tell".

The marks for pairs and for empty places stood in the plan before any two names were compared, and held for both rounds. The other rules were written before any picture of the second round was drawn, but after we had seen the six lights ourselves.

## What went wrong in the first round

- The places were foretold for the middle of the Earth. That is up to 0.5 arcseconds off.
- A night with stray light had been called good (2011 HL103), and the good nights of 2011 KW48 had been thrown out. So that pair wasn't in the first round.
- A light is known to about 0.15 arcseconds, not better: the pairs the Center had joined need that.

## Along the line, and across

The error of a foretold place isn't round. It is a long, narrow line in the sky, because mostly the time at which the body passes is uncertain. Counted after the result by the second agent, with an orbit program of its own (arcseconds):

| Light | Off along the line | Error along | Off across | Error across |
|---|--:|--:|--:|--:|
| 2016 FY59 | 0.99 | 1.71 | 0.20 | 0.05 |
| 2011 KW48 | 1.02 | 1.71 | 0.23 | 0.05 |
| 2011 HL103 | 2.02 | 1.20 | 0.10 | 0.03 |
| 2015 FF490, 2021 and 2023 | 0.45, 0.14 | 0.44, 0.38 | 0.29, 0.01 | 0.02 |
| 2016 FR203 | 0.26 | 0.27 | 0.00 | 0.04 |
| 2003 GM53 | 3.72 | 2.80 | 0.15 | 0.03 |
| **2015 KY178, outside its circle** | **2.43** | **0.59** | 0.06 | 0.03 |

A light is known to about 0.15, and that has to be added to the errors. All lie within 0.3 of their line. This includes the one that cost 2015 KY178 with 2025 MZ391 its place. A spot as strong comes as near as that by chance in 1 of 370 cases. If the nights of 2015 had errors of 0.2 instead of the ones we assumed, the place would be good to 1.1, and the light would lie inside the circle. So the rule takes the pair off the list, but the picture doesn't settle it. We don't put it back: the rule stood before the look.

## More about single lights

- **2016 FR203 with 2026 GY131:** Wentao Li's entry of 25 December 2026 (`2016-ga369-2026-dl67`) shows this light in two of our three exposures. Without this pair the second round has 5 of 6 (asked: 5), the first 2 of 5.
- **2011 KW48 with 2025 NR547:** on 24 June 2015 a light stands 1.3 east and 0.2 north of the foretold place, on 21 June it was 1.1 east and 0.1 north (arcseconds). The first agent saw it, the second measured it. A star is close, the judge didn't get that night, and it isn't counted.
- **2011 HL103 with 2025 NS548:** two nights were open, so a stray light had more than the 1 chance in 7 of the one night.
- **2016 FY59 with 2026 EK124:** in the third exposure a cosmic ray (a particle that hit the camera) lies 1.4 arcseconds beside the light and makes it look too bright there.
- **One name alone:** for 2011 KW48 and for 2015 KY178 the best orbit through the first name's nights isn't even bound to the Sun, so its forecast means little. By the orbits that Lowell Observatory lists for the single names, one would have missed the seven pairs' lights by 3 arcseconds to 5 degrees. Only 2026 DX90 (3 and 10) and 2026 GT27 (11) come near.

## Files

| File | What it holds |
|---|---|
| `lights.csv` | One row for each night: mean place of the light (degrees, J2000), error (arcseconds), and where the telescope stood (`x`, `y`, `z`: au from the Solar System's center of mass). `day` counts from 1 January 2000, 12:00 (TDB). `observatory`: W84 is Cerro Tololo, 568 is Mauna Kea. `judge`: the answer of the second round. `spots` in `area_arcsec2`: how many spots at least as strong as the light lie in that much sky of the same picture, added up over six sums. For 2015 KY178 the place is that of the light outside the circle |
| `exposures.csv` | The same lights in each single exposure, where they stand out by 2.5 times the noise or more |
| `orbits.csv` | Place (au) and speed (au a day) on one day. `both`: nights of both names, without the light. `first`, `second`: one name alone; these are loose, a few nights give no more. `both with light`: the best orbit once the light is added |
| `rounds.csv` | Every picture of both rounds: pair, what it was, what the judge said. Offsets in arcseconds east and north |
| `chart.py` | Draws the chart (matplotlib, pillow) |

2019 GR140 with 2026 EV125 is one of the entry's four weaker pairs. It had a light in both rounds (0.7 arcseconds off, a stray light falls into that large circle in 1 of 5 cases). It was told apart beforehand and isn't counted.

How much the misses grow when a light joins the orbit: 0.7 to 3.2 for 2 numbers, 5.8 for 4. About 2 a night is normal. For 2015 KY178 it is 16.1. Seven true pairs together would have missed the mark of the second round in 1 to 16 of 100 cases, depending on how large our errors are.

Not counted again by `check.py`: the two sections on the line and on single lights, how deep each night is, the share of 99 in 100 for 2015 KY178, and the brightness. Each of the six lights is within about half a magnitude of what the two names foretell (the exposures of 2011 HL103 differ by up to one). The pictures aren't attached; they lie in the public archives.

## Credit

Pictures: Dark Energy Camera at the Blanco Telescope, Cerro Tololo (archive of NSF's NOIRLab); MegaCam at the Canada-France-Hawaii Telescope (Canadian Astronomy Data Centre). Stars: ESA's Gaia, DESI Legacy Imaging Surveys. Known bodies: SkyBoT (IMCCE, Paris Observatory). This research has made use of data and/or services provided by the International Astronomical Union's Minor Planet Center. Our tables, chart and text: CC BY 4.0. Our programs: Apache 2.0.
