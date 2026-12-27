# Files

`python3 numbers.py` recalculates the light left at each wavelength, the ratios between colors, the share of heat and the two limits on other stars. It needs no packages and starts from `colors.csv`.

**Not recalculated here:** the measurements in the pictures, the normal brightness, the errors, the heat between 3 and 22 microns (1.7e-14 W/m2) and the missing light (5.8e-13 W/m2), and the count over the list of Miras.

- `colors.csv`: magnitudes lost at eight wavelengths in 2010. `error` is mostly the star's own pulsation. Where `faint_magnitude` or `normal_magnitude` is empty, our page gives only the loss. J, H and K are on the scale of 2MASS. The archive's own values are 14.228, 12.731 and 11.738. We moved them with stars of the same brightness by 0.04, 0.08 and 0.06.
- `dates.csv`: what was seen when. "Too faint" is always in magnitudes against the normal brightness.

**The normal brightness**
- 3.4 and 4.6 microns: middle of NEOWISE from January 2015 to 2024.
- 1.24 to 2.16 microns: a single look of 2MASS in August 1999. The pulsation adds 0.2 to 0.25 to the error.
- 0.75 micron: OGLE's mean of 2018 and 2019 (I 15.77), moved to the scale of Pan-STARRS with 97 Miras of like color (by 1.60 +- 0.08).
- 0.87 and 0.96 micron: Pan-STARRS from April 2013 on. The star may not have been fully back. With 0.6 more lost at 0.75, 0.87 and 0.96 micron the ratio of 3.4 to 0.96 micron is 0.78 +- 0.07 instead of 0.92 +- 0.10, and that of 2.16 to 0.75 micron 1.23 +- 0.17 instead of 1.53 +- 0.25. Ordinary dust gives at most 0.2 for both.

**No simple curve fits.** A curve of the form loss = A times wavelength to the power of -b misses the eight points by a chi-square of 35 (23 with the 0.6 added). We draw no conclusion from b.

**The rule for "hidden in the same way".** At least 1.5 magnitudes below the later middle at 3.4 microns in both visits of 2010, and not a neighbor's doing. First step: 1.3 fainter at 3.4 and 1.0 at 4.6 microns between the lists AllWISE and CatWISE2020. The 70 stars that passed it were looked at visit by visit. Two fitted: our star and OGLE's BLG-LPV-177211, which a brighter star 5.2 arcseconds away explains.

**The rule for a second dimming.** At least 1.0 below normal for at least 150 days. The longest gap between two visits of WISE is 202 days, so WISE alone would only be sure to see a dimming longer than that. Gaia (80 passes, 2015 to 2019) and OGLE (54 nights, 2018 and 2019) saw only the pulsation.

**June 2012.** Between 0.75 and 0.96 micron the star was redder by 2.0 magnitudes than in 2010 (mark: 1.0). By our plan that means fine dust on the way out, or a second dip. The 1.4 magnitudes still missing at 2.16 microns in August 2012 don't fit fine dust alone.

**Older dimmings.** One old infrared plate shows no sign of one. But the star is blended with a neighbor there, and the list gives no date for the plate.

**What went differently.** We had expected the star to be burnt out in the UKIDSS pictures of June 2010 and wanted to fit its outer light. The plan allowed the archive's own values only as a limit. It was so faint that it wasn't, so the archive's own values could be used. Our own fit gives 11.67 at 2.16 microns, the archive 11.68 on the same scale. At J and H our fit gave no value.

**The picture** shows our measurements and those of the surveys, in magnitudes below normal.

Data: 2MASS, AllWISE, CatWISE2020, NEOWISE, SPHEREx (IRSA), unWISE (NERSC), UKIDSS (WFCAM Science Archive), Pan-STARRS1 (MAST), IPHAS and AKARI (VizieR), Gaia DR4 (ESA), OGLE Miras (Iwanek and others 2022, arXiv 2203.16552). Our tables and text: CC BY 4.0. Program: Apache 2.0.
