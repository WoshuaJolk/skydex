# Tables and program

`python3 recount.py` counts the numbers of the entry again from the tables here and runs the rule again on Gaia's days (plain Python, no packages, a few seconds).
`python3 recount.py 13.0506 -1.1115` says whether one of the 298 lights stands within 10 arcseconds of a place (right ascension and declination in degrees).

Brandon Lang searched the same way before us. Lang's tables are in the public collection [missed-explosions, folder hidden_2018](https://github.com/yoitsblang/missed-explosions/tree/main/hidden_2018), since 25 December 2026.

Haden Wasserbaech, too, searched for such lights before us. Their table and light curves are in [hidden-2018-flares-ztf-comparison-images](https://skydex.org/hidden-2018-flares-ztf-comparison-images).

## lights-298.csv: 298 lights

No single light is shown to be an exploding star. The safe part are the lights with two or more days in `gaia_days_seen` and nothing in `caution`: 30 of the 120 that stand in none of the lists. Don't use ZTF19aapvbxd. Lights from Gaia's release are being added to the name service this month, so ask there again before you use a row.

Gaia's numbers have 19 digits. A spreadsheet rounds them, so open that column as text.

| Column | Meaning |
|---|---|
| `ztf_name` | ZTF's name of the alerts that make the hole. One place can have several names; four of the 113 lights in Wasserbaech's table have another one there |
| `ra_deg`, `dec_deg` | Place of the hole in ZTF's alerts, in degrees (2000). Gaia's source lies within 0.3 arcseconds |
| `gaia_dr4_source_id` | Number in Gaia's fourth release. 263 of the 298 stand only in its table of all sources, not in the main one |
| `listed_in` | Lists that hold the light: `Fazal`, `Gathright`, `Lang`, `Meneguzzo`, `Myers` (a paper of 2024), `Wasserbaech`, `name service`, `variable star index`, or `none of the lists asked` |
| `name_there` | Name in these lists, where they give one |
| `lang_grade` | Where the light stands in Lang's tables: `list` (the list of 231), `less certain` (the 179 others) or `filed as stars` (Lang's list of supernovae that catalogs file as stars) |
| `lang_gaia` | `yes` if Lang's table rests on a sighting by Gaia at this place (a Gaia number, or the word "gaia") |
| `wasserbaech_grade` | Wasserbaech's grade: clear, weaker or known |
| `missing_mag` | **Brightness of the hidden light:** the light missing in ZTF's later pictures, the middle value of the alerts that say "fainter". Added on 29 December 2026 |
| `comparison_mag`, `comparison_band` | Magnitude in ZTF's star list of the comparison picture, and its color filter. Beside a galaxy it also holds light of the galaxy, up to 1.5 magnitudes too bright, so use `missing_mag`. Our rule for holes compares the two |
| `comparison_first`, `comparison_last` | First and last photo that went into the comparison picture |
| `long_comparison` | `yes` if more than 30 in 100 of the days on which Gaia looked would fit the comparison picture anyway |
| `gaia_first_day`, `gaia_last_day` | First and last day on which Gaia saw the light |
| `gaia_brightest_day`, `gaia_brightest_mag` | Day and magnitude (G) of Gaia's brightest measurement. The true peak was often brighter |
| `gaia_days_seen` | Days with a sighting. Sightings less than a day apart count as one |
| `gaia_looks_seen` | Single looks with a sighting. One day can have several |
| `empty_days_before`, `empty_days_after` | Days on which Gaia looked and listed nothing, before the first and after the last sighting |
| `share_of_days_in_window` | Share of all days on which Gaia looked that would fit the comparison picture, without the first and last three |
| `galaxy_arcsec` | Distance of the nearest galaxy in Pan-STARRS (a source wider than a star and brighter than magnitude 21.5), up to 10 arcseconds. Empty: none. Three of the 120 have one slightly closer than 1.5 arcseconds, although our rule asks for nothing there: two versions of the Pan-STARRS list differ |
| `beside_north`, `beside_east` | The same question 1 arcminute north and east: `galaxy`, `none`, or `not usable` (something stands within 1.5 arcseconds, so our rule would never have taken this place) |
| `ned_nearest` | Nearest object in NED within 5 arcseconds, asked for 145 lights on 29 December 2026. Empty: not asked. At 7 of the 120 it is within 1.5 arcseconds, mostly an infrared source: a small galaxy, or a faint star that was always there |
| `simbad_nearest` | Nearest object in SIMBAD within 10 arcseconds, its kind and distance, asked for all 298 on 29 December 2026 |
| `caution` | What makes a light less sure: `one look only` (57 of the 120), `long comparison picture` (12), `toward the star-forming clouds of Orion` (3), `impossible brightness in Gaia`, or something close by. Empty: nothing of this kind |

