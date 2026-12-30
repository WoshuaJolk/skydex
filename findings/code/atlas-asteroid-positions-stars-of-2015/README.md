# ATLAS and the stars of mid-2015: files

## Use the correction
`python3 correct.py T05 2026-01-01 01:06:49.0 -32:39:36` prints how far to move one published ATLAS position. Arguments: telescope code, day (UTC; 2026-01-01.5, "2026 01 01.5" and 2026-01-01T12:00:00Z all work), right ascension, declination. Both places may also be decimal degrees. Plain Python 3, needs only `star_motions.csv` beside it. In your own program: `import correct`, then `correct.correction(correct.load(), ra_degrees, dec_degrees, year)` gives arcseconds to add to the east and to the north.

Only for the codes T05, T08, M22, W68 and R17, and only for positions that name Gaia's second star list (V in column 72 of the 80-column format, "Gaia2" in ADES).

The program takes the part of the sky whose middle lies nearest. Our tests used the exact borders of the parts (HEALPix, 8 parts to a side, nested order, equator system). For 9 of 100 places that is a neighboring part. Neighboring parts typically differ by 0.01 arcseconds in 2026, one pair in ten by more than 0.03.

**In the form of the usual correction tables.** Those of Eggl and others (2020) hold a value for the year 2000 and one for each year after it, and the sum is *subtracted* from a position. In that form this correction is: for 2000, +15.5 × star motion. For each year, minus the star motion. A check with their own table: for Gaia's first list they give the middle values -49.2 thousandths of an arcsecond for 2000 and +3.27 a year in declination. That is the same form for a star motion of -3.27 and a list that holds for 2015.0.

**Positions of T05 and T08 with the letter U** (Gaia's first list, to December 2018) aren't covered. Eggl and others publish a table for that list, but left it out of their own orbits.

## Count the numbers again
`python3 check.py` counts the numbers of the page from the tables here and says for each whether it agrees. No network, about ten seconds.

**What it can't count again,** because it needs every single position: the column "all positions" in the table of telescopes with its errors, the year 2015.62 ± 0.07, the largest turned map 0.47, the years missing in `years.csv`, and ATLAS's middle distance from Gaia's paths (0.206 arcseconds, and 0.191 with the star motions put back). They are copied from the full calculation, and so are `more_fits.csv` and `more_fits_again.csv`. For the first three it prints its own value from the small tables beside them. The part missing then comes out as 0.93 (T05), 0.94 (T08), 0.96 (M22), 0.98 (W68), 0.92 (R17), 0.03 (G96), 0.02 (F51), 0.12 (F52) and 0.17 (V00). By star list it gives 0.47 (Pan-STARRS, first list, 2018 to 2022), 1.12 (ATLAS on Hawaii, 2017 and 2018), 0.06, 0.00 and 0.96 (later lists), and for the two own shifts 0.96 and 0.90. The Bok telescope (V00) has 0.17 instead of 0.00 because its groups are small, and a quarter of its positions fall under the limit of five.

## Tables
| File | What it holds |
|---|---|
| `star_motions.csv` | the correction: 768 equal parts of the sky, the middle of each in degrees, and the mean motion of Gaia's stars of magnitude 12 to 17 there, to the east (along the sky) and to the north, in thousandths of an arcsecond a year |
| `cells_atlas_hawaii.csv`, `cells_atlas_south_and_tenerife.csv`, `cells_other_telescopes.csv` | the positions in groups. For each telescope, year and part of the sky: number of positions, mean time, and the middle distance (median) of the published positions from Gaia's paths, east and north, in thousandths of an arcsecond. Groups of fewer than five positions are left out. Made by `programs/pack_tables.py`, then split into three files |
| `telescopes.csv` | the result for each telescope from all positions, also from the second program |
| `years.csv` | years of star motion that are missing, for each group of telescopes and year: the numbers in the chart |
| `pictures.csv` | the 62 pictures: file name in NASA's archive, number of stars, how far they stand from their places of that day |
| `eight_pictures.csv` | the eight later pictures |
| `star_list_letters.csv` | how many ATLAS positions name which Gaia list, by month. The set holds only positions that name one of Gaia's lists |
| `more_fits.csv` | the part missing by star list, and with other causes allowed for. Counted after the tests from all positions of the 1,441 asteroids, by an agent who read this page before it went out, with a program of its own (`programs/more_fits.py`) |
| `more_fits_again.csv` | the same 31 fits, counted by the writer of the page with another program (`programs/more_fits_again.py`), written before looking at the first one. All agree within one error. The page gives the values of `more_fits.csv` |
| `neodys_errors.csv` | errors that NEODyS gives to ATLAS positions with the letter V, counted in its files of 102 asteroids |

## How it was calculated
1. **Paths.** Gaia's fourth release gives place and speed of each asteroid at one moment. We carried them on with the pull of the Sun, all planets, the Moon and 14 heavy asteroids (JPL's DE440), and worked out where each asteroid stood for the telescope at the moment of each picture. No position from the ground goes into this.
2. **Positions.** From the Minor Planet Center, only those that name one of Gaia's star lists, after 1 July 2014. Positions more than 1.5 arcseconds off were left out.
3. **Fit.** Distance from Gaia's path = fixed shift of the telescope, minus part × mean star motion there × (year − 2015.5). Part 1 means that no star was moved on since mid-2015, part 0 that all were. Outliers count less. For the errors each asteroid counts once.
4. **Pictures.** Drawn at random, at least 20 degrees from the Milky Way's middle line. In each we measured thousands of stars with the scale written in the file, and compared them with Gaia's places of that day.

