# Three red variables with Gaia frequencies

Use Python 3 with NumPy, SciPy and Astropy. From the repository root run

    python3 findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/verify.py

The script repeats the Gaia searches, checks the trimmed fits and counts matches in the supplied independent period summaries. It does not re-download the external images. The external extraction recipe follows. Preserve source_id as a string or 64-bit integer.

## Gaia

Use the listed source IDs in the ESA Gaia archive. Query gaiadr4.vari_classifier_feature for ls_frequency, hybrid_frequency and model_half_frequency, all in cycles/day. The half-frequency model does not determine the physical period. The Gaia DR4 short-timescale and eclipsing-binary queries returned no rows for these IDs. For each epoch series, retain finite G visits with flux over error above three. Subtract the first time in days and the median magnitude. Use errors of 1.0857362 divided by flux over error with a floor at half their median. The chart is described below.

The original selected peak was refined with two harmonics to give trial_min. Compare it with the unrestricted sinusoidal blind_min and the two independent halves. The amplitude is the fitted magnitude range with the tabulated number of harmonics, using two when adding the second harmonic gave a nominal F test p below 0.001. Trimmed R squared uses the same frequency and harmonic count. at_DR4_LS_power uses the tabulated classifier LS frequency on the supplied data. Published digits facilitate comparisons, not error estimates.

The neighbour column uses Gaia DR3 sources between 0.55 and 28 arcseconds from the input position. A blank indicates none returned in that interval. It does not establish isolation.

## External timing checks

Rows in external.csv refer to the specified sectors or filters. Compare absolute dfT, the difference between the external and trial frequencies times the baseline in days, with 0.5. Split by observation count, re-search each half over the same range and use each half's own span. The revised external.csv includes all TESScut sectors returned for these three positions at the time of this check. S4 and S44 are retained even where the strongest peak misses. The original five rows form a subset. For the complete search run

    python3 findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/coverage.py

An optional cache directory uses tessNN_S.fits with NN = 01, 02 or 03 in catalog order and S the integer sector number. The script writes external.csv and prediction.csv. The fixed list of sectors is in SECTORS. For 30-minute sampling only the main period search and reduced prediction model are interpreted. The pixel distance is taken from the same simultaneous harmonic fit as in alternation.py. At low cadence it can be affected by aliases.

For each TESS row request a 7 by 7 pixel MAST TESScut at the catalog position and sector. Keep finite frames with QUALITY zero. Subtract the median of the outer pixels beyond 2.5 pixels with below-median baseline flux. Subtract a 0.4 day running mean in cadence order using the nearest lower even count plus one, with reflected boundaries. Sum pixels within 1.45 pixels of the WCS coordinate, clip beyond ten median absolute deviations, and scan uniformly weighted sinusoids over 0.5 to min(100, 0.495 divided by the median cadence in days) cycles/day. Use seven samples per peak and refine the maximum locally. peak_pixel_distance is the distance of the largest fitted sinusoidal amplitude pixel at the trial frequency from the target position. The 21 arcsecond pixels allow confusion.


# Checking the alternating cycles of J0416−5055

From the repository root run

    python3 findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/alternation.py

Python 3, NumPy, SciPy, Astropy and requests are required. Online runs request four 7 by 7 pixel TESS cutouts from MAST. To use cached cutouts, supply one directory containing tess01_30.fits, tess01_31.fits, tess01_32.fits and tess01_97.fits as the first argument. The script regenerates tests.csv and residual.csv. No TESS images are bundled.

## Data and period search

* Gaia DR4 source 4782130283740997504. The derived table uses G transit times relative to the first accepted observation, in days, and magnitudes relative to the sample median. Use finite values with flux over error above three. The magnitude error is 1.0857362 divided by flux over error with a floor at half the median error. Time offsets do not affect these tests.
* TESS sectors 30, 31, 32 and 97 at ICRS 64.242606, −50.917798 degrees. Keep finite frames with quality zero. Subtract the median among outer pixels beyond 2.5 pixels with below-median baseline. Subtract a running mean of about 0.4 day in cadence order. Sum within 1.45 pixels of the WCS position. Discard samples more than ten median absolute deviations from the median. Retain native TESS times. No inter-survey timing fit or dilution correction.
* Scan a floating-mean sinusoid independently in each full set and each time-ordered half with seven samples per peak. The range is 0.05 to 100 cycles/day for Gaia and 0.5 to the smaller of 100 and 0.495 divided by the median cadence in days for TESS. Refine the top peak locally. Extra digits allow numerical comparison, not a measurement of the period error.

## Alternating-cycle test

The test frequency f is 1440 divided by 62.05994157576468 in cycles/day, from the original Gaia two-harmonic fit near the selected peak. Compare constant plus sine and cosine at f and 2f with the same terms plus sine and cosine at f/2 and 3f/2. These four additional coefficients permit alternating cycles. The amplitude ratio is the norm of the f/2 pair divided by the norm of the f pair in the extended fit.

The statistic is the reduction in weighted residual sum of squares. The simulation flips signs of restricted-model residuals in nonoverlapping six-hour blocks, with both models refitted by projection each time. The reported local p is (1 + exceedances) / 10000 for 9999 trials. Blocks start at the first retained time. The run uses one seeded random sequence across the five data sets. Results can vary slightly with implementation. This diagnostic assumes block sign symmetry and does not account for the initial search or all instrumental systematics. A p value of 0.0001 means no simulated exceedance at this resolution.

Offsets are distances from the WCS position to the pixel of largest fitted amplitude, in TESS pixels, across the entire cutout. These are coarse checks, not subpixel astrometry. The chart shows S97 after subtracting the restricted model. Points average residual flux in 48 bins over two cycles from the first kept timestamp. Bars are within-bin standard errors and ignore time correlations. The line is the difference of the two fitted models at bin centres. It is a fit to these data, not an independent prediction.

[ESA Gaia archive](https://gea.esac.esa.int/archive/) · [NASA MAST TESScut](https://mast.stsci.edu/tesscut/) · [Gaia DR3 neighbourhood](https://vizier.cds.unistra.fr/viz-bin/VizieR-4?-source=I/355/gaiadr3&-c=64.242606%20-50.917798&-c.rs=28)

The individual series used by alternation.py is j0416.csv, also included in gaia.csv. The two scripts use different grid oversampling, six and seven respectively, for the initial Gaia comparison.


## Conditional prediction and phase

Split by time order into nearly equal counts using numpy.array_split. For each held-out group refit all coefficients on the remaining observations. Sum inverse-variance weighted squared residuals over the held-out groups, with unit weights for TESS. Gaia_equal_weights repeats the Gaia test with unit weights for fitting and scoring. delta_loss_pct is 100 times the ratio of expanded to baseline error minus 100. Negative values indicate improvement. The selected frequency stays fixed throughout. This tests shape at a known frequency, not a blind detection.

For S3, S4 and S5 the reduced baseline contains a constant and f. The expansion adds f/2 only. S4 misses the main peak, so its amplitude ratio and phase are unreliable. Other rows compare f and 2f with a model adding f/2 and 3f/2. Use minus delta G for Gaia and flux for TESS. For a cosine coefficient a and sine coefficient b, define phase as atan2(b,a). Report phase(f/2) minus half of phase(f) modulo 180 degrees because the choice of main cycle is arbitrary. This is a shape diagnostic, not an absolute timing measurement.
