# UDS-25A in the simultaneous NIRCam long channel

This is a follow-up to [the original Webb search](https://skydex.org/minerva-uds-moving-source). UDS-25A is a local candidate identifier. No third date or size measurement is claimed.

## Replay

Run `python3 -B scores.py` in this directory with NumPy and pandas. Each CSV has a target row followed by displaced controls. Columns are the four filters in wavelength order, each with a visit 0 and a visit 1. The offsets are multiples of 0.0315 arcsec. Invalid measurements are blank. The code also pairs every valid offset from one pointing with every offset from the other, keeping filters together within visits. Many pairs reuse the same data.

To redo the photometry with Python 3.12, NumPy 2, SciPy, Astropy, requests, pandas, Pillow and Matplotlib, work in a writable copy of this directory. The drawing code uses DejaVu Sans.

1. Run `python3 detector.py` to fetch the first 50.76 MB of each MAST calibrated GO 7814 product and reconstruct the local cutouts. Budget about 1.22 GB of network transfer. The script checks the first 17,280,000 bytes, which include science pixels. A later reprocessing may change those checksums. See pointings.csv for exact IDs and the processing dates. The input positions are fixed. No long-channel feature is used for recentering.
2. Run `python3 scores.py --export` and `python3 stats.py` to recreate the comparison tables from the local arrays. The nominal and sensitivity settings are all in ranks.csv. Blank ranks are unusable central data.
3. Run `python3 reflect.py` for the photometry. To reconstruct solar.csv first, run `python3 solarfetch.py` then `python3 reflect.py --solar`. Input URLs and checksums appear in references.csv. The spectrum is STScI CALSPEC sun_mod_001. Filter curves are from the SVO Filter Profile Service, Rodrigo et al. 2024, A&A 689 A93. Solar fluxes use photon-counting band averages with wavelengths in angstroms.
4. Run `python3 draw.py` and `python3 figure.py` to recreate the WebP files. The residuals and the PSF template locations are recovered from the three F250M exposures of each visit.

## Measurement

The starting track uses the short-channel measurement for each timestamp. See sw0.csv, sw1.csv and aligned.csv in the parent study. The detector predictions x and y in pointings.csv are zero-based full-frame SCI pixels, after applying the field translation and short-channel centroid offset. J maps arcsec east and north to detector pixels. The time stamps, local plate scales, shifts, nominal trails and public file identifiers are saved so they stay fixed across the four reductions.

For each group of three exposures through one filter in one visit, resample data and a moving unit-flux trail onto a common tangent plane, sampling every 0.0315 arcsec. The radial light profile uses the derivative of encircled energy versus squared radius from STScI CRDS jwst_nircam_apcorr_0005.fits. A matched exponential core continues below the first tabulated aperture. Integrate along the track using the read cadence. Weight independent exposures by their inverse sky variance. Reject unusable pixels and samples with less than 95 percent valid interpolation support.

At each sky position project out an arbitrary constant sky by subtracting the weighted mean across the three exposures from both image and template. The numerator is the inner product of residual image and template. The denominator is the squared weighted length of the residual template. Flux is the numerator divided by the denominator. For ranking, divide by the square root of the denominator instead. Discard offsets with less than half the median template information within 5.01 arcsec. For the signed comparison, use a forward template minus the same track reflected in time about the triplet midpoint. This uses the same pixels as the forward test.

Control positions span 1 to 5 arcsec at 0.126 arcsec intervals, with identical offsets in both visits and every filter. Center each score on its control median and scale it by 1.4826 times the median absolute deviation. Sum the standardized visit scores, standardize again and take the best of the four filters at every fully covered position. For the flux table, subtract the control median for each visit, average the two flux estimates with inverse local variance weights and report the scatter across combined controls on the same robust scale. Errors omit systematic calibration and PSF modeling uncertainty. The illustration uses a linear contrast stretch after robust normalization and slight smoothing of each residual.

## Selection and limits

The discovery used only the short-channel data. Long-channel statistics were inspected during earlier exploratory work. The current four-band comparison is retrospective. It accounts for choosing a filter, but cannot account for every prior analysis choice. The nominal mask excludes DO_NOT_USE pixels. A stricter test excludes every nonzero DQ flag. Two other variants change the model PSF radius by ten percent. The tests share the same exposures. The low signed F300M estimate is permissible in sky-subtracted data. Neither a formal significance nor a composition follows from this exercise.

The optional size calculation uses the parent F140M estimate of 68.184 nJy. It treats the heliocentric and observer distances as equal, neglects phase dimming, and uses geometric albedos of 0.20 and 0.04 at 1.4 μm. For distances r and delta in au and solar flux density at 1 au, D = 2 au × r × delta × sqrt(F / (p × F_sun)). The results are conditional scales. Unknown albedo, phase, shape and the short arc preclude a diameter determination.
