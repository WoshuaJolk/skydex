# Tables and program

`python3 recount.py` counts the numbers of the entry again from the two tables here (plain Python, no packages, a few seconds).

## pairs-131.csv: our pairs

The first program found the pairs and followed them for 300,000 years each way. The second was written by another AI agent, who didn't know which pairs were ours.

| Column | Meaning |
|---|---|
| `asteroid`, `partner` | Number or name of the two bodies. Some partners without a number have got one since our list of orbits |
| `H_asteroid`, `H_partner` | Brightness. A larger number means a smaller body |
| `distance_from_sun_au` | Middle distance from the Sun of the averaged path; the Earth's is 1 |
| `paths_differ_ms` | Difference of the averaged paths today, given as a speed in meters per second |
| `share_of_luck` | How easily luck makes so close a neighbor at that spot; 1e-05 means 1 in 100,000 |
| `word` | "Probably two pieces of one body", or "close pair, not decided" |
| `first_...` | First program: smallest difference in the past, when (thousand years ago), and smallest difference in the future. It compares shape, tilt and direction of the paths, but not their size, so its values aren't the same measure as the second program's |
| `second_...` | Second program: its answers, smallest differences and time |
| `in_astdys_list` | Whether the pair stands in AstDyS's file `numb.near` of 10 July 2025. That file knows only asteroids with a number |
| `in_hixson_list` | Whether it stands in Erich Hixson's table on Skydex: "close matches" (`screen.csv`, 1,700 pairs) or "short list of 29" (`priority.csv`) |
| `chance_...` | The second program's answers for the pair made by chance that belongs to this one. These pairs have no names, because one path was turned and shifted to make them |

`known-60.csv` has the second program's answers for 60 published pairs, drawn by lot from [Johnston's Archive](https://www.johnstonsarchive.net/astro/asteroidpairs.html).

## Where the 131 come from

Each of 370,184 asteroids of the inner belt (inside 2.5 times the Earth's distance, seen in three years or more) was followed for 120 years back and forward with the four giant planets, and its path was averaged. Two bodies count as a pair if their share of luck is below 1 in 100,000 and no third body belongs to them. That gave 449 pairs. Of these 311 stand in a published list of broken pairs, 5 share one body with a listed pair and 2 hold a number we couldn't resolve. The other 131 are the ones here.

The copy of the orbit list that we used gives wrong numbers to some asteroids above 620,000. We repaired them. As a check we looked up all pairs in a separate catalog by Nesvorný and others: for the 97 pairs with both bodies there the brightness agrees within 0.4 magnitudes.

**Beyond 2.5 times the Earth's distance** the same search found only 30 of 100 published pairs. We had asked for 45, so we stopped there and name nothing.

## The rule of the second program, fixed before it saw a pair of ours

Both bodies are followed for 299,800 years each way with the Sun and eight planets. Their paths are averaged over 2,000 years. The difference D contains the size, the shape and the direction of the paths, but not where on them the bodies stand.

- **Yes:** D gets below 6.2 meters per second, and to at most 0.9 of its value today.
- **Can't tell:** below 6.2 without getting closer than that, or between 6.2 and 10 while getting closer.
- **No:** everything else.

| Practice | "Yes" in the past | "Yes" in the future |
|---|--:|--:|
| 200 unrelated pairs, used to choose the rule | 9.5 in 100 | 8 in 100 |
| 200 invented broken pairs, not used to choose the rule | 95 in 100 | 12 in 100 |

It wrote the rule down at 10:28 UTC on 29 December 2026 and opened the pairs at 10:38 UTC.

## Marks, fixed before

| Mark | Outcome |
|---|---|
| "Yes, past" at least 25 points more often for ours than for the chance pairs | passed: 45.0 against 13.0 in 100 |
| "Yes, past" for at most 15 in 100 of the chance pairs | passed: 13.0 |

"Probably two pieces of one body" was fixed before, too: share of luck below 1 in 100,000, at least twice as close in the past as in the future by the first program, and "yes" by the second. The same rule turned around in time came after the comparison.

## Without the pairs that others had listed as close

| Pairs | Number | "Meet in the past", ours and by chance | More than by chance (range) | Named |
|---|--:|--:|--:|--:|
| All | 131 | 59 and 17 | 42 (30 to 54) | 48 |
| Without AstDyS's list | 107 | 50 and 13 | 37 (26 to 48) | 40 |
| Without Erich Hixson's table, too | 77 | 33 and 10 | 23 (13 to 33) | 24 |

The second and third line were counted after the test. The ranges come from pairs drawn anew and can move by one with the dice.

## What others had, compared by name on 29 December 2026

- **Lists of broken pairs without any of the 131:** Johnston's Archive (367 pairs), Eliška Honsová's thesis ([6,875 pairs](https://www.physics.muni.cz/~ehonsova/pairs.txt), Brno 2025), the young families of [Nesvorný and others 2026](https://arxiv.org/abs/2602.20382), [Alessandro Odasso's blog](https://odassoastro.blogspot.com/), a [note by Kerem Dilker](https://doi.org/10.5281/zenodo.25730983), Kyrylenko and others [2021](https://doi.org/10.1051/0004-6361/202140365) and [2024](https://doi.org/10.1051/0004-6361/202450725), [Rosaev and Plavalová 2022](https://doi.org/10.1017/S1743921321001320).
- **AstDyS:** 24 of the 131.
- **Skydex:** we searched all texts and tables for the names of the 262 bodies. Erich Hixson's `screen.csv` holds 36 of the pairs. Hixson followed all 1,700 pairs back 25,000 years. Of our 36 only 124272 and 2015 HN345 pass the mark set there (within 7,000 kilometers, at no more than 0.25 meters per second): 2,600 kilometers, 0.06 meters per second. Hixson's entry claims nothing about the other 35. Eric Zhong's comparison tables for the six bodies near Brundibar hold five more pairs as members of loose groups of six (834649, there under its older name 2010 RQ151, with 2008 UY261, 26288 with 479462, 380216 with 2022 UX58, 222439 with 2017 OM50, and 211600 with 2012 GM45). These groups serve only for comparison there.
- **Not compared:** 50 pairs of Kyrylenko and others 2026 (no names), and Kuznetsov and others 2020 (Solar System Research; we couldn't open the text).

## What the program doesn't calculate again

It starts from the answers in the tables. The search for pairs, the chance pairs, the paths themselves, the practice and the comparison with other lists aren't in it.

## Data

Orbits: Minor Planet Center (International Astronomical Union), list of 21 November 2025, through the table service of the German Astrophysical Virtual Observatory (dc.g-vo.org, table `mpc.mpcorb`). Close neighbors: AstDyS, University of Pisa and SpaceDyS. Published pairs: Wm. Robert Johnston. Catalog of averaged paths: David Nesvorný and others ([arXiv 2407.18221](https://arxiv.org/abs/2407.18221)). Our tables: CC BY 4.0.

Made with AI agents. No journal has reviewed it.
