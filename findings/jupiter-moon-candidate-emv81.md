---
# Copyright (c) 2027 Mars Projects LLC. Text, tables, positions and pictures: CC BY 4.0, please credit Eric Magvas. Code: MIT.
id: "jupiter-moon-candidate-emv81"
name: "Candidate moon of Jupiter in the Himalia group"
short_description: "A possible new moon of Jupiter, about a mile wide, tracked from 2003 to 2022 in public telescope images"
claim: "EMv81 is a candidate satellite of Jupiter, about 2 km wide (r = 24.3), that circles the planet in 268 days. One orbit fits ten positions on five nights from 2003 to 2022 (rms 0.13 arcsec). It also leads, within 0.6 arcsec, to the only earlier report: two positions by others on January 21, 2026, which it does not use."
claim_type: candidate
kind: Irregular satellite of Jupiter
uat:
- Jovian satellites
- Irregular satellites
- Orbit determination
- Astrometry
moving: true
discoverer: Eric Magvas (@ericmagvas)
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: "findings/assets/jupiter-moon-candidate-emv81/added-up.webp"
  cutout_label: "Dot in the middle: the possible moon. Its five nights from 2003 to 2022 added up, each centered where the orbit puts it; 24 arcsec wide. The other spots are what is left of stars"
  cutouts:
  - src: "findings/assets/jupiter-moon-candidate-emv81/added-up.webp"
    label: "Dot in the middle: the possible moon. Its five nights from 2003 to 2022 added up, each centered where the orbit puts it; 24 arcsec wide. The other spots are what is left of stars"
  - src: "findings/assets/jupiter-moon-candidate-emv81/added-up-beside.webp"
    label: "Control: the same five nights, 18 arcsec beside the orbit; 24 arcsec wide. Nothing in the middle; the bright spots are what is left of stars"
  - src: "findings/assets/jupiter-moon-candidate-emv81/six-nights.webp"
    label: "Dot in the middle: the same, night by night, 12 arcsec per window: its five nights and, at the end of the second row, February 8, 2003, where I had predicted it. Bottom row: control, the nights of the top row, 18 arcsec beside. The two other spots in the middle window are stars"
  crosshair: false
  scale_label: "North up, east left; width in each caption"
coords:
  ra_deg: 131.8278692
  dec_deg: 19.4216818
  epoch_mjd: 52697.3419
identifiers:
- EMv81
summary_rows:
- label: "Seen before by others"
  value: "once, on January 21, 2026"
  dim: "two positions with the Magellan Baade Telescope in Chile (tracklet j3124c3), without an orbit; the first sighting is theirs"
- label: "Weakest"
  value: "every single dot is faint: 3.2 to 6.6 times the noise"
  dim: "seven of the ten positions are below 4; on March 23, 2017, almost nothing shows at the place"
- label: "Predicted, then seen"
  value: "on February 8, 2003, August 30 and September 2, 2022, at 4.5, 6.2 and 3.8 times the noise"
  dim: "light exactly at the places that I had written down before I looked; 4.6, 5.0 and 4.4 expected; 0.0, 0.9 and 0.2 of 100 other places are as bright"
- label: "Match with the earlier sighting"
  value: "0.6 arcsec from the calculated place"
  dim: "the place is known to 0.4; by luck, only about one orbit in 70,000 would have one of the 21,238 public sightings near Jupiter this close"
- label: "Size and orbit"
  value: "about 2 km (1.3 miles) wide, 268 days per orbit"
  dim: "width if it reflects 4% of the light"
- label: "Group"
  value: "Himalia"
  dim: "by average orbit; it moves forward, with the spin of the planet, like the 11 known moons of this group"
- label: "Where to look"
  value: "known to 0.2 arcsec in mid-January 2027"
  dim: "positions from January 5 to May 30, 2027 in ephemeris_2027.csv"
- label: "Status"
  value: "candidate, not yet confirmed"
  dim: "reported to the Minor Planet Center on January 1, 2027"
