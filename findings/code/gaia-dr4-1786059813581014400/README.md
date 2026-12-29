# Gaia DR4 1786059813581014400: files and method

`check.py` prints the numbers of the page (one to two minutes), `positions.py` the test of the star's position, `make_figure.py` draws the figure, `planted.py KIND N` repeats the planted events (about 6 seconds each). They need numpy, scipy and astropy; the figure also needs matplotlib and pillow.

| File | Content |
|---|---|
| gaia.csv | Gaia DR4 epoch photometry of the star: day since 2010-01-01 (barycentric), G, BP, RP magnitudes and errors. All 114 passages are kept |
| decam.csv | Brightness change in three DECam images against two images of 2018 in the same band (minus = brighter) |
| ztf.csv | ZTF light curves within 1.5 arcsec, through SNAD, May 2018 to October 2025 |
| planted.csv | Planted events: true model, chi2 of the lens seen from the moving Earth, of two stars behind one lens, of two stars behind separate lenses |
| positions.csv | Gaia DR4 positions of the star along the scan, one line per CCD, after leaving out values beyond 4 sigma |
| positions_control.csv | The same position test on 80 steady stars of like brightness nearby |
| lensfit.py | The models |

**Errors.** Gaia's errors in G are multiplied by 1.11 and 0.3 per cent of the light is added. With this, 925 nearby stars of G 18.7 to 19.7 have a median chi2 of 1.07 per degree of freedom. For the colour test the BP and RP errors are widened to the scatter (2.3 and 2.1 times); 2 BP and 6 RP values are left out.

**DECam.** Images of programme 2014B-0404 (DECaLS) from the Legacy Surveys viewer, compared with Gaia stars on the same chip. Four separately written programs gave -0.158 to -0.172 (z), -0.059 to -0.067 (r) and -0.066 to -0.070 (g); the table holds the middle values. The error is the scatter of stars of like brightness. Images: MJD 57615.18, 58377.09, 58379.04 (z); 58018.07, 58360.06, 58398.02 (r); 58018.07, 58364.11, 58396.02 (g).

**Colours.** The three DECam bands need to know how much of the light in each band belongs to the lensed star. Its colour, BP-RP 0.76, comes from the slopes of BP and RP against G. Nearby stars of that colour, in Pan-STARRS and Gaia, then give its share in g, r and z as 1.35, 1.13 and 0.60 times its share in G (errors 0.05, 0.04, 0.03). A straight line between Gaia's visits is also tried with 0.70, the measured factor for RP.

**The search.** The star was picked by hand among stars with one passing change in Gaia. There, 54 of 1,288 brightenings and 21 of 568 fadings turned upside down pass the rule "a lens fits, but only with the Earth's motion".

**Planted events.** Drawn around the best fit of each model to this star, with this star's visits and errors, then fitted with all three models.
