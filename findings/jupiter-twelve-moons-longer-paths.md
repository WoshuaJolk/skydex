---
# Copyright (c) 2026 Mars Projects LLC. Text, tables, positions and pictures: CC BY 4.0, please credit Eric Magvas. Code: MIT.
id: jupiter-twelve-moons-longer-paths
name: "12 candidate moons of Jupiter"
batch_count: 12
short_description: "Twelve candidate moons of Jupiter, first published by others, now followed through 16 to 21 years of public images"
claim: "Twelve candidate satellites of Jupiter (r = 23.6 to 24.5) that others published first, found independently in Blanco and CFHT images, then also measured in Subaru images: one orbit each over 16 to 21 years (166 positions, rms 0.07 to 0.18 arcsec). Nine orbits pass within 0.6 arcsec of later sightings by others; seven were found or extended with such help."
claim_type: confirmation
kind: Irregular satellite of Jupiter
uat:
- Jovian satellites
- Irregular satellites
- Orbit determination
- Astrometry
moving: true
discoverer: Eric Magvas (@ericmagvas)
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: "findings/assets/jupiter-twelve-moons-longer-paths/emv11-nine-nights.webp"
  cutout_label: "EMv11 where its orbit puts it, on nine nights from 2001 to 2022; 12 arcsec per window"
  cutouts:
  - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv11-nine-nights.webp"
    label: "EMv11 where its orbit puts it, on nine nights from 2001 to 2022; 12 arcsec per window"
  - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv11-beside.webp"
    label: "Control: the same nine nights, 18 arcsec beside EMv11. Nothing in the middle"
  - src: "findings/assets/jupiter-twelve-moons-longer-paths/twelve-moons.webp"
    label: "All twelve, 8 by 11 arcsec per window, one night each: EMv37, 38, 39, 40 (top), EMv41, 15, 47, 60 (middle), EMv61, 67, 64, 11 (bottom)"
  - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv60.webp"
    label: "EMv60: 2010-09-08, Canada-France-Hawaii Telescope, MegaCam, 24 arcsec wide"
  - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv47.webp"
    label: "EMv47: 2010-09-08, Canada-France-Hawaii Telescope, MegaCam, 24 arcsec wide"
  - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv39.webp"
    label: "EMv39: 2017-03-26, Blanco 4-m, Dark Energy Camera, 24 arcsec wide"
  - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv64.webp"
    label: "EMv64: 2005-03-11, Subaru Telescope, Suprime-Cam, 24 arcsec wide"
  crosshair: false
  scale_label: North up, east left
coords:
  ra_deg: 134.9672818
  dec_deg: 18.8655217
  epoch_mjd: 52694.42469
identifiers:
- EMv11
- EMv15
- EMv37
- EMv38
- EMv39
- EMv40
- EMv41
- EMv47
- EMv60
- EMv61
- EMv64
- EMv67
- JMRD302
- JMRD203
- JMRD251
- JMRD206
- S03B008
- JMRD303
- JMRD201
- JUL0005
- JMRDS49
- JMRD214
- S02B003
- JMRD231
- S03B005
- JMRD243
- JMRD216
- JMRD304
- jw8120c
- j20r112a25
- j35r115a26
- J4c8
- j4c103b
- K705508
- j1c010a
- S85180
- as09c6c
- j3c130a
- j1c040a
- j4c1101
- j1133c8
- JMRDS10
- j1c137c
- j4c016a
- S85279b
- j4c114a
summary_rows:
- label: Published first by
  value: "Sam Deen, Maia K, K Ly, Aditya Singh, Anton Sibilev and Paul Friend"
  dim: "in December 2026; EMv47 and EMv60 first by Edward Ashton, Matthew Beaudoin and Brett Gladman, in 2020"
- label: Published positions
  value: "91 of 96 within 1 arcsec of my orbits"
  dim: "no orbit uses them; the other five are from February 12, 2003"
- label: Same object under two names
  value: JMRD206 = JMRD251 and JMRD216 = JMRD304
- label: Recorded by others in later years
  value: "9 of 12, but only two of these orbits were made without them"
  dim: "all nine seem to come from Scott Sheppard's surveys; 2.3 to 6.6 years after the last image I used; 31 positions, median distance 0.21 arcsec; none of 239 false orbits, the same ones moved 30 to 600 days ahead, matched anything"
