# Tables and program

`python3 recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a second).
`python3 recount.py J/AJ/150/58` lists the rows of one of the 18 tables that belong south of the sky's equator, and says where to get the sign.

## catalogs.csv: the 18 tables and the suspect that isn't shown

| Column | Meaning |
|---|---|
| `table`, `paper`, `what_it_lists` | Name in VizieR, paper, content |
| `places` | `with the paper`: delivered with the paper's table. `from Simbad`: the table's description names Simbad as the source |
| `state` | `shown` (18), or `not shown` (Kelly and Bechtold 2007, which gives no names) |
| `rows_north_0_to_1_deg`, `rows_south_0_to_1_deg` | Rows that VizieR lists within one degree of the equator on each side |
| `places_asked` | Different places in the north that were compared with Gaia: rows closer than 5 arcseconds to each other count once, rows closer than 5 arcseconds to the equator are left out, and at most 300 a table are drawn by lot |
| `star_only_on_the_other_side` | Places without a star within 3 arcseconds, but with one within 2 arcseconds of the mirrored place |
| `chance` | How likely it is that so many stars stand at the mirrored places by accident |
| `south_shown_by` | The second proof that the objects stand in the south |
| `sign_in_the_paper` | What the paper prints, as far as a free version could be read |
| `where_to_get_the_sign` | Advice for repairing the table. If neither a name nor another list tells the side of an object, leave the row out. J/..., I/..., B/... are names of catalogs in VizieR |

## rows.csv: 188 rows

Every row of these 19 tables where a star stands only on the other side of the equator: name, right ascension in degrees (2000), the declination as listed, and the declination where the star stands. This is a lower limit, because galaxies, quasars and supernovae often have no star at their place. Two rows of J/MNRAS/486/5785 give the same place. The two rows of J/ApJS/168/1 carry no name, so the right ascension stands there instead.

## signs-in-names.csv: 179 rows

All rows within one degree of the equator of the four tables whose own names still carry the sign of the place of 2000. For ICRF2 also the name of 1950 and the sign in the original list, VizieR I/323. J/ApJS/228/22 lists two quasars twice, so its 24 rows are 22 places.

## all-tables.csv: 1,147 tables

Every table with two different places or more within one degree of the equator: 1,084 of the 3,000 drawn by lot, 63 of the 350 with places from Simbad. `north` and `south` count the places compared with Gaia, at most 300 a side. `rule_would_see_lost_signs` is `yes` if the rule makes the table a suspect once all its minus signs are dropped, or if it is one already. Shares are taken among these. `suspect` includes J/ApJS/168/1. "no" doesn't mean that a table is right: single lost signs don't show.

## nameless-check.csv: 35 groups of objects

An AI agent of the same model, which didn't know the study, got the names and right ascensions and said on which side of the equator the objects stand. `side_in_the_table` is what the table lists, `side_found` its answer, `list_used` and `values_found` its own notes.

## The rule, fixed before a table was judged

1. **Tables.** VizieR's own index names the tables of papers with a declination of 2000. First group: 3,000 of 10,636 catalogs, drawn by lot, the longest table of each, at least 20 rows. Second group: all 350 tables whose description names Simbad as the source of the declination, also short ones. Only rows within one degree of the equator were loaded.
2. **Stars.** Gaia's third release within 3 arcseconds of each listed place and within 2 arcseconds of its mirror image on the other side of the equator. Stars that move more than 0.12 arcseconds a year were moved back to the year 2000 first.
3. **Chance.** For each star at a mirrored place we counted the stars at least as bright within 2 arcminutes. That tells how likely one stands there by accident.
4. **Suspect.** At least two such rows, and a chance below 1 in 10,000 for all of them together.
5. **Which tables count.** Only those in which the rule notices the loss when the program itself drops all minus signs.
6. **Shown.** The table's own column must lack the sign, not only the place that VizieR works out. And at least two of the objects must stand in the south by a name that carries the place, by the same name in another list, or in the paper.

The rule ran once over both groups, on 29 December 2026. Over single rows: in the first group 13,139 clear southern stars are listed in the south and 80 in the north. The rule turned around, which shows what accident does, counts 21. In the second group it is 137 and 60, and turned around none.

## Names of 1950

Names such as 1401+000 or HE 0901-0003 give the place on the sky's grid of 1950. Since then a place near the equator has moved by up to about 0.3 degrees north or south. So the sign in such a name can differ from the sign of 2000, in both directions. In ICRF2 it does for 7 of the 62 quasars within one degree: five have a minus and stand in the north, two have a plus and stand in the south. The column IVS of J/ApJS/228/22 holds such names, too.

## What the program doesn't calculate again

It starts from the tables here. The comparison with Gaia, the chances, the test with 603 good tables whose minus signs we dropped, the 60 empty answers of each group asked again, and the count over single rows need the rows of all tables and Gaia's stars.

## Data

- VizieR (CDS, Strasbourg): Ochsenbein and others 2000, through its copies at Harvard and in South Africa. Both hold the same rows for the 18 tables and the suspect.
- Gaia, third release: ESA/Gaia/DPAC, through ESA's archive
- ICRF2, original list: VizieR I/323
- The 19 papers: see `catalogs.csv`. Rows quoted here belong to their authors

Tables and text: CC BY 4.0. Program: Apache 2.0.
