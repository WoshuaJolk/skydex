# SPHEREx J172654.9-341118 and ten glows that fell away: what each file is

`python3 recount.py` (plain Python 3, no packages, no web) counts the numbers of the entry again from the tables here.

| File | What it holds |
|---|---|
| light.csv | All 258 SPHEREx measurements of the candidate, 18 August 2025 to 22 September 2026: visit, date (UTC), mjd (day count of astronomers), detector, color in micrometers, light and error in millijansky (mJy) |
| lines.csv | Light in the three lines on three visits, divided by the part of the line that the filter let through |
| dots.csv | Are the dots shaped like stars? Share of the light in the brightest pixel, the same for stars placed alike in their pixel, chi-square (smaller fits better) for a star and for one bright pixel, name of the public picture |
| line-shift.csv | The program's fit of the candidate with the lines at their usual place and moved by 0.006 and 0.012 micrometers. A smaller misfit is better |
| glows.csv | All 53 clear glows: 44 of the main search, 9 of the practice sky. Place (J2000, degrees), what the lists say, whether it changes, whether the program calls it new since 2010, how far the fit moved the lines, what became of the eleven that stood in no list at first |
| glow-visits.csv | Their light on each visit, in the stronger of the two lines that could be measured there. `middle_day` is the middle of the visit, not the day of one picture |
| repeat.csv | The 42 answers of the measurement without names. An empty light means: no picture near the top of the line |
| counts.csv, tests.csv, planted.csv | Outcome of all 898 spots, of the four tests in both rounds, and of the artificial glows |
| other-telescopes.csv | Spitzer 2005/2006 and the radio survey VLASS |

## Two sets of numbers for the candidate

- **The fixed rule** fits all colors of a visit together: 15.2 ± 3.6, 74.1 ± 8.5 and 25.0 ± 4.0 mJy at magnesium (number 0764). It gave the word "grows". It moved the lines by -0.012 micrometers, the most it may. Of the 53 glows only this one and 0675, an error of measurement, end there, and 50 stay within 0.006. Unmoved, the fit gives 12 ± 3, 108 ± 22 and 46 ± 10 and is about as good. The rise is 4 to 5 times its error either way (10% added to each error, as the rule asks). In the moved fit the picture of 22 March lets through 1% of magnesium and 75% of argon, so its light would be argon, with 47 ± 9 mJy in March and 40 ± 9 in August 2026.
- **lines.csv** takes single pictures and leaves the lines at their usual place: 18.4 ± 4.3, 115.5 ± 12.9 and 38.3 ± 14.0. It was made after the rule had spoken and describes only. The errors are the scatter of those of 60 random places nearby that are as faint as this one. `recount.py` finds the values again to within 0.5 mJy, but not these errors, because the 60 places aren't here.

A picture counts for a line if its filter lets at least 0.45 of the line through. That share is exp(-0.5 × (|color - line| / 0.0145)^3.07), measured on 72 steady nebulae, with magnesium at 4.4859, argon at 4.5282 and hydrogen at 4.0523 micrometers. The picture of 22 March 2026 lets 0.37 through, so it isn't in the table and is told separately (84 ± 13, the picture's own error).

"Beside the lines" in the entry is the mean of the pictures between 3.8 and 5.0 micrometers that lie more than 0.035 from every line, with an error from their scatter: 3.9 ± 0.8 mJy in August 2025 (25 pictures), -0.9 ± 0.9 in March 2026 (21) and -0.1 ± 1.2 in August 2026 (25). Of 60 places nearby one faded as much until March, none until August 2026 (2 and 6 others brightened as much). So the light in all colors of August 2025 is a hint that speaks for the outburst of a young star.

## The rule

