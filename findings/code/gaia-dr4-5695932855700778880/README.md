# Files

- `measure.py`: run it in this folder (`uv run --with numpy,scipy python measure.py`, about half a minute). It prints every measured number of the page and writes `numbers.json` and `skymapper_ratios.json`.
- `gaia.csv`: Gaia DR4 brightness of the star and its neighbour (Gaia DR4 5695932855700778496), visit by visit: mean flux, flux in the sky-mapper detector and in each of the nine detectors behind it, BP and RP flux, scan angle. Dates are MJD in Gaia's own time scale (TCB, at the solar system's centre). `rejected_ccds` counts detectors that Gaia's processing rejected.
- `skymapper_stamps.csv`: 19 by 19 pixel cut-outs (0.5 arcsec a pixel, sky subtracted) from 52 of the 56 SkyMapper DR4 images in g, r, i and z at this place (three could not be downloaded here, in one the pair is too close to the edge), with up to six single stars of each image. `x`, `y`: expected place of the star from the middle of the cut-out. `others`: further Gaia stars in or near the cut-out, with their offsets in pixels.
- `asassn_v.csv`: ASAS-SN V, median flux of each night and camera, for photometry centred on the star, on the neighbour, and on ten comparison stars (Sky Patrol V3, release 85548276addd484b).
- `make_figure.py`: draws the figure from these tables.

# Method

**Gaia.** 1 = median of the visits before 13 November 2017 and after 1 July 2018 without rejected detectors. Of the 103 visits outside the fade one is above 103%: 20 January 2020, 110% (all nine detectors agree; not explained).

**SkyMapper.** The shape of a star is fitted to the single stars of each image. The pair is then fitted with this shape, with the offset between the two stars taken from Gaia. Images with fewer than three single stars are left out. As a control the same second star is fitted beside the single stars, where there is none; this false light is removed in the second version of the result. The images of 2 January 2018 are short (5 to 20 seconds). The g image is the most blurred (3.0 arcsec).

| Loss of the star on 2 January 2018 | |
|---|---|
| this script, r, i, z | 31 ± 5%; 33 ± 4% with the false light removed |
| this script, g, r, i, z | 31 ± 4%; 37 ± 4% with the false light removed |
| second program, same images | 40 ± 4% |
| third program, written without knowing the result | 31 ± 3% |

**ASAS-SN.** Each camera divided by its own median outside November 2017 to May 2018. The measure is the median of all nights from 1 December 2017 to 28 February 2018; its error combines the scatter of the nights with the scatter of the ten comparison stars. With March included the loss is 3.8 ± 0.8% (centred on the star) and 2.1 ± 0.7% (centred on the neighbour). The third program, with other comparison stars and 10 December to 25 February, gives 5.0 ± 0.7%.

**Speed.** A rigid screen, opaque or partly transparent, sharp or soft, cannot change the light faster than its speed divided by the star's radius, times the brightness of the strip through the star's middle (limb darkening 0.6).
