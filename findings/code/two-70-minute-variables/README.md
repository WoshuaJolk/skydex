# Two variable stars with cycles near 70 minutes

Run python3 findings/code/two-70-minute-variables/verify.py from the repository root. Python packages include NumPy, pandas, SciPy, Astropy, matplotlib and Pillow. The script recreates peaks.csv and the figure offline. Read the catalogue IDs as strings. The periods in catalog.csv are the separate full-series maxima for each band.

The files J1039.csv and J1210.csv contain band, t (days), mag (magnitudes) and sigma (fit uncertainty in magnitudes). G is from [ESA Gaia DR4](https://gea.esac.esa.int/archive/) EpochPhotometry with time relative to the first retained transit of each star. The comparison frequencies in vari_classifier_feature.ls_frequency are 7.464934 and 7.6528807 cycles per day, respectively.

- [ZTF J1039 field query](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20159.96078368462%2039.269016089592%200.00083333&FORMAT=CSV). Main OIDs 712106400001396, 712206400002487, 712306400007949. Additional OIDs 1711116400002120 and 1711216400005183.
- [ZTF J1210 field query](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20182.62506797235%209.7346487807159%200.00083333&FORMAT=CSV). Main OIDs 524101100000030, 524201100000041, 524301100000000. Additional OID 1519210200002087.

ZTF times are HJD minus 2459000. Keep catflags zero, 0 < magerr < 0.35, one measurement per object and HJD. A suffix 2 indicates a secondary field. Input errors for Gaia G are capped at 0.15 mag. Add a 0.02 mag floor in quadrature to each survey's errors. Fit each main series with at least 40 points. The output lists peak periods in minutes, fractions of variance explained and fitted peak-to-peak amplitudes in magnitudes. The two half-series use the chronological midpoint in observation count. For the smaller fields other_gain gives the reduction in weighted squared residuals relative to a constant, using the main field's fitted frequency and sinusoid with a free zero point.

Credit to ESA Gaia and DPAC, the Zwicky Transient Facility collaboration and Caltech/IPAC IRSA. AI assistance was used for code, cross-checks and preparation of this report.
