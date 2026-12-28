# 23 star tables on a wrong clock: files

**tables.csv**: the 23 tables, one row each.

- `catalog`, `files_at_vizier`, `rows_that_are_off`: which rows of which tables.
- `label_at_vizier`: name and explanation of the time column as VizieR gave them on 28 December 2026 (ranges of values left out).
- `days_to_add_by_the_label`, `hours_to_add_on_top`: for programs. Julian date = number in the table + days by the label + hours / 24. By our reading, not by the authors' word.
- `second_proof`: what shows the shift without the sun. `second_proof_foreseen_in_the_plan`: `no` if we allowed this kind only after the plan was fixed.
- `where_the_mistake_stands`: only in VizieR's label, in the paper itself, or not known.
- `other_rows_look_off_too`: rows of other telescopes in the same table look off, but without a second proof. Please check them before you use them.
- `counted_in_the_share`: whether the table is one of the 19 behind the share of 3.3 in 100.
- `times_checked`, `night_as_listed_percent`, `night_corrected_percent`: how many different times we checked and how many of 100 lie at night.

**times.csv**: 2,262 numbers from the time columns of these rows, at most 100 for each table and telescope group, evenly spread in time, with the place of the telescope. Only times, no brightness. They come from VizieR and belong to the authors of each table.

**sun_check.py** needs Python 3, nothing else.

- `python3 sun_check.py` recomputes the height of the sun for these times, the counts of the text and the share with its ranges. It ends with an error if a number doesn't fit.
- For your own table: `python3 sun_check.py mytable.csv --column HJD --add 2400000 --lon -70.73 --lat -29.26`. An example with a file from here: `python3 sun_check.py times.csv --column number_in_the_table --add 2400000 --lon -70.40 --lat -24.62 --only catalog=J/A+A/625/A151`. As labeled 0 of 100 times lie at night, with 12 hours all of them.
- With `--star RA DEC` it also asks whether the star was up. For J/other/RAA/9.1035 the sun alone allows 7 to 14 hours later or 8 to 14 earlier, with the star only 7 to 9 later.
- **The sun doesn't tell the direction.** After 12 hours forward and after 12 hours back it is night. So the program can't say whether to add or to take off. In `tables.csv` the sign of `hours_to_add_on_top` comes from the second proof.

**What the program doesn't recompute.** The second proofs, the counts of right catalogs (632 and 102) and how often the program notices a planted fault (75.1 and 80.4 of 100) are taken as given. It also doesn't search VizieR again. The sun's place is good to a few hundredths of a degree.

**The picture.** `clocks.webp` is our own drawing. It shows the 19 tables of the main search, from all their times. The four of the practice part aren't in it: J/A+A/668/A77, J/ApJ/905/7, J/ApJ/819/35 and J/AJ/155/31.

**Credits.** VizieR (CDS, Strasbourg, doi:10.26093/cds/vizier) and the authors of each table. Made with AI agents. List, program and picture CC BY 4.0.
