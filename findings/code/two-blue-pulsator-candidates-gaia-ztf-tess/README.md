# Repeating pulses and three close periods

Run check.py in Python 3 with NumPy, SciPy and Astropy. The script reads the adjacent files without network access. Allow several minutes for the full searches. Run plot.py with Matplotlib and Pillow to write folds.webp in the working directory.

A is Gaia DR4 4291239234350458624. B is Gaia DR4 1617269522992413696. In gaia.csv, ra and dec are degrees, st_f is the Gaia short-timescale frequency and the last two columns are classifier frequencies. All frequencies are in cycles per day. Blank means unavailable here.

## Relative brightness

The photometry.csv day column preserves Gaia G g_obs_time in days from JD 2455197.5 TCB and ZTF HJD minus 2457000. No absolute timing comparison between surveys is made. Brightness increases upwards. Gaia uses 2.5 log10 of positive G flux minus its median, with errors propagated from the flux. ZTF uses the median magnitude of each object ID minus the measured magnitude. Use unflagged IRSA measurements with positive errors under 0.3 mag, median object positions within 1.5 arcsec, one entry per exposure per filter with smallest error, and a symmetric cut at the larger of 0.35 mag and seven robust scatter estimates. zg, zr and zi identify ZTF filters. Archived extractions were rounded to nine decimals in magnitude.

## TESS

Use 7 by 7 MAST TESScut images at the listed coordinates. A uses sectors 54 and 81. B uses sectors 48, 50 and 76. Keep finite frames with QUALITY zero. Subtract a per-frame median over the fainter half of pixels beyond 2.75 pixels from the target. Reject outliers in background and high-pass aperture flux beyond eight robust scatter estimates (1.4826 times the median absolute deviation, with a floor of one for background). Use a running median of about 0.72 d for clipping and subtract a centred 18-hour median from each retained pixel before summing within 1.4 pixels. The attached tables give BTJD and relative electrons per second. TESS measurements have equal weight. They cover an aperture and cannot separate close neighbours.

## Reading the figure

A folds on 55.18165 minutes from the first point of each series. B uses 36.76533, 38.43610 and 40.82400 minutes relative to HJD 2457000. Its folds remove the fitted light of the other two periods. Bars show 1.253 times the within-bin standard deviation divided by the square root of the bin count as an approximate error on the median. The individual band searches in check.py do not use these folds to select their first three peaks.

