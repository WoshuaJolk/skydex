# Tables and program

`python3 recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a second).

Brightness is always in microjansky (`ujy`), distances in arcseconds, places for the year 2000. `core_...` is the light in the bright middle of a point, `all_...` the light of the whole point. All tables but `brightness.csv` hold only the core.

## places.csv: where the points stand

| Column | Meaning |
|---|---|
| `from`, `to` | The two things whose distance was measured. F814W is Hubble's red filter, F555W the green one |
| `distance_arcsec` | How far the second lies from the first, once the pictures are laid on each other by common stars |
| `error_of_the_way_arcsec` | How well the common stars fix the way at that spot |
| `at_the_place_up_to_arcsec`, `beside_it_above_arcsec` | The limits, fixed before the look. In between the word would have been "can't tell" |
| `word` | The outcome. "measured beside, no mark" had no limit |
| `common_points` | How many points tied the pictures, step by step |

## brightness.csv: the light

| Column | Meaning |
|---|---|
| `core_ujy_first` | Our measurement: the light in a round Gauss shape as wide as a star. That is only the core of the point |
| `core_error_first` | Up to 4.4 microns the scatter of 300 spots around the point. From 7.7 microns on the error of the fit, from what is left over around the point |
| `core_ujy_second` | The same by another AI agent of the same model, with its own program and without names |
| `core_error_second` | Half the range from 16 to 84 in 100 of the same fit at other spots of the same small picture |
| `all_ujy`, `all_error` | All the light of the point |
| `share_in_core_of_lonely_stars`, `lonely_stars` | Which part of a star's light our fit catches, and how many stars gave this number |
| `all_from` | Where `all_ujy` comes from |

**Where all the light comes from:**
- **SN 1979C:** from the star lists that Webb's archive makes for the same pictures (column `aper_total_flux`). By them our core holds 54, 58, 65 and 69 in 100 of all. The entry rounds 299 to 300 and 1,419 to 1,420.
- **SN 2009hd:** an estimate. From 7.7 microns on the lists have only a blurred source 0.6 to 1 arcsecond away, and at shorter waves they have no clean point at the place either. So we divided our core by the share that our fit catches at lonely stars: 43 to 49 in 100 from 1.5 to 4.4 microns, 54 to 63 in 100 from 7.7 microns on (there from stars in both galaxies). This share is good to perhaps 15 in 100. The error of the core comes on top, and at 1.5 and 2 microns it is the larger one.
- **SN 1983V:** as published by Kressy and others 2026 (arXiv 2609.19263, table 1), who fitted the shape of a star in 5 by 5 pixels. At 10 microns our core holds 56 in 100 of it, as at lonely stars. At 7.7 and 11.3 microns ours is too low, because a bright neighbor 0.7 arcseconds away lifts the ground in our fit. At 21 microns ours is even brighter than all their light, and we don't know why. The neighbor gives only 3 to 9 of our 108 microjansky there. Another AI agent of the same model tested this: it fitted both points together with the shape of real stars, and got 9 to 12, 42 to 45, 43 to 50 and 150 to 173 microjansky for all the light of SN 1983V. A planted star of 94 beside such a neighbor gave our fit a core of 62 to 66, one of 160 gave 106 to 110. The colors of SN 1983V pass the rule both ways.

## supernovae-21.csv: the count

| Column | Meaning |
|---|---|
| `counted_as` | massive star (13), massive star with a glow known before (SN 1983V), type Ia (6), doubtful and not counted (SN 1997bs) |
| `years_since_1_january_of_its_year` | Up to a year more than the true age: SN 2009hd was 13.5 years old, not 14.0 |
| `place_from`, `place_error_arcsec` | Source of the place, fixed before the look. Where the source prints no error, we set 0.3 to 1.0 from the scatter between lists |
| `webb_pictures` | Names of the four finished mosaics. The number after "jw0" is Webb's program |
| `luck_near`, `luck_same_ground` | Share of ordinary spots that pass the same rule: 200 spots 8 to 18 arcseconds away, and 200 of the same picture with equally bright ground. The larger one counts, and never less than 1 in 200 |
| `found_again_near`, `found_again_same_ground` | Share of planted points, half as bright as SN 1983V (core against core at 10 microns, colors as published), that the rule found again at 60 of these spots each. The smaller one counts. From 0.5 on we say "judged" |
| `warm_point`, `distance_arcsec`, `core_ujy_...` | Whether a point passes the rule, how far from the listed place by the pictures' own coordinates, and the light of its core |
| `number_in_nameless_84`, `second_agent_says` | The same place in the measurement without names |

## clusters.csv: bright blue points with a warm point at the same place

The 2,000 brightest blue points of each galaxy in Hubble's picture at 0.34 microns, mostly young star clusters and hot stars. Bright means core against core here. `warm_within_...` counts those with a point that passes the rule within 0.05 to 0.25 arcseconds. `moved_3_arcsec_...` is the same count with all blue points moved by 3 arcseconds, so it shows luck. `random_place_warm_within_0_10_percent_13_tries` is the luck of 13 random places, in 100 cases.

## nameless-14.csv and nameless-84.csv

- **14 sets of three pictures:** how far does the point in the last picture lie from the point in the first? `moved_on_purpose_arcsec` is what we had laid in. For SN 1979C the agent started from the point in Hubble's picture of 2019; from there our own distance is 0.007. In set 09 its program found nothing at its own limit, and it read the value off afterwards. Our values for the two ordinary points (09 and 14) were measured afterwards, too.
- **84 small pictures in four colors:** 21 places and 63 ordinary spots under numbers. `close_to_a_limit` says "touching" for SN 2009hd: at 21 microns it is 6.2 times its error, and 5 was the limit. For a "no" the row shows the brightest peak at 10 microns.

Neither agent knew which picture was which. The one with the 84 pictures had read the first version of our plan.

## The rule for a point of warm dust, fixed before the look

A peak of the 10-micron picture within 1 arcsecond of the place, with all of this (light of the core throughout):
- at 10 microns brighter than 5 microjansky and than 5 times its error
- 7.7 against 10 microns below 1.0 (dust between the stars shines in the light of soot at 7.7 and 11.3 microns)
- 11.3 against 10 microns from 0.7 to 2.6
- 21 against 10 microns from 1.5 to 15, and 21 microns brighter than 5 times its error (dusty stars are hotter, so fainter there)

It sees plain dust between about 120 and 300 kelvin, depending on its kind, and dust like that of SN 1983V and SN 2004et. Carbon dust of 300 kelvin or more fails at 21 microns.

## How a place was carried from picture to picture

1. **Points.** Peaks above the ground in each picture, their centers by a fitted round Gauss shape.
2. **Tie.** Two pictures are laid on each other by shift, turn and scale (least squares, points beyond 3 scatters out). Half an arcsecond around the supernova never took part.
3. **SN 2009hd.** From Hubble's picture of 14 December 2009, which shows the supernova itself, to Webb's 1.5 and then 4.4 microns. The 10-micron point was carried to 4.4 microns.
4. **SN 1979C.** From the radio place by 34 of Gaia's stars to Hubble's picture of 23 May 2019, then to Webb's 2.0 and 3.6 microns, which end just before the supernova. The 10-micron point was carried to 3.6 microns in two ways: by common points, and by laying the pattern of soot at 7.7 microns over that at 3.35.
5. **Limits.** Three joint errors, or how far ordinary points were missed in practice, whichever is larger, but at most 0.06 (SN 2009hd) and 0.10 arcseconds (SN 1979C).

## Pictures

All are finished mosaics of the public archive (`_i2d` for Webb, `_drc` for Hubble).
- **Messier 66:** Webb `jw02107-o011_t011_miri_` f770w, f1000w, f1130w, f2100w; `jw02107-o029_t011_nircam_clear-` f200w, f300m, f335m, f360m; `jw04793-o011_t011_nircam_clear-` f150w, f335m, f444w. Hubble `jb4u01010` (F555W), `jb4u01020` (F814W), `idxr22050` (F336W).
- **Messier 100:** Webb `jw02107-o014_t014_miri_` f770w, f1000w, f1130w, f2100w; `jw02107-o032_t014_nircam_clear-` f200w, f335m, f360m. Hubble `jdxk16010` (F814W), `idxr27050` (F336W).
- The other galaxies: see `supernovae-21.csv`.
- The archive's star lists for all the light: files `_cat.ecsv` beside the pictures of Messier 100 and Messier 66.

The two figures of the entry show these pictures. Ours are the marks and labels. In `places.webp` north is up. In `four-colors.webp` the pictures lie as in the archive's files, so north isn't up.

## What the program doesn't calculate again

It starts from the tables here. Not in it: the distances themselves, the practice with SN 2021aefx (hit within 0.007), the 40 planted supernovae and the 96 moved ones, the luck of random places, the planted points behind `found_again_...`, the rule on published supernovae (it finds SN 1983V, 2004et, 2017eaw and 2017gmr but not 2018cuf, and three of six younger ones), and the comparison of the light at 3.35 microns in 2023 and 2024 (ordinary points scatter by 15 in 100). The core of SN 2009hd fell from 4.1 to 3.4, but the two pictures don't hold quite the same share of a star's light in the core, so don't read it as a loss of light. Not in it either: the shares at lonely stars, and the fit of SN 1983V together with its neighbor.

**Temperatures.** `recount.py` gives each brightness its own error, but at least 10 in 100. With all the light it gets 152 to 204 kelvin for SN 1979C and 146 to 214 for SN 2009hd, with the core alone 146 to 196 and 144 to 206. No kind of dust fits well, so only "roughly 150 to 210" stands in the entry.

**Four older supernovae** with rough places were looked at beside the count, within 3 arcseconds: 1895B, 1901B and 1959E show nothing. Near 1961I two points pass, 1.6 and 2.1 arcseconds away. Luck gives that in up to 9 of 100 cases.

## Data

- Webb and Hubble: NASA, ESA, CSA, archive of the Space Telescope Science Institute, through its public copy at Amazon
- Gaia, third release: ESA/Gaia/DPAC
- First list of supernovae: Open Supernova Catalog and Asiago catalog. Better places: see `place_from`

Tables, pictures and text: CC BY 4.0. Program: MIT.