reproduce:
  command: "cd findings/code/jupiter-moon-candidate-emv81 && python3 check.py de440s.bsp"
  files:
  - path: "findings/code/jupiter-moon-candidate-emv81/README.md"
    label: "Start here: a check in two minutes, what the files are, how to repeat everything"
  - path: "findings/code/jupiter-moon-candidate-emv81/check.py"
    label: "My positions and those of the earlier sighting against the orbit, or the orbit without one year against that year"
  - path: "findings/code/jupiter-moon-candidate-emv81/count_again.py"
    label: "Counts the numbers in the text and the table again from the files, and names those that the files can't show"
  - path: "findings/code/jupiter-moon-candidate-emv81/ephemeris_2027.csv"
    label: "Where to look: predicted positions, brightness, motion and errors, January 5 to May 30, 2027"
  - path: "findings/code/jupiter-moon-candidate-emv81/sighting_2026.csv"
    label: "The earlier sighting by others, against the orbit"
  - path: "findings/code/jupiter-moon-candidate-emv81/sightings_near.csv"
    label: "All public sightings within half a degree of the orbit"
  - path: "findings/code/jupiter-moon-candidate-emv81/predictions.csv"
    label: "Places written down before I looked there: every look, hits and misses"
  - path: "findings/code/jupiter-moon-candidate-emv81/other_nights.csv"
    label: "Light at the calculated place on all 28 other nights"
  - path: "findings/code/jupiter-moon-candidate-emv81/blind_test.csv"
    label: "The blind test, night by night"
  - path: "findings/code/jupiter-moon-candidate-emv81/positions_blanco.psv"
    label: "The six positions from the Dark Energy Camera (ADES)"
  - path: "findings/code/jupiter-moon-candidate-emv81/positions_cfht.psv"
    label: "The four positions from the Canada-France-Hawaii Telescope (ADES)"
  - path: "findings/code/jupiter-moon-candidate-emv81/second_measurement.csv"
    label: "The ten positions measured again by separate programs"
  - path: "findings/code/jupiter-moon-candidate-emv81/images.csv"
    label: "The names of the 23 exposures behind the positions"
  - path: "findings/code/jupiter-moon-candidate-emv81/orbits.csv"
    label: "The orbit with its errors"
  - path: "findings/code/jupiter-moon-candidate-emv81/covariances.csv"
    label: "Covariances of the orbit"
  - path: "findings/code/jupiter-moon-candidate-emv81/horizons.csv"
    label: "The orbit in the form that JPL Horizons takes, with two links"
  - path: "findings/code/jupiter-moon-candidate-emv81/seasons_left_out.csv"
    label: "The orbit without one year against the positions of that year"
  - path: "findings/code/jupiter-moon-candidate-emv81/mean_orbits.csv"
    label: "Average orbits of EMv81 and of the 107 known outer moons"
  - path: "findings/code/jupiter-moon-candidate-emv81/group_chart.csv"
    label: "The Himalia group among them (the chart)"
  - path: "findings/code/jupiter-moon-candidate-emv81/COLUMNS.txt"
    label: "What every column means, with units"
  - path: "findings/code/jupiter-moon-candidate-emv81/fit_orbit.py"
    label: "The orbit, from the position files alone"
  - path: "findings/code/jupiter-moon-candidate-emv81/leave_one_season_out.py"
    label: "The test with one year left out"
  - path: "findings/code/jupiter-moon-candidate-emv81/mean_orbits.py"
    label: "Makes mean_orbits.csv and the chart"
  - path: "findings/code/jupiter-moon-candidate-emv81/ephemeris_2027.py"
    label: "Makes ephemeris_2027.csv"
  - path: "findings/code/jupiter-moon-candidate-emv81/horizons.py"
    label: "Makes horizons.csv and links for other times and years"
  - path: "findings/code/jupiter-moon-candidate-emv81/jupiter_orbit.py"
    label: "The orbit calculation used by all programs"
  - path: "findings/code/jupiter-moon-candidate-emv81/known_moons.csv"
    label: "The 107 known outer moons, from JPL Horizons"
  - path: "findings/code/jupiter-moon-candidate-emv81/start.csv"
    label: "Rough starting point for the fit"
  - path: "findings/code/jupiter-moon-candidate-emv81/output.txt"
    label: "What fit_orbit.py and leave_one_season_out.py print"
  - path: "findings/code/jupiter-moon-candidate-emv81/CITATION.cff"
    label: "How to cite"
  - path: "findings/code/jupiter-moon-candidate-emv81/acknowledgments.txt"
    label: "Acknowledgments that the archives ask for"
  data_inputs: "Needs Python 3.9 or later with numpy, scipy, astropy and jplephem, and JPL's planet file de440s.bsp (33 MB, https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp). The images are in the NOIRLab Astro Data Archive and at the Canadian Astronomy Data Centre, under the names in images.csv"
