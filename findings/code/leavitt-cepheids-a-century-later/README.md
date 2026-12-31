# Tables and programs: Henrietta Leavitt's Cepheids a century later

`python3 check.py` counts 46 numbers again: plain Python, no packages, no network, under a second. `chart.py` draws the picture from `history.csv` (needs matplotlib and Pillow).

| File | What it holds |
|---|---|
| `old_stars.csv` | The 2,462 Cepheids of the Magellanic Clouds in the General Catalogue of Variable Stars, with old place, period and swing, today's star in OGLE's list, and today's swing in infrared light. `old_light`: P photographic, B blue, V yellow. `word`: same, false period, far, swapped, open and so on. `found_afterwards`: how 14 open ones were explained after the count. `swing_compared`: yes for the 2,209 whose swings were compared |
| `history.csv` | The swing by telescope and year for the seven stars of the entry and two others (OGLE-SMC-CEP-1055, still open, and OGLE-LMC-CEP-3057, a steady one). All values are brought to OGLE's infrared light |
| `marked.csv` | The 67 stars that the rule marked as changing since 2001, with the word after a closer look |
| `steady-in-atlas.csv` | 46 steady Cepheids in the same pictures of ATLAS: change of the swing from 2022 and 2023 to 2025 and 2026 |
| `yearly-waverers.csv` | The swing year by year of eight more stars, from OGLE's public light: four that change fivefold and return, four that don't quite |

## Four that waver from year to year

The rule compares a star's years before 2010 with Gaia's of 2014 to 2020. It isn't made for a star that sinks and returns in between. So all single years since 2001 were compared afterwards, for 8,551 one-tone Cepheids with at least three usable years. Four change fivefold or more and return:

| Star | Beat, days | Weakest year | Strongest year | Times | Then |
|---|--:|---|---|--:|---|
| OGLE-LMC-CEP-1189 | 0.49 | 0.013 (2007) | 0.099 (2003) | 7.7 | 0.096 in 2015 |
| OGLE-LMC-CEP-1546 | 1.53 | 0.016 (2014) | 0.207 (2006) | 13 | 0.19 in 2016 and 2017, by Gaia |
| OGLE-SMC-CEP-2994 | 1.38 | 0.025 (2014) | 0.149 (2010) | 5.9 | 0.131 in 2015 |
| OGLE-SMC-CEP-4237 | 1.30 | 0.018 (2004) | 0.174 (2006) | 9.7 | 0.033 in 2007, 0.110 in 2012 |

- **How it was measured:** one wave for each year with at least 25 nights and no gap above 0.15 of a beat. The period may float a little within the year (`swing`), so that a beat that only comes early or late isn't taken for a weak one. `swing_with_listed_period` is the value without that freedom.
- **How sure:** with two errors off the strongest year all four still change more than fivefold. With two errors against them on both sides it is 3.2 to 7.3 times.
- **Checked another way:** each year cut into pieces of at most 45 days, each piece free to beat early or late. Of the eight stars in the table the same four come out as sinking fivefold and returning. In 2015 Gaia looked, too, and agrees with OGLE for all four within the errors (12 to 17 measurements each).
- **The rule and these four:** it passed over three. OGLE-LMC-CEP-1189 is in `marked.csv`, with the word "wavers".
- **Known before:** OGLE-LMC-CEP-1189 and -1546 carry the mark for a changing swing in Poleski's electronic list of 2008. OGLE's own remarks call the latter modulated.

**Four that don't quite** are in the table, too:
- **OGLE-LMC-CEP-1119** misses by little: 4.7 to 4.9 times, depending on which strong year is taken. It sinks every few years and comes back, and Poleski's list marks it.
- **OGLE-LMC-CEP-3354:** 4.8 times, but only three usable years. Its beat takes almost exactly two days, so one season sees only a part of it. Can't tell.
- **OGLE-LMC-CEP-3588** changes 5.3 times, but not with two errors off. It has no record from before 2010, so it isn't among the 6,356. OGLE sees no return. It swung by 0.218 in 2013, and by only about 0.01 in Gaia's light from 2016 to 2019. This is not checked further here.
- **OGLE-LMC-CEP-3340** doesn't weaken. Its beat shifts in time within the year, and a wave with a fixed period then comes out too low.

## Traps

- **OGLE's stretched years.** In the third run's files for Cepheids the points of 1997 to 2000 are stretched by a factor that differs from star to star (0.22 to 1.65). Haden Wasserbaech showed that. These years are left out here. For two stars `history.csv` gives them from OGLE's own catalogue of 1999 instead.
- **Four stars left out by a hair.** Three have an old swing of exactly 0.5 magnitudes, which the computer had stored as 0.49999. One lies 0.251 arcminutes from its old place, and 0.25 was the limit. The program tests them, too: their swings are as usual.
- **"Times weaker"** is measured against a line: today's swing over the old one, for stars of the same old light, against the logarithm of the period. For HV 1557 and HV 11491 the program also draws the line through the overtone stars alone. That was done after the count.
- **Slow stars are rare here.** The compared stars beat in 3.5 days in the middle, and only 18 of 2,209 take more than 30. V19 in the galaxy M33 takes 54.7. So "63 expected" is a rough comparison.

## What the program counts, and what it only reads

It counts what became of the old stars, the comparison of old and later swings, the limits, the values of the single stars, their pace, and the fall of OGLE-LMC-CEP-1451 since 2023.

It only reads the yearly swings (from OGLE's, Gaia's and MACHO's public light and ATLAS's pictures). The exams with planted changes, the count of 6,356 stars since 2001 and ATLAS's 0.026 ± 0.006 for all years of OGLE-LMC-CEP-2716 are not in the tables.

Text, tables and picture: CC BY 4.0. Programs: Apache 2.0. Data: OGLE, General Catalogue of Variable Stars, ESA/Gaia/DPAC, MACHO Project, ATLAS.