- label: "Seen in seasons that their orbits don't use"
  value: "all twelve, at 3.7 to 9.5 times the noise"
  dim: "light exactly at the calculated place, nothing searched; 65 nights, counted per object, none of which had helped to find it"
- label: Weakest fit
  value: EMv64
  dim: "a misfit this large happens by chance in 1.6 of 100 cases"
- label: Size and orbit
  value: "about 2 to 3 km (1 to 2 miles) wide, about two years per orbit"
  dim: width if they reflect 4% of the light
- label: Groups
  value: "8 Carme, 3 Pasiphae, 1 Ananke"
  dim: "by average orbit; all twelve move backward"
- label: Where to look
  value: "all twelve known to 1 arcsec in mid-January 2027"
  dim: "a large telescope could check them in one night; positions from January 5 to May 30, 2027 in ephemeris_2027.csv"
- label: Status
  value: candidates, not yet confirmed
  dim: "reported to the Minor Planet Center on December 30 and 31, 2026"
reproduce:
  command: "cd findings/code/jupiter-twelve-moons-longer-paths && python3 check_one.py EMv61 de440s.bsp"
  files:
  - path: "findings/code/jupiter-twelve-moons-longer-paths/README.md"
    label: "Start here: a check in two minutes, what the files are, how to repeat everything"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/check_one.py"
    label: "One object in seconds: my positions and those of other observers against its orbit"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/count_again.py"
    label: "Counts the main numbers in the text and the table again from the files"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/ephemeris_2027.csv"
    label: "Where to look: predicted positions, brightness, motion and errors, January 5 to May 30, 2027"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/orbits.csv"
    label: The twelve orbits with their errors
  - path: "findings/code/jupiter-twelve-moons-longer-paths/covariances.csv"
    label: Covariances of the orbits
  - path: "findings/code/jupiter-twelve-moons-longer-paths/mean_orbits.csv"
    label: "Average orbits of the twelve and of the 107 known outer moons"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/groups_chart.csv"
    label: The backward ones among them (the chart)
  - path: "findings/code/jupiter-twelve-moons-longer-paths/horizons.csv"
    label: "The orbits in the form that JPL Horizons takes, with a link for each object"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/horizons_distances.csv"
    label: "My 166 positions against the paths that JPL Horizons calculates"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/positions_blanco.psv"
    label: "The 92 positions from the Dark Energy Camera (ADES)"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/positions_cfht.psv"
    label: "The 40 positions from the Canada-France-Hawaii Telescope (ADES)"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/positions_subaru.psv"
    label: "The 34 positions from the Subaru Telescope (ADES)"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/flags.csv"
    label: "Three positions that are less certain than their rows say"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/published.csv"
    label: "The 96 positions of others, compared with the orbits"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/left_out_seasons.csv"
    label: "Every season left out once and searched for: what was found, and how rare such light is"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/season_paths.py"
    label: "Calculates the searched paths of that test again, and how many tests a random path would pass"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/tracklets.csv"
    label: "17 sightings by other observers in the Minor Planet Center's public file, compared with the orbits"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/tracklet_positions.csv"
    label: Their 67 single positions
  - path: "findings/code/jupiter-twelve-moons-longer-paths/unused_nights.csv"
    label: "Light at the calculated position, 151 cases of an object on a night that is not in its orbit"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/unused_light.py"
    label: "How much light the objects show on those nights, and how much my choice of nights explains"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/nights_left_out.csv"
    label: "The 95 nights that I measured and did not use, with the reasons"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/known_objects.csv"
    label: "15 known asteroids measured the same way, compared with JPL"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/images.csv"
    label: "The names of the 302 exposures behind the positions"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/COLUMNS.txt"
    label: What every column means, with units
  - path: "findings/code/jupiter-twelve-moons-longer-paths/fit_orbits.py"
    label: "One orbit for each object, from the position files alone"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/leave_one_season_out.py"
    label: The test with one season left out
  - path: "findings/code/jupiter-twelve-moons-longer-paths/chart.csv"
    label: Distances in that test
  - path: "findings/code/jupiter-twelve-moons-longer-paths/mean_orbits.py"
    label: Makes mean_orbits.csv
  - path: "findings/code/jupiter-twelve-moons-longer-paths/ephemeris_2027.py"
    label: Makes ephemeris_2027.csv
  - path: "findings/code/jupiter-twelve-moons-longer-paths/horizons.py"
    label: "Makes horizons.csv and links for other times and telescopes"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/jupiter_orbit.py"
    label: "The orbit calculation used by all programs"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/known_moons.csv"
    label: "The 107 known outer moons, from JPL Horizons"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/start.csv"
    label: Rough starting points for the fits
  - path: "findings/code/jupiter-twelve-moons-longer-paths/output.txt"
    label: "What fit_orbits.py and leave_one_season_out.py printed"
  - path: "findings/code/jupiter-twelve-moons-longer-paths/CITATION.cff"
    label: How to cite
  - path: "findings/code/jupiter-twelve-moons-longer-paths/acknowledgments.txt"
    label: "Acknowledgments that the archives ask for"
  data_inputs: "Needs Python 3.9 or later with numpy, scipy, astropy and jplephem, and JPL's planet file de440s.bsp (33 MB, https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp). The images are in the NOIRLab Astro Data Archive and at the Canadian Astronomy Data Centre, under the names in images.csv"