`programs/` holds the original programs. They need the full data, which are too large for this folder. `residuals.py` also needs a program of ours for the orbits, which isn't attached. Any program that carries an orbit on with DE440 does the same. The programs also calculate a tenth station, I41, which isn't part of this page. `plan.md` is the plan, written before the tests. Two sentences about our own organization are taken out.

## Other causes, and the star lists (counted afterwards, no marks)
These fits take only ATLAS positions that name Gaia's second list: 864,329 of the 921,927. Without anything else left free they give 0.96 ± 0.01.
- **A wrong clock** moves an asteroid along its path. With a free clock error for each telescope the part stays the same, and the clocks come out within 0.1 seconds.
- **An own shift for each telescope and year** takes out whatever changes in the same way all over the sky. Then only the pattern on the sky counts: 0.97 ± 0.01.
- **An own shift for each telescope and part of the sky** takes out whatever stays the same at one place: colors of the stars, height above the horizon, errors of a star list by region. Then only the growth counts: 0.90 ± 0.02.
- **The paths.** Gaia measured these asteroids until January 2020, later the paths are carried on. Until then the part is 1.05 ± 0.04 (1.03 ± 0.03 in the second count).
- **An older picture as the scale,** such as the one that ATLAS subtracts, would put the stars at the date of that picture. The telescopes in South Africa and Chile started in 2022, and at them the motion is missing since 2015, too.
- **East and north.** By `more_fits.py` east alone gives 0.99 ± 0.01 and north alone 0.88 ± 0.02 for all five telescopes together. The second program has 1.00 and 0.81 (T08), 0.98 and 0.79 (T05), 0.98 and 0.92 (M22), 1.00 and 0.92 (W68), 0.94 and 0.89 (R17). We don't know why.
- **Amount and year both free:** the positions since 2019 prefer 0.88 and 2014.7.
- **One telescope at a time in the pictures:** 0.80 to 1.19, in the second program 0.79 to 1.27.
- **Star lists.** Mt. Lemmon named Gaia's first list until September 2018 and the second since. Pan-STARRS named the first until April 2023 and the third since. With the first list 0.41 (Pan-STARRS 1) and 0.57 (Pan-STARRS 2) are missing, so by itself that time would have missed the mark of 0.25. Why about half is missing and not all, we don't know. With the third list it is -0.01 and 0.03.
- **Counted from which year?** The marks count from 2015.5, the year of ATLAS's star list. Gaia's first list holds for 2015.0, so more than 1 has to come out for it: 1.18 ± 0.09 at Mt. Lemmon, 1.29 ± 0.07 at ATLAS and 0.50 ± 0.01 at Pan-STARRS. Counted from 2015.0 these are 0.99 ± 0.08, 1.11 ± 0.06 and 0.46 ± 0.01, and those stand on the page. ATLAS's 1.11 comes from 57,598 positions of 864 asteroids in 14 months. It lies two errors above 1.

## Slips
- The numbers of one picture appeared on a screen before all were measured.
- The plan speaks of 1,407 asteroids. The list held 1,442, and all 1,441 with usable positions were taken.
- Six pictures of Mt. Lemmon got no star list at first, because a server was down, and were asked again.

None of them changed a mark.

## Also looked at
- Asteroids that were reported from the very pictures we measured: 21 positions, too few to say anything.
- The Minor Planet Center's chart of 6 October 2025: we took the picture out of slide 22 and compared the colors of the column V with its scale. Good to about 0.003 arcseconds. North: T05 0.042, T08 0.038, M22 0.047, W68 0.046. Missing star motions alone would give 0.039, 0.037, 0.043 and 0.042 for our positions up to September 2025. East: 0.006 to 0.012. The other telescopes of our table lie north there, too, but less: Pan-STARRS 0.022 and 0.025 (third list), the Bok telescope 0.023, Mt. Lemmon 0.014. Some observatories that we didn't look at here lie farther north than ATLAS. So this chart alone doesn't show the cause. Slide 20 shows T08 alone, and at 19:14 the speaker points out its offset in declination. This was done while the page was written, after all tests.

## Terms
Text and tables CC BY 4.0, programs Apache 2.0. Data: Minor Planet Center; ESA Gaia (DPAC), third and fourth releases; ATLAS and Catalina Sky Survey in NASA's Planetary Data System; NEODyS; JPL's DE440.
