# EMv81, a candidate moon of Jupiter in the Himalia group: the files

Copyright (c) 2027 Mars Projects LLC. Text, tables, positions and pictures: CC BY 4.0, please credit Eric Magvas. Programs: MIT License.

## Check it in two minutes

**Without any program of mine.** Open the link in the column `sighting_2026` of `horizons.csv`. It gives my orbit to JPL's Horizons, which calculates where EMv81 stood on January 21, 2026, as seen from the Magellan telescopes. Compare with `sighting_2026.csv`: two positions that other observers reported from there, and that I did not use. They lie 0.5 and 0.6 arcsec from Horizons' places. The link in the column `ephemeris_2027` gives the places from January to May 2027; they differ from `ephemeris_2027.csv` by up to 1 arcsec, because Horizons takes Jupiter as a point, without its flattening and its moons.

**With Python.** You need numpy, scipy, astropy and jplephem (`pip install numpy scipy astropy jplephem`) and JPL's planet file [de440s.bsp](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp) (33 MB) in this folder. Then:

    python check.py
    python check.py 2018

The first one compares my ten positions and the two of the others with the orbit. The second one leaves out my two positions of 2018, fits the orbit to the other eight, and shows where it puts EMv81 in May 2018. Its last line should be: `2 positions left out: median distance 0.19, largest 0.32 arcsec`.

## Repeat everything

| Command | What it does | Time |
|---|---|---|
| `python count_again.py` | counts the numbers in the text and the table again from the files, and names those that the files can't show | seconds |
| `python fit_orbit.py` | fits the orbit; writes `orbits.csv` and `covariances.csv` | seconds |
| `python leave_one_season_out.py` | where the other years put each year; writes `seasons_left_out.csv` | seconds |
| `python mean_orbits.py` | average orbits and groups, also of the known moons; writes `mean_orbits.csv` and `group_chart.csv` | about a minute |
| `python ephemeris_2027.py` | writes `ephemeris_2027.csv` | seconds |
| `python horizons.py` | writes `horizons.csv` | seconds |

`output.txt` is what `fit_orbit.py` and `leave_one_season_out.py` print. Nothing connects to the internet.

## Files

Every column of every table is explained in `COLUMNS.txt`.

| File | What it is |
|---|---|
| `positions_blanco.psv`, `positions_cfht.psv` | my six and four positions (ADES), as they went to the Minor Planet Center |
| `images.csv` | the 23 exposures behind them |
| `sighting_2026.csv`, `sightings_near.csv` | the earlier sighting by others against the orbit, and all public sightings within half a degree of the orbit |
| `predictions.csv` | places that I wrote down before I looked there: every look, hits and misses |
| `other_nights.csv` | light at the calculated place on all other nights |
| `blind_test.csv` | the blind test, night by night |
| `second_measurement.csv` | the ten positions measured again by separate programs |
| `orbits.csv`, `covariances.csv` | the orbit with its errors, and the full covariances |
| `seasons_left_out.csv` | the orbit without one year against the positions of that year |
| `mean_orbits.csv`, `group_chart.csv`, `known_moons.csv` | average orbits of EMv81 and of the 107 known outer moons; the Himalia group for the chart; JPL's starting places |
| `horizons.csv` | the orbit in the form that JPL Horizons takes, with two links |
| `ephemeris_2027.csv` | where to look from January 5 to May 30, 2027 |
| `jupiter_orbit.py`, `start.csv` | the orbit calculation used by all programs, and a rough starting point for the fit |
| `CITATION.cff`, `acknowledgments.txt` | how to cite, and the lines that the archives ask for |

## What to know about the numbers

