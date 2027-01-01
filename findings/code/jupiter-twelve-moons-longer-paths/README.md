# 12 candidate moons of Jupiter: the files

Copyright (c) 2026 Mars Projects LLC. Text, tables, positions and pictures: CC BY 4.0, please credit Eric Magvas. Programs: MIT License.

## Check one moon in two minutes

**Without any program of mine.** Open a link in the last column of `horizons.csv`. It gives the orbit of that object to JPL's Horizons, which calculates where it stands from January to May 2027. Compare with `ephemeris_2027.csv`. `python horizons.py EMv61` prints links for the times of my positions. For all twelve objects, Horizons passes within 1 arcsec of all 166 positions (`horizons_distances.csv`).

**With Python.** You need numpy, scipy, astropy and jplephem (`pip install numpy scipy astropy jplephem`) and JPL's planet file [de440s.bsp](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp) (33 MB) in this folder. Then:

    python check_one.py EMv61

It takes the orbit as it stands in `orbits.csv` and shows how far my positions and those of other observers lie from it. The last line should be: `7 positions, 2010 to 2024: median distance 0.42, largest 0.61 arcsec`. The two of December 2, 2024 come from the Subaru Telescope, more than two years after my last image; I had found EMv61 without them.

## Repeat everything

| Command | What it does | Time |
|---|---|---|
| `python count_again.py` | counts the main numbers in the text, the table and this file again; needs the page itself, two folders up | seconds |
| `python fit_orbits.py` | fits the twelve orbits; writes `orbits.csv` and `covariances.csv` | about a minute |
| `python leave_one_season_out.py` | where the other seasons put each season; writes `chart.csv` | 1 to 4 minutes |
| `python season_paths.py` | the paths that were searched in `left_out_seasons.csv`, and how many tests a random path would pass | 1 to 4 minutes |
| `python unused_light.py` | how much light the objects show on the nights of `unused_nights.csv`, and how much my choice of nights explains | half a minute |
| `python mean_orbits.py` | average orbits and groups, also of the known moons; writes `mean_orbits.csv` | about a minute |
| `python ephemeris_2027.py` | writes `ephemeris_2027.csv` | half a minute |
| `python horizons.py` | writes `horizons.csv` | seconds |

`output.txt` is what `fit_orbits.py` and `leave_one_season_out.py` print. Nothing connects to the internet.

## Files

Every column of every table is explained in `COLUMNS.txt`.

| File | What it is |
|---|---|
| `positions_blanco.psv`, `positions_cfht.psv`, `positions_subaru.psv` | my 92, 40 and 34 positions (ADES), as they went to the Minor Planet Center |
| `flags.csv` | three of them that are less certain than their rows say, with better errors |
| `images.csv` | the 302 exposures behind the positions |
| `published.csv` | the 96 positions that others had published, compared with the orbits |
| `orbits.csv`, `covariances.csv` | the twelve orbits with their errors, and the full covariances |
| `mean_orbits.csv`, `groups_chart.csv`, `known_moons.csv` | average orbits of the twelve and of the 107 known outer moons; the backward ones for the chart; JPL's starting places |
| `horizons.csv`, `horizons_distances.csv` | the same orbits in the form that JPL Horizons takes, and my positions against its paths |
| `ephemeris_2027.csv` | where to look from January 5 to May 30, 2027 |
| `left_out_seasons.csv` | every season left out once and searched for |
| `tracklets.csv`, `tracklet_positions.csv` | 17 sightings by other observers in the Minor Planet Center's public file, and their 67 positions |
| `unused_nights.csv` | light at the calculated place, 151 cases of an object on a night that is not in its orbit |
| `nights_left_out.csv` | the 95 nights that I measured and did not use, with the reasons |
| `known_objects.csv` | 15 known asteroids measured the same way, compared with JPL |
| `chart.csv`, `output.txt` | the distances of `leave_one_season_out.py`, and the printouts |
| `jupiter_orbit.py`, `start.csv` | the orbit calculation used by all programs, and rough starting points for the fits |
| `CITATION.cff`, `acknowledgments.txt` | how to cite, and the lines that the archives ask for |

## What to know about the numbers

