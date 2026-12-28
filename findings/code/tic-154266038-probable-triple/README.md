# TIC 154266038: files

- `eclipse_times.csv`: 25 eclipse times. A and B are the two eclipses of each 15.96-day orbit. Shifts are in minutes from the reference times BTJD 2833.709348 + 15.962842 n (A) and BTJD 2833.709348 + 15.962842 (n + 0.528952) (B). BTJD = BJD_TDB - 2457000. QLP: MIT Quick-Look Pipeline light curves; TESSCut: our 3x3-pixel light curves.
- `folded_eclipses.csv`: 14 eclipses with 200-second data, aligned on their measured times and combined in 15-minute steps.
- `gaia_velocities.csv`: the 49 valid Gaia DR4 visit velocities of the bright star.
- `gaia_orbit.csv`: Gaia DR4 orbit with errors and correlations.
- `check.py`: fits, controls and the forecast (numpy only, about a minute).
- `forecast.csv`: expected shifts of the A eclipses from July to December 2027, for three models. 68% and 95% ranges include the errors of the Gaia orbit. Reference times are BJD_TDB - 2457000, not UTC: convert them to local observing times, including the Earth's light-travel correction (2 to 5 minutes here), before adding the predicted delays.

The test for two overlapping sets of lines in the 55 Gaia spectra, and the pixel measurements, are described in the entry but not repeated by this script.