credit:
  observed_by: "Dark Energy Camera on the Víctor M. Blanco 4-meter Telescope: based on observations at NSF Cerro Tololo Inter-American Observatory, a program of NOIRLab (NOIRLab Prop. ID 2017A-0367, 2018A-0393 and 2022A-246202; PI: S. Sheppard), which is managed by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the U.S. National Science Foundation. Canada-France-Hawaii Telescope: program 03AC17 (PI: B. Gladman). The earlier sighting of January 21, 2026 (tracklet j3124c3) belongs to its observers at the Magellan Baade Telescope (station 269, program code 7)"
  measured_by: Eric Magvas
  found_by: "Eric Magvas (the path from 2003 to 2022). The first sighting is that of January 21, 2026, by others: tracklet j3124c3 in the Minor Planet Center's public file"
data:
  survey: "Canada-France-Hawaii Telescope (MegaCam) and Dark Energy Camera (Blanco 4-meter Telescope)"
  release: "Public images from the Canadian Astronomy Data Centre and the NOIRLab Astro Data Archive, 2003 to 2022"
  usage_rules: "Public archive data. Only positions, image names and small processed pictures are included. The lines that the archives ask for are in acknowledgments.txt"
known_check:
  date: "2027-01-01"
  sources:
  - "JPL's 115 known moons of Jupiter, December 30, 2026"
  - "The Minor Planet Center's file of isolated tracklets, January 1, 2027"
  - "Candidate moons that others had published by January 1, 2027: the Jovian Moon Hunt (Sam Deen, Maia K, K Ly and Aditya Singh, https://github.com/thunkii/jovian-moon-hunt), and James Mifflin, Anton Sibilev, Matthew Lee and Paul Friend on skydex.org"
  - "Ashton, Beaudoin and Gladman 2020, PSJ 1, 52 (https://doi.org/10.3847/PSJ/abad95): 52 detections in images of September 8, 2010, without orbits; on that night, EMv81 stood 2.5 degrees from the middle of that field, which is one degree wide"
  result: "EMv81 is not a known moon and not among the candidates of others. One public sighting lies on its orbit: tracklet j3124c3 (Magellan Baade Telescope, January 21, 2026), two positions without an orbit."
reported_to: "Minor Planet Center, January 1, 2027. Waiting for review"
viewer_data:
  plot:
    made_from: {"file": "findings/code/jupiter-moon-candidate-emv81/group_chart.csv", "x": "mean_a_million_km", "y": ["mean_i_deg"], "by": "kind"}
    mode: "scatter"
    x_label: "Average semi-major axis (million km)"
    y_label: "Average inclination (degrees), Himalia group"
    series:
      - label: "Known moons (JPL)"
        style: points
        points:
          [[11.44, 29], [11.71, 28.9], [11.7, 27.2], [11.14, 28], [12.26, 28.1], [11.48, 28.1], [11.4, 30.1], [11.72, 28.7], [11.42, 29.3], [11.1, 27.8], [11.78, 28.1]]
      - label: "Candidate (this entry)"
        style: points
        points:
          [[11.99, 28.1]]
---

## Plain-language summary
I found a faint dot in old public telescope images that may be a new moon of Jupiter, which has 115 known ones. It is probably a dark rock about 2 kilometers (a little over a mile) wide that circles Jupiter once in nine months, in the same direction as the planet spins. Others had seen it once: on January 21, 2026, with a Magellan telescope in Chile. So the first sighting is theirs. What was missing was the path. I followed the dot through five nights from 2003 to 2022, and the path leads to their sighting, although I had not used it. It is a candidate until the Minor Planet Center confirms it.

## Introduction
Himalia, Jupiter's largest outer moon, has ten known smaller companions on similar orbits ([groups of outer moons: Brozović and Jacobson 2017](https://doi.org/10.3847/1538-3881/aa5e4d)). EMv81 would be one more. So far, it was only a dot from a single night in the Minor Planet Center's public file of unidentified sightings.

## Methods
In images of February 26, 27 and 28, 2003 (Canada-France-Hawaii Telescope), I searched for dots that move like a moon of Jupiter, and joined one of them to a pair of dots of September 1 and 2, 2019 (Blanco telescope). Two dots, of March 26, 2017 and May 12, 2018, fitted this rough orbit and made it sharp. They are no test: in areas that wide, 19 and 3 of 100 random places are as bright. The orbit then led to August 30, 2022. On the five nights in the table, I measured two positions each against Gaia stars. February 26, 2003 is not among them, because its two positions disagree, nor are the nights of 2019: their field is so crowded that 9 to 21 of 100 random places are as bright.

