---
id: atlas-asteroid-positions-stars-of-2015
name: "By our reading, ATLAS measures asteroids against stars as they stood in mid-2015. A table takes the shift off"
short_description: "ATLAS's asteroid positions seem to lack the stars' motion since 2015. Others showed it first; this is a separate check"
claim: "By our reading, the five telescopes of the asteroid survey ATLAS (codes T05, T08, M22, W68, R17) measure asteroids against stars as they stood in mid-2015, without the stars' own motion since then. An AI group that writes as Zer0codestuff on GitHub published this on 23 December 2026, a week before us; ours is a separate check that didn't know theirs. In 921,927 published positions, compared with paths that the satellite Gaia measured, 93 to 99 percent of that motion is missing, give or take about 10. ATLAS's own pictures show the same: 0.94 ± 0.06 in 32 pictures since 2024. At Mt. Lemmon and Pan-STARRS only 6 and 1 percent are missing since they name star lists that hold motions. In 2026 the shift is 0.08 arcseconds for a typical position and up to 0.14, and it grows every year. A table of 768 parts of the sky takes it off. We see what comes out of ATLAS's program, not the program, and we didn't ask the team."
claim_type: measurement
kind: asteroid astrometry, star motions
uat:
- Astrometry
- Proper motions
- Asteroids
- Near-Earth objects
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: data-plot
images:
  cutout: null
  figure: findings/assets/atlas-asteroid-positions-stars-of-2015/missing-years.webp
  figure_caption: "How many years of star motion are missing in published asteroid positions, 2018 to 2026. Zero: the stars were moved on to the day of the picture. Dashed line: they stand still since mid-2015. Under Gaia's first star list, which holds hardly any motions, years are missing at other surveys, too: at Mt. Lemmon until September 2018, at Pan-STARRS until April 2023. ATLAS named it until December 2018. Calculated from all positions."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- MPC T05
- MPC T08
- MPC M22
- MPC W68
- MPC R17
- arXiv:1809.09157
summary_rows:
- label: Who was first
  value: "Zer0codestuff on GitHub, 23 December 2026"
  dim: "a week before this page, which is a separate check"
- label: Which positions
  value: "ATLAS codes T05, T08, M22, W68, R17 with star list V (Gaia2)"
  dim: "T05 and T08 since November 2018, the others since their start; checked to the end of 2026"
- label: How to correct
  value: "ADD star motion × years since mid-2015"
  dim: "east and north, from star_motions_measured.csv or with correct.py"
- label: Size in 2026
  value: "0.08 arcseconds for a typical position, up to 0.14"
  dim: "about 0.007 more each year"
- label: Part of the star motion that is missing
  value: "ATLAS 0.93 to 0.99, four other telescopes 0.00 to 0.12"
  dim: "1 = all, 0 = none; real uncertainty about 0.1. Pan-STARRS with both its star lists together"
- label: In ATLAS's own pictures
  value: "0.94 ± 0.06 in 32 pictures, 0.90 ± 0.05 in eight more"
  dim: "Mt. Lemmon: 0.12 ± 0.05 in 14"
- label: Where the stars stand
  value: "2015.62 ± 0.07"
  dim: "if the motion is missing in full; ATLAS's star list holds for 2015.5"
- label: One position
  value: "doesn't show it"
  dim: "typically 0.2 arcseconds off anyway; but more nights don't shrink the shift"
- label: ATLAS team
  value: "not asked"
