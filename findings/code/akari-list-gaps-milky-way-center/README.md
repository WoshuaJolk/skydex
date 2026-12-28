# Files

`python3 numbers.py` recounts the shares, their ranges, the four strips next to the center, the patches and the comparison with WISE. It needs no packages and takes a few seconds. It starts from `sources.csv`, `strips.csv` and counts printed in the entry. It doesn't repeat the match of the lists.

**Not recalculated here:** the numbers of rows and sources before the last step (328,933, 844,649, 45,581, 36,765), the 62% of the neighbors, the strangers, the invented losses, and the second program's count.

- `sources.csv`: the 11,611 bright MSX sources that were checked. Galactic longitude and latitude are cut to 0.01 degrees. `in_akari` is 0 if the source is missing in AKARI's list. The file doesn't say which 13 of them WISE lacks, too.
- `strips.csv`: 36 strips of 10 degrees of Galactic longitude. `bright_msx_sources`: sources of 1996 that AKARI's list would show even at a tenth of their light. `not_in_akari`: those of them that it doesn't have. `faintest_checked_jy`: the faintest one of the strip. `fainter_tenth_below_jy`: a tenth of the strip's sources are fainter than this.

**The rules in full**
1. MSX sources with quality 4 at 8.3 microns (band A), at least two sightings, a good fit to a point, brighter than 1 Jy. The plan had 0.5 Jy and a rule that raises it to 1 Jy if too few invented sources can be counted. That happened.
2. Color: the light at 14.65 microns is at most 1.3 times, that at 21.3 microns at most 1.0 times that of band A, where measured well.
3. Neighbors: no other MSX source with 0.3 times the light within 60 arcseconds, none above 100 Jy within 10 arcminutes.
4. Scale: the middle ratio of AKARI's 9 microns to MSX's 8.3 microns for sources that match within 5 arcseconds. The middle 68% agree within 0.89 to 1.21, and 0.5% differ by more than four times.
5. Depth of AKARI's list in 36 strips and three zones (less than 1, 1 to 3, more than 3 degrees from the plane): the brighter of two values. One is where AKARI's own counts turn over. The other is where MSX sources begin to be found less often.
6. A source is countable if a tenth of its light is above that depth. It is missing if all AKARI sources within 12 arcseconds together have less than a tenth of the expected light and none has a tenth at 18 microns.
7. WISE: 12 micron light from the main and the reject list. The color ratio (0.775) and the distance (7.2 arcseconds) were set on half of the steady sources and tested on the other half.

**The patches.** For each source within 20 degrees of the center `numbers.py` looks for the nearest other checked source. For the wider ranges it draws whole cells of 2 by 2 degrees by lot, 40,000 times, with a fixed random seed. Other seeds change the limits by less than 0.1 points. This was worked out after everything else.

**The first step, the search for eruptions of 1996.** 45% of invented eruptions above 1 Jy came through (30% asked). Of six known eruptions of those years MSX lists none above 0.15 Jy, so they could not show that the search works. The first start of the count failed, because a screen log overwrote a small file of the program. The tests were repeated with the same result before anything was counted. The three plans were fixed on our own computer, each before its data were asked for, but published only afterwards. The second and third plan were made after the result before them was known.

**The last step.** All three steady sources that the picture test missed have 16 to 18 Jy. All 16 below 8 Jy were seen. We didn't repair the rule, because a rule repaired after a look at the result proves nothing. Whoever wants to go on: use pictures only below 8 Jy, or fit the wings of brighter sources, and test it on fresh steady sources first.

Data: MSX6C (Egan and others 2003), AKARI/IRC (Ishihara and others 2010), AllWISE. Table and text: CC BY 4.0. Program: Apache 2.0.
