# Two variables in the same TESS aperture

Run python check.py and python plot.py offline with Python 3, NumPy, SciPy, Astropy, Matplotlib and Pillow. The figure uses the included pixel fits. Keep the published directory structure.

## Selection

Deep Gaia fades at a faint star led to a TESS field. Recentring the measurement on TYC 6514-1147-1 (TIC 49613628) recovers a strong signal independently present in that star's Gaia data. The other bright comparison is TIC 49613627. The two Gaia files give the source ID in the filename, archive g_obs_time and g_mag for positive G measurements with flux over error above 3. Their periodograms use their own time scale, with no absolute phase comparison between surveys.

## TESS

Use MAST TESSCut at ICRS 95.44067281, −27.89647954 degrees with size 5 by 5 for sectors 6, 33, 87 and 107 through 110. Keep quality zero, finite times and all 25 fluxes finite. Compute distances to 95.43987542741, −27.89679164849 degrees using aperture WCS. Subtract each cadence's median beyond two pixels. For each pixel subtract a centred 3.5 day running median with at least 12 samples. Clip residuals at six times 1.4826 times their median absolute value. Sum at radii 0.79 and 1.45 pixels. Keep common finite points. Sector files give BTJD and both aperture sums in electrons per second. The apertures overlap.

Scale each curve by its standard deviation. At each of five steps find the largest Lomb–Scargle peak and refine it locally. Refit all selected sinusoids jointly by linear least squares before the next search. The first two printed sets for each aperture after the full scan show the early and late sectors separately. These are checks on recurrence, not formal error estimates. The period digits support replication. Nearby aliases may interchange in gapped data.

## Maps

Fit all five rounded trial periods simultaneously to the processed flux of each pixel using BTJD 3000 as origin. maps.csv gives cos and sin coefficients plus WCS offsets in arcsec. Project onto the phase of the strongest pixel for each signal. Fit a circular Gaussian with a constant background. Use fits explaining over 80 percent of spatial variance for coordinate medians. This is a heuristic position check and does not resolve the closest pairs. A single mode may generate multiple peaks if its amplitude or phase evolves.

## Credits

ESA Gaia and DPAC for epoch photometry and classifications. NASA TESS full frame images from MAST at STScI via https://mast.stsci.edu/tesscut/ . Funding for the TESS mission is provided by NASA's Science Mission Directorate. VizieR, AAVSO VSX (4479442 and 4479501) and TIC 8.2 provide the catalogue context. Gaia DR4 vari_classifier_feature lists 0.9259673 cycles per day for the brighter star.