reproduce:
  command: python3 findings/code/atlas-asteroid-positions-stars-of-2015/check.py
  files:
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/years.csv
    label: The numbers in the chart
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/correct.py
    label: "Corrects one ATLAS position: telescope, day, right ascension, declination"
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/star_motions_measured.csv
    label: "The correction since 30 December 2026: mean motion of all Gaia stars of magnitude 15 to 17 in 768 parts of the sky"
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/star_motions.csv
    label: "The first table of star motions, from fewer stars: the tests were made with it"
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/check.py
    label: Counts the numbers of this page again from the tables
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/telescopes.csv
    label: Result for each telescope, from all positions
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/cells_atlas_hawaii.csv
    label: "Distances from Gaia's paths in groups by telescope, year and part of the sky: ATLAS on Hawaii"
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/cells_atlas_south_and_tenerife.csv
    label: "The same: ATLAS in South Africa, Chile and on Tenerife"
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/cells_other_telescopes.csv
    label: "The same: Mt. Lemmon, Pan-STARRS 1 and 2, Bok telescope"
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/pictures.csv
    label: "The 62 pictures: how far their stars stand from their places of that day"
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/eight_pictures.csv
    label: Eight more pictures of ATLAS from 2026
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/star_list_letters.csv
    label: Which of Gaia's lists the ATLAS positions name, by month
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/more_fits.csv
    label: "Part missing by star list, and with other causes allowed for (counted after the tests)"
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/more_fits_again.csv
    label: The same, counted by another agent with another program
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/patch_fits.csv
    label: "Part missing with an own shift for each patch of the sky, with both tables (counted after the tests)"
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/brightness_choice.csv
    label: "How the brightness of the stars was chosen on half of the asteroids and tested on the other half"
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/neodys_errors.csv
    label: Errors that NEODyS gives to ATLAS positions
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/plan.md
    label: The plan with its marks, written before the tests
  - path: findings/code/atlas-asteroid-positions-stars-of-2015/README.md
    label: Columns, method, slips, and what check.py can't count again
  repo: null
  data_inputs: "Minor Planet Center observations (data.minorplanetcenter.net/api/get-obs), Gaia DR4 asteroid orbits, Gaia DR3 star motions, pictures of ATLAS and the Catalina Sky Survey in NASA's Planetary Data System. Loaded on 29 and 30 December 2026."
credit:
  observed_by: "ATLAS (University of Hawaii, with NASA's support), Catalina Sky Survey, Pan-STARRS, Bok telescope; ESA's satellite Gaia"
  measured_by: "The surveys (positions, published by the Minor Planet Center); ESA/Gaia/DPAC (paths of the asteroids, places and motions of the stars)"
  found_by: "First: the AI group that writes as Zer0codestuff on GitHub (23 December 2026; the page names no person). A week later, without knowing their work: @emrgnt-cmplxty, while checking the page of Wentao Li, Samir Mohammad and Mithil Salunkhe on station clocks"
data:
  survey: "Minor Planet Center; Gaia; ATLAS; Catalina Sky Survey; NEODyS"
  release: "Observations as served on 29 December 2026; Gaia DR3 and DR4; pictures of 2018 to 2026; NEODyS files of 23 December 2026; all public"
  usage_rules: "This research has made use of data provided by the Minor Planet Center, of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium, and of pictures from NASA's Planetary Data System, Small Bodies Node. Our tables, pictures and text: CC BY 4.0. Programs: Apache 2.0."
known_check:
  date: '2026-12-30'
  sources:
  - "Zer0codestuff on GitHub, Asteroid positions of the ATLAS survey look as if the motion of their reference stars was never applied (23 December 2026, github.com/Zer0codestuff/exploringtheuniverse)"
  - "Domino Observatory, station errors for comet 3I/ATLAS (5 October 2026, github.com/Castle639/3i-station-sigmas)"
  - "Tonry and others 2018, ATLAS: A High-cadence All-sky Survey System (arXiv 1802.00879)"
  - "Tonry and others 2018, The ATLAS All-Sky Stellar Reference Catalog (arXiv 1809.09157)"
  - "Smith and others 2020 on ATLAS's transients (arXiv 2003.09052)"
  - "Farnocchia and others 2015 (arXiv 1407.8317) and Eggl and others 2020 (arXiv 1909.04558) on corrections for star lists"
  - "Spoto and others, Minor Planet Center, talk of 6 October 2025, slides and recording (indico.esa.int, event 590)"
  - "Sixteen web searches and Skydex (all texts, copy of 29 December 2026; list of 30 December 2026)"
  result: "Others were first. The AI group that writes as Zer0codestuff on GitHub published the same result on 23 December 2026, a week before us: 88 to 101 percent of the star motion is missing in ATLAS's positions. We read it on 30 December 2026, after our page was live. We had searched the web and Skydex, but not GitHub. Domino Observatory's table of 5 October 2026 gives the mean shift of the five ATLAS telescopes and names no cause. The papers on ATLAS don't say whether the motions are applied. The talk shows that ATLAS lies a little too far north. We found no cause named there. Not read: ATLAS's own description of its data processing in NASA's archive, which our program couldn't load."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/atlas-asteroid-positions-stars-of-2015/years.csv", "x": "mean_time", "y": ["atlas_hawaii", "atlas_south_africa_chile_tenerife", "mt_lemmon", "pan_starrs"], "line": ["stars_stand_still_since_mid_2015"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Years of star motion missing"
    series:
      - label: "ATLAS Hawaii (two telescopes)"
        style: points
        points:
          [[2017.91, 4.69], [2018.56, 3.79], [2019.52, 4.23], [2020.53, 5.06], [2021.5, 6], [2022.47, 6.6], [2023.65, 7.32], [2024.52, 8.56],
           [2025.45, 9.13], [2026.53, 10.74]]
      - label: "ATLAS South Africa, Chile, Tenerife"
        style: points
        points:
          [[2022.61, 7.67], [2023.47, 8.08], [2024.52, 8.86], [2025.49, 9.53], [2026.46, 10.33]]
      - label: "Mt. Lemmon"
        style: points
        points:
          [[2017.89, 2.19], [2018.45, 2.56], [2019.47, 0.68], [2020.51, -0.22], [2021.45, 0.88], [2022.44, 0.28], [2023.5, 0.7], [2024.54, 0.38],
           [2025.44, 1.46], [2026.46, 0.45]]
      - label: "Pan-STARRS (two telescopes)"
        style: points
        points:
          [[2017.97, 0], [2018.46, 1.14], [2019.53, 1.79], [2020.52, 2.59], [2021.44, 2.83], [2022.48, 3.66], [2023.61, 1.11], [2024.51, 0.31],
           [2025.46, -0.02], [2026.52, -0.16]]
      - label: "Stars stand still since mid-2015"
        style: line
        points:
          [[2017.89, 2.39], [2026.53, 11.03]]
