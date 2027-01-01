---
# Copyright (c) 2026 Mars Projects LLC. Text, tables, positions and pictures: CC BY 4.0, please credit Eric Magvas. Code: MIT.
id: jupiter-twelve-moons-longer-paths
name: "12 candidate moons of Jupiter"
batch_count: 12
short_description: "Twelve candidate moons of Jupiter that others published first, now followed for up to 21 years"
claim: "Twelve published candidate satellites of Jupiter (r = 23.6 to 24.5), found independently in public DECam and CFHT images and then measured in Subaru images too: 166 positions from 2001 to 2022 give each one orbit over 16 to 21 years, with an rms of 0.07 to 0.18 arcsec per coordinate. None of the 96 positions that others had published is in these orbits: 91 lie within 1 arcsec of them, and five from February 12, 2003 do not fit. JMRD206 and JMRD251 are one object, and so are JMRD216 and JMRD304."
claim_type: confirmation
kind: Irregular satellite of Jupiter
uat: ["Jovian satellites", "Irregular satellites", "Orbit determination", "Astrometry"]
moving: true
discoverer: "Eric Magvas (@ericmagvas)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: "findings/assets/jupiter-twelve-moons-longer-paths/twelve-moons.webp"
  cutout_label: "EMv37, 38, 39, 40 (top), EMv41, 15, 47, 60 (middle), EMv61, 67, 64, 11 (bottom): each on one night, several images added up along its path"
  cutouts:
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/twelve-moons.webp"
      label: "EMv37, 38, 39, 40 (top), EMv41, 15, 47, 60 (middle), EMv61, 67, 64, 11 (bottom): each on one night, several images added up along its path"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv37.webp"
      label: "EMv37: 2018-05-12, Blanco 4-m, Dark Energy Camera"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv38.webp"
      label: "EMv38: 2018-05-12, Blanco 4-m, Dark Energy Camera"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv39.webp"
      label: "EMv39: 2017-03-26, Blanco 4-m, Dark Energy Camera"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv40.webp"
      label: "EMv40: 2018-05-12, Blanco 4-m, Dark Energy Camera"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv41.webp"
      label: "EMv41: 2018-04-12, Blanco 4-m, Dark Energy Camera"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv15.webp"
      label: "EMv15: 2018-05-11, Blanco 4-m, Dark Energy Camera"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv47.webp"
      label: "EMv47: 2010-09-08, Canada-France-Hawaii Telescope, MegaCam"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv60.webp"
      label: "EMv60: 2010-09-08, Canada-France-Hawaii Telescope, MegaCam"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv61.webp"
      label: "EMv61: 2003-02-06, Subaru Telescope, Suprime-Cam"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv67.webp"
      label: "EMv67: 2018-05-12, Blanco 4-m, Dark Energy Camera"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv64.webp"
      label: "EMv64: 2005-03-11, Subaru Telescope, Suprime-Cam"
    - src: "findings/assets/jupiter-twelve-moons-longer-paths/emv11.webp"
      label: "EMv11: 2009-09-15, Canada-France-Hawaii Telescope, MegaCam"
  crosshair: false
  fov_arcsec: 24
  scale_label: "24 arcsec across, north up, east left"
coords:
  ra_deg: 134.9672818
  dec_deg: 18.8655217
  epoch_mjd: 52694.42469
identifiers: ["EMv11", "EMv15", "EMv37", "EMv38", "EMv39", "EMv40", "EMv41", "EMv47", "EMv60", "EMv61", "EMv64", "EMv67", "JMRD302", "JMRD203", "JMRD251", "JMRD206", "S03B008", "JMRD303", "JMRD201", "JUL0005", "JMRDS49", "JMRD214", "S02B003", "JMRD231", "S03B005", "JMRD243", "JMRD216", "JMRD304", "jw8120c", "j20r112a25", "j35r115a26"]
summary_rows:
  - label: "Positions"
    value: "166, two per night"
    dim: "5 to 9 nights for each object, over 16 to 21 years"
  - label: "Positions of others"
    value: "96, none of them in an orbit"
    dim: "91 lie within 1 arcsec of the orbits, five from February 12, 2003 do not fit"
  - label: "One object each"
    value: "JMRD206 = JMRD251"
    dim: "and JMRD216 = JMRD304"
  - label: "One season left out"
    value: "60 of 60 seasons tested"
    dim: "least well EMv64 in 2005: a miss that large happens by chance in 2 of 100 cases"
  - label: "Weakest fit"
    value: "EMv64"
    dim: "its misfit is 28 where about 14 is expected"
  - label: "Reported"
    value: "Minor Planet Center, December 30 and 31, 2026"
    dim: "waiting for review"
