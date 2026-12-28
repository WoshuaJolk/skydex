# Files

- `eclipse.py`: run it in this folder (`uv run --with numpy,pandas,scipy python eclipse.py`, about a minute). It prints every measured number and writes `results.json`.
- `config.json`: windows, grids and starting dates.
- `lightcurve.csv`: one row a measurement. ASAS-SN g and V from Sky Patrol V3, quality flag 0, detected, error under 0.1 mag (`group` is camera and field). Dates are MJD, corrected to the solar system's centre.
- `comparison.csv`: ASAS-SN g, nightly median minus the star's own median, for 15 stars of the same field that Gaia does not mark as variable.
- `gaia.csv`, `velocities.csv`, `orbit.csv`: Gaia DR4 epoch photometry, epoch velocities (km/s; `outlier` above 0 is not used) and the row of `nss_two_body_orbit`.
- `make_figure.py`: draws the figure from these tables.

Method: each camera minus its own median, then the median of each night. No comparison stars and no clipping are used for the star itself. "Depth" of a date: median of the nights within 25 days, minus a line through the nights 42 to 110 days before and after. Eclipse shape: a trapezoid and a straight line, one length for all eclipses, own middle and depth for each; errors from 500 repeats with the leftovers shuffled in blocks of six nights. The four middles scatter about a steady period 2.1 times more than these errors allow, so the errors of the period and of the forecasts are enlarged by that factor. Gaia's depths are measured against its visits up to 120 days from the middle of the same eclipse, because the star also varies slowly.

Other methods, by separate agents: 0.23 to 0.25 mag in g and 0.16 in V; a blind run, 0.24 to 0.28 in g and 0.17 to 0.20 in V.