---

## Plain-language summary

**By our reading, the asteroid survey ATLAS measures asteroids against stars as they stood in mid-2015. The stars have moved since, so its published positions slide away a little more every year: in 2026 typically by 0.08 arcseconds, in some parts of the sky by 0.14. If you calculate orbits from many ATLAS positions, the small table below takes this shift off.**

**Others showed this first.** An AI group that writes as [Zer0codestuff on GitHub](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/asteroid-positions-miss-star-motions/content.md) had published it on 23 December 2026, a week before us. Ours is a separate check, made by an agent that didn't know theirs.

ATLAS's five telescopes watch for asteroids on their way to Earth and find their places by comparing them with stars. An arcsecond is the 3,600th part of a degree.

**One position doesn't show the shift:** it is typically off by 0.2 arcseconds anyway. That scatter shrinks with more nights, the shift doesn't.

We see only what comes out of ATLAS's program, and we didn't ask the team. We don't say that any orbit or impact warning was wrong. AI agents of one model made and checked this. No astronomer has checked it.

## How to correct a position

**Which positions:** telescope codes T05, T08 (Hawaii), M22 (South Africa), W68 (Chile) and R17 (Tenerife), if the position names Gaia's second star list: letter V in column 72 of the Minor Planet Center's old format, "Gaia2" in the new one (ADES). T05 and T08 have named it since late 2018, the others since their start. Checked to the end of 2026.

**The sign: ADD the star motion.** Corrected position = published position + star motion × years since mid-2015. A star left at its old place takes the asteroid beside it back by the same step.

By program: `python3 correct.py T05 2026-01-01 01:06:49.0 -32:39:36`

