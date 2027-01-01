# 41 candidate moons of Jupiter: the files

Copyright (c) 2026 Mars Projects LLC. Text, tables, positions and pictures: CC BY 4.0, please credit Eric Magvas. Programs: MIT License.

## Check one moon in two minutes

**Without any program of mine.** Open a link in the last column of `horizons.csv`. It gives the orbit of that object to JPL's Horizons, which calculates where it stands from January to May 2027. Compare with `ephemeris_2027.csv`. `python horizons.py EMv52` prints links for the times of my positions. For all 41 objects, Horizons passes within 1 arcsec of 472 of the 476 positions (`horizons_distances.csv`).

**With Python.** You need numpy, scipy, astropy and jplephem (`pip install numpy scipy astropy jplephem`) and JPL's planet file [de440s.bsp](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp) (33 MB) in this folder. Then:

    python check_one.py EMv52

It takes the orbit as it stands in `orbits.csv` and shows how far my positions and those of other observers lie from it. The last line should be: `4 positions, 2024 to 2024: median distance 0.23, largest 0.38 arcsec`. Others took these four with the Subaru Telescope more than two years after my last image, and I had found EMv52 without them.

## Repeat everything

| Command | What it does | Time |
|---|---|---|
| `python count_again.py` | counts the main numbers in the text, the table and this file again; needs the page itself, two folders up | seconds |
| `python fit_orbits.py` | fits the 41 orbits; writes `orbits.csv` and `covariances.csv` | 1 to 4 minutes |
| `python leave_one_season_out.py` | where the other seasons put each season; writes `chart.csv` | 2 to 12 minutes |
| `python season_paths.py` | the paths that were searched in `left_out_seasons.csv`, and how many tests a random path would pass | 2 to 12 minutes |
| `python unused_light.py` | how much light the objects show on the nights of `unused_nights.csv`, and how much my choice of nights explains | about a minute |
| `python mean_orbits.py` | average orbits and groups, also of the known moons; writes `mean_orbits.csv` | about a minute |
| `python ephemeris_2027.py` | writes `ephemeris_2027.csv` | half a minute |
| `python horizons.py` | writes `horizons.csv` | seconds |

`output.txt` is what `fit_orbits.py` and `leave_one_season_out.py` print. Nothing connects to the internet.

## Files

Every column of every table is explained in `COLUMNS.txt`.

| File | What it is |
|---|---|
| `positions_blanco.psv`, `positions_cfht.psv`, `positions_subaru.psv` | my 286, 158 and 32 positions (ADES), as they went to the Minor Planet Center |
| `flags.csv` | seven of them that are less certain than their rows say, with better errors where known |
| `images.csv` | the 470 exposures behind the positions |
| `orbits.csv`, `covariances.csv` | the 41 orbits with their errors, and the full covariances |
| `mean_orbits.csv`, `groups_chart.csv`, `known_moons.csv` | average orbits of the 41 and of the 107 known outer moons; the backward ones for the chart; JPL's starting places |
| `horizons.csv`, `horizons_distances.csv` | the same orbits in the form that JPL Horizons takes, and my positions against its paths |
| `ephemeris_2027.csv` | where to look from January 5 to May 30, 2027 |
| `left_out_seasons.csv` | every season left out once and searched for |
| `tracklets.csv`, `tracklet_positions.csv` | 58 sightings by other observers on the paths, and their 223 positions |
| `outside_positions.csv` | Anton Sibilev's 37 positions, compared with the orbits |
| `unused_nights.csv` | light at the calculated place, 435 cases of an object on a night that is not in its orbit |
| `nights_left_out.csv` | the 307 nights that I measured and did not use, with the reasons |
| `search_test.csv`, `known_objects.csv` | two tests of the method: artificial moons, and known asteroids |
| `chart.csv`, `output.txt` | the distances of `leave_one_season_out.py`, and the printouts |
| `jupiter_orbit.py`, `start.csv` | the orbit calculation used by all programs, and rough starting points for the fits |
| `CITATION.cff`, `acknowledgments.txt` | how to cite, and the lines that the archives ask for |

## What to know about the numbers

