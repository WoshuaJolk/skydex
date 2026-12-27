# DREAMS DR1 D02.S23.0104

Run python check.py to reproduce the local period fits, amplitude comparison, separations and preview.webp. Python 3, NumPy, SciPy, Matplotlib, Pillow and Astropy are required. No network is needed.

Extract 1217 (global 01870706) and 11257 (global 01870236) are about 0.46 arcsec apart. Each file contains barycentric days t relative to BJD TDB 2460856.5, original MJD, difference brightness y and uncertainty e in counts, FWHM in pixels and phase. Analysis uses t, y and e. Select finite unflagged exposures with positive errors. Retain errors below three times the median and points within six scaled median absolute deviations of the median. Floor errors at half the median. The initial 162 r and 927 z measurements per extraction give 154 and 880 rows.

The script refines a previously selected peak within 0.002 cycles/day of 233.67296241135412. It does not repeat the survey search. The local interval uses delta chi-square one assuming independent Gaussian errors and a sinusoid. This excludes alias and systematic uncertainties. For comparing amplitudes and phases we fix that common frequency. The magnitude conversion adds the fitted constant to the reference flux. It does not separate blends.

The global and tile positions used for the distance checks are rounded. Gaia positions are compared at their listed reference epochs without propagating motion. Proximity does not identify the variable. The two reductions share exposures.
