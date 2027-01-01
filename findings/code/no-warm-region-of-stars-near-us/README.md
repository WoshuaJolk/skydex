# Tables and program for the search for a warm region of stars near the Sun

`python3 check.py` counts both searches again in a few seconds. It needs no packages and no network.

| File | What it holds |
|---|---|
| `balls-first.csv` | first count: the balls that are warmer than the stars in front and behind, by two errors each (282 of 79,467; only such balls can stand out). Place of the middle, stars inside, and the averages with their errors, in a million of the starlight |
| `stars-of-highest-balls.csv` | first count: the single stars of the warmest ball of each size and of the space in front and behind, each with its value and error |
| `warm-stars.csv` | second count: the 393 clearly warm stars, with place, color, brightness, how many errors they are too warm, and how likely such a star usually is to be warm |
| `balls-second.csv` | second count: the 4,001 balls with two or more warm stars (only such balls can stand out). Warm stars inside and in front and behind, and how many are usual there |
| `shuffled-skies.csv` | the highest ball of each of the 199 shuffled skies, one column for each count and size |
| `planted.csv` | every kind of planted region: size, distance, heat, share of the light, how many of 60 were found, and whether that was before or after the count |
| `space.csv` | how many balls could be judged, by distance |
| `groups.csv` | known answer of the first count: 215 known groups of stars with age and heat |
| `planted-by-second-agent.csv`, `planted-by-second-agent-sums.csv` | planted regions of a second agent, one line each, and the sums |

Distances in the tables are in parsecs (1 parsec = 3.26 light-years). The limits of distance "160, 330, 490, 815 light-years" are 50, 100, 150 and 250 parsecs. Radii of 33, 65 and 130 light-years are 10, 20 and 40 parsecs.

**What the program can't count again.** The star tables (215,594 and 87,475 stars, 21 megabytes) are too big to attach. So these are taken over as they are: the value of each star, the averages of all balls but the three warmest, the usual number of warm stars in a ball, the shuffled skies, the planted regions, the empty skies, the slopes, and the known answer of the second count. A second agent did count the main ones again from the star tables, with programs written anew (see below).

## The recipe

**Stars.** Gaia DR3, nearer than 333 parsecs, single by Gaia (RUWE below 1.4, no flag for a double star), within 1.2 magnitudes of the line of grown-up dwarf stars, Bp-Rp 0.6 to 3.6, Ks 5.5 to 10.2, one 2MASS partner, clean and not extended at 12 microns (W3) in AllWISE. 509,672 loaded, 215,594 good, 155,627 after the surroundings of 306 known young groups were taken out (two half-star radii, at least 10 parsecs, groups younger than 200 million years, Hunt and Reffert 2023). The second count also leaves out the band within 10 degrees of the Milky Way's middle line: 132,221.

**Value of a star.** Ks minus W3, less what dwarfs of that color give, less the running middle with brightness and then with distance, apart for north and south (2MASS had two telescopes). In units of the star's own scatter.

**First count.** Values are cut at 2.5 errors (radius 130: at 1), so that a few dusty stars can't make a ball warm. One smooth slope over the whole volume is taken off. A ball's height is its weighted average minus that of the stars in front and behind in the same cone (1.25 to 3 radii away), in errors. It counts only if the ball is warmer than each side alone by two errors. At least 10 stars inside, 6 in front, 6 behind.

**Second count.** A star is clearly warm from 5 errors on. Usual number: a smooth curve with brightness and distance (five numbers for the whole sky), corrected by what is met in front and behind, where the curve has the weight of two warm stars. Height: minus the logarithm of the chance of so many warm stars (negative binomial).

**Mark.** Within patches of sky of 5 degrees all values are moved along in distance, 199 times. That keeps what is uneven on the sky (clouds, crowding, depth of the pictures) and destroys places in space. A ball has to beat the highest ball of all 199. In the second count the warm stars of the ball itself are first replaced by lot, or a crowd would raise its own mark.

**Heat.** A star that gives back 1 in 1,000 of its light at 300 kelvin is about 49% brighter at 12 microns if it is like the Sun; 3 in 10,000 make 15%. Of the same heat next to nothing falls into the reference light Ks (less than 1 part in a million). With WISE's real filter in place of the study's simple box the star grows 9% more at 300 kelvin and a third more at 150. So the planted heat was on the careful side.

## Every test

**First count**

