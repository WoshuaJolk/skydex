# Tables and program: a Cepheid whose beat was too weak to see from 2001 to 2008 and tripled from 2015 to 2019

`python3 check.py` counts 43 numbers again: plain Python, no packages, no network, under a second.

| File | What it holds |
|---|---|
| `gaia-light.csv` | Gaia's 176 single measurements of the star in all light (`g`, 61), blue (`bp`, 59) and red (`rp`, 56). `day` is Gaia's own count: days since 1 January 2010, 0 hours (barycentric date minus 2455197.5) |
| `course.csv` | The swing by telescope and time. `swing_as_measured` is in the telescope's own color, `swing_in_red_light` is brought to Gaia's red light. `error` belongs to the former, or to the latter where the former is empty. `light_top`: when in the beat the star is brightest, 0 to 1, counted from day 0 |
| `asked.csv` | The 104 Cepheids that stood in none of the lists from before 2009 that we asked, and what OGLE's old maps say about them. The last three columns are explained under "How often?" |

**How the swing is fitted:** one wave with the beat of 4.374036 days and a middle, for each span of time. Points more than four times the usual distance from the wave are left out. That happens to two of the 61 in all light, both of May 2015. With them the swing for 2015 would be 0.139.

**The limit for 2001 to 2008.** OGLE's map gives only the scatter of the star's 366 measurements: 0.008 magnitudes. The calmest sixth of its neighbors has 0.0056. A wave of height 1 makes a scatter of 0.31 in these maps, measured on known Cepheids. What is left beside the calm part allows a swing of 0.020 in infrared light. If all of the scatter were swing, it would be 0.027. The lowest of ATLAS's five years, two errors taken off, is still 4.4 and 3.2 times that.

**Factors:** red over all light 0.748 (the star itself), red over OGLE's infrared 1.02 (known Cepheids), TESS over Gaia's red 0.786 (eight known Cepheids), ATLAS's orange over OGLE's infrared 1.275 (46 known Cepheids in seven other fields). "2023: 21 percent smaller" has the eight Cepheids' own change of 1.8 percent taken off.

## How often?

- 31 of the 104 stars swing by 0.07 magnitudes or more today and lie in the old fields. For each one, `a_quiet_star_would_have_been_noticed` says how many calm stars of the same brightness our rule would have called quiet, taken from an exam before the opening.
- **0.000 has two reasons.** 15 stars have no entry in the maps. Ten more had fewer than 20 exam stars within 0.3 magnitudes (`quiet_exam_stars_as_bright`), and the rule fixed beforehand counts those as zero. **The star of this page is one of the ten:** it is bright, and only 15 exam stars were near it. The other nine are faint.
- The sum gives 14.8 of 100, and one star among 7,804 Cepheids then means 1 in 1,155, with a 95% range from 1 in 250 to 1 in 46,000. The entry says "about 1,100" and "50,000".
- **Counted later:** by the 15 exam stars it has, this star is noticed in 0.60 of the tries (last column). With that alone the rate is 1 in 1,300. The other nine are fainter than every exam star, so the maps can't tell how well they would do. If quiet ones among them would have been noticed, too, such stars are rarer still.

## What the program counts, and what it only reads

It counts Gaia's five swings and errors, blue against red, the pace, the limit from the old map, the steps from TESS and ATLAS, the timing, how often, and the room in a close pair.

It only reads the scatter in OGLE's map and the swings from TESS's and ATLAS's pictures. The pictures are public, but too large for this folder. The width of 48 Suns comes from brightness and color, with 46 to 48 for more or less dust, and about the same from the beat.

Text, tables and picture: CC BY 4.0. Program: Apache 2.0. Data: ESA/Gaia/DPAC, OGLE, NASA's TESS, ATLAS.
