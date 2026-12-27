# ZTF comparison

Xinghang Yu, Tianjin University. Gaia DR4 photometry, ESA and the Gaia Data Processing and Analysis Consortium. Public Zwicky Transient Facility light curves from NASA/IPAC IRSA (https://irsa.ipac.caltech.edu/docs/program_interface/ztf_lightcurve_api.html).

Run python ztf_repeat.py for the fixed-frequency comparison, python ztf_search.py for a separate scan in each filter and python ztf_plot.py for the example folds. These use NumPy, SciPy, Astropy and Matplotlib. The Gaia input and original analysis are unchanged.

The subset is archival and incomplete. We used available ZTF g and r light curves for catalogue positions north of -30 degrees, omitting positions flagged as approximate or rounded. We used new IRSA cone searches and earlier downloads. A missing row may mean no data, an unsuccessful retrieval or too few clean epochs. It says nothing about constancy.

In each filter we used one OID with the most accepted measurements. We required a median position within one arcsecond, catflags = 0, finite magnitudes and HJD, 0 < magerr <= 0.2 mag, one row per exposure, at least 60 measurements and 20 integer HJD dates. Epochs retain the IRSA heliocentric dates, magnitudes and uncertainties. The target list identifies the exact OIDs so a reader can retrieve unfiltered measurements by ID. Different releases can return slightly different counts.

Each fit uses a floating mean and inverse variance weights. For a fixed Gaia period, pp_mmag is twice the sinusoidal semi-amplitude. The alias column gives the strongest trial one or two solar or sidereal cycles per day to either side. The phase difference uses a common epoch within each filter. We randomly reversed the signs of centred residuals together by integer HJD date 10,000 times. The last column counts trials that matched or exceeded the observed absolute reduction in weighted squared residuals. This is a conditional diagnostic under symmetric errors and independence across dates. It is neither a survey-wide false-alarm probability nor a test of host identity.

The separate frequency search uses 3 to 500 cycles per day, extended to 1,500 for Gaia folds shorter than three minutes. Gaia sets the broad range, never the peak location. The grid uses six samples per inverse baseline. We refine leading peaks by direct weighted fits. The offset is (ZTF frequency minus Gaia frequency) times the ZTF time span. Absolute offsets below one count as frequency matches. Nearby daily aliases can trade places. A match does not establish a physical class or a phase connection between spacecraft and ground-based time standards. The figures use the same numerical period but retain the native dates of both surveys.

Public values and prior reports are credited in the main article. The linked report version documents inclusion in this sample. It does not establish worldwide discovery priority.

## How closely do the periods agree?

The extension adds 13,143 visits at 10 positions under the same selection. The complete tables now cover 27,482 visits in 25 fields. The figure shows selected examples.

For the 14 fields passing the one-resolution-element test in both filters, run python local_periods.py in this directory. Each series gets its own clock and phase. We fit a mean, a sinusoid and its first harmonic by inverse-variance weighting. We allow the frequency to move by up to 0.35 divided by the time span in days from the reported Gaia frequency or the separate ZTF search peak. The sine-only column checks the influence of wave shape. Amplitudes are for individual components. The phase shift is the difference in fundamental phase between equal-count halves at the fitted frequency, in cycles.

The local limits are percentiles 2.5 and 97.5 of 400 refits resampling integer observing dates with replacement. The input ID seeds each series. These ranges measure sensitivity to the sampled dates near a selected peak. They omit possible changes of alias, survey clock differences and calibration errors. They cannot establish a changing period or a unique host.

## Search for a second wave

Run python second_wave.py after local_periods.csv is in place. For each of the 14 fields, we subtract a mean and terms at the local frequency and twice that frequency, then search the residuals in each series independently. We refine the top grid peaks with direct fits. The power column refers to a sine fitted to the residuals. The gain columns give the fractional reduction in weighted squared error when fitting both frequencies together compared with the primary and its harmonic alone. We hold the selected frequencies fixed for the half tests. pp_mmag is the fitted peak-to-peak swing of the additional component. The window column is the modulus of the normalized weighted sampling transform at the frequency difference.

The check is exploratory. Matching peaks do not rule out contamination or establish two pulsation modes in a single star. The VSX entry for Gaia DR3 3371260293243464576 appears in the VizieR B/vsx/vsx table as OID 3141448 with a classification and no period in the retrieved row.