1. **Spots.** In SPHEREx's color cube (first release, May 2025 to May 2026) the mean of 4.467, 4.500 and 4.533 micrometers has to stand above that of 4.405, 4.435, 4.566 and 4.600 by at least 2 mJy, 6 times the noise around, half of the star's own light and 3 times the scatter of the side colors. 623 fields of 1.8 degrees around the middle of the Milky Way.
2. **Out** goes what the list AllWISE of 2010 explains: a source within 9 arcseconds as bright as the extra light, a bright nebula, or the edge of a brighter star.
3. **Single pictures** (to October 2026). "Glow": a line of at least 4.5 times its error, 1.5 mJy and 0.3 times the level beside it on two visits, and three pictures that stand out. Or one visit with 6 errors that differs from another one, with the line in two pictures at least two hours apart.
4. **"Fades" or "grows":** the same line differs between two visits by a factor of 2 and by 3 errors, with 10% added to each error. Only visits with a picture near the top of the line count. So the 1.6 mJy of glow 0394 in September 2026 is no measured change, and the repeat calls that one steady.
5. **New since 2010:** nothing with a third of the expected light in AllWISE or in Spitzer's list, though both would have seen it.
6. **A missed nova** needs a glow that changes or is new, and no entry in any list. If the false changes to be expected are more than a fifth of the finds, it has to be new as well.

Test, marks and rule were fixed on 29 December 2026 before the main search was opened. Two tests failed at first, because our errors for bright nebulae were too large and the shape we assumed for the color filters was wrong. One repair was allowed and used, and the tests were done again on other places.

## Told for completeness

- **False changes:** the 0.4 comes from the 115 test nebulae. In the main search 1 of the 36 glows listed as something else seems to change as well, PN G283.4+01.1 (0529, "fades"). The repeat calls it steady (case 042). With both, 2 of 151, one would expect about 0.5. Glow 0675 "grows" by the rule and counted as new, too, so it met the strict rule by the program's words. A look at the pictures showed an error beside two very bright stars, and the repeat couldn't tell. So two false changes happened where 0.4 were expected. By chance that comes about 5 times in 100.
- **The other half:** the plan had a second part, 533 fields along the rest of the Milky Way's plane, allowed only after a find. A candidate isn't one, so it stays unsearched.
- **Hydrogen molecules** shine at 4.41 and 4.69 micrometers when a shock hits gas. The program finds -0.2 ± 1.3 mJy there.
- **The hydrogen dot of 28 August 2025**, looked at again after its word "can't tell" was known: with the neighboring stars of Spitzer's list in the fit, the star shape wins by 9.8 instead of 8.7. No other dot this bright came and went among 2,640 pixels of the same picture. That speaks for a real light, but it came late and changes no word.
- **Hydrogen, stricter rule:** more than one of 60 places nearby jumps as far as ours in each of the two hydrogen colors alone, one of them in both. By that rule the word is "no change". So the order a nova should show, first hydrogen and later magnesium, is only a hint.
- **"New since 2010"** worked badly: it called 18 of 32 listed nebulae new, because the list of 2010 leaves out much that its pictures show.
- **HASH**, the largest list of planetary nebulae, was asked only on the last day. It knows four of the eleven glows.
- **48 spots** show the line on one visit only. They are leads and aren't listed here. A second rule meant to sort them failed its own check.
- **Dust:** giant stars within 1.5 arcminutes have a color J-Ks of 3.65, which means about 17 magnitudes of dimming in visible light for something behind all of them.
- **Faint stars beside the place:** the VISTA survey VVV lists stars 1.2 and 1.9 arcseconds away with Ks 16.5 and 15.8 (its list VIRAC: 16.6 and 16.0). Together with others they add about 2.5 mJy at shorter colors.
- **The bright neighbor:** AllWISE J172654.42-341109.2 stands 10.3 arcseconds away, just outside the circle we measure in (9.8). It has magnitude 9.79 at 4.6 micrometers, about 21 mJy.
- **WISE 2014 to 2024:** the faintest tenth of the sources that AllWISE lists around the place has 6.1 mJy, and the glow would give 5.8 there. So WISE's silence speaks only against a brighter light.

## Not counted again here

The errors in lines.csv, the search itself, Spitzer, VLASS, Fermi and the dust. The pictures are public at IRSA and in NASA's store at Amazon.

## Data and thanks

SPHEREx is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, funded by NASA (first release and quick release 3). Also AllWISE and NEOWISE, Spitzer (GLIMPSE II) and 2MASS from IRSA, the Very Large Array Sky Survey (National Radio Astronomy Observatory, a facility of the U.S. National Science Foundation), Fermi's weekly flare lists, the VISTA survey VVV (ESO), VizieR and SIMBAD (CDS, Strasbourg), the Variable Star Index of the AAVSO, HASH (Parker and others 2016) and Koji Mukai's list of novae. Our tables, program, picture and text: CC BY 4.0.
