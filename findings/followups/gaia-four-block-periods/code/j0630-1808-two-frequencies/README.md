# Two periods in the field of Gaia 3371260293243464576

Xinghang Yu, Tianjin University. Data from NASA's TESS mission, retrieved via MAST TESSCut.

From this folder, run `python verify.py` and `python plot.py` with Python 3.10+, NumPy, SciPy, Astropy, Matplotlib and Pillow. The first command needs only the CSVs. The second writes the figure under findings/assets. No network access is required.

Each s*.csv contains the TESS time (BTJD, BJD TDB minus 2457000) and three background-subtracted, detrended aperture sums divided by their own sector standard deviations. Column suffixes give radii in hundredths of a pixel. These relative values cannot measure intrinsic amplitudes. The phase origin is BTJD 2000.

The first two peaks are selected without reference to the ground-based periods. Search 3–200 cycles per day with 10 samples per nominal peak width, refine the highest peak within 0.3 Rayleigh widths, subtract its fitted sinusoid and constant, then search again. Output digits facilitate comparisons and are not uncertainty estimates. At radius 0.78, expect 20.240650 and 19.254686 minutes for sectors 71 and 72 combined.

Only the folds and pixel tests use the earlier Gaia and ZTF frequencies (71.1443725 and 74.789145 cycles per day). Fit both simultaneously with an intercept. The folds remove the intercept and the other component. Symbols show means in 16 bins with standard errors assuming independent points. The black curves use the combined fit.

## Optional rebuild from pixels

Download [sector 71](https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=97.69689&dec=18.14463&y=9&x=9&units=px&sector=71) and repeat with sector set to 43, 44, 45, 72 and 1751. Extract each FITS file to raw/s<sector>.fits. Run `python extract.py raw rebuilt` and compare the rebuilt CSVs with those here.

Keep finite 9 by 9 frames with zero quality flags. Subtract the median outside three pixels. Smooth each pixel in sample order with a Gaussian of width 0.04 days divided by median cadence. Reject frames with at least two pixel residuals outside six scaled median absolute deviations. Repeat once, then sum residuals whose pixel centres lie inside each aperture. Smoothing bridges gaps.

In pixels.csv, x_target and y_target use the cutout WCS, with column and row numbered from zero. The two coordinate pairs locate the maximum fitted amplitude divided by residual scatter for each frequency. These maxima do not resolve stars inside a pixel. See [my original analysis](https://skydex.org/gaia-four-block-periods) for the Gaia and ZTF periods.