credit:
  observed_by: "Dark Energy Camera on the Víctor M. Blanco 4-meter Telescope: based on observations at NSF Cerro Tololo Inter-American Observatory, a program of NOIRLab (NOIRLab Prop. ID 2017A-0367, 2018A-0393 and 2022A-246202; PI: S. Sheppard; Prop. ID 2019B-1010; PI: J. Peña), which is managed by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the U.S. National Science Foundation. Canada-France-Hawaii Telescope: programs 03AC17, 03BC10, 09BD94 and 16BP06 (PI: B. Gladman), 10AD95, 10BD94, 11AD91 and 11BD92 (PI: C. Veillet), 03AH55 (PI: S. Sheppard), h43a (PI: D. Jewitt) and 03ALP3 (CFHT Legacy Survey). Suprime-Cam on the Subaru Telescope: programs o01329, o02323, o04230, o09135"
  measured_by: Eric Magvas
  found_by: "EMv47 and EMv60 were published first in 2020, by Edward Ashton, Matthew Beaudoin and Brett Gladman. All twelve were published in December 2026 by Sam Deen, Maia K, K Ly and Aditya Singh (JMRD, JMRDS, S02B and S03B names), Anton Sibilev (JUL0005) and Paul Friend (jw8120c, first reported by observers at Cerro Tololo in 2018; Owen Colegrove then found it in images of 2003 and 2009, and the six positions lie within 0.3 arcsec of my orbit). Found independently by Eric Magvas. For five of the twelve, his first orbit over several years also needed isolated sightings by others from the Minor Planet Center's public file. The 17 sightings on the paths come from observers at Cerro Tololo (code 807), Las Campanas (269 and 304) and Maunakea (568, T09, T14 and T15); by their program codes, 11 of them seem to come from Scott Sheppard's surveys; by their labels, JMRD201 (EMv41) and JMRDS10 (EMv61) are by Sam Deen's team"
data:
  survey: "Dark Energy Camera (Blanco 4-meter Telescope), Canada-France-Hawaii Telescope and Suprime-Cam (Subaru Telescope)"
  release: "Public images from the NOIRLab Astro Data Archive and the Canadian Astronomy Data Centre, 2001 to 2022"
  usage_rules: "Public archive data. Only positions, image names and small processed pictures are included. The lines that the archives ask for are in acknowledgments.txt"
known_check:
  date: "2026-12-31"
  sources:
  - "JPL's 115 known moons of Jupiter, December 30, 2026"
  - "The Minor Planet Center's file of isolated tracklets, December 30, 2026"
  - "Candidate moons that others had published on skydex.org and GitHub by December 31, 2026"
  - "Ashton, Beaudoin and Gladman 2020, PSJ 1, 52 (https://doi.org/10.3847/PSJ/abad95): 52 detections in images of September 8, 2010, without orbits"
  result: "None of the twelve is a known moon. Others published all twelve: eleven before I reported them, and jw8120c about four hours after."
