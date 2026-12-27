# Files

- `measure.py`: prints every number on the page from `visits.csv` and `stars.csv` (needs numpy only) and writes the three result files.
- `displacements.csv`: every visit that could be tested, with its offset from the star's visits outside 27 January to 9 February 2018. **`leave_out` = 1 marks the 26 visits to drop**, by Gaia `transit_id`. Not in this file: Sirius (too few of its visits are good) and 11 visits outside the fortnight whose stars have too few others to compare with, or others that all scan in nearly one direction (Capella 4, Alnitak 2, Aldebaran, Alnilam, Antares, Bellatrix and Betelgeuse 1 each). They are in `visits.csv`; apart from Alnitak's they are used in `positions.csv`.
- `positions.csv`: new positions of the nine stars at the mean date of the visits kept, with errors.
- `results.json`: the same with more digits and checks, plus Sargas, Castor, Shaula and Spica.
- `visits.csv`: one row per visit with at least 3 usable CCDs, the median over the CCDs, from Gaia DR4 `BrightSourceEpochAstrometry`.
- `stars.csv`: the published row of each star, and its Hipparcos (van Leeuwen 2007, VizieR I/311) and USNO Bright Star Catalog (Zacharias et al. 2022, VizieR J/AJ/164/36) values.
- `extract.py`: how the two input tables were made from the public files. Not needed for the check.
- `make_figure.py`: draws the figure.

Offsets are in milliarcseconds along the scan, times and dates in TCB. Alpha Crucis (two entries, both of the same star) and Alnitak are listed but not counted, because some of their visits caught the companion.