| Test | Mark | Outcome |
|---|---|---|
| Planted, radius 65, 1 in 10,000 | 54 of 60 in each range of distance | 45, 57, 56, 29: **missed** nearer than 160 and farther than 490 light-years |
| Planted, radius 130, 1 in 20,000 | 54 of 60, from 160 to 490 light-years | 51, 58: **missed** from 160 to 330 |
| Empty skies | 18 of 20 without a ball above the mark | 20 |
| Slopes as metals and dust make them, put in | at most 2 of 20 skies with a false ball, for each size | 0, 0 and 1 |
| 87 groups younger than 50 million years, together | 5 errors above zero, above all shuffled skies, 190 of these within 3 errors | 6.3 ± 1.2 in a million, 5.1 errors, highest shuffled sky 3.4, 193 within 3. **Narrow.** The shuffled skies scatter by 1.2 errors, so it is rather 4.5 |
| 22 groups older than 500 million years | not warm | -3.7 ± 2.3 |
| Balls that are too cold, opened first | none above the mark | 5.00, 5.42 and 3.71: none |

**Second count, first try.** Its count was never run.

| Test | Mark | Outcome |
|---|---|---|
| Planted, radius 130, one star in five, 1 in 1,000 | 54 of 60 | 60, 59, 59. Done honestly (see below) 62 of 90 |
| Planted, radius 65, one in five, 3 in 1,000 | 51 of 60 | 60, 58, 56. Done honestly 65 of 90 |
| Empty skies | 18 of 20 | 20 |
| 30 groups younger than 20 million years | 3 times as many warm stars as usual, and more than in any shuffled sky | 17 where 9.8 are usual, highest shuffled sky 17: **both parts missed** |

**Second count, second and last try**

| Test | Mark | Outcome |
|---|---|---|
| Planted, radius 130, one in five, 1 in 1,000 | 51 of 60 in each range | 60, 59, 58 |
| Planted, radius 65, one in five, 3 in 1,000 | 48 of 60, nearer than 490 light-years | 60, 56, 57 (farther, without a mark: 49) |
| One star in ten, radius 130, 1 in 1,000 | none | 60, 55, 55 |
| False finds far from a planted region | none | 3 in 600 skies |
| Empty skies | 57 of 60 | 59 |
| The 30 young groups, on a list of brighter stars that the count doesn't use | more warm stars than in any of 199 shuffled skies | 126 of 1,031, highest shuffled sky 62. This test could hardly fail |
| Are known groups recognized as stars that move together? | 7 of 10 | 4: **missed**. It would have told a young group from strangers if a ball had stood out |
| Does the smooth curve fit? | chance at least 1 in 100 | 3 in 100. **Narrow** |

## Changes

1. **First count:** the program didn't print the highest shuffled sum of the young groups, which a mark needs. A small extra program repeats the run and prints it. The last 15 of 192 pieces of stars came from MAST and IRSA, because NOIRLab's service failed. On one piece loaded both ways all 3,203 stars and values were the same.
2. **Regions planted after the first count,** with the same program: 2 and 3 in 10,000, every second star, every fifth star with more heat. They are marked in `planted.csv`.
3. **Between the two tries of the second count:** the known answer moved to a list of brighter stars, because the count's own list leaves out 73 of the 77 warm stars near the young groups. The usual number now comes from a smooth curve instead of a running mean, which a crowd lifts. The mark comes from skies without the ball's own warm stars. The usual rate got the weight of two warm stars instead of half a star. The marks for planted regions were set anew (51 and 48 of 60 instead of 54 and 51). A reader had found the fault by asking for a harder rehearsal. Nobody had run the count on the real sky.

## Could the search fool itself? A second agent's own count

This agent had read the results first. The programs were written anew from the star tables: other grid, other patches (in galactic coordinates), other random numbers.

| | The study | The second agent |
|---|---|---|
| Stars | 155,627 and 132,221, of them 393 clearly warm | the same |
| First count, radius 33 | 4.38, 186 of 199 shuffled skies as high | 4.84, 178 of 199 |
| First count, radius 65 | 5.41, 61 of 199 | 6.64, 5 of 199 |
| First count, radius 130 | 2.89, 195 of 199 | 3.53, 122 of 199 |
| Second count, radius 65 | 6 warm of 163, 64 of 199 | 3 warm of 27, 0.1 usual, 90 of 199 |
| Second count, radius 130 | 15 warm of 1,511, 7 of 199 | 7 warm of 326, 0.5 usual, 14 of 199 |
| Space judged, first count, radius 65 | 57% | 76%, with a ball at every place of the grid. The study set one only where a star stood near its middle |
| Space judged, second count | 84% and 69% | 84% and 68% |
| Known answer of the second count | 126 warm stars, highest shuffled sky 62 | 126, highest 76 |