reported_to: "Minor Planet Center, December 30 and 31, 2026: tickets MPCHLP-7941, MPCHLP-7979, MPCHLP-7985 and MPCHLP-7986, and submissions 2026-12-31T16:02:40.365_0000CTiy, 2026-12-31T16:02:45.713_0000CTiz, 2026-12-31T16:03:33.813_0000CTj4, 2026-12-31T16:03:39.053_0000CTj5 and 2026-12-31T16:03:44.278_0000CTj7. Waiting for review"
viewer_data:
  plot:
    made_from: {"file": "findings/code/jupiter-twelve-moons-longer-paths/groups_chart.csv", "x": "mean_a_million_km", "y": ["mean_i_deg"], "by": "kind"}
    mode: "scatter"
    x_label: "Average semi-major axis (million km)"
    y_label: "Average inclination (degrees), backward moons only"
    series:
      - label: "Known moons (JPL)"
        style: points
        points:
          [[23.46, 147.8], [23.68, 157.3], [23.14, 164.5], [21.03, 147.5], [23.79, 145.5], [23.64, 150.1], [23.1, 164.7], [22.93, 164.8],
           [20.89, 147.7], [23.3, 164.4], [21.06, 148.8], [23.03, 164.2], [22.98, 165], [20.93, 148.1], [23.79, 150.8], [20.97, 147.9],
           [21.1, 150], [23.06, 164.4], [22.89, 149.1], [20.82, 148.2], [19.26, 145.3], [20.9, 144.4], [23.54, 149.3], [23.05, 164.3],
           [22.84, 164.5], [23.34, 152.1], [20.82, 147.4], [23.77, 155.9], [20.97, 150.8], [23.09, 164.3], [23.02, 164.4], [20.91, 154.3],
           [23.06, 165], [23.65, 146.4], [24.2, 141.3], [23.15, 164.4], [23.18, 164.5], [20.79, 147.5], [20.8, 145.4], [20.33, 145.5],
           [22.9, 151.7], [23.05, 165], [22.6, 146.2], [23.74, 146.1], [20.76, 148], [23.15, 164.3], [22.95, 164.2], [20.94, 147.8],
           [23.2, 164.5], [23.25, 149.7], [20.96, 147.7], [22.82, 164.6], [21.76, 155.6], [23.12, 164.8], [20.99, 149.8], [22.92, 148.7],
           [23.2, 164.4], [23.38, 164.6], [20.96, 149.9], [20.88, 147.5], [23.82, 144], [22.88, 165], [23.4, 164.8], [20.95, 150.8],
           [20.93, 148], [20.78, 147.9], [23.02, 164.7], [23.42, 165.1], [22.87, 164.6], [22.72, 164.4], [23.11, 147.6], [22.74, 164.5],
           [23.07, 164.4], [21.02, 148.2], [21.08, 145.1], [22.99, 164.9], [23.27, 165.1], [23.46, 164.9], [23.53, 164.4], [23.87, 148.3],
           [22.79, 164.7], [23.58, 164.6], [21.49, 150.2], [23.24, 164.8], [23.27, 165], [22.84, 164.5], [23.41, 142.5], [23.17, 149.1],
           [23.01, 164.3], [22.92, 164.6], [23.31, 149.7], [20.98, 147.2]]
      - label: "Candidates (this entry)"
        style: points
        points:
          [[22.87, 164.5], [22.87, 164.8], [23.44, 143.9], [22.95, 164.7], [20.96, 148.9], [23.01, 164.7], [23.15, 164.5], [23.27, 164.5],
           [23.38, 164.4], [23.18, 149.4], [22.97, 164.6], [23.28, 150.8]]
---

## Plain-language summary
Sam Deen, Maia K, K Ly, Aditya Singh, Anton Sibilev and Paul Friend published these twelve possible moons of Jupiter in December 2026, most of them from images of a single year; Edward Ashton, Matthew Beaudoin and Brett Gladman had published two of them in 2020. I found the same twelve in public telescope images and noticed only afterward that others had published them. I followed each one through 16 to 21 years of images and worked out its orbit, so it can be found again. They are probably dark rocks, 2 to 3 kilometers (1 to 2 miles) wide, and orbit backward, against the planet's spin. They are candidates until the Minor Planet Center confirms them.

