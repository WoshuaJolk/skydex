## Archive data and conventions

Each row of catalog.csv gives the Gaia DR4 source ID, coordinates, adopted period, classifier LS frequency and basic source properties. Read IDs as text. The short labels follow right ascension. Treat the periods as fold values. Their printed digits do not give confidence intervals.

Gaia. Use source_id at https://gea.esac.esa.int/archive/ to retrieve DR4 EpochPhotometry and the Gaia source and classifier features. The G tables use g_obs_time in days as delivered, flux divided by the median minus one, and flux error divided by the median. Keep finite measurements with positive flux and positive error. Floor errors at half their median for fitting. A missing scan screen is unknown. A low flag cannot guarantee clean photometry.

ZTF. Query https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves with POS=CIRCLE RA DEC 0.00055556 in degrees, BAD_CATFLAGS_MASK=32768 and FORMAT=csv. Require catflags zero, separation below 1.5 arcsec and magnitude error between 0 and 0.35. Keep the lowest-error row for each exposure and filter. Subtract each object ID's median magnitude. Keep absolute residuals below the larger of 0.4 mag and 6 times 1.4826 times their median absolute value. Include filters with at least 15 points. Time is HJD minus 2457000. Use equal weights for ZTF. Do not compare absolute phases across the different time systems.

## Verification

Run verify.py with Python 3, NumPy, SciPy and Astropy. It searches 0.002 to 30 cycles per day on a grid spaced by one sixth of the inverse baseline, then refines the ten strongest local peaks. A hit is within one inverse baseline of the reference frequency. The first and second halves divide the time-sorted points by count. For four-block prediction, group integer Gaia days into four successive blocks. Re-select the frequency using only the other three blocks, fit a constant and one sinusoid there, then predict the held-out data without refitting. Gain is one minus the ratio of pooled weighted squared errors relative to training means.

The ZTF check rotates the phases of whole integer HJD days independently 2,000 times at a fixed Gaia frequency and compares fitted variance reduction. It preserves within-day spacings. It measures a conditional null at one frequency, not the false discovery rate of the original search. Source selection used the same data. Day aliases can survive this check. Nearby frequency comparisons refine peaks within 0.0003 cycles per day of the fold frequency and its two sidereal-day offsets.

The figure uses individual points and equal phase bin medians (10 for Gaia, 14 for ZTF). Each panel starts at its own first measurement. Positive values mean brighter. Data credits go to ESA/Gaia/DPAC and the Zwicky Transient Facility via NASA/IPAC IRSA. Xinghang Yu used OpenAI Codex for computation, checking and writing.

## Spectral check for J1126

SDSS DR17 BOSS plate 6685, MJD 56412, fiber 694. Use the full spec-6685-56412-0694.fits on the SDSS Science Archive Server. Read CLASS, SUBCLASS and ZWARNING from extension 2. Pair the blue and red arms by exposure number and TAI-BEG. The four pairs span two nights. Average the flux density weighted by wavelength within 4100 to 5500 and 6100 to 7300 Angstrom, excluding invalid pixels and nonpositive inverse variance. The instrumental colour is minus 2.5 times log10 of the short to long ratio. Formal errors propagate pixel variances only.

sdss.csv lists the resulting pairs. The prediction column uses a constant per ZTF object ID plus the fundamental and first harmonic in each band, fitted unweighted at the listed Gaia period. Average model flux over 81 points across each exposure centered on the heliocentric UTC midpoint. Compare changes within each night. The synthetic bands differ from the ZTF filters. These values are a diagnostic, outside the timing verification script.
