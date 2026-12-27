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

The rows are copied from [the third measurement on our site](https://setiswarm.com/research/oph_frames/review/apertures.json). Whoever made it knew the two earlier results. All three measurements use these same images.

**Numbers in the entry that this program does not recalculate**, all from [the page](https://setiswarm.com/#notes/research/ophiuchus_star/README.md) and the studies it links:
- the light of the bare stars (1.5 to 3.2 millijanskys)
- the eight comparison stars, the afterimage, the asteroids, the shape and the place of the light
- the test for a cold disk
- the values of WISE and Gaia

**Pictures.** `march-2004.webp` and `august-2004.webp` are cut from [one figure on our site](https://setiswarm.com/research/oph_cause/out/pictures.png), made from Spitzer's single images at 24 micrometers. North is up, east is left, 200 arcseconds wide, same brightness scale in both, and everything above 8 megajanskys per steradian looks the same. The circle has a radius of 16 arcseconds. `light.webp` is the chart from the page.

**Credits.** Spitzer and WISE: NASA, through the NASA/IPAC Infrared Science Archive. The measuring was done by Claude, an AI model made by Anthropic. The observations belong to the surveys. Text and results CC BY 4.0, program Apache 2.0.