- **Does a real region raise its own mark?** Yes. In the real count the shuffled skies hold the region, too, moved along in distance. The study's planted regions of the first count were measured against a mark from skies without the region. Of the second agent's 300 regions 284 passed their own mark and 286 the mark from skies without them.
- **Is a warm region taken away as if it were a fault?** Hardly. All regions were put in before the calibration, and the calibration was then repeated. The study repeats the middles with brightness and distance and the slope. The second agent repeated the color curve and the size of the errors, too. Of the planted heat 0.94 to 1.03 was left.
- **One sky or many?** The study planted all regions of one size into one shuffled sky for the first count (239 of 240), and into a second one afterwards (239 of 240). The second agent took a new sky for each region and found 155 of 160. An earlier run without own marks, nearer than 160 light-years, gave 54 of 60. So "about 95 in 100" is safer than "239 of 240".
- **Regions anywhere.** Dropped evenly into the space, judged or not, 105 of 150 were found in the first count (radius 65, 3 in 10,000, nearer than 815 light-years) and 183 of 200 in the second (radius 130, one star in five, 1 in 1,000, 160 to 815 light-years). That is more than 57% and 81%: a region whose middle can't be judged often reaches into a ball that can. So both shares are on the careful side.
- **Where the grid lies.** With five positions of the grid the warmest ball of radius 65 reached 5.3, 5.6, 5.8, 6.0 and 6.6 errors. As high were 68, 34, 21 and 9 of 99 shuffled skies and 5 of 199. Three of the five, and the study's own, lie at nearly the same place, right ascension 135 to 137 and declination -48 to -50 degrees, 720 to 760 light-years away, in the band of the Milky Way. An earlier reader with 60,000 random middles got 6.3 and 3 of 99. All stay below their marks.
- **What is uneven in the sky** stays in the shuffled skies, as the plan wants. The price: the values scatter more near the Milky Way, so the mark is made there and is stricter than needed elsewhere.
- **The heat** was checked with WISE's real filter (see "Heat" above).
- **The curve of usual warm stars.** With a sixth number (the square of the logarithm of the distance) the two most crowded balls of the second agent stay the same, 99 and 17 of 199.

## Other temperatures and shares

**First count,** radius 65, every star, found of 60, near to far: at 150 kelvin 57, 60, 60 and 59 with 1 in 1,000 of the light; at 600 kelvin 24, 52, 40 and 8 with 1 in 10,000; at 100 kelvin 4, 19, 10 and 0 with 1 in 1,000. If every second star gives back 6 in 10,000: 40, 58, 52 and 27. If every fifth star gives back 5 in 1,000: 1, 2, 1 and 0. Radius 33, every star, 3 in 10,000: 55, 44 and 27. More in `planted.csv`.

**Second count,** radius 130, one star in five, 1 in 1,000, found of 100, from 160 to 330, to 490 and to 815 light-years. An earlier reader's test with a program of their own; only 300 kelvin was part of the plan:

| Heat, kelvin | Found |
|---|---|
| 1,000 | 70, 60, 20 |
| 600 | 100, 97, 97 |
| 300 | 99, 96, 94 |
| 200 | 97, 87, 92 |
| 150 | 88, 77, 43 |
| 120 | 0, 0, 0 |

The plan had said that only heat below about 120 kelvin escapes. That was too good. With WISE's real filter the cold rows would come out somewhat better.

## Warmest and most crowded balls

| Count | Radius, light-years | Right ascension, declination (degrees) | Distance, light-years | |
|---|---|---|---|---|
| First | 33 | 301.9, 37.6 | 442 | 13 stars |
| First | 65 | 136.3, -49.9 | 734 | 46 stars |
| First | 130 | 258.2, 15.3 | 474 | 1,172 stars |
| Second | 65 | 232.9, 8.2 | 409 | 6 warm of 163, 0.4 usual |
| Second | 130 | 243.2, 9.6 | 357 | 15 warm of 1,511, 2.4 usual |

The last two are the same crowd: all 6 warm stars are among the 15. All lie below the mark, so we didn't follow them.

## With the young groups left in

Nothing passes there, either. First count, 215,594 stars: 5.88, 5.61 and 2.80 against marks of 7.55, 7.50 and 5.14; the warmest ball of radius 65 holds the Pleiades. Second count, 179,430 stars: 11 and 74 of 199 shuffled skies reach as high.

## Credits

Stars: ESA's mission Gaia, data release 3 (Gaia DPAC). 2MASS (University of Massachusetts, IPAC/Caltech, NASA, NSF). AllWISE (University of California Los Angeles, Jet Propulsion Laboratory, NASA). Groups of stars: Hunt and Reffert 2023, arXiv 2303.13424. Colors and total light of dwarfs: Pecaut and Mamajek 2013.

Tables, picture and text: CC BY 4.0. Program: Apache-2.0.

AI agents of one model made and checked this. No astronomer has checked it.