## other-places.csv: 470 places

The 26 places in no older list where Gaia lists a source but the rule doesn't say "at the right time", and the 444 places somebody had reported and Gaia lists. `what_gaia_saw` is the answer of the rule (`then` means at the right time), `reported_as` the names in the lists. The other columns are as above. AT 2018mlo has an impossible brightness in Gaia, too: 26.5.

## gaia-days-298.csv and gaia-days-other.csv

For every place all days on which Gaia looked (MJD, a running count of days; 58119 is 1 January 2018). `seen`: day and magnitude, joined by a colon. `empty`: a steady star within 3 arcminutes was seen, so Gaia looked, but it listed nothing at the place. `comparison_first_mjd` and `comparison_last_mjd` are the first and last photo of the comparison picture.

## controls.csv: 153 rows

- `galaxies beside known supernovae`: 73 known supernovae with the same kind of hole, for the comparison of galaxies. They come from the half on which our rule was built.
- `rule on known supernovae`: 54 others, from the half that stayed closed until the test.
- `rule on restless stars`: 26 variable stars and flickering galaxy centers with holes of the same kind. An easy test, because Gaia saw all of them all the time.

## nameless-look.csv: 40 rows

An AI agent of the same model, which didn't know the study, got 40 tables with days and brightness only. All days of a table were moved by an unknown number. It said whether a light appeared and vanished, and on which day it was brightest. `brightest_day_agrees`: within 3 days of the program. The 20 lights in "no older list" were drawn by lot from 236, before we knew Lang's and Wasserbaech's tables.

## The two rules, fixed before the search

**A hole counts if,** in at least one color,

1. ZTF's comparison picture lists a light within 0.7 arcseconds of the hole;
2. Pan-STARRS (2010 to 2014) has nothing within 1.5 arcseconds;
3. from 200 days after the last photo of the comparison picture there are at least 10 measurements in at least 2 calendar years, and 95 in 100 of them say "fainter";
4. the hole is steady: scatter up to 0.3 magnitudes, no drift above 0.25;
5. it is as deep as that light was bright: at most 0.5 magnitudes deeper, 1.5 shallower. (`missing_mag` is the depth, `comparison_mag` the listed light.)

Holes closer than 2 arcseconds are one place. Then Gaia's third release (looks from 2014 to 2017) takes out places with a fast star within 1.5 arcseconds, any source within 1 arcsecond, or a star brighter than magnitude 14 within 15 arcseconds. Unclear cases are out, too. We searched north of declination -28 (a line in the southern sky, as latitude on a globe) and more than 15 degrees from the middle of the Milky Way's band.

**Gaia saw it "at the right time" if** all sightings lie within 400 days, the brightest lies between 120 days before the first and 60 days after the last photo of the comparison picture, and there are empty looks on at least 3 separate days both before and after, more than a day away from the sightings.

## Lists