reproduce:
  command: "cd findings/code/jupiter-twelve-moons-longer-paths && python3 fit_orbits.py de440s.bsp && python3 leave_one_season_out.py de440s.bsp"
  files:
    - path: findings/code/jupiter-twelve-moons-longer-paths/README.md
      label: "What the files are and how to repeat the calculation"
    - path: findings/code/jupiter-twelve-moons-longer-paths/positions_blanco.psv
      label: "The 92 positions from the Dark Energy Camera (ADES)"
    - path: findings/code/jupiter-twelve-moons-longer-paths/positions_cfht.psv
      label: "The 40 positions from the Canada-France-Hawaii Telescope (ADES)"
    - path: findings/code/jupiter-twelve-moons-longer-paths/positions_subaru.psv
      label: "The 34 positions from the Subaru Telescope (ADES)"
    - path: findings/code/jupiter-twelve-moons-longer-paths/published.csv
      label: "The 96 positions of others, compared with the orbits"
    - path: findings/code/jupiter-twelve-moons-longer-paths/images.csv
      label: "The names of the 302 exposures behind the positions"
    - path: findings/code/jupiter-twelve-moons-longer-paths/fit_orbits.py
      label: "One orbit for each object, from the position files alone"
    - path: findings/code/jupiter-twelve-moons-longer-paths/leave_one_season_out.py
      label: "The test with one season left out"
    - path: findings/code/jupiter-twelve-moons-longer-paths/jupiter_orbit.py
      label: "The orbit calculation used by both programs"
    - path: findings/code/jupiter-twelve-moons-longer-paths/start.csv
      label: "Rough starting points for the fits"
    - path: findings/code/jupiter-twelve-moons-longer-paths/output.txt
      label: "What the two programs printed"
    - path: findings/code/jupiter-twelve-moons-longer-paths/orbits.csv
      label: "The twelve orbits"
    - path: findings/code/jupiter-twelve-moons-longer-paths/chart.csv
      label: "The numbers in the chart"
    - path: findings/code/jupiter-twelve-moons-longer-paths/acknowledgments.txt
      label: "Acknowledgments that the archives ask for"
  data_inputs: "JPL's planet file de440s.bsp (https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp). The images are in the NOIRLab Astro Data Archive and at the Canadian Astronomy Data Centre, under the names in images.csv"
