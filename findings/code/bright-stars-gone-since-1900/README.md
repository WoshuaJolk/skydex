# Files

`python3 numbers.py` needs no packages. It recalculates the two limits and the way from 242 to 76, and counts the three tables. It doesn't repeat the comparison with the sky or any of the tests. Those numbers are copied from our records.

**`wrong-digits.csv`**, 12,219 lights of AC 2000.2 that very probably belong to a star one exact step away:
- `ac2000`: number in the catalog (VizieR I/275)
- `step`: arcseconds, before the small correction for each observatory (0.98 to 1.0)
- `dir`: N means that the light lies north of its star. So from the light you find the star by going south. The step follows the grid of the plate, which is tilted a little against north. At 300 arcseconds the star can stand 12 arcseconds or more to the side, most of all near the poles
- `gaia_dr3`: the star it points to
- `date`: `o` the star's own entry has another date, which speaks for a slip. `m` its date is a mean of several plates, `n` it has no entry of its own. For `m` and `n` the date can't say anything
- `chance`: how many of 100 such rows are chance neighbors

Left out are 1,566 rows that are only possible: chance above 20 in 100, two stars that fit, or the same date.

**`explained.csv`**, 145 entries that had seemed to be missing: number, blue magnitude, year, plates, how far the plates disagree, what became of it, the star of today and its distance. The brightest ones were a separate step: nine are so bright that Gaia leaves them out (Aldebaran, Fomalhaut, Alhena, Nunki, Gacrux, Peacock, Almach, both stars of alpha Centauri), five had moved (61 Cygni, Groombridge 1830, HIP 105090, HIP 12114, HIP 63738), four stand 5 to 11 arcseconds beside their place (xi Bootis among them), and two are ordinary stars next to a brighter one. These 20 and SAO 244567 are not in the table. With its 145 rows they make the 166.

**`caught-in-eruption.csv`**, 30 known erupting stars with a light of a single old plate within 1.5 arcseconds. 18 were bright on the plate. At 10 the star is less than 2 magnitudes fainter today, one stands in a cluster core, and for one the listed place comes from this catalog. By chance about 0.1 matches are expected. `plate_B` can be off by half a magnitude or more. Noted before by others: DM Geminorum (Turner 1903), CW Monocerotis and BF Arae (Kato and others 2003).

**Two slips of our own, repaired:** SAO 244567 stood unnoticed on our list, because the list of variable stars gives it a change of 1.95 magnitudes and we had asked for 2. The rule for the bright phases was changed once before the search, because its first form lost half of the known stars. The old form would have met the chance test (1.6).

**The two limits.** The one for 167,000 also takes off the 1.4 in 100 entries that get a cause by chance. The one for 128,000 doesn't; with it, it would be 126,000.

**Tests that aren't in the entry's table.** First comparison: 148 of 149 fast stars noticed as gone with their motion switched off, 146 of 149 explained with it, 0.84 in 100 invented losses hidden by a chance star. The brightest entries: 40 of 40 ordinary ones found, 47 of 50 spoiled ones given the right cause, 1 of 340 invented places explained. Its program had a fault that was found only after the pictures had been read. German plates: 53 of 100 ordinary stars get an answer (mark 40). Bright phases: 1 of 194 ordinary faint stars passes (mark 2), 32 of 60 rare dwarf novae pass (mark 24). An asteroid fits by chance at 0 of 60 invented places.

**The 76 open places aren't here on purpose.** At 27 of them no fitting star stands today, although the plates agree within an arcsecond. Chance explains one to nine of these 27.

Data: AC 2000.2 (Urban and others), Gaia (ESA), VSX (AAVSO), APPLAUSE, DASCH. Tables and programs: CC BY 4.0.
