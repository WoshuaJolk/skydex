# Methods

**Images.** Single-visit calibrated CCD images from HSC-SSP Public Data Release 3 (Wide). Visits and CCDs are in exposures.csv. Times are UTC mid-exposure, taken from the start and end MJD and checked against the TAI header average.

**Calibration.** The HSC-SSP astrometric solution was kept and shifted to Gaia DR3 with 13 to 48 stars per CCD. The shifts are below 0.05 arcsec and the star scatter is 7 to 25 mas per axis. Magnitudes use the HSC-SSP zero points (AB).

**Measurement.** The fixed sky and a moving point source are fitted together to the original pixels of each night. No image was resampled or subtracted. Position errors come from the likelihood curvature. The four first nights also have a free rate, which agrees with the orbit within 1.3 sigma on each axis.

**Controls.** About 30 displaced positions per night. astrometry.csv gives the highest value reached.

**Simulated sources.** 64 sources of the same brightness and motion were added to the first four nights. 63 were recovered within 0.15 arcsec, with bias below 0.015 arcsec.

**Order of the work.** The three tracklets were linked by a search of the MPC isolated tracklet file. The four nights were then measured in the images and an orbit was fitted. That orbit and the detection rule were written to a file before the images of six other nights were reduced (frozen_prediction.json). Two nights passed the rule. They were added to the final orbit.

**Nights that did not pass.** At the position of the final orbit, S/N is 3.1 (2018-04-22, r), 3.9 (2019-02-02, g), 3.9 (2019-03-03, z) and 4.7 (2019-03-07, Y). These values were measured after the rule had failed. From the brightness on the detected nights, S/N 5.5, 4.2, 6.2 and 7.7 were expected. The r, z and Y nights are therefore 2.4, 2.3 and 3.0 sigma too faint. Simulated sources at 20 to 24 positions, 5 to 9 arcsec away, were recovered at 1.04 (r), 1.05 (z) and 0.96 (Y) of their true flux, with a scatter of 0.17 to 0.19. The object gave 0.57, 0.62 and 0.56. Variability is possible but not established, because this check was made after the result was seen and each filter has only one reference night. They are not claimed as detections. On 2019-03-07 the frozen search picked a saturated star, which the controls also reached.

**Orbit.** Barycentric integration with the Sun, planets, Moon and Pluto from JPL DE440s, light time and observatory position. A common error of 0.015 arcsec per night was added.