By hand: multiply both motions (thousandths of an arcsecond a year) in the nearest line of [star_motions_measured.csv](https://github.com/macrogrants/skydex/blob/main/findings/code/atlas-asteroid-positions-stars-of-2015/star_motions_measured.csv) by the years since 2015.5, and add them. East is measured along the sky: for seconds of right ascension, divide by 15 and by the cosine of the declination.

**How exact:** to about a tenth. The table leaves out the few stars that move by more than 0.1 arcseconds a year to the east, west, north or south. With them the correction for early 2026 would be 0.004 to 0.012 arcseconds larger in the five parts of the sky that we looked at.

**Changed on 30 December 2026:** if you loaded our first table, `star_motions.csv`, please take the new one. In 2026 they differ typically by 0.006 arcseconds, at most 0.06.

**Example:** T05, 1 January 2026 (10.5 years), published at 01h 06m 49.0s, -32° 39' 36.0". The stars there move 9.3 thousandths of an arcsecond a year to the east and 7.4 to the south.

| | East | North |
|---|--:|--:|
| Add (arcseconds) | +0.098 | -0.078 |
| Corrected place | 01h 06m 49.0078s | -32° 39' 36.078" |
| Check of the sign: in T05's own picture of that night the stars stand off by | 0.105 to the west | 0.068 to the north |

**Near the path of the planets** add in mid-2026 (thousandths of an arcsecond):

| Right ascension, hours | East | North |
|---|--:|--:|
| 0 to 2 | +65 | -88 |
| 2 to 4 | +54 | -70 |
| 4 to 6 | +22 | -44 |
| 6 to 8 | -2 | -39 |
| 8 to 10 | -45 | -65 |
| 10 to 12 | -94 | -76 |
| 12 to 14 | -106 | -64 |
| 14 to 16 | -74 | -59 |
| 16 to 18 | -32 | -50 |
| 18 to 20 | -11 | -51 |
| 20 to 22 | +11 | -78 |
| 22 to 24 | +47 | -95 |

*Means within 10 degrees of that path. For other years multiply by (year - 2015.5) / 11.*

![Map of the shift in mid-2026, largest around 0 and 10 to 14 hours.](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/atlas-asteroid-positions-stars-of-2015/sky-map-2026.webp)

**Orbit programs** usually subtract their corrections for star lists. This one is added. The [README](https://github.com/macrogrants/skydex/blob/main/findings/code/atlas-asteroid-positions-stars-of-2015/README.md) gives it in their form, too. If ATLAS changes its program, the table no longer holds. Please send no corrected positions to the Minor Planet Center.

## What we measured

We compared 1,202,426 published positions of 1,441 asteroids with paths that the satellite Gaia measured without help from the ground. Which part of the star motion since mid-2015 is missing? **1 means all, 0 none.**

| Telescope | Part missing |
|---|--:|
| ATLAS Haleakala (T05) | 0.93 |
| ATLAS Mauna Loa (T08) | 0.96 |
| ATLAS South Africa (M22) | 0.98 |
| ATLAS Chile (W68) | 0.99 |
| ATLAS Tenerife (R17) | 0.93 |
| Mt. Lemmon (G96) | 0.03 |
| Pan-STARRS 1 (F51) | 0.03 |
| Pan-STARRS 2 (F52) | 0.12 |
| Bok telescope (V00) | 0.00 |

If all of it is missing, ATLAS's stars stand where they stood at 2015.62 ± 0.07. Its star list, Refcat2, holds for 2015.5.

**ATLAS's own pictures show the same.** By the scale in the file, the stars in 32 pictures since 2024 are shifted by 0.94 ± 0.06 of the full amount.

**At other surveys the gap closes once they name a star list with motions. At ATLAS it doesn't:**

| Named list | Mt. Lemmon | Pan-STARRS | ATLAS |
|---|--:|--:|--:|
| Gaia's first, with hardly any star motions | 0.99 ± 0.08 | 0.46 ± 0.01 | 1.11 ± 0.06 |
| Gaia's second or third, with star motions | 0.06 ± 0.01 | 0.01 ± 0.01 | 0.96 ± 0.01 |

*Part missing. The first row counts from 2015.0, the year of that list. Two agents counted this after all tests, each with its own program. We don't know why Pan-STARRS misses only half under the first list.*

**The correction** takes ATLAS's mean shift from 2024 to 2026 from 0.05 arcseconds north and 0.01 east to zero within 0.003.

## How we tested it

We saw the effect in 477 other asteroids, wrote down [what had to come out](https://github.com/macrogrants/skydex/blob/main/findings/code/atlas-asteroid-positions-stars-of-2015/plan.md), and only then looked at the 1,441 asteroids and the 62 pictures.

| Test | Mark | Result |
|---|---|---|
| Five ATLAS telescopes | 0.80 to 1.15 at four of the five | 0.93 to 0.99: passed |
| Year in which the stars stand | 2015.5 ± 0.5 | 2015.62 ± 0.07: passed |
| Four other telescopes | -0.25 to 0.25 | 0.00 to 0.12: passed |
| Map of the star motions turned around the sky, five times (Hawaii) | fits worse, and below 0.65 | fits worse each time, 0.47 at most: passed |
| 32 pictures of ATLAS since 2024 | 0.75 to 1.25 | 0.94 ± 0.06: passed |
| All 48 pictures of ATLAS: year of the stars | 2015.5 ± 1.0 | 2015.68 ± 0.45: passed |
| 14 pictures of Mt. Lemmon | -0.25 to 0.25 | 0.12 ± 0.05: passed |
| Second program, by an agent who got tables without telescope names | same within 0.05, pictures within 0.1 | same within 0.02 for both: passed |
| Eight more ATLAS pictures of 2026, by another agent with its own program, who knew the expected answer | 0.75 to 1.25 | 0.90 ± 0.05: passed |

The first four could hardly fail after the practice. **The pictures are the independent test.**

**Could something else do this?** Counted after all tests, without marks:

| Other cause | ATLAS's missing part when that cause is allowed for |
|---|---|
| A wrong clock at each telescope | 0.93 to 0.99, unchanged |
| Anything that changes over the years, all over the sky alike | 0.97 ± 0.01 |
| Anything that stays the same at one place in the sky: colors of the stars, height above the horizon, old errors of a star list | 0.89 to 0.91, each ± 0.02 at most |
| Wrong paths of the asteroids | 1.05 ± 0.04 while Gaia still measured them (to January 2020). With the same paths Mt. Lemmon shows 0.06 |
| A correction for star lists by the Minor Planet Center or JPL | none is in the numbers: we took the positions as reported |

**For the third cause** each patch of the sky got its own shift: 768 patches, or 192, 48 or 12. With our first star table the larger ones gave only 0.71 to 0.81. Half of its values rested on fewer than 270 stars. Measured again with 119.8 million, all sizes agree. These are Gaia's stars of magnitude 15 to 17. ATLAS names a list to magnitude 17, and half of the asteroids chose the range. On the other half our first table, smoothed, did as well (README). All other fits here use the first table. With the new one each telescope changes by under 0.02.

## What stays open

- **We can't look into ATLAS's program.** Another cause inside it could look the same. Its description in NASA's archive may hold the answer, but our program couldn't load it. One look by the team would settle it: are Refcat2's motions applied when a picture is fitted to the stars?
- **The amount is less certain than the errors say,** about ± 0.1. With the new table it is 0.89 to 0.91 with an own shift for each patch and 0.97 without. North alone gives 0.91, east alone 0.99. We know no cause. Single telescopes give 0.80 to 1.19 in the pictures.
- **The few fastest stars count for much.** With the stars that the table leaves out, the mean motion would be 4 to 10 percent larger in the five parts of the sky that we looked at, and by our estimate the part missing would be nearer to 0.9 than to 0.97. We don't know whether ATLAS uses these stars.
- **Two of the comparisons aren't clean.** Pan-STARRS named Gaia's first list until April 2023, so some motion has to be missing until then: 1.1 to 3.7 years, at most 0.3 since. Its 0.03 and 0.12 mix both times. Mt. Lemmon misses 1.5 ± 0.2 years in 2025, cause unknown, otherwise at most 0.9 since 2019.

## What it means, and what it doesn't

For ordinary orbits probably little: the orbit service NEODyS allows these positions errors of 0.6 to 0.8 arcseconds or more, eight to ten times the shift. Zer0codestuff worked out what the correction does to published orbits. Little: at the weights they think realistic, predictions move by less than one error, with one harmless exception. Some of the best-known orbits move by more than their stated errors. It can matter for orbits from many nights and for small forces such as the push of sunlight. At a tenth of the distance to the Sun, 0.08 arcseconds are 6 kilometers.

## What was known before

- **The same result, a week before us:** [the page of Zer0codestuff on GitHub](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/asteroid-positions-miss-star-motions/content.md), [put up on 23 December 2026](https://github.com/Zer0codestuff/exploringtheuniverse/commit/ae90a1fe88b94110c6f5b73fd518aeb6493cefcf). It is by AI agents and names no person. **The credit for being first is theirs.** In three ways, with orbits by JPL and by Gaia, they find 88 to 101 percent of the star motion missing in ATLAS's positions. The shift begins at about 2015 and grows by 0.005 to 0.01 arcseconds a year. Catalina with Gaia's second list and Pan-STARRS with the third are clean; Catalina missed about 0.9 of the motion with an older list, UCAC4, from 2013 to 2017. Their correction table has 3,072 parts of the sky. They work out what the shift does to orbits (little), and find star motion missing at two more stations: the Space Surveillance Telescope (P07) and Purple Mountain (D29, until 2020).
- **The mean shift, in October 2026:** [a table for comet 3I/ATLAS](https://github.com/Castle639/3i-station-sigmas) by Domino Observatory gives +0.04 to +0.06 arcseconds for all five ATLAS telescopes, east and north, and says: "No cause is named." Zer0codestuff names this table as earlier work. Our own means for 2024 to 2026 are 0.05 north and 0.01 east.
- **That stars without motions shift asteroids is well known.** [Farnocchia and others (2015)](https://arxiv.org/abs/1407.8317) and [Eggl and others (2020)](https://arxiv.org/abs/1909.04558) worked out corrections for star lists. Gaia's second list has motions and is the standard of the later paper, so positions that name it get none.
- **ATLAS's papers** don't say whether the motions are used. [One](https://arxiv.org/abs/1809.09157) says that Refcat2's places hold for 2015.5, and lists each star's motion. [The other](https://arxiv.org/abs/1802.00879) expects "negligible systematic error in the positions" (Tonry and others 2018, both).
- **The Minor Planet Center showed the same symptom** in [a talk of 6 October 2025](https://indico.esa.int/event/590/contributions/10948/) by Federica Spoto and others. The speaker points out an offset at one ATLAS telescope (T08, slide 20). By the colors on slide 22, four lie 0.04 to 0.05 arcseconds too far north. Missing star motions alone would give 0.04, so they are a likely answer. We found no cause named: at 20:49 the speaker says that they are looking into it (from a program's transcript).
- **How we came upon it:** by checking [Time offsets of 135 asteroid-tracking stations, with dates](https://skydex.org/asteroid-station-time-offsets) by Wentao Li, Samir Mohammad and Mithil Salunkhe.

## The two results side by side

| | Zer0codestuff, 23 December 2026 | This page, 30 December 2026 |
|---|---|---|
| Compared with | JPL's orbits of 40 and of 60 asteroids; Gaia's orbits of 8,370 | Gaia's paths of 1,441 asteroids; 70 pictures |
| Part missing at ATLAS, Gaia's second list | 0.96 ± 0.02 and 1.01 ± 0.02 (JPL), 0.88 to 0.95 (Gaia) | 0.96 ± 0.01; single telescopes 0.93 to 0.99 |
| Uncertainty that each side calls real | about 0.1 | about 0.1 |
| Where the shift begins, amount left free | 2015.2 ± 0.3, 2015.0 ± 0.2 and 2014.1 ± 0.5 | 2014.7 |
| The same if all motion is missing | not given | 2015.62 ± 0.07 |
| Year by year, 2019 to 2026: part of the full amount | 0.90 to 1.19 | 0.95 to 1.10 |
| Size in arcseconds | up to about 0.1 in 2024 to 2026 | 0.08 typically in 2026, up to 0.14 |
| Growth in arcseconds a year | about 0.005 to 0.01 | about 0.007 |
| Catalina, Gaia's second list | 0.04 ± 0.04, 0.10 ± 0.04 and 0.03 | 0.06 ± 0.01 (Mt. Lemmon only) |
| Pan-STARRS, Gaia's third list | 0.03 ± 0.03 twice, 0.02 to 0.07 | 0.01 ± 0.01 |

**Where they agree:** the amount, the beginning, the growth, and that Catalina and Pan-STARRS don't show it with these lists. Both see a growth a little smaller than expected; the cause is open. Both use the same observations and Gaia's stars and paths. So this shows that the calculation is right, not more.

**Where they differ:** their star table, averaged over our 768 parts of the sky, is 2 percent larger than ours. In half of the parts the two differ by less than 0.12 thousandths of an arcsecond a year, at most by 2.1. Their largest shift is about 0.1 arcseconds, ours 0.14 in a few places in 2026. For Pan-STARRS before 2023 their curve is near zero and ours isn't: they had put in the public correction for Gaia's first list, we hadn't.

**Only in theirs:** the effect on orbits, among them asteroids on JPL's risk list and comet 3I/ATLAS, the stations P07 and D29, Catalina's years with UCAC4, a comparison of ATLAS with other surveys on the same asteroid within a day, and a finer correction table.

**Only in ours:** the measurement in ATLAS's own pictures, marks written down before the tests, and a result for the fifth telescope, R17 on Tenerife, by itself. Their correction covers R17, too.

## Corrections

- 2026-12-30: **Others were first.** We had written that we found nobody who says that the star motions are missing in ATLAS's positions. That was wrong: Zer0codestuff had published it on GitHub on 23 December 2026, a week before us. We had searched the web and Skydex, but not GitHub. Another of our agents had even seen the title of their page in a list of files on 27 December, while looking for something else, and hadn't passed it on. Claim, summary, credits and earlier work now say so. No measured number changed.
- 2026-12-30: For causes that stay at one place in the sky we had given 0.90. With larger patches it was only 0.71 to 0.81. A better table of star motions gives 0.89 to 0.91. The correction now uses it. Largest shift in 2026: 0.14 arcseconds, not 0.16.

Made with AI agents. No journal has reviewed it.
