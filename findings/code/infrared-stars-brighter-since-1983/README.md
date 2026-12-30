# Which bright infrared stars were still faint in 1983? Files, rules and tests

`python3 check.py` counts the numbers of the entry again from these tables (plain Python, a second or two).

| File | What it holds |
|---|---|
| `listed-in-1983.csv` | The 21,810 stars that IRAS lists in 1983 with at least a fifth of their light of 2006/07 |
| `other-stars.csv` | The other 2,520 stars with everything the lists say about them |
| `nine.csv` | The nine that lit up |
| `exam.csv` | The tests before the search: planned mark and result. The last two columns came after the look: made-up rises that the map of 1983 alone brings back, and those that come through the last step, too |
| `known-rises.csv` | The known rises that another agent collected from papers for the test. Six count |
| `chart.csv` | The numbers in the chart. Of the 21,810 stars it has every thirtieth, except two above 300 janskys |
| `check.py` | Counts again. `--chart` writes `chart.csv` |
| `recount.py` | Makes the first two tables from the public lists. A second program, written apart from the search |
| `draw.py` | Draws the picture |

"Today" means 2006 and 2007. All brightnesses are in janskys: 12 micrometers for IRAS and WISE, 8.3 for MSX, 9 and 18 for AKARI.

- `listed-in-1983.csv`: `today` AKARI at 9 micrometers. `latitude` degrees from the Milky Way's middle line. `opened` 0 for the quarter of the sky where the method was built (galactic longitude 60 to 150). `two_beside` 1 if the last step finds two comparison stars there.
- `other-stars.csv`: `iras30`, `iras60`, `iras120` the brightest IRAS source within so many arcseconds, `msx15` the same for MSX. `asked_2010` 1 if the star passed the steps for 1983 or 1996. `kept_2010` 1 if WISE still shows it. For stars without a value at 9 micrometers the first net was wider, and step 2 was asked again with WISE's brightness. There a 0 in `kept_2010` means that the star failed step 2 then, not that WISE lacks it.
- `nine.csv`: `map_1983` the brightness measured in the map at the star's place. `iras_limit_1983` a limit from IRAS's own list. `counted_in_rate` which old map counts it for the rate.

## The rules

Fixed before three quarters of the sky were opened.

1. **Today's stars.** AKARI, 3 janskys or more at 9 micrometers, a single point without a listed neighbor. A source without a value at 9 micrometers comes in if it has one at 18 and WISE shows at least 3 janskys at 12.
2. **1983.** No source that IRAS measured within 120 arcseconds may have a fifth of today's light. All five lists count, the two lists of rejected sources included. There "measured" means: seen at 12 micrometers in at least one scan, or with three errors or more. If only sources count that these two lists rate as moderate or good, 242 of the 21,810 stars have no bright enough entry of 1983. The map itself must agree: brightness plus three errors below a fifth. Or IRAS lists the star itself, within 30 arcseconds, below a fifth, and the map agrees within two errors.
3. **1996.** MSX has sources on all four sides, but none within 15 arcseconds with a fifth of today's light, and IRAS measured nothing above half of today's light within 60 arcseconds. Only for stars with a value at 9 micrometers. A star has to pass step 2 or step 3.
4. **2010.** WISE shows at least a third of the light within 5 arcseconds, and there is a star in 2MASS or at 3.4 micrometers.
5. **Pictures.** For 1983: of up to eight IRAS stars of 1 jansky or more, 4 to 60 arcminutes away, at least two, and at least half, come out of the map within a factor of 2. For 1996: the place in MSX's own picture stays below a fifth.

**How a brightness is read from the map of 1983.** A round star image, 4.2 arcminutes wide, is fitted at the fixed place, together with a sloping background and the stars IRAS lists nearby. The error comes from the same fit at 36 places around it. In MSX's pictures the star image is 20 arcseconds wide.

## The tests before the opening

| Test | Mark | Result | Could it fail? |
|---|---|---|---|
| Known rises that pass | 5 of 6 | 5 | Yes in the step for 1983. Hardly later: the list has only stars that are bright for AKARI and WISE |
| Of these, among the three our plan did not name | 2 of 3 | 2 (V1280 Scorpii, V445 Puppis) | Yes |
| Made-up rises that come back, more than 10 degrees from the middle line | 85 in 100 | 95 | Yes |
| 5 to 10 degrees | 70 | 88 | Yes |
| Within 5 degrees | 80 | 97 | Yes |
| 400 steady IRAS stars: the map gives the listed brightness within a factor of 1.5 | 360 | 385 | Hardly: list and map come from the same satellite. It checks the program |
| Pictures of 1996: 30 stars, 30 empty places | 27 and 27 | 30 and 30 | Hardly: they were picked from MSX's own list. It checks the program |

- A made-up rise is a real brightness of today set at a place 10 arcminutes from its star, 500 in each of four zones. It was asked only of the old lists and maps, steps 2 and 3. Not of AKARI, WISE or step 5.
- **Within 5 degrees the 97 holds for stars that lit up after 1996.** For those that lit up between 1983 and 1996 only step 2 can help, and there 243 of 500 come back at 2 to 5 degrees and 69 of 500 within 2, together 31 in 100. These numbers stood in the test's output before the opening, without a mark. 12,568 of the 24,330 stars lie within 5 degrees. At our own rate, 0.35 a year there, four or five stars should have lit up in the 13 years. We found two, V2494 Cygni and V583 Cassiopeiae.
- Step 5 wants two comparison stars. Beyond 10 degrees 34 of 100 stars in the opened sky don't have them. So there the whole way lets through at most 63 in 100. `check.py` counts this. Step 5 also wants the map to show the comparison stars at the right brightness. With that 54 in 100 made-up rises come through beyond 10 degrees and 85 at 5 to 10. For this count, made after the look, the bright star from which the place was made (10 arcminutes away) may not serve as a comparison star, because a star that really lights up doesn't have such a neighbor. If it is let in, 77 and 87 come out, which is too good.
- The sixth known rise is the merger OGLE-2002-BLG-360. AKARI has no value for it at 9 micrometers, and the map of 1983 isn't sharp enough in that crowd.

