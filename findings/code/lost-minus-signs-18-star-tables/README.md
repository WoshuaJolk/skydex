# Tables and program

`python3 recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a second).
`python3 recount.py J/AJ/150/58` lists the rows of one table that have the wrong sign, and says where to get the right one.

The name of this folder still says 18, because the entry had 18 tables on its first day. Now it has 38.

## catalogs.csv: 41 tables

| Column | Meaning |
|---|---|
| `table`, `paper`, `what_it_lists` | Name in VizieR, paper, content |
| `group` | `drawn by lot` (11 shown), `places from Simbad` (7), `second round` (20). The first two are the first round. Simbad means that the table's description names this database as the source of the declination |
| `state` | `shown` (38 with lost signs), `another fault` (2), or `not shown` (Kelly and Bechtold 2007, which gives no names) |
| `rows_north_0_to_1_deg`, `rows_south_0_to_1_deg` | Rows that VizieR lists within one degree of the equator on each side |
| `wrong_side`, `out_of`, `wrong_side_counted_by` | How many rows stand on the wrong side, of how many, and how we counted. `names, all rows` is a complete count. `stars, at least` is a lower limit |
| `places_asked` | Different places that were compared with Gaia: rows closer than 5 arcseconds to each other count once, rows closer than 5 arcseconds to the equator are left out, and at most 300 on each side are drawn by lot. More than 300 have only J/MNRAS/445/2440 and J/ApJ/675/1459 |
| `star_only_on_the_other_side` | Places without a star within 3 arcseconds, but with one within 2 arcseconds of the mirrored place |
| `chance` | How likely it is that so many stars stand at the mirrored places by accident |
| `south_shown_by` | The second proof that the objects stand on the other side |
| `sign_in_the_paper` | What the paper prints, as far as a free version could be read. `paper not read`: no free version was read |
| `where_to_get_the_sign` | Advice for repairing the table. "By place" means on both sides: search the other list at the listed place and at the same place with a minus. The object stands where the other list has it. If it has something on both sides, compare the brightness. If nothing tells the side, leave the row out. J/..., I/..., B/... are names of catalogs in VizieR |

## galaxies.csv: 1,497 rows

All galaxies of J/ApJ/675/1459 within one degree of the equator. `side` is `south` (612), `north` (609) or `open` (276). All are listed in the north. `told_by`:

- **HyperLEDA** (VizieR VII/237), by the PGC, NGC, IC or UGC number: 565 south, 568 north. A galaxy counts if HyperLEDA has it within one arcminute of the listed or of the mirrored place. 7 stand too near the equator to tell
- **its own name**, for galaxies not found there, such as SDSSJ024623.93-002955.1: 44 south, 41 north
- **a star stands only there**: 3 south, not found by number

Leave out the 276 that are open. The sum of 1,174 rows in the entry counts only the 565, so it is a lower limit.

## signs-in-names.csv: 545 rows

All rows within one degree of the equator of eight tables whose own names carry the sign of the place of 2000. For J/AJ/142/188 the letters m and p in the name are written as - and + here. `name_of_1950` is the old name in ICRF2 and in J/AJ/142/188, and `sign_in_the_original_list` that of VizieR I/323. J/ApJS/228/22 lists two quasars twice, so its 24 rows are 22 places. J/ApJ/872/199 lists pictures: its 157 rows show 5 stars, two of them in the south.

## galactic-places.csv: 174 rows

Three tables that give each place a second time, in Galactic coordinates: two in their own columns, one in the names of planetary nebulae (PN G). The program turns them into a place on the sky's grid of 2000 and looks which side fits. It says "can't tell" if both sides fit nearly as well (13 star clusters), or none.

## rows.csv: 815 rows

Every row of these 41 tables where a star stands only on the other side of the equator: name, right ascension in degrees (2000), the declination as listed, and the declination where the star stands. This is a lower limit, because galaxies, quasars, star clusters and supernovae often have no star at their place. 537 rows belong to the 38 tables, 2 to the suspect, 273 to Collinder 70 and 3 to J/AJ/124/1190. "Record" is VizieR's own number of the row, for tables without names. The two rows of J/ApJS/168/1 carry no name, so the right ascension stands there instead.

## all-tables.csv: 2,362 tables

Every table with two different places or more within one degree of the equator: 1,084 of the 3,000 drawn by lot, 63 of the 350 with places from Simbad, 1,215 of the 3,922 of the second round. `north` and `south` count the places compared with Gaia, at most 300 a side. `rule_would_see_lost_signs` is `yes` if the rule makes the table a suspect once all its minus signs are dropped, or if it is one already. Shares are taken among these. `suspect` includes J/ApJS/168/1 and J/A+A/376/441. "no" doesn't mean that a table is right: single lost signs don't show.

## nameless-check.csv: 35 groups of objects, first round only

An AI agent of the same model, which didn't know the study, got the names and right ascensions and said on which side of the equator the objects stand. `side_in_the_table` is what the table lists, `side_found` its answer, `list_used` and `values_found` its own notes. For 17 of the 18 tables with lost signs it found the south, against the table. The one it couldn't tell is J/A+A/700/A154, whose names we know from no other list. There Gaia's own numbers in the table prove it. For all 17 good tables it agreed with the table. The 20 tables of the second round had no such check.

## The rule, fixed before a table was judged

1. **Tables.** VizieR's own index names the tables of papers with a declination of 2000. First group: 3,000 of 10,636 catalogs, drawn by lot, the longest table of each, at least 20 rows. Second group: all 350 tables whose description names Simbad as the source of the declination, also short ones. Second round: of the 7,341 catalogs left, all 3,922 that write degrees, minutes and seconds. 3,419 with decimal degrees weren't asked, because none of the 390 judged before had the fault. 295 catalogs had been used for practice and are left out of both rounds. Only rows within one degree of the equator were loaded.
2. **Stars.** Gaia's third release within 3 arcseconds of each listed place and within 2 arcseconds of its mirror image on the other side of the equator. Stars that move more than 0.12 arcseconds a year were moved back to the year 2000 first.
3. **Chance.** For each star at a mirrored place we counted the stars at least as bright within 2 arcminutes. That tells how likely one stands there by accident.
4. **Suspect.** At least two such rows, and a chance below 1 in 10,000 for all of them together.
5. **Which tables count.** Only those in which the rule notices the loss when the program itself drops all minus signs.
6. **Shown.** The table's own column must lack the sign, not only the place that VizieR works out. And at least two of the objects must stand in the south by a name that carries the place, by a second place in the table, in another list, or in the paper.

The rule ran once for each round, on 29 December 2026, and wasn't changed in between. Over single rows of the first round: in the first group 13,139 clear southern stars are listed in the south and 80 in the north. The rule turned around, which shows what accident does, counts 21. In the second group it is 137 and 60, and turned around none.

**The tests, fixed before a table was judged:**

| Test | First round | Second round |
|---|---|---|
| We drop the minus signs of good tables: the rule must see at least 80 in 100 | 558 of 603, or 92.5 in 100 | same rule, not tested again |
| The rule turned around, a minus sign too many: fewer than a third as many suspects | none | 2 against 21, the two tables with the other fault |
| 60 empty answers of each group asked again: at most 1 may have rows then | none | not asked again |
| Tables that answered | all | 3,918 of 3,922 |

**The forecast for the second round,** written down at 13:53 UTC, before the count at 15:09: 12 suspects in the 1,586 tables with minutes and seconds that were drawn by lot let expect 30 in 3,922, range 17 to 52. The plan had said 25 to 60, without a calculation. The count gave 21.

## What the papers print

Eleven papers that we read print places just south of the equator, and all lack the sign: Lee, Placco 2010, van Belle, Kilborn, Loubser, Calamida, Frew, Cruz, Piirola and Vigan among the 38, and Kelly and Bechtold. In Kilborn, Calamida and Cruz another table of the same paper still has such signs. Placco 2010 prints a star as "HE 0901-0003 09:03:53.6 +00:15:48", with the minus in the name and a plus in the place. (The name gives the place of 1950. In 2000 this star stands even farther south.) We read the free versions on arXiv, not the journals' own.

## Names of 1950

Names such as 1401+000 or HE 0901-0003 give the place on the sky's grid of 1950. Since then a place near the equator has moved by up to about 0.3 degrees north or south. So the sign in such a name can differ from the sign of 2000, in both directions. In ICRF2 it does for 7 of the 62 quasars within one degree: five have a minus and stand in the north, two have a plus and stand in the south. In J/AJ/142/188 it does for 29 of 182 stars, 15 and 14. The column IVS of J/ApJS/228/22 holds such names, too.

## Names that don't fit: J/A+A/630/A101, combkxka

In this table as VizieR serves it, the names belong to other rows. For 4,442 of the 4,617 rows the place of 2000 is more than 0.3 hours in right ascension, or more than one degree in declination, away from what the name says (column IERS). For example, the first row has the name 0000+212 and the place 00 05 04.4 +54 28 25, which is that of 0002+541, nine rows below. So its rows must be looked up by place. 64 of the 93 rows near the equator stand in the original list ICRF2 (I/323): 34 in the south and 30 in the north. Leave out the other 29.

## What the program doesn't calculate again

It starts from the tables here. The comparison with Gaia, the chances, the test with 603 good tables whose minus signs we dropped, the 60 empty answers of each group asked again, the count over single rows, the search in HyperLEDA and the names of J/A+A/630/A101 need the rows of all tables, Gaia's stars and the other lists.

## Data

- VizieR (CDS, Strasbourg): Ochsenbein and others 2000, through its copies at Harvard and in South Africa. Both hold the same rows for all 41 tables. The main service in Strasbourg was out of order, so we couldn't ask it
- Gaia, third release: ESA/Gaia/DPAC, through ESA's archive
- ICRF2, original list: VizieR I/323. HyperLEDA: Paturel and others 2003, VizieR VII/237
- VizieR's file of the star clusters, May 2019, made from the journal's electronic version: github.com/tlrh314/supaharris, folder data/MW_StarClusters_Bica2019
- Places of two of the flashes in J/A+A/691/A181: ALeRCE, an alert service for the sky survey ZTF
- The papers: see `catalogs.csv`. Rows quoted here belong to their authors

Tables and text: CC BY 4.0. Program: Apache 2.0.
