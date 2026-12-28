# Files

- `clock.py`: run it in this folder (`uv run --with numpy,pandas,scipy python clock.py`, under a minute). It prints every measured number and writes `points.csv` and `figure_data.json`.
- `surveys.csv`: one row a measurement of the star. Gaia DR4 (G, BP), ZTF (g, r, i; SNAD mirror) and Pan-STARRS DR2 (g, r, i, z, y). `t` is the middle of the exposure, BJD(TDB) minus 2400000.5.
- `tess_folded.csv`: the six TESS sectors with 2-minute data (SPOC, PDCSAP flux, quality 0), each folded in 200 steps on the reference clock.
- `int_stars.csv`: our photometry of the star (`star` 0) and its field stars on 33 frames of the Isaac Newton Telescope (IGAPS image archive), aperture of two seeing widths. `g`, `r`, `i` are Pan-STARRS magnitudes.
- `int_headers.csv`: start time, airmass and field centre from the headers of the three frames of 17 September 2007.
- `points.csv`: delay of the eclipse for each season, seconds against the reference clock.
- `make_figure.py`: draws the figure (`uv run --with numpy,pandas,matplotlib,pillow python make_figure.py figure.webp`).

Reference clock: period 0.2925064716 days, mid-eclipse BJD(TDB) 2459965.647546, both from Brian Jordan's survey table.

Method: one light-curve shape per colour (three cosines and two eclipses, the eclipse form taken mainly from TESS), one brightness level per data set and season, one time shift per season, all solved together. Halpha uses the red shape; the ultraviolet frames are not used for the timing. The frames of 2009 and 2010 only fix the brightness level and share the shift of Pan-STARRS 2010. Curves are compared on the season values, with 5 s (ZTF, TESS), 10 s (Gaia) and 20 s (Pan-STARRS) added for clock differences between surveys, then with three times that.

Times: Gaia from TCB, ZTF from the mirror's heliocentric dates, Pan-STARRS from TAI, the telescope from DATE-OBS in UTC plus half the exposure. In 2003 to 2005 a second date in the headers (MJD-OBS) differs by up to 59 s, far below the errors of those years; in 2007 the two agree within 3 s.

Three other analyses, by separate agents with their own photometry, gave for the 2007 eclipse -5319 (first), -5311 (second) and -5294 s (third, not told the result). Steady-rate curves fitted to 2010 to 2025 put it at -5940, -5898 and -5692 s; ours gives -5901 s. Chi-square of a steady rate against a changing one: 325 and 17, 391 and 26, 287 and 18; ours 272 and 13.

Without any Isaac Newton frame, also those of 2009 and 2010, 22 seasons are left: 56 and 8.

Published numbers typed into `clock.py` as checks, not used in our fits: the eight TESS points of Brian Jordan's survey and ten eclipse times of Şimşir et al. 2026 (Turkish Journal of Astronomy and Astrophysics 7, 21).
