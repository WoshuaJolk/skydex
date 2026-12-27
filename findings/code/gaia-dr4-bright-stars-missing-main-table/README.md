# Stars that Gaia DR4's main table has lost

The effect was known. Megan Bedell noted it in the code of her Kepler cross-match (github.com/megbedell/gaia-kepler.fun, 2 December 2026), and Matthew J. Hooton gave the rate and the cause (github.com/mhooton/gaia-tmass-sqlite, 17 December 2026; Zenodo 25343875). This is a count over the whole sky.

| File | What it is |
|---|---|
| `missing_brighter_than_13.csv` | The 3,724 entries brighter than G 13, each looked up in DR3 and in DR4's main table. Columns with `_1` are from the position record, `_2` from the brightness record. `dr3_source_id` is empty if DR3 has no star within 0.5 arcsec and 0.5 mag. `neighbour_*`: a fainter main-table source within 0.6 arcsec |
| `random_sample.csv` | 1,000 entries drawn at random from all 142,246, with the same look-ups |
| `test_regions.csv`, `test_regions_missing.csv` | The seven test regions, and the 538 DR3 stars in them that have no similar source in the DR4 main table, with what became of each |
| `planet_hosts.csv` | Four known planet hosts among the missing stars |
| `counts_brightness.csv`, `counts_difference.csv`, `counts_sky.csv` | Counts behind the figure (sky: nested HEALPix level 4 pixels, equatorial). `dr3_stars_in_4_million`: DR3 stars of that brightness among 4,000,000 random DR3 sources. `one_in`: one entry per so many DR3 stars; rough where the counts are small |
| `queries.sql` | Archive queries: the entries for one small part of the sky, the DR3 comparison, and ESA's own DR3-DR4 neighbour table |
| `count_from_files.py` | Counts them from ESA's public files, region by region |
| `check_list.py` | Recounts the numbers on the page from the tables here |
| `make_figure.py` | Draws the figure |

**An entry.** Records in `all_source_astrometry` that share one `astrometric_duplicate_source_id`. The *position record* is the preferred one: `quality_flag` 0, but no calibrated G, and `in_gaia_source` false. The *brightness record* has a calibrated G and `quality_flag` 8, which means that being the duplicate is its only fault.

**Counts.** 27,623,167 groups of duplicates in 2,793,009,568 records; 24,251,147 have a position record with `quality_flag` 0; 1,122,289 of those have no member in `gaia_source`. None of the 1,122,289 position records has a calibrated G. In 988,983 a brightness record has one, and in 142,246 it is brighter than 17. By ESA's crude `raw_g_mean_mag` instead, about 139,050 are brighter than 17. Two scans with separate code gave the same 1,122,289. A third reading, of ESA's regions 620, 622, 832, 2110 and B312 (they hold the five naked-eye stars), looked for every record number in the `gaia_source` files themselves: 839 groups without a member there, 411 of them brighter than G 17, the same ones as in the whole-sky count.

**"Similar source in DR4".** A `gaia_source` source within 1 arcsec and 1 mag. **"In DR3".** A DR3 `gaia_source` source within 0.5 arcsec (moved to 2016.0) and 0.5 mag. At places shifted by 20 arcsec, 1 of the 1,000 passes the DR3 test and 10 pass the DR4 test. A second random draw of 400 entries, with separate code, gave 393 in DR3, 6 with a similar source in DR4 (6 also at places shifted by 30 arcsec) and 388 in DR3 and missing.

**ESA's own comparison.** `gaiadr4.dr3_neighbourhood` pairs DR3 with the DR4 main table within 2 arcsec and marks probable matches (closer than 0.06 arcsec, G between 0.25 brighter and 0.35 fainter). It marks none for any of the 4,631 different missing stars in the two look-up tables.

**Planet hosts.** Sean Russell (Zenodo 25017544, 9 December 2026) lists 119 of 4,495 planet hosts whose DR3 number is not in DR4's main table, three of them without a DR4 source within 4 arcsec. Four of the 119 are entries of our count: Kepler-1046 and Kepler-1791 (without a DR4 source in his list), and Kepler-1715 and HATS-39 (his list gives the faint neighbour's number). His third case, Teegarden's Star, only moved.

**Fainter neighbour.** A main-table source within 0.6 arcsec, more than 1 mag fainter than the star and within 0.3 mag of the crude G of the position record. In the second draw 151 of 268 entries fainter than G 16 and 48 of 132 brighter ones have one; at shifted places 4 and 0.

**The seven test regions.** ESA cuts its files by sky region. We took regions 80113, 90331, A11010, A20202, A113320, A131103 and A131112 and all 275,652 DR3 stars brighter than G 17 in them. They are not a fair sample of the sky: five lie in ESA's sky tile A, four of these toward the inner Milky Way, and 80113 lies toward the Large Magellanic Cloud. The coordinates in `test_regions.csv` are the medians of the stars listed, not region centres. Similar means within 1 arcsec and 1 mag. 538 have no similar source in the DR4 main table: 286 belong to the entries counted here, 244 have a main-table entry under the preferred record's number, 8 are other cases. For 236 of the 244 we could read the main-table magnitude: it is 3.15 mag too faint in the median. The two groups are not in a fixed ratio: 6 against 20 in region 80113, 78 against 74 in A113320.

**Share of all stars.** 348,012 of 4,000,000 random DR3 sources are brighter than G 17, so about 158 million of all 1,811,709,771. About 138,500 of them are missing: 1 in 1,140.

**Missing for other reasons, not counted.** Other naked-eye stars of DR3 have no source in DR4's main table within 15 arcsec either, for example Zeta Sagittarii (DR3 6760703042771435136) and Iota Leonis (3915612630249291008), whose numbers are not in the all_source tables, and Alpha Gruis (6560604777055249536) and Castor B (892348694913501952), whose all_source records have `quality_flag` 5. Alpha Gruis and Castor A are in ESA's table of 49 very bright stars, `bright_source_astrometry`; Castor B, Zeta Sagittarii and Iota Leonis are not.

**Before using the values.** The two records of one star can disagree. Alpha Sextantis has a parallax of 8.42 +- 0.24 mas in one and 4.76 +- 0.37 in the other, against 7.66 +- 0.37 in DR3 and 11.51 +- 0.98 from Hipparcos (van Leeuwen 2007). Of the entries brighter than G 13, 27% have parallaxes that differ by more than 10%, and nearly all have RUWE above 1.4. DR3 is not a safe judge for such stars. Take both, and compare with DR3 and, for the brightest, with Hipparcos.