- **Positions:** the rows are unchanged from the files that went to the Minor Planet Center on December 30 and 31, 2026. They are measured against Gaia DR3. 108 come from several exposures added up along the motion of the object (note K), 58 from one. The time is then the middle of the exposure named in `obsSubID`, and the position is for that time. The last letter of a label is the night. Half of the 166 positions are less than 6.1 times as strong as the noise.
- **Positions of others:** `published.csv` compares them with the orbits. They come from https://github.com/thunkii/jovian-moon-hunt, https://skydex.org/moonsearch-iii-jupiter-2003-2026 and https://skydex.org/jupiter-irregular-moon-candidate-2003-2018, read on December 31, 2026. None of them is in an orbit. The five that are far off, two of JMRD231 and three of JMRD243, are from February 12, 2003. Some of the same sightings are also in the Minor Planet Center's file (`tracklets.csv`), which helped me to find the objects in other years. Five of the 17 sightings listed there come at least partly from exposures that I measured, too. By their program codes, 11 of the 17 seem to come from Scott Sheppard's surveys: the Minor Planet Center's [list](https://minorplanetcenter.net/iau/lists/ProgramCodes.txt) names Scott Sheppard for 5 at T09 (7 of them), 7 at 269 (1) and . at 807 (2); for 5 at 568 (1, September 2021) it has no entry. EMv60 was found both ways, with j1133c8 in one search and without it in the other. The S02B and S03B names are second names of JMRD candidates, as their finders had noticed.
- **The paper of 2020:** Ashton, Beaudoin and Gladman list EMv47 and EMv60 as j20r112a25 and j35r115a26. Their positions of September 8, 2010, as the Jovian Moon Hunt gives them, lie about 1 arcsec from my orbits; they were measured against an older star catalog and are not among the 96.
- **False orbits:** the same twelve orbits with the clock moved ahead by 30, 60, ... 600 days (239 in all, without those within 10 days of a whole turn), compared with the Minor Planet Center's public file of isolated tracklets of December 30, 2026 under the same rule: at least two positions of one tracklet within 3 arcsec and the median distance of the whole tracklet under 3 arcsec, all of it at least a year after my last image. They matched nothing. The real ones matched nine tracklets of nine objects.
- **Seasons that the orbits don't use:** 65 of the 151 cases in `unused_nights.csv`, of all twelve objects on 33 nights, lie more than 120 days from every night that the orbit of the object uses (column `days_to_orbit_night`) and had not helped to find it (column `helped_to_find`). No sighting by others falls into these seasons either, so nothing from them went into the calculated places. Added up for each object, all twelve show at 3.7 to 9.5 times the noise, together with 73% of the expected light. Left out is EMv61 on July 6, 2019, because I had first seen it in images of that night (16 of the 151 cases are such nights). This test could have failed: with a wrong orbit, there is nothing but noise at the calculated place.
- **One season left out and searched for:** `left_out_seasons.csv` has all 60 seasons. 59 could be tested. In 19 of them, some of the paths searched lay 1 arcsec or more from my positions, so the test could fail; 18 passed. If the strongest path were at a random place among those searched, about 8 would have. That tells only that no stronger light lies elsewhere on the searched paths: a chance spot that I had picked for its brightness would nearly always pass, too. Light as strong as mine at a random place would make only 0.09 of the 19 tests fail (the column `as_strong_of_20000`, added up and divided by 20,000). How rare spots that bright are is what the comparison with displaced searches tells: in 15 of these 19 tests, none of 20,000 was as strong. The rule of the search was written down before the first run; the limit of 1 arcsec and the split into tests that could and could not fail came on January 1, 2027, when I knew the results. EMv40 in 2017 fails with any limit up to 1.1 arcsec and passes from 1.2 on. Four objects had no test that could fail, because they are known too well: EMv11, EMv15, EMv37 and EMv60. In the other 40 the place was known so well that only the comparison with 20,000 displaced searches says something. These searches overlap: for a season of a single night (34 of the 53 without an equal), the image holds only about 40 to 1,000 separate places. There, none of 20,000 means a chance below about one in that number. In the other six tests, 44 to 970 of the 20,000 were as strong, most for EMv40 in 2017, which failed. Without its one night of 2018, the place of EMv64 is not known to 15 arcsec, so that season could not be tested.
- **Unused nights:** 151 cases, 45 different nights. The calculated place is the one from my positions and the sightings by others together. Added up, each object shows there, at 6.3 to 16.6 times the noise. All twelve together show 75% of the light that their brightness would give, EMv38, EMv11 and EMv15 the least: 61%, 62% and 68%. Less than 100% must come out, because a night became a position only if the object showed in both halves of it with 3 times the noise or more: the better nights were used. That choice alone would give 85% if the brightness were steady and 76% if it varied by 0.2 magnitudes from night to night (`unused_light.py`). On one of these nights, EMv15 should have shown at 3 times the noise or more and stayed below 1 (March 12, 2003); chance gives about two such nights.
- **The simpler test** (`leave_one_season_out.py`): in all 60 seasons, my positions lie where the other seasons put them, within the errors; least well EMv64 in 2005, where a miss that large happens by chance in 2 of 100 cases. But each position had been looked for near that place, so this test can hardly fail.
- **Other orbits:** with all positions there is only one orbit for each object. Without their nights of 2018, others would also fit for EMv40 and EMv41, and without those of 2010 for EMv64, though less well (misfit 14.0 against 10.4 for 6). For these three, the search with one season left out looked only near the orbit in the table.
- **Known asteroids:** `known_objects.csv` has 28 good positions of 15 asteroids (r = 17.6 to 22.2, much brighter than the moons), each from one image. Half of them lie within 0.03 arcsec of JPL's. The nine from the Subaru Telescope lie 0.06 arcsec too far east on average, and I don't know why.
- **Pictures:** `emv11-nine-nights.webp` shows the images of each of the nine nights added up, centered where the orbit puts EMv11 (not where I measured it), with the same blur and the same brightness scale in units of the noise. Row by row: December 11, 2001, February 27, 2003, September 15, 2009; March 24 and 26, 2017, April 12, 2018; April 13 and May 12, 2018, August 30, 2022 (UTC). `emv11-beside.webp` shows the same images 18 arcsec farther east, as a control. `pictures.csv` in the folder of the pictures describes the others.
- **Not repeated here:** the search, the adding up of the images, the measuring, and the searches for other and false orbits. For how complete the search is, see `search_test.csv` of my entry on [41 candidates](https://skydex.org/jupiter-forty-one-moon-candidates).

## How to cite

Magvas, Eric (2026). 12 candidate moons of Jupiter: longer paths for published candidates. https://skydex.org/jupiter-twelve-moons-longer-paths

Reported to the Minor Planet Center, December 30 and 31, 2026: tickets MPCHLP-7941, MPCHLP-7979, MPCHLP-7985 and MPCHLP-7986, and submissions 2026-12-31T16:02:40.365_0000CTiy, 2026-12-31T16:02:45.713_0000CTiz, 2026-12-31T16:03:33.813_0000CTj4, 2026-12-31T16:03:39.053_0000CTj5 and 2026-12-31T16:03:44.278_0000CTj7.