credit:
  observed_by: "Dark Energy Camera on the Víctor M. Blanco 4-meter Telescope: based on observations at NSF Cerro Tololo Inter-American Observatory, a program of NOIRLab (NOIRLab Prop. ID 2017A-0367, 2018A-0393 and 2022A-246202; PI: S. Sheppard; Prop. ID 2019B-1010; PI: J. Peña), which is managed by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the U.S. National Science Foundation. Canada-France-Hawaii Telescope: programs 03AC17, 03BC10, 09BD94 and 16BP06 (PI: B. Gladman), 10AD95, 10BD94, 11AD91 and 11BD92 (PI: C. Veillet), 03AH55 (PI: S. Sheppard), h43a (PI: D. Jewitt) and 03ALP3 (CFHT Legacy Survey). Suprime-Cam on the Subaru Telescope: programs o01329, o02323, o04230, o09135"
  measured_by: "Eric Magvas"
  found_by: "EMv47 and EMv60 were published first in 2020, by Edward Ashton, Matthew Beaudoin and Brett Gladman. All twelve were published in December 2026 by Sam Deen, Maia K, K Ly and Aditya Singh (JMRD, JMRDS, S02B and S03B names), Anton Sibilev (JUL0005) and Paul Friend (jw8120c, first seen by observers at Cerro Tololo in 2018). Found independently by Eric Magvas. For five of the twelve, his first orbit over several years also needed isolated observations by others from the Minor Planet Center's public file"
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
    made_from: {"file": "findings/code/jupiter-twelve-moons-longer-paths/chart.csv", "x": "expected_arcsec", "y": ["distance_arcsec"], "line": ["as_expected", "twice_as_far"], "log": "xy"}
    mode: "scatter"
    x_label: "Distance to expect from the errors (arcsec)"
    y_label: "Distance found (arcsec)"
    x_log: true
    y_log: true
    series:
      - label: "166 positions, each against the orbit from the other seasons"
        style: points
        points:
          [[0.224, 0.401], [0.306, 0.091], [0.212, 0.233], [0.218, 0.339], [0.11, 0.157], [0.109, 0.15], [0.275, 0.276], [0.311, 0.332],
           [0.212, 0.407], [0.211, 0.279], [0.23, 0.238], [0.218, 0.17], [0.158, 0.156], [0.153, 0.18], [0.129, 0.12], [0.136, 0.081],
           [0.096, 0.04], [0.103, 0.05], [0.158, 0.097], [0.184, 0.165], [0.172, 0.164], [0.199, 0.285], [0.17, 0.152], [0.233, 0.374],
           [0.417, 0.288], [0.394, 0.198], [0.381, 0.257], [0.351, 0.136], [0.28, 0.335], [0.274, 0.169], [0.257, 0.209], [0.261, 0.388],
           [0.361, 0.206], [0.357, 0.312], [0.225, 0.101], [0.251, 0.051], [0.146, 0.119], [0.129, 0.069], [0.262, 0.265], [0.23, 0.132],
           [0.161, 0.128], [0.235, 0.108], [0.264, 0.272], [0.268, 0.107], [0.242, 0.052], [0.242, 0.181], [0.164, 0.243], [0.17, 0.023],
           [0.344, 0.624], [0.361, 0.279], [0.364, 0.32], [0.355, 0.328], [1.073, 0.265], [1.066, 0.612], [1.14, 0.386], [1.137, 0.432],
           [0.273, 0.235], [0.284, 0.272], [0.252, 0.034], [0.262, 0.057], [0.241, 0.335], [0.216, 0.142], [0.136, 0.025], [0.137, 0.027],
           [0.117, 0.127], [0.132, 0.156], [0.316, 0.392], [0.316, 0.468], [0.224, 0.433], [0.334, 0.191], [0.117, 0.051], [0.105, 0.079],
           [0.263, 0.274], [0.34, 0.287], [0.253, 0.175], [0.295, 0.183], [0.34, 0.062], [0.282, 0.257], [2.216, 2.046], [2.221, 1.812],
           [0.751, 0.98], [0.791, 0.394], [0.514, 0.63], [0.529, 0.747], [0.409, 0.298], [0.413, 0.635], [1.379, 1.805], [1.379, 1.735],
           [2.875, 0.946], [2.873, 1.091], [0.306, 0.145], [0.316, 0.555], [1.256, 0.914], [1.234, 1.071], [1.228, 1.103], [1.247, 1.221],
           [1.313, 1.154], [1.295, 1.06], [1.916, 0.583], [1.927, 0.637], [1.122, 1.268], [1.118, 1.567], [0.27, 0.355], [0.177, 0.18],
           [0.25, 0.456], [0.286, 0.351], [0.153, 0.265], [0.157, 0.238], [0.216, 0.335], [0.18, 0.22], [0.342, 0.426], [0.366, 0.665],
           [0.32, 0.525], [0.344, 0.624], [0.162, 0.24], [0.163, 0.352], [0.165, 0.179], [0.164, 0.086], [0.14, 0.161], [0.216, 0.154],
           [0.114, 0.209], [0.114, 0.22], [0.095, 0.125], [0.1, 0.057], [0.165, 0.065], [0.144, 0.217], [0.165, 0.276], [0.113, 0.01],
           [0.203, 0.284], [0.202, 0.118], [0.315, 0.269], [0.372, 0.271], [0.202, 0.069], [0.245, 0.224], [0.233, 0.142], [0.209, 0.12],
           [0.255, 0.115], [0.232, 0.069], [0.22, 0.087], [0.219, 0.12], [0.466, 0.673], [0.415, 0.309], [1.121, 0.22], [1.143, 0.697],
           [5.004, 6.516], [5.004, 6.444], [0.718, 1.082], [0.718, 0.813], [2.091, 0.366], [2.092, 0.301], [2.062, 0.62], [2.062, 0.366],
           [22.977, 11.878], [22.972, 11.676], [4.601, 6.729], [4.598, 6.83], [4.564, 6.829], [4.563, 6.667], [0.768, 0.582], [0.824, 0.186],
           [0.745, 0.824], [0.716, 0.993], [0.691, 1.044], [0.692, 1.007], [0.37, 0.228], [0.395, 0.27]]
      - label: "As far as expected"
        style: line
        points:
          [[0.095, 0.095], [22.977, 22.977]]
      - label: "Twice as far"
        style: line
        points:
          [[0.095, 0.191], [0.1, 0.199], [0.103, 0.205], [0.105, 0.211], [0.117, 0.233], [0.117, 0.234], [0.129, 0.257], [0.129, 0.258],
           [0.132, 0.263], [0.14, 0.281], [0.146, 0.293], [0.153, 0.305], [0.158, 0.317], [0.158, 0.316], [0.161, 0.323], [0.162, 0.323],
           [0.165, 0.33], [0.165, 0.331], [0.17, 0.34], [0.17, 0.339], [0.177, 0.355], [0.18, 0.36], [0.211, 0.423], [0.212, 0.423],
           [0.216, 0.433], [0.218, 0.435], [0.23, 0.459], [0.23, 0.461], [0.232, 0.463], [0.245, 0.491], [0.253, 0.507], [0.255, 0.509],
           [0.261, 0.523], [0.264, 0.527], [0.306, 0.613], [0.306, 0.611], [0.315, 0.631], [0.316, 0.631], [0.32, 0.641], [0.361, 0.723],
           [0.361, 0.721], [0.364, 0.729], [22.977, 45.954]]