## Introduction
A moon that was seen in only one year is soon lost again. In the table, the JMRD, JMRDS, S02B and S03B names are those of the [Jovian Moon Hunt](https://github.com/thunkii/jovian-moon-hunt) (Deen, K, Ly and Singh), [JUL0005](https://skydex.org/moonsearch-iii-jupiter-2003-2026) is Sibilev's and [jw8120c](https://skydex.org/jupiter-irregular-moon-candidate-2003-2018) Friend's. These two came with orbits over 19 and 15 years; the one of JUL0005 is longer than mine.

## Methods
I searched images from the Blanco and Canada-France-Hawaii telescopes as for my [41 candidates](https://skydex.org/jupiter-forty-one-moon-candidates), and then also measured images from the Subaru Telescope: two positions per night against Gaia stars, within about 0.9 arcsec of an orbit through all sightings, those by others included. The final orbits use only my positions. The groups are families of moons on similar orbits, assigned by average orbits as in [Brozović and Jacobson 2017](https://doi.org/10.3847/1538-3881/aa5e4d); in the chart, the twelve lie among the known ones.

## Results
**Nearly all published positions lie on my orbits,** which don't use them. Of the 96 published in December 2026, 91 are within 1 arcsec. The other five, from February 12, 2003 (two of JMRD231, three of JMRD243), are 11 to 16 arcsec away and probably show something else; the rest of both candidates fits. The seven published in 2020 (EMv47 and EMv60) lie 0.8 to 1.2 arcsec away.

**Four published candidates are only two objects.** JMRD206 (2002) and JMRD251 (2003) are both EMv39, and JMRD216 (2002) and JMRD304 (2005) are both EMv64. The Jovian Moon Hunt has since merged both pairs and fitted all twelve again, with most of my positions.

**Seen in seasons that their orbits don't use.** For all twelve, I have images from seasons (usually all nights of one year) that their orbits don't use and that had not helped me to find them. I took the light exactly at the calculated place, without searching, and added up all those nights. Each object shows, at 3.7 to 9.5 times the noise.

**Same light with one season left out.** I left out one season of an object and searched its images along every path near the orbit in the table that the other seasons allow, out to twice their error. In 18 of 19 tests that could fail, for eight of the twelve, the strongest light lay within 1 arcsec of my positions. That shows only that nothing brighter lies on those paths; a chance spot that I had accepted would nearly always pass, too. But light that strong is rare: in 15 of the 19, none of 20,000 overlapping searches nearby found as much. For a single night, that means a chance below about 1 in 40 to 1 in 1,000. EMv40 failed in 2017, where the path lay 1.2 arcsec away (`README.md`).

**Sightings by others from later years also lie on nine of the orbits.** All nine seem to come from Scott Sheppard's surveys in 2021, 2024 and January 2026. The Jovian Moon Hunt published eight of these nine matches on December 31, 2026, Anton Sibilev the ninth (EMv15). I found or extended seven of the nine orbits with such sightings, so they test only two: EMv60 (found both with and without) and EMv61. The six positions for these two lie within 0.4 arcsec, all 31 within 0.6.

**Check one yourself.** [JPL's Horizons](https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND=%27%3B%27&OBJECT=%27EMv61%27&EPOCH=2457838.75&ECLIP=J2000&EC=0.279888743915&QR=3.162249904383&TP=2459423.291319001&OM=26.6094758330&W=343.4351869195&IN=5.1278403882&MAKE_EPHEM=YES&OBJ_DATA=NO&EPHEM_TYPE=OBSERVER&CENTER=%27T09%40399%27&TLIST=%272460647.085410%202460647.091540%27&TLIST_TYPE=JD&TIME_TYPE=UT&QUANTITIES=%271%27&ANG_FORMAT=DEG&CSV_FORMAT=YES) puts EMv61, from my orbit, at 77.23115, +21.91101 degrees on December 2, 2024, 14:03 UT. The Subaru Telescope recorded a dot at 77.23122, +21.91098 (j1c137c in the Minor Planet Center's public file), 0.3 arcsec away. By my own calculation, which also counts Jupiter's flattening and its large moons, it is 0.1.

|Object|Published as|Their years|My years (nights)|Theirs, arcsec|Group|Axis, million km|Inclination|Eccentricity|rms, arcsec|
|---|---|---|---|---|---|---|---|---|---|
|EMv11*|jw8120c|2003 to 2018|2001 to 2022 (9)|0.14|Carme|22.9|164.5°|0.27|0.10|
|EMv15|JUL0005|2005 to 2024|2005 to 2022 (8)|0.12|Carme|22.9|164.8°|0.27|0.10|
|EMv37|JMRD302|2005|2003 to 2022 (7)|0.14|Pasiphae|23.4|143.9°|0.42|0.07|
|EMv38|JMRD203|2002|2001 to 2022 (7)|0.11|Carme|22.9|164.7°|0.26|0.14|
|EMv39*|JMRD251, JMRD206, S03B008|2002 and 2003|2002 to 2022 (8)|0.14 / 0.27 / 0.11|Ananke|21.0|148.9°|0.24|0.10|
|EMv40|JMRD303|2005|2005 to 2022 (5)|0.12|Carme|23.0|164.7°|0.26|0.18|
|EMv41|JMRD201|2005|2005 to 2022 (6)|0.80|Carme|23.1|164.5°|0.27|0.17|
|EMv47*†|JMRDS49|2010|2002 to 2018 (7)|0.09|Carme|23.3|164.5°|0.25|0.10|
|EMv60†|JMRD214, S02B003|2002 and 2010|2002 to 2022 (8)|0.18 / 0.09|Carme|23.4|164.4°|0.26|0.09|
|EMv61|JMRD231, S03B005|2003|2002 to 2022 (7)|0.19 / 0.19|Pasiphae|23.2|149.4°|0.34|0.16|
|EMv64*|JMRD216, JMRD304|2002 and 2005|2002 to 2018 (5)|0.15 / 0.11|Carme|23.0|164.6°|0.27|0.12|
|EMv67*|JMRD243|2003|2003 to 2019 (6)|0.19|Pasiphae|23.3|150.8°|0.30|0.12|

Theirs: how far their positions lie from my orbit (median, in the order of the names). Axis (half the length of the orbit), inclination (above 90°: backward) and eccentricity (0: a circle) are averages over 1950 to 2090. rms: typical distance of my positions from the orbit, per coordinate. *: sightings by others helped to find the orbit. †: published first [in 2020](https://doi.org/10.3847/PSJ/abad95), from one night in 2010, as j20r112a25 (EMv47) and j35r115a26 (EMv60). 1 arcsec is about 1/1,900 of the Moon's width. [Pictures of all twelve](https://github.com/dexes-org/skydex/tree/main/findings/assets/jupiter-twelve-moons-longer-paths)

## Discussion
The weak points:

- **Same images:** for nine of the twelve, some of the images I used are also behind the positions published in December 2026, for EMv47 and EMv60 behind those of 2020, and for five behind sightings in the public file. I measured them separately, those from Subaru only after I had seen the published candidates; without these, EMv39, EMv40, EMv41, EMv64 and EMv67 cover only 2 to 8 years.
- **Help from others:** for EMv11, EMv39, EMv47, EMv64 and EMv67, my first orbit began with sightings from the public file, and five others were extended with them.
- **EMv40, EMv41 and EMv64:** without their nights of 2018 (EMv64: of 2010), another orbit would also fit. The six positions of JMRD201 are 0.8 to 0.9 arcsec from the orbit of EMv41, where 0.3 is expected.
- **Faint:** 12 of my 166 positions are less than 3.5 times as strong as the noise. I rejected 95 more nights, 62 of them as too faint.

## Corrections
- January 1, 2027: Ashton, Beaudoin and Gladman (2020) had already published EMv47 and EMv60, as j20r112a25 and j35r115a26, from images of September 8, 2010. The page now says so. The [Jovian Moon Hunt](https://github.com/thunkii/jovian-moon-hunt) had already matched both. The page also names the leaders of the programs at the Canada-France-Hawaii Telescope. No position and no orbit changes.
- January 1, 2027: new text and new files. The table now gives average orbits instead of those of one day, March 26, 2017. I left out 95 nights, not 96: one of them, December 11, 2001 for EMv11, had gone into its orbit. The first position of EMv61 on February 5, 2003 is less certain than its row says: its error should be 0.11 arcsec, not 0.05, because a faint stationary source is close (`flags.csv`). The widths in the files are about a tenth smaller, because I now correct more exactly for the angle of the sunlight (phase angle). New weak points: without its nights of 2010, another orbit would also fit EMv64; without the Subaru images, five of the orbits cover only 2 to 8 years; and in the search with one season left out, EMv40 failed for its season of 2017. Added: the light in seasons that the orbits don't use, the search with one season left out, the later sightings by others, the check with JPL's Horizons and the positions for 2027. My name now stands without the middle name. My positions and orbits have not changed.
- December 31, 2026: added a weak point that was missing. Without their nights of 2018, other orbits would also fit the remaining positions of EMv40 and EMv41. No number and no conclusion changes.
- December 31, 2026: both positions of EMv60 on September 1, 2019 are less certain than first stated, because stars are close. No other number and no conclusion changes.
- January 1, 2027: `acknowledgments.txt` left out the camera CFH12K, which took the images of December 2001, and now names it. In each of the three position files, two comment lines were longer than the 100 characters that the ADES format allows. They now break at another place. No position, no number and no conclusion changes.