- **Positions:** the rows are unchanged from the two files that went to the Minor Planet Center on January 1, 2027 (submissions 2027-01-01T16:29:47.554_0000CU9k and 2027-01-01T16:29:50.976_0000CU9l). They are measured against Gaia DR3. Six come from several exposures added up along the motion of the object (note K), four from one. The time is then the middle of the exposure named in `obsSubID`, and the position is for that time. The static sky was subtracted first, except on August 30, 2022. For February 27, 2003, only the raw exposures were available; I corrected them with the overscan and a flat field from 24 other exposures of that night.
- **The way to the orbit:** a first orbit came from three dots of February 26, 27 and 28, 2003 and two of September 1 and 2, 2019. It gave the place in 2017 and 2018 to 2 to 5 arcsec. I saved these places and looked on four nights. None passed the limit that I had set (at most 2 of 100 other places as bright). Two dots, of March 26, 2017 and May 12, 2018, fitted one orbit with the five others, each within 0.8 times its error, so I took them into the orbit. They prove nothing by themselves. Then I saved the places on ten more nights and looked again, at exactly these places. On eight of them together there is 4.8 times the noise (7.7 expected). On May 11, 2018 a star covers the place, and December 9, 2001 is far too bright to be the object alone. With this night in the sum, the limits that I had set were met, but for that reason I don't count this test on the page. `predictions.csv` has every one of these looks.
- **August 30 and September 2, 2022:** the places on these nights, known to 0.2 arcsec, were saved at the same time, 05:12 UT on January 1, 2027, together with those on 23 other nights. I looked there a few hours later. Exactly at the places there is light of 6.2 and 3.8 times the noise. The two positions of August 30, 2022 that went to the Minor Planet Center lie 0.24 and 0.11 arcsec from the places saved beforehand. On September 2, only the first position is strong enough (0.14 arcsec from its place), so this night is not among my positions. On the other 13 of the 25 nights, little light was to be expected; eleven of them stand in `other_nights.csv`, two I did not measure (January 8 and August 30, 2023, one short exposure each).
- **February 8, 2003:** the place was saved at 10:25 UT on January 1, 2027, with a checksum and with limits for a hit: at least 3.5 times the noise, at least 35% of the light expected, at most 1 of 1,000 other places as bright. These three images had been in no search. Result: 4.5 times the noise, 98% of the light expected, 0 of 3,997 places. With the orbit of this page, which doesn't know this night, it is 4.3.
- **The sighting by others:** the Minor Planet Center's file of isolated tracklets of January 1, 2027 has 21,238 sightings within 5 degrees of Jupiter since January 2000. 143 of them come within half a degree of the orbit, and only j3124c3 comes closer than 122 arcsec. (The next one, ABR64P of November 27, 2000, has one position 108 arcsec away, and it moves differently.) The chance that one of the other 142 would lie within 0.58 arcsec by luck is 142 x (0.58 / 1800)^2, 1 in 68,000. I compared about 150 orbits with the file in this way, so one lucky match as close as this one would turn up in about 1 of 450 such searches. Its motion fits, too: it differs by 0.3 arcsec an hour, 0.07 arcsec over the 14 minutes between the two positions. I saw this sighting only after the orbit was finished.
- **The blind test:** the three paths were thrown off by 20 to 80 arcsec on every night, so that none of them led to the object. All seven nights are nights on which I had found it: a chance path through the same dots would have been found again, too. Which one was real was saved with a checksum and opened only after the answer had been saved. The seven nights were February 26, 27 and 28, 2003, March 26, 2017, May 12, 2018, and September 1 and 2, 2019. `blind_test.csv` has the path that was found.
- **Other nights:** `other_nights.csv` has all 28 other nights whose public images I have and that show the place. On 17, neither a star nor a gap is in the way, and light on them had not helped me to find the object. Separate programs measured them, at the place that their own orbit gives. The poorest is March 23, 2017. Three measurements of it exist: 0.5 times the noise where 2.5 was expected (the separate programs), 1.0 of 3.2 (when I looked at the place saved beforehand, `predictions.csv`) and 0.3 of 4.5 (the programs behind my positions, column `own_found`). They expect different amounts, because they take the brightness of the object from different nights and weigh the images differently. All three say the same: almost nothing.
- **Another orbit?** A search from several thousand starting points finds no other orbit for the ten positions, and none with one year left out either.
- **Brightness:** at equal distances and full light, the object is 0.24 +- 0.21 magnitudes brighter on August 30, 2022 than on the other four nights; without this correction, it is 0.48. The eleven images of July 12, 2010, from the Canada-France-Hawaii Telescope, show nothing at its two places of August 30, 2022, down to r = 24.8 (5 times the noise).
- **Pictures:** every window is centered where the orbit puts the object, not where I measured it. North is up, east is left, nothing is drawn. The brightness is in units of the noise. In `added-up.webp`, each night counts by its strength. `pictures.csv` in the folder of the pictures describes the windows of `six-nights.webp`.
- **Not repeated here:** the search, the adding up of the images, the measuring, and the search for other orbits.

## How to cite

Magvas, Eric (2027). EMv81, a candidate moon of Jupiter in the Himalia group: positions from 2003 to 2022 and orbit. https://skydex.org/jupiter-moon-candidate-emv81

The first sighting, tracklet j3124c3 of January 21, 2026, belongs to its observers (Magellan Baade Telescope, station 269, program code 7).