- **Asked for all 324 places, within 3 arcseconds and for any year:** the international name service (complete list of 22 December 2026), the Open Supernova Catalog, David Bishop's supernova pages (2004 to 2026), Gaia's alerts, Gaia's class "supernova", ASAS-SN, ZTF's list of bright lights, CRTS, CBAT, OGLE, Koji Mukai's list of novae, the eruptive stars of the Variable Star Index. By Gaia number: the lists of Fazal and Meneguzzo.
- **Brandon Lang's collection,** 17 tables in the state of 29 December 2026, 19:15 UTC, within 5 arcseconds of all 298: 79 stand there, none of them more than 0.3 arcseconds away. With all places moved by 3 arcminutes: none. GitHub's record has the first list (95 places) on 25 December 2026, 19:53 UTC, and the second round (231 in all) on 26 December, 01:00 UTC. Lang reported 21 of the 79 to the name service on 28 December. The names are in `name_there`, beside Lang's own (H for the list of 231, F for those filed as stars).
- **The whole Variable Star Index** was asked for the 120: nothing within 5 arcseconds.
- **Asked for the 120 by a second agent,** at VizieR, within 5 arcseconds: the variable stars of the ATLAS survey (Heinze and others 2018), the periodic variables of ZTF (Chen and others 2020), and Milliquas, a list of active galaxies. Nothing but one entry marked "dubious", 4.1 arcseconds from ZTF18aahvcan, which has a galaxy beside it.
- **Skydex:** every text and table, by place, Gaia number and ZTF name, on 29 December 2026.
- **Close, but not the same:** the name service has AT 2019ctj 3.7 arcseconds from ZTF18abyfank and AT 2025ajhm 6.0 arcseconds from ZTF18acesjqx. They were first seen in March 2019 and December 2025. Gaia saw our two lights only in spring 2018. SN 1998eb lies 8.9 arcseconds from ZTF19acehpjz, and PTF 10jdw, a supernova of 2010, 6.0 arcseconds from ZTF18aatbzry.
- **AT 2018mxd** has the same first day as Gaia's first sighting, 19 March 2018. The name isn't in our copy of the name service, so it was entered after 22 December. We know it from Wasserbaech's table `listed_transients.csv`.
- **AT 2018mxs** is ZTF18abaqmhh, and **WTP 19aalnxx** ([Myers and others 2024](https://arxiv.org/abs/2405.14663)) is ZTF18abxgjqx. Wasserbaech's `catalog.csv` says so for both. SIMBAD has WTP 19aalnxx 0.5 arcseconds from our place.
- **NED** was asked for 145 lights within 5 arcseconds: the 120 and 25 that we later found in lists. It has no reported light there. For comparison we asked for 17 of the 398 reported lights, drawn by lot: it has 11.
- **SIMBAD** (its copy in South Africa) was asked for all 298 within 10 arcseconds. It has something near 20 of the 120: 16 times a galaxy is nearest, twice a star, once a gas cloud, once SN 1998eb. It has no report of one of the 120. That alone says little: of 50 of the 398 reported lights, drawn by lot, it knew 18. ZTF18aaryymn lies 2.1 arcseconds from something an old list calls a star. NED and Pan-STARRS have a galaxy there.
- **Not asked:** the name service itself after 22 December, telegrams and private lists.

## What the program doesn't calculate again

It starts from the tables here. Not attached are the search for the 5,132 holes, the first three tests of the entry, the count with ZTF's own measurements (14 of 208, and that 45 of the 208 are fainter than 19 by `missing_mag`), the 1,870 moved places, and the list of the 831 unreported places without a Gaia source: many of those are camera faults, and we can't tell which.

The ranges are those that hold in 95 of 100 cases. The ones for galaxies come from drawing the places again by lot, so their ends can differ by a point between two runs. The range "47 to 61" was "48 to 61" in our first calculation.

The first study's look without names was planned with the ATLAS telescopes. Their queue was too long, so it didn't take place.

**Corrected on 29 December 2026:** the counts by brightness used `comparison_mag`. Now they use `missing_mag`. `recount.py` prints both. At the 71 of the 298 lights with no galaxy within 10 arcseconds the two agree (middle difference 0.02 magnitudes). With a galaxy closer than 2 arcseconds the listed light is 0.5 magnitudes brighter in the middle.

By our plan's own count 236 lights stood in no list. It leaves out the 62 in Meneguzzo's list and the Variable Star Index, and counts Lang's and Wasserbaech's as unlisted, because we didn't know their tables yet. It gives 236 of 634, 37 in 100 (33 to 41), by brightness 4, 24 and 53. The entry's 43 in 100 was chosen after the count. It holds only for lights that Gaia lists. Gaia's own alerts fed the lists of reported lights, so among all hidden lights the part in no list is probably larger.

## Data

- ZTF: Bellm and others 2019, Masci and others 2019, through ALeRCE (Förster and others 2021)
- Gaia, fourth release: ESA/Gaia/DPAC. Light curves from ESA's archive
- Pan-STARRS1: Chambers and others 2016, through MAST
- NED: NASA/IPAC Extragalactic Database. SIMBAD: CDS, Strasbourg. Variable Star Index: AAVSO

Tables, picture and text: CC BY 4.0. Program: Apache 2.0.
