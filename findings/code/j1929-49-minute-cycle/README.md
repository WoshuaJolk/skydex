# J1929+1353 · Independent period searches

Run `python3 findings/code/j1929-49-minute-cycle/verify.py` from the repository root. The script reads three adjacent tables offline, prints the periods, amplitudes and model comparisons, and writes `findings/assets/j1929-49-minute-cycle/fold.webp`. It uses Python 3, NumPy, SciPy, pandas, Astropy, Matplotlib and Pillow. Keep all identifiers as integers or strings.

## Observations

- [Gaia Archive](https://gea.esac.esa.int/archive/) DR4 EpochPhotometry for source 4316641938676081280. The 122 G transits in gaia.csv include time in BJD(TCB) minus 2455197.5 days, magnitude and flux divided by its uncertainty. The approximate magnitude error is 1.0857362 divided by that ratio. No clipping was applied to G.
- source.csv gives the source position in degrees at epoch 2017.5, proper motion in mas/yr, parallax in mas, photometry, variability flag, empty best-class field and the automatic LS, hybrid and model frequencies in cycles/day from Gaia DR4 vari_classifier_feature. The absolute magnitude uses inverse parallax without extinction or parallax zero-point corrections.
- Public ZTF light curves from NASA/IPAC IRSA, field 540, [r](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?ID=540214300040029&FORMAT=CSV&BAD_CATFLAGS_MASK=32768) and [i](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?ID=540314300152594&FORMAT=CSV&BAD_CATFLAGS_MASK=32768). Keep catflags equal to zero and magnitude errors between 0.00001 and 0.25 mag, deduplicate exposure IDs within each object ID and retain finite time and magnitude. The table contains MJD (UTC), calibrated magnitude, its error and the measured coordinates in degrees.
- For the position check propagate the Gaia position linearly to each ZTF epoch using pmra and pmdec. The calculation neglects annual parallax. For the time correction use Astropy's builtin ephemeris, the catalog direction and the Palomar site. All fits use days relative to BJD(TCB) 2457697.5.

## Tests

Each search spans 0.01 to 100 cycles/day, with seven grid samples per inverse time span. In each 10 cycles/day interval the script re-evaluates the 80 strongest fast Lomb–Scargle grid samples by direct calculation, then locally refines the strongest separated peaks. The searches use independent floating means and inverse variance weights. Only the subsequent folds and amplitude fits fix the frequency to the Gaia maximum. Phase zero is the fitted maximum brightness in G. The r points in the figure are arithmetic means with standard errors. The fits use individual measurements. The common vertical range clips some uncertainty bars.

Amplitude intervals use the 2.5 and 97.5 percentiles from 2,500 resamples of whole UTC days within each filter at fixed frequency. They do not account for sampling different seasons. The i observations span 166 days within the much longer r series.

The P model includes f and 2f. The 2P model adds f/2 and 3f/2. The script prints BIC(2P) minus BIC(P) as n times the natural log of the residual sum-of-squares ratio plus 4 ln(n), first weighted and then unweighted. Negative values favor the longer model. The test evaluates alternating cycles at the chosen frequency.

## Credits

This analysis uses data from ESA's Gaia mission processed by DPAC and observations obtained with the Samuel Oschin Telescope at Palomar Observatory as part of the Zwicky Transient Facility, accessed through NASA/IPAC IRSA.