---

## Plain-language summary
Sam Deen, Maia K, K Ly, Aditya Singh, Anton Sibilev and Paul Friend published these twelve candidate moons of Jupiter in December 2026, most of them from images of a single year. Ashton, Beaudoin and Gladman had already published two of them, EMv47 and EMv60, in 2020, from one night in 2010. I found the same twelve in public images, noticed only afterwards that others had published them, and followed each of them over 16 to 21 years.

## Introduction
A moon that was seen in only one year is soon lost again. A path over many years keeps it findable. And when different people find the same object with different programs, a mistake is unlikely.

## Methods
The images come from the Blanco telescope in Chile (2017 to 2022), the Canada-France-Hawaii Telescope (2001 to 2017) and the Subaru Telescope (2002 to 2009). Two positions per night were measured against Gaia stars, and one orbit was fitted to all my positions of each object. As a first test, I left out one season at a time and compared it with the orbit from the others. As a second test, I compared the orbits with the 96 positions that others had published. None of those went into an orbit.

## Results
|Object|Published as|Their years|My years|Nights|Size of orbit, million km|e|Tilt|Misfit, arcsec|Their positions, arcsec from my path|
|---|---|---|---|---|---|---|---|---|---|
|EMv11|jw8120c|2003 to 2018|2001 to 2022|9|22.99|0.227|165.2°|0.10|0.14|
|EMv15|JUL0005|2005 to 2024|2005 to 2022|8|22.48|0.198|165.4°|0.10|0.12|
|EMv37|JMRD302|2005|2003 to 2022|7|24.12|0.181|141.0°|0.07|0.14|
|EMv38|JMRD203|2002|2001 to 2022|7|22.56|0.279|166.1°|0.14|0.11|
|EMv39|JMRD251, JMRD206, S03B008|2002 and 2003|2002 to 2022|8|20.58|0.135|148.2°|0.10|0.14 / 0.27 / 0.11|
|EMv40|JMRD303|2005|2005 to 2022|5|23.02|0.207|165.3°|0.18|0.12|
|EMv41|JMRD201|2005|2005 to 2022|6|22.66|0.256|166.1°|0.17|0.80|
|EMv47|JMRDS49|2010|2002 to 2018|7|22.54|0.313|163.8°|0.10|0.09|
|EMv60|JMRD214, S02B003|2002|2002 to 2022|8|22.91|0.320|165.2°|0.09|0.18 / 0.09|
|EMv61|JMRD231, S03B005|2003|2002 to 2022|7|23.90|0.454|153.1°|0.16|0.19 / 0.19|
|EMv64|JMRD216, JMRD304|2002 and 2005|2002 to 2018|5|23.95|0.173|163.9°|0.12|0.15 / 0.11|
|EMv67|JMRD243|2003|2003 to 2019|6|23.02|0.227|145.7°|0.12|0.19|

