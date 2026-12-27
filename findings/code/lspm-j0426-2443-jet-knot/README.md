# LSPM J0426+2443 is a knot in the jet HH 300

| File | What it is |
|---|---|
| `positions.csv` | Place of the knot in ten images, arcsec east and north of the protostar IRAS 04239+2436 (RA 66.734583, Dec +24.726472). Each image was tied to Gaia DR4 stars, moved to its date. The last two rows are places from another scan and from a paper. `used` = in the fit |
| `second_measurement.csv` | Eight of these images measured again with separate code, tied to Gaia DR3 stars |
| `published_places.csv` | Five places of the knot from public catalogues and one paper, as published |
| `fit_motion.py` | Straight-line fits. Prints every speed, date and prediction quoted on the page |
| `make_figure.py` | Draws the figure (needs two public images, named in the script) |

**How the place was measured.** *Centre*: mean position of the light above 1.5 times the noise inside 7 arcsec, repeated until steady. *Brightest*: the brightest smoothed pixel in the same circle. The two differ because the knot is long and changes shape. In the second measurement *centre* is the mean position of the connected light above 3 times the noise within 8 arcsec, and *ellipse* is the centre of a fitted elliptical Gaussian.

**Published places.** The 1950, 1994 and 2002 entries come from the same plates or images that we measured, but were found and measured by other people's software. The Pan-STARRS and López et al. places come from other telescopes.

**Place of the protostar.** It is 2MASS J04265629+2443353. Table 1 of López et al. (2021) gives RA 04 26 55.3 for the IRAS source, 13.6 arcsec farther west; we did not use that.

**Checks.**
- López et al. (2021, Table 7) list knot D at 04 26 59.2 +24 43 59 from images of November 2016: (39.5, 23.7) arcsec from the protostar, with the right ascension rounded to 1.4 arcsec. Our line for the brightest point gives (39.0, 23.3) for that month.
- Gómez, Whitney & Kenyon (1997, Table 2) list two knots, both part of HH 300D, in a sulphur-line image of 8 November 1993, with places good to about 2 arcsec. The outer one, D2, is at (25.9, 17.7), 2.2 arcsec from our line for the centre of light. The inner one, D1, is at (15.0, 7.7), near the 1950 place of the knot we follow; the images of 1989 to 2020 alone carry our knot back to that place (below).
- Edinburgh's own scan of the 1950 plate has the knot at (12.1, 8.3); our value from the Digitized Sky Survey is (12.0, 8.0). With that scan, SDSS and DECam alone, the centre of light moves 0.430 +- 0.005 arcsec a year.
- The images of 1989 to 2020 alone predict the 1950 place 1.2 arcsec from where it was measured. In `positions.csv` all of that is in the north, about 2.5 times the expected error; in `second_measurement.csv` it is about the expected error.
- The two images of 2020-11-23 are from one night. Taken as one, the speeds change by 0.002 or less.
- Gaia: the nearest source in DR3 and in DR4's main table is 31 arcsec from the path.
- Gas, not starlight: SDSS (DR16) has g 21.73, r 19.53, i 20.62 on 2002-12-06, class 3 (extended).

**Direction in the literature.** The introduction of Arce & Goodman (2001) has HH 300D 0.02 pc (30 arcsec at their 140 pc) northwest of the source and the knots A to C southeast. In their section on the gas the red lobe is in the southwest and the blue lobe, to which knot D belongs, is expected in the northeast. Reipurth, Bally & Devine (1997), who found the jet, López et al. and every image here agree with the latter.

**Images left out.** SDSS i (faint) and two 90-second DECam i images of 2025-10-29, which show no secure knot.

**Where the catalogue places come from.** LSPM gives 0.412 arcsec a year toward position angle 61 deg and a place for 2000.0 that lies 1.9 arcsec from our line. Luyten gave 0.438 arcsec a year toward 65 deg; his rough 1950 place is 18 arcsec off, so NLTT 13268 is tied to the knot through LSPM, which lists it under that number. Luyten's remarks to the NLTT call NLTT 13414 and 13424 "embedded in small nebula"; they have no remark on NLTT 13268.