- **Positions:** measured against Gaia DR3. 327 come from several exposures added up along the motion of the object (note K), 149 from one. The time is then the middle of the exposure named in `obsSubID`, and the position is for that time. The last letter of a label is the night. Half of the 476 positions are less than 5.3 times as strong as the noise.
- **Sightings by others:** from the Minor Planet Center's isolated tracklet file of December 30, 2026. `tracklets.csv` says what each one was used for. None is in an orbit. Seven of the 58 come at least partly from exposures that I measured, too. By their program codes, 45 of the 58, on 39 of the paths, seem to come from Scott Sheppard's surveys: the Minor Planet Center's [list](https://minorplanetcenter.net/iau/lists/ProgramCodes.txt) names Scott Sheppard for 5 at T09 (29 of them), 7 at 269 (7) and . at 807 (1, K705520 of 2022); for 5 at 568 (8, all of September 2021) it has no entry. EMv63 was found both ways, with j1c130a in one search and without it in the other; the orbit in the table comes from the search without it. Of the 166 later positions, 164 lie within 2.2 arcsec of the orbits; the other two are the ones of JMRD241. The name jcc8sep stands for two nights; the one of September 3, 2021 lies 42 arcsec from EMv17 and fits the candidate JMRD241 instead, as [Anton Sibilev](https://skydex.org/jmrd-jovian-moons-2001-2026#followup-jmrd241-jcc8sep) found on December 25, 2026. The name 118a12 is also used for an unrelated object of 2006, which is left out.
- **False orbits:** the same 41 orbits with the clock moved ahead by 30, 60, ... 600 days (816 in all, without those within 10 days of a whole turn), compared with the same file under the same rule: at least two positions of one tracklet within 3 arcsec and the median distance of the whole tracklet under 3 arcsec, all of it at least a year after my last image. They matched nothing. The real ones matched 46 tracklets of 38 objects.
- **Seasons that the orbits don't use:** 177 of the 435 cases in `unused_nights.csv`, of 34 objects on 41 nights, lie more than 120 days from every night that the orbit of the object uses (column `days_to_orbit_night`) and had not helped to find it (column `helped_to_find`). No sighting by others falls into these seasons either, so nothing from them went into the calculated places. Added up for each object, 30 of the 34 show at 3.6 to 12.2 times the noise. EMv16 shows at 2.8 where 5.3 is expected (four nights), EMv17 at 1.4 of 1.4 and EMv45 at 1.2 of 2.2 (one night each), EMv27 at 0.9 of 2.2 (two nights). All together show 82% of the expected light. EMv24, EMv34, EMv44, EMv48, EMv54, EMv56 and EMv57 have no such night. Left out are eight cases in whose images I had first seen the object, because its light there proves nothing: EMv27 on March 23 to 26, 2017, EMv44 on September 1 and 2, 2019, EMv55 on March 26, 2017 and April 12, 2018. With them, it would be 32 of 35. This test could have failed: with a wrong orbit, there is nothing but noise at the calculated place.
- **One season left out and searched for:** `left_out_seasons.csv` has all 161 seasons. 127 could be tested. In 68 of them, some of the paths searched lay 1 arcsec or more from my positions, so the test could fail; all 68 passed. If the strongest path were at a random place among those searched, about 28 would have. That tells only that no stronger light lies elsewhere on the searched paths: a chance spot that I had picked for its brightness would nearly always pass, too. Light as strong as mine at a random place would make only 0.16 of the 68 tests fail (the column `as_strong_of_20000`, added up and divided by 20,000). How rare spots that bright are is what the comparison with displaced searches tells: in 60 of these 68 tests, none of 20,000 was as strong. The rule of the search was written down before the first run; the limit of 1 arcsec and the split into tests that could and could not fail came on January 1, 2027, when I knew the results. But with any limit from 0.8 to 2 arcsec, all tests that could fail pass. In the other 59 the place was known so well that only the comparison with 20,000 displaced searches says something. These searches overlap: for a season of a single night (75 of the 114 without an equal), the image holds only about 40 to 1,000 separate places, and only about 10 to 40 in the three widest searches (EMv26 in 2019, EMv30 in 2017, EMv34 in 2003). There, none of 20,000 means a chance below about one in that number. In the other 13 tests, 6 to 1,414 of the 20,000 were as strong, most for EMv32 in 2018 (2,511 with the later, better mask). In 25 other seasons the rest does not give the place to 15 arcsec, in eight a stationary source covers it, in one there are only two images. For 17 objects (EMv9, 10, 12, 14, 16, 17, 19, 21 to 24, 26, 27, 30 to 32 and 34), these are the results of the first run. A later one that masks stationary sources better finds the object in every test, too, and in three more seasons (EMv10 in 2017, EMv12 in 2009, EMv16 in 2001). Seven objects had no test that could fail: EMv13, EMv36, EMv45 and EMv52 are known too well, EMv23, EMv24 and EMv27 not well enough.
- **Two tests that failed at first:** in an earlier run, EMv13 and EMv25 failed in 2003: for EMv25, a stronger path lay 13 arcsec away; EMv13 lay 6 arcsec from the calculated place, outside the searched paths. Later, one more night was found for each of ten objects (EMv13, 18, 20, 25, 28, 29, 33, 35, 36 and 46; eight of them had not failed), and I repeated the tests of all ten. With the added night, the other seasons give the place in 2003 to 0.2 arcsec for EMv13 and to 0.9 for EMv25, and my positions fit. EMv13 is known so well now that its test can no longer fail. Two of the repeated runs did not use one of the older nights (see the remarks in the table).
- **The simpler test** (`leave_one_season_out.py`): in all 146 seasons that it can compare, my positions lie where the other seasons put them, within the errors; least well EMv36 in 2018, where a miss that large happens by chance in 1 of 100 cases. But each position had been looked for near that place, so this test can hardly fail.
- **Unused nights:** 435 cases, 54 different nights. 209 of them are also among the rejected nights, 162 of these because they were too faint for a position. The calculated place is the one from my positions and the sightings by others together. Added up, each object shows there, at 3.5 to 18.9 times the noise. On 67 of the 435, I had first seen the object (column `helped_to_find`). Without these, EMv23, EMv24 and EMv27 show at 13.3, 6.3 and 5.2 times the noise on 11, 1 and 5 nights, where 14.6, 10.1 and 7.8 are expected; the one night of EMv24 is from a year that its orbit already uses. All 41 together show 82% of the light that their brightness would give, EMv24 the least, 64%. Less than 100% must come out, because a night became a position only if the object showed in both halves of it with 3 times the noise or more: the better nights were used. That choice alone would give 85% if the brightness were steady and 75% if it varied by 0.2 magnitudes from night to night (`unused_light.py`). On six of these nights, an object should have shown at 3 times the noise or more and stayed below 1; chance gives about five.
- **EMv44:** its night of February 28, 2003 is uncertain (`flags.csv`). Without it, the place in mid-January 2027 moves by 1.0 arcsec and is known to 0.8 arcsec instead of 0.2.
- **EMv55:** its four nights alone fit one orbit (misfit 8.6 for 10). With the two positions of j3c024b, which others recorded on December 2, 2024, they don't (35.5 for 14, chance 0.1%, if those two are good to 0.15 arcsec). Without my night of December 11, 2001, all the rest fits (6.6 for 10), and that night then lies 2.3 arcsec off; on January 15, 2027, that orbit puts EMv55 0.7 arcsec from the one in the table. Without August 5, 2011 instead, the rest would fit, too (10.2 for 10), but that orbit misses my unused nights of August and September 2011 by 1.0 to 1.8 arcsec. I measured the light at both places on ten nights that the orbit doesn't use: together it is 6.4 times the noise at the place of the orbit in the table and 3.7 times at the other one, where 7.6 is expected.
- **Nights that I rejected:** `nights_left_out.csv` gives the reason for each of the 307. On six of them, the object lay 0.5 to 0.8 arcsec, 3 to 5 times the error, from an orbit through all sightings, those by others included: one night each of EMv12, EMv26, EMv54 and EMv57, and two of EMv55 (August 4, 2011 and March 26, 2017). These two lie about as far from its other possible orbit as from the one in the table.
- **Other orbits:** searched from several thousand starting points, with all positions and with one season left out. With all positions there is only one for each object. With one season left out, others would also fit for EMv21, EMv22, EMv23, EMv24, EMv26, EMv27, EMv30, EMv31, EMv34, EMv44, EMv48, EMv54, EMv55 and EMv57. For these, the search with one season left out looked only near the orbit in the table.
- **How complete the search is:** 399 artificial moons were planted into the light maps of the same images. The version of my search program with which I found most of the 41 finds 59 of 83 at r = 23.2 to 23.6, 39 of 66 to 24.0, 30 of 79 to 24.4, 8 of 64 to 24.8 and none of 107 fainter ones. The test is for the program that joins the dots of single nights. EMv52, EMv55 and EMv57 first showed in images added up over several nights, and 18 objects needed a sighting by others for their first orbit over several years.
- **Known asteroids:** `known_objects.csv` has 28 good positions of 15 asteroids (r = 17.6 to 22.2, much brighter than the moons), each from one image. Half of them lie within 0.03 arcsec of JPL's. The nine from the Subaru Telescope lie 0.06 arcsec too far east on average, and I don't know why.
- **Pictures:** `emv36-nine-nights.webp` shows the images of each of the nine nights added up, centered where the orbit puts EMv36 (not where I measured it), with the same blur and the same brightness scale in units of the noise. Row by row: December 10, 2001, February 25, 2003, August 5, 2011; April 13, May 11 and May 12, 2018; July 4, 2019, August 30 and September 2, 2022 (UTC). `emv36-beside.webp` shows the same images 18 arcsec farther east, as a control. `pictures.csv` in the folder of the pictures describes the others.
- **Not repeated here:** the search, the adding up of the images, the measuring, and the searches for other and false orbits.

## How to cite

Magvas, Eric (2026). 41 candidate moons of Jupiter: positions from 2001 to 2022 and orbits. https://skydex.org/jupiter-forty-one-moon-candidates

Reported to the Minor Planet Center on December 30 and 31, 2026: tickets MPCHLP-7940 to 7943, 7948, 7949, 7961, 7964, 7965, 7971, 7973, 7976, 7986, 7988 and 7994.