## Results
**The sighting by others.** When I had the orbit, I compared it with all 21,238 sightings near Jupiter since January 2000 in the Minor Planet Center's public file. One lies on it: two positions of January 21, 2026 (tracklet j3124c3), 0.6 arcsec from the calculated place, which is known to 0.4, and with the same motion. The next one is 122 arcsec away. By luck, only about one orbit in 70,000 would have one of these sightings this close.

**Predicted, then seen.** I wrote down where the object should be, and only then looked, exactly there. On February 8, 2003, in three images that no search of mine had used, there was light of 4.5 times the noise (4.6 expected), and none of 3,997 other places was as bright. This confirms the object of 2003. On August 30 and September 2, 2022, it was 6.2 and 3.8 times the noise (5.0 and 4.4 expected); 0.9 and 0.2 of 100 other places are as bright. These two nights, the sighting of 2026 and the nights below tie the later dots to the object of 2003.

**Blind test.** Separate programs got three paths, each moved by 20 to 80 arcsec: that of EMv81 and those of two invented moons, without being told which was which. In the images of seven nights, they found one object, on a path within 0.24 arcsec of mine on every night, and nothing along the other two. I had found it on the same nights, so this shows that the light is there, not that it is one moon.

**Other nights.** On 17 nights that are not in the table, September 2, 2022 among them, they took the light exactly where the orbit puts the object. Added up, it is 5.4 times the noise, where 7.6 is expected. The twelve nights after 2003 alone give 4.4 (5.9 expected).

**Check it yourself.** From my orbit, [JPL's Horizons](https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND=%27%3B%27&OBJECT=%27EMv81%27&EPOCH=2458249.5&ECLIP=J2000&EC=0.401033885064&QR=5.248210829852&TP=2458566.246153789&OM=215.7978036014&W=43.0829395401&IN=5.3135078275&MAKE_EPHEM=YES&OBJ_DATA=NO&EPHEM_TYPE=OBSERVER&CENTER=%27269%40399%27&TLIST=%272461061.627847%202461061.637766%27&TLIST_TYPE=JD&TIME_TYPE=UT&QUANTITIES=%271%27&ANG_FORMAT=DEG&CSV_FORMAT=YES) puts EMv81 at 108.74187, +22.81606 degrees on January 21, 2026, 03:04 UT. The dot that the others reported stood at 108.74179, +22.81594, 0.5 arcsec away.

|Night|Telescope|Images|Strength of the two positions, times the noise|Distance from the orbit, arcsec|
|---|---|---|---|---|
|February 27, 2003|Canada-France-Hawaii|3|3.7 and 5.4|0.30 and 0.17|
|February 28, 2003|Canada-France-Hawaii|3|3.2 and 3.7|0.13 and 0.10|
|March 26, 2017|Blanco|7|3.6 and 3.6|0.17 and 0.30|
|May 12, 2018|Blanco|8|3.7 and 6.6|0.24 and 0.05|
|August 30, 2022|Blanco|2|4.6 and 3.7|0.09 and 0.08|

If one of the four years is left out, the orbit from the others comes within 0.45 arcsec of my positions of that year. The errors of single positions are 0.09 to 0.20 arcsec. 1 arcsec is about 1/1,900 of the Moon's width.

## Discussion
The weak points:

- **Every single dot is faint.** Seven of the ten positions are less than 4 times as strong as the noise. Separate programs measured all ten again, within 0.15 arcsec of mine, but two came out weaker: the second of March 26, 2017 at 2.5 times the noise, the first of May 12, 2018 at 3.1.
- **It doesn't always show.** On March 23, 2017, there is almost nothing at the place: 0.3 to 1.0 times the noise in three measurements, where 2.5 to 4.5 is expected. On the 17 nights together, it shows 71% of the light that its brightness would give.
- **The position in 2027 rests on one night.** Without August 30, 2022, it would be known only to 1.1 arcsec in January.
- **Brighter in 2022.** On August 30, 2022, it is 0.5 magnitudes brighter than on the other four nights, about half of it because it was nearer. It isn't a star: eleven images of July 12, 2010 show the same piece of sky without the object.

One good night with a large telescope could settle it.
