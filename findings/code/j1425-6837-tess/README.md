# TESS photometry near J1425−6837

Run python check.py and python plot.py with Python 3, NumPy, SciPy, Astropy, Matplotlib and Pillow. The scripts work offline on the supplied reductions. Preserve the directory layout for the plot.

## Source and selection

NASA TESS full frame images from MAST TESSCut (https://mast.stsci.edu/tesscut/), centred at ICRS 216.41846086, −68.62583176 deg. The original selection used deep Gaia visits. The nine sector files include all sectors returned in the coverage query. The modulation was selected after inspecting this field and other fields. The sector and aperture counts are descriptive, with overlapping measurements in the two apertures.

## Light curves

sNN.csv contains FITS TIME (BTJD, days) and changes in flux (electrons per second) for radii 0.79 and 1.45 pixels. To extract them again, obtain a 5 by 5 pixel TESSCut for the indicated sector and transform the position with the aperture WCS. Use QUALITY zero, finite time and all 25 finite fluxes. Subtract the median of pixels more than two pixels from the position at each cadence. Sum pixels by centre distance. Subtract a centred 3.5 day running median with at least 12 samples and mask absolute residuals above six times 1.4826 times the median absolute residual. A nan marks an omitted point.

check.py searches each curve independently by floating mean Lomb–Scargle, then reports a local joint fit near the recurring peak, scaling each small aperture series to unit standard deviation. Phase zero is BTJD 3000. For display add 0.35 cycle. Profile bins show mean flux relative to the sector mean. The displayed sinusoid has its fitted constant removed. Period digits facilitate folding. They do not give an uncertainty or count cycles uniquely across every gap. The printed 2-day block resamples at fixed period describe amplitude scatter. They do not test the significance of a selected period.

## Pixel check

maps.csv holds the sine and cosine coefficients and pixel offsets on the sky. For this separate reduction subtract the same spatial background, then subtract a centred 0.8 day running median per pixel (10 samples minimum). Use cadences whose absolute small aperture sum is below the larger of 70 electrons per second and 12 times its robust scatter. Clip each pixel to five times its own robust scatter, defined above. Fit a constant and sine and cosine at 1112.534 minutes with epoch BTJD 3000. Project each pixel onto the phase vector of the pixel with largest amplitude. Fit a circular Gaussian plus a constant to the projected image. An affine interpolation of WCS offsets gives a position relative to the CV. R squared is a spatial fit diagnostic. Low contrast maps cannot identify a source. The closest Gaia DR3 neighbour lies 4.47 arcsec away, within one TESS pixel.

## Prior work

Pelisoli et al. (2025), https://doi.org/10.1093/mnras/staf761, Table 2 and section 5.4. Haden Wasserbaech included the star in spike_stars.csv, https://skydex.org/gaia-false-quasar-redshift-stars. Other context comes from ESA Gaia / DPAC, AAVSO VSX via VizieR and the TESS Input Catalog. The light curves use NASA TESS data archived at MAST, operated by STScI. Funding for the TESS mission is provided by NASA's Science Mission Directorate.
