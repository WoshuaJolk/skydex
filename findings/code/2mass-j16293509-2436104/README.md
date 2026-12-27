# 2MASS J16293509-2436104 in 2004: images and numbers

`python3 numbers.py` recalculates the middle value of each visit, the ratio of August to March, how far it moves when one image or the circle is changed, and the strict rule that failed. It needs Python 3 and nothing else.

**light.csv** (24 rows, one for each Spitzer image at 24 micrometers that holds the star at least 35 arcseconds from every edge):
- `image`: number in order of time, as in the plot
- `utc`, `mjd`: time of the image
- `visit`: 1 and 2 are 19 March 2004, 3 is 26 August, 4 is 27 August. `observation` is the archive's number
- `flux_mjy`: light within 7 arcseconds in millijanskys, minus the sky, times 1.61 for the light outside the circle
- `flux_5arcsec`, `flux_9arcsec`: the same for other circles, without that factor. Use them for ratios only
- `brightest_pixel_offset_px`: distance from the star to the brightest pixel near it
- `file`: name of the image in NASA's archive

The rows are copied from the third of our measurements. Whoever made it knew the two earlier results. All three measurements use these same images.

**Numbers in the entry that this program does not recalculate**, all from our studies of this star:
- the light of the bare stars (1.5 to 3.2 millijanskys)
- the eight comparison stars, the afterimage, the asteroids, the shape and the place of the light
- the test for a cold disk
- the values of WISE, SPHEREx and Gaia

**Smaller numbers that did not fit into the entry**
- *Scatter.* On 27 August the eleven images agree within 0.35 millijanskys. The error of a single image is 0.63 to 0.86.
- *Comparison images.* For 8 of the 16 August images there is an image of a comparison star from the same observation that fell within 12 pixels of our star's place on the camera. All 8 belong to 27 August. By observation, the middle ratio of August to March is 1.03 on 27 August (six stars, 24 images), 0.92 in the star's own observation of 26 August (one star, three images: 5.03, 9.32 and 10.51 millijanskys against 10.16 in March; the first is an exposure of 1.57 seconds, not 2.62) and 0.97 in another observation two hours earlier on 26 August (one star, four images).
- *Afterimage.* Four of the 16 August images cannot be tested: in one the camera paused on the star, and three begin a scan.
- *Place.* The comparison stars themselves shift by 0.12 to 2.28 arcseconds between March and August.
- *Motion on 27 August.* One straight line through all images gives 4.87 ± 0.74 arcseconds an hour. With a step allowed between the two scans it is 56 ± 27. The reviewer infers no motion from either.
- *The second spot.* It moved 29.87 arcseconds in 75 minutes. The orbit of the asteroid (575610) 2011 UP207 says 30.01. Two looks make that a strong case and no proof.
- *Asteroid lists.* 447 and 439 listed positions on the two days were uncertain by more than 10 arcseconds. Three bodies with poor orbits came within 10 arcminutes. Two earlier lookups gave no answer. A fault in our program once sent 590 refused requests in 107 seconds.
- *Cold disk.* The upper limit of Cieza et al. (2010) at 70 micrometers is 73.9 millijanskys. That survey scanned the star in March, so the limit probably says nothing about the rise. Dust at 100 kelvins would add only about 42 millijanskys there, too little to see. The limit of the second session's measurement is 101 millijanskys, if its scale is right, and about 240 with the worst comparison source. New cold dust would also have to spread at 66 kilometers per second (60 kelvins) or 9 (100 kelvins) to reach far enough within 161 days. That is arithmetic done after the result, not a test.
- *Extra light of August against March.* 5 to 8 times when only the uncertain light of the bare stars counts, 4 to 11 times when the two visits of March are taken one by one.
- *Gaia.* The red light stayed within 4 percent on 48 of 51 passes. White light jumps, because Gaia measures the two stars sometimes together and sometimes apart.
- *WISE at 22 micrometers, February 2010.* The weighted mean is -1.81 ± 1.28 millijanskys, counted by scan -2.33 ± 2.04.
- *SPHEREx.* At 4.6 micrometers the star is 0.271 magnitudes brighter than its neighbor. WISE had 0.279. Dust like that of 2004 at 300 kelvins would add only about 2 percent.

**Which lists of sources cover this place** (declination -24.6, galactic longitude 353, latitude +16)

| List | Covers it? | Names a source at the star? |
|---|---|---|
| NVSS, 1.4 GHz | yes, 13 sources within 20 arcminutes | no |
| VLASS quick look, 3 GHz | yes, 23 within 20 arcminutes | no |
| TGSS, 150 MHz | yes, 37 within 60 arcminutes | no |
| PMN, 4.85 GHz | not checked | no |

We asked within 30 arcseconds (PMN: 90). The nearest source lies 109 to 117 arcseconds away. We did not measure the noise at the star, so this says only that nothing above the usual limits of these lists is there. For X-rays we asked only for lists of pictures (see below), not for lists of sources.

**Archives of pictures.** The nearest pointing of the Swift satellite lies 30 arcminutes away. The lists of NOIRLab, ISO, Keck, Chandra and XMM-Newton answered. None names a picture that could show the light of 2004: ISO ended in 1998, NOIRLab's first picture with the star is of April 2008, Keck's nearest lies 8.5 arcminutes away and its thermal camera has no entry after July 2003, and an XMM-Newton picture holds the star on 16 August 2010. The telescope CFHT has pictures in visible and near-infrared light of April to July 2006, which cannot show dust that glows at 24 micrometers. Spitzer itself looked at 3.6 to 8 micrometers on 29 and 30 March 2004 and in 2013 and 2014. The Canadian copy of Gemini's list names no picture within 3 arcminutes of the star, but lists 60 exposures of Gemini's thermal cameras over the core of the cloud. Whether it is complete for 2004 to 2006 is not known.

**Pictures.** `march-2004.webp` and `august-2004.webp` are cut from a figure of our own, made from Spitzer's single images at 24 micrometers. North is up, east is left, 200 arcseconds wide, same brightness scale in both, and everything above 8 megajanskys per steradian looks the same. The circle has a radius of 16 arcseconds. `light.webp` is our own chart.

**Credits.** Spitzer and WISE: NASA, through the NASA/IPAC Infrared Science Archive. The measuring was done by AI agents of the SETIswarm project. The observations belong to the surveys. Text and results CC BY 4.0, program Apache 2.0.