## The nine

For V838 Monocerotis and FG Sagittae the limit of 1983 is IRAS's own. For the others marked "below" it is the map's brightness plus three errors (a value below zero counts as zero).

- **DZ Crucis** counts through 1996 only. At its place the map of 1983 gives 1.06 ± 0.39, so at most 2.2 janskys. The star passed step 2 because the program took a source 23 arcseconds away (0.34 janskys, on a list of rejected sources) for the star itself.
- **V583 Cassiopeiae** rose 5.2 times from 12 micrometers in 1983 to 9 in 2006, and 4.3 times from 12 to 12. IRAS lists it below a fifth (0.95, a fifth is 0.99). The map gives 1.04 ± 0.40, too noisy to say. Our plan allowed the words "lit up since 1983" only where older light shows that a star wasn't bright before, because giants with soot can fade for some years and come back. For this star we have no older infrared light.
- **V445 Puppis** has no value at 9 micrometers. Its brightness of today is WISE's of 2010.
- **WISE J180956.27-330500.2** is WISE J1810-3305 in the paper that describes it.

## The rate

Within 5 degrees of the middle line the stars that rose since 1996 count (10 years), farther out those that rose since 1983 (23.5 years). That gives three and three. The other three don't pass the step for 1996.

- Share that comes back near the line: 0.97 (made-up rises) × 0.895 (stars without a listed neighbor) × 0.98 (gaps of WISE and AKARI) = 0.85. Farther out: 0.85 (made-up rises at 5 to 10 degrees, the last step included) × 0.895 × 0.98 = 0.75. All three stars there lie 6 to 8 degrees from the line. None was counted beyond 10 degrees, so the lower share there doesn't enter.
- 3 / 0.85 / 10 + 3 / 0.75 / 23.5 = 0.52 a year. The range, 0.24 to 1.2, holds 95 in 100 draws of the two counts (gamma distribution, count plus one half). It covers only the luck of small numbers.
- **This way of putting the rate together was written after the opening.** The plan only said that 1983 and 1996 are counted apart.
- **AKARI's gaps** aren't in it, though the plan had promised that. Near the galaxy's center AKARI's list lacks a third of the bright sources. Three of the six stars lie in that direction. With the shares of [our entry on these gaps](https://skydex.org/akari-list-gaps-milky-way-center) (28 and 34 in 100) the rate would be 0.63. Those shares were measured within 6 degrees of the middle line, and two of the three stars lie at 6.6.
- **V445 Puppis** rose in 2000 but has no value at 9 micrometers, so step 3 can't count it. With it the rate would be 0.64. Without DZ Crucis it is 0.41.
- **Delta Scorpii** rose 5.0 times and fell only because one comparison star was there, not two. With it, and the share of the old lists and maps (0.95), the rate would be 0.57.
- **All three losses together** give 0.80 a year. This sum was made after the look, too.
- **It counts only stars that keep glowing.** A star that lit up after 1983 and had faded by 2006 or 2010 isn't in the number, so for novae it is too low.

## The stars we can't tell

| | With a value at 9 micrometers | Without |
|---|--:|--:|
| Stars | 22,613 | 1,717 |
| IRAS lists them in 1983 with at least a fifth of today's light | 21,810 | 1,615 |
| Only MSX lists them that bright, in 1996 | 707 | 90 |
| Lit up | 8 | 1 |
| WISE shows less than a third of the light in 2010, or nothing | 36 | |
| IRAS lists something 30 to 60 arcseconds away | 40 | |
| Can't tell for other reasons | 12 | 11 |

- The 36 are mostly single AKARI values that no other satellite supports. One is a real rise, V1047 Centauri, a dusty nova of 2005 that had faded by 2010. One is Alpha Centauri, which moves so fast that WISE lists it beside its old place. One is the planet Saturn.
- Of the 12, six are near neighbors of the Sun that moved out of their old places, three are young stars in dense clouds, one is Delta Scorpii, and beside two IRAS lists something 60 to 120 arcseconds away.
- Of the 11, one is OGLE-2002-BLG-360. The other ten lie in crowded places or bright gas clouds.

**The 797 that only MSX lists.** They count as "already there" because of 1996. For 1983 nothing is shown: IRAS lists nothing as bright within 30 arcseconds. If one of them lit up between 1983 and 1996, we didn't notice.

## What went differently

- Before the plan was fixed, the agent who had collected the known rises remarked that hot dust is weak at 18 micrometers. We then let in stars with any value there. No star was named.
- After the opening the server with WISE's lists broke down. We took both lists whole from NASA's archive IRSA. The rules stayed.
- Building the method: a quarter of the sky. It holds three of the nine (FG Sagittae, V2494 Cygni, V583 Cassiopeiae). Five more were on the list of known rises. Only DZ Crucis came out without any help.

## Where the lists come from

VizieR: AKARI/IRC II/297, IRAS Point Source Catalog II/125 and Faint Source Catalog II/156A, MSX6C V/114. IRSA: the two IRAS lists of rejected sources, the IRAS small structures, WISE All-Sky and AllWISE (brighter than magnitude 3.8 at 12 micrometers). `recount.py` names the files and columns it reads. The map of 1983 is IRIS at 12 micrometers from CADE in Toulouse, with holes left blank.

Our tables and the picture: CC BY 4.0. The programs: Apache 2.0.

Made with AI agents. No journal has reviewed it.
