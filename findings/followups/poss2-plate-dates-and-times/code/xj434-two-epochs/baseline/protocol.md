# Held-out moving stars

Zeel Patel, a researcher

The ten existing recentered fields have positional residuals suggesting a later epoch. To check the two reported epochs use all stars in the two cached Gaia DR3 25-arcminute catalogues with total proper motion above 100 mas per year, G below 18.5 and BP below 19.5. Reject neighbours within 15 arcseconds in the catalogue propagated to 1993.0. This leaves five stars. These were selected on the catalogue alone before looking at their new images. Report all five, including failures.

For each star use an 8 arcminute STScI and a 9 arcminute ESO image, selecting by the two survey names. Compare via integer scan offsets. To investigate epoch without fitting the moving star, fit a local affine calibration to other matched Gaia stars with motions below 50 mas per year. Associate stars at the midpoint of the competing epochs, then fit both epoch hypotheses independently and measure the pixel residual of the held-out moving star. Record the winning hypothesis for each case and the combined sum of squared errors. A day or exposure cannot be inferred by this test. The test checks data consistency, with no population significance claim.
