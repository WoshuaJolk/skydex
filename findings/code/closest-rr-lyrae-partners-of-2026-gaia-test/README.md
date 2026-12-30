# Tables and program

`python3 recount.py` measures the slide of ten stars again from Gaia's positions and counts the numbers of the entry again (plain Python, no packages, a few seconds). All lengths are in thousandths of an arcsecond (mas), directions in degrees from north through east.

**The eight closest had been tested before us.** [A record of 7 December 2026](https://github.com/ag8/sci-archive/tree/main/sci/publications/a6/a6fa2ef84ac69eab732e8e4372d13ccf98a99e78f58380d681f26eaccb331271) in the public archive ag8/sci-archive, which names no author, looked for them in the same Gaia measurements (its test H9, part R6). None is detected. Six are "not detected", BH Pegasi and WZ Hydrae "inconclusive". Our words differ at three stars, because the marks differ: these two are "not there as reported" here, and IK Hydrae is "not detected" there but "can't tell" here. By its own words that rule can't tell a partner that isn't there from a slide that Gaia hides. [A second record](https://github.com/ag8/sci-archive/tree/main/sci/publications/b4/b4db4a704b55ec945297bebf84055762a7dc2467d03bfb9a70626baf2ab712eb) of 8 December has the angles to the line overhead, as in our `line-overhead.csv`. We read both only on 30 December 2026. Nothing from them is copied here or calculated again.

## The idea

A second light with the steady strength C stands at the distance r from the star, too close for Gaia to separate. Gaia then measures the middle of the light: star + r x C / F, where F is all light of that moment. When F changes, the place slides along the line to the second light.

**What is fitted,** all in one linear fit for each star: place, motion, a slow bend, parallax, three terms for color (color factor, magnitude, their product), and the slide D = r x C / F(middle), multiplied by F(middle) / F - 1. One more error, common to all passages, is chosen so that the scatter fits. Passages more than 5 errors off are left out, in up to four rounds.

**The rules,** fixed before we opened Gaia's new data of the 81 stars:

- **"Not there as reported":** measured slide + 3.5 x its error is smaller than the slide of the report's weakest version. That version is 1.3 magnitudes fainter than the fainter reported number, stands at 0.85 x the smaller reported distance x `orbit_closest`, and is counted at the star's faintest.
- **`orbit_closest`:** 200,000 random bound orbits for each star, 1.2 to 2 Suns together, that stand at the reported distance on the day of the picture. 99 of 100 of them stand farther than this part of the reported distance in Gaia's years, 2014 to 2020.
- **Both ways:** with the strips of the camera that Gaia's own solution used, and with all. If the two words differ, it is "can't tell".
- **A slide counts** if it is more than 7 times its error, and both halves of the data in time show it with more than 3 errors and within 40 degrees. This is Raymond Flanagan's rule. The method itself goes back to [Roland Wielen 1996](https://wwwadd.zah.uni-heidelberg.de/publikationen/pap1996/1996050/1996050.htm) (Astronomy & Astrophysics 314, 679), of which we read the summary.

## stars-81.csv: all 81 stars of the report

| Column | Meaning |
|---|---|
| `gaia_dr4`, `gaia_dr3` | Gaia numbers. The second is the one in the report's table. UY Cygni, DM Andromedae and W Tucanae have a new one in DR4. AT Andromedae isn't in DR4's main table |
| `ra_deg`, `dec_deg` (J2000), `period_days`, `iron_feh`, `distance_pc`, `gaia_dr3_ruwe`, `gaia_dr3_mean_g` | copied from the report's Table A.1. RUWE is Gaia's quality number, about 1 for an ordinary single star |
| `middle_g`, `light_swing_mag`, `passages` | middle brightness, swing (5 to 95 in 100) and passages used, Gaia DR4 |
| `slide_mas`, `slide_error_mas`, `slide_toward_deg` | the slide. For a quiet star the direction means nothing |
| `first_half_in_errors`, `second_half_in_errors`, `halves_differ_deg` | the two halves of the data |
| `own_scatter_mas` | the extra error of the fit |
| `slide_counts`, `gaia_own_slide_mas` | by the rule above; and Gaia's own table of such stars (VIMF) |
| `faintest_partner_at_30_mas_mag` | how many magnitudes below the star at its faintest a partner 30 mas away could be and still reach 7 errors |
| `reported_partner`, `verdict` | |

## reported-ten.csv: the reports, one row for each camera

`camera_nm`, `toward_deg`, `distance_mas`, `fainter_by_mag` are from Table 1 of the report. `picture_year` and the star's light at the picture come from its Table A.1. `would_slide_mas` is the slide of the partner as reported, `weakest_mas` that of the weakest version. The pictures always show a mirror image, too, so a direction can be off by 180 degrees. Our rule for "not there" doesn't use the direction.

## positions-ten.csv: Gaia's positions for ten stars

One row for each passage. `gaias_own_choice`: "yes" with only the strips that Gaia's own solution used, "no" with all. `place_mas` along the scan, against a fixed point for each star. `scan_angle_rad`, `parallax_factor`, `color_factor` as delivered, `g_mag` from Gaia's light curve. Each passage is the average of up to nine strips, without strips more than 5 errors off.

## The tests

- `planted.csv`: 12 other RR Lyrae stars. 624 = 12 stars x 13 reports (one for each camera) x 4 ways (star at its faintest or middle light, with and without a bend). 96 = 12 x 8 stars. "Nothing planted" for all eight reports 89 of 96, without IK Hydrae's 83 of 84.
- `known-slides.csv`: seven stars from Gaia's own table. Agree = size within 3 errors and direction within 25 degrees.
- `nameless-20.csv`: the second measurement. Another AI agent of the same model got 20 numbered files without names and wrote a program of its own. It didn't know which files were real, planted or empty.
- `line-overhead.csv`: the angle between the line from star to partner and the line from star to the point overhead. `used` = no: nearer than 15 degrees to that point.

## AT Andromedae and RR Geminorum

- **AT Andromedae:** Gaia DR4's main table has 1925406252227946499 (magnitude 13.25) 222 mas toward 75.7 degrees from the star's place. That place is DR3's, moved to 2017.5. Gaia published no small pictures of this star.
- **RR Geminorum:** in Gaia's small pictures a free search finds a second light 167 mas away toward 138.5 degrees with 1.5 in 100 of the light. Our rule asked for 2 in 100.

## What the program doesn't calculate again

The slides of the other 70 stars, `orbit_closest`, the planted and known stars, the second measurement, the line overhead and the search in the small pictures. They are here as tables or numbers only.

## Data

- ESA/Gaia/DPAC, data release 4 (December 2026): single positions, light curves, small pictures, main table, tables of two-body solutions. Data release 3 for old numbers.
- The report: Salinas and others 2026, Astronomy & Astrophysics 711, A102 (arXiv 2603.28684), Tables 1 and A.1.

This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Our tables, picture and text: CC BY 4.0. Program: MIT.