The misfit is the rms distance from the orbit in each coordinate. The last column is the median, in the order of the names. EMv47 and EMv60 were published first in 2020, as j20r112a25 and j35r115a26 ([Ashton, Beaudoin and Gladman](https://doi.org/10.3847/PSJ/abad95)). Their positions lie about 1 arcsec from my paths and are not among the 96. All twelve move backwards around Jupiter.

**The published positions lie on the paths.** Of the 96, 91 are within 1 arcsec. The other five, from February 12, 2003 (two of JMRD231, three of JMRD243), are 11 to 16 arcsec away and probably show something else. The rest of both candidates fits well. In all 60 seasons that I could test, the object is where the other seasons put it, within the errors.

**Four of the published candidates are only two objects.** JMRD206 (2002) and JMRD251 (2003) are both EMv39. JMRD216 (2002) and JMRD304 (2005) are both EMv64. The S02B and S03B names are second names of JMRD candidates, as their finders had noticed.

## Discussion
All twelve are candidates until the Minor Planet Center confirms them. What is weak or needs to be known:

- **Same images:** for ten of the twelve, some of my images are also behind the published positions. For EMv47 and EMv60, they include the images of September 8, 2010 that Ashton, Beaudoin and Gladman used. I measured them myself, but those from Subaru only after I had seen the published candidates.
- **Help from others:** for EMv11, EMv39, EMv47, EMv64 and EMv67, my first orbit over several years needed other people's isolated observations from the Minor Planet Center's public file. That file also helped me to find five others in more years. Some of its observations are the same sightings as the published ones, for example all of JMRD201.
- **EMv64:** its orbit fits less well than it should. A misfit this large happens by chance in 1.6 of 100 cases.
- **EMv41:** the six positions of JMRD201 are 0.8 to 0.9 arcsec from the orbit, where 0.3 is expected.
- **EMv15:** the orbit published as JUL0005 covers more years than mine.
- **Faint:** 12 of my 166 positions are less than 3.5 times as strong as the noise. On 96 more nights I measured an object and left it out, most often because it was too faint.

In January 2027 the orbits give each place to 1 arcsec or better, so a large telescope could check all twelve in one night.

## Corrections
- December 31, 2026: added a weak point that was missing. Without their nights of 2018, other orbits would also fit the remaining positions of EMv40 and EMv41. No number and no conclusion changes.
- December 31, 2026: both positions of EMv60 on September 1, 2019 are less certain than first stated, because stars are close. No other number and no conclusion changes.
- January 1, 2027: `acknowledgments.txt` left out the camera CFH12K, which took the images of December 2001, and now names it. In each of the three position files, two comment lines were longer than the 100 characters that the ADES format allows. They now break at another place. No position, no number and no conclusion changes.
- January 1, 2027: Ashton, Beaudoin and Gladman (2020) had already published EMv47 and EMv60, as j20r112a25 and j35r115a26, from images of September 8, 2010. The page now says so. The [Jovian Moon Hunt](https://github.com/thunkii/jovian-moon-hunt) had already matched both. The page also names the leaders of the programs at the Canada-France-Hawaii Telescope. No position and no orbit changes.
- January 1, 2027: my name now stands without the middle name.
