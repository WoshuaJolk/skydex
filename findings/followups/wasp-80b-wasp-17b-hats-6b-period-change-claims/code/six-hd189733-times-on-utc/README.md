# Files
- `corrected_rows.csv`: the eleven rows, as listed, as printed in the source paper, and corrected. For HD 189733 b the last time column gives Agol et al. (2010) plus 65.184 s for the same transit; that is the safer value.
- `analyze.py`: prints every number that rests on published times (`uv run --with numpy python analyze.py`, one second). Writes `results.json` and `corrected_rows.csv`.
- `hd189733_times.csv`: the 37 times fitted by Wu et al. 2026 (from their public repository, MIT licence), with the values printed by Morvan et al. 2020 and Agol et al. 2010 for the six Spitzer transits.
- `tess_times.csv`: our times of 29 transits in TESS sectors 41, 54 and 81. `tess_transit_times.py FOLDER` makes it from the public SPOC 2-minute files of TIC 256364928 (needs numpy, scipy, astropy, batman-package, and "setuptools<80" on Python 3.12 or later).
- `wasp12_times.csv`: 147 times of WASP-12 b from Ivshina & Winn 2022 (VizieR J/ApJS/259/62).
- `wasp17_times.csv`: the WASP-17 b times of the parent entry (literature_times.csv and space_times.csv there), with the values printed by Southworth et al. 2012.
- `wasp17_clock.py`, `wasp17_light_curves.csv`, `wasp17_clock.json`: the test of the WASP-17 b clock; light curves of Southworth et al. 2012 from CDS J/MNRAS/426/1338 (needs numpy, scipy, astropy, batman-package, and "setuptools<80" on Python 3.12 or later).
- `make_figure.py OUTPUT.webp`: draws the figure (needs numpy, matplotlib, pillow).

# Notes
- Errors in ms/yr are given scaled to the scatter where the page says so; the script prints both.
- Fits to the Wu et al. list use their error floors (43.2 s for ground-based and 8.64 s for Spitzer times). Their printed line comes back within 0.1 s in T0 and exactly in the period.
- Spitzer clock: in raw frame headers of two HD 189733 and two WASP-12 observations (AOR 22807296, 27773440, 41260032, 41587200) the time after light travel (HMJD_OBS) minus the time before it (MJD_OBS, labelled UTC) equals the light travel time from the spacecraft position to 0.01 s. BMJD_OBS differs from HMJD_OBS by under 2 s. So BMJD_OBS holds no leap seconds: it is on UTC.
- Separate agents timed the same TESS sectors with their own code. For the ephemeris printed in 2026 they find the transits of sector 81 to come 12.8 +- 3.1 s early; for the change of period with the rows corrected they find -0.9 to -1.6 ms/yr.
