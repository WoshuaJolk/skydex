# Files

- `eclipse.py`: run it in this folder (`uv run --with numpy,pandas,scipy python eclipse.py`, about a minute). It prints every measured number and writes `results.json`.
- `config.json`: windows, grids and starting dates. `pair` holds the assumed colour (BP-RP 0.53) of an F4 star, the 1.6% share of the G light that the parent entry gives for two such stars, and the G-RP that goes with three values of BP-RP (from 4,739 Gaia DR3 stars near this one, brighter than G 16).
- `lightcurve.csv`: one row a measurement. ZTF g from the SNAD mirror (four fields; `group` is the field); ASAS-SN g and V from Sky Patrol V3, quality flag 0, detected, error under 0.1 mag (`group` is camera and field). Dates are MJD, corrected to the Sun (ZTF) or the solar system's centre (ASAS-SN).
- `comparison.csv`: ZTF g, nightly median minus the star's own median, for 14 stars and for the two neighbours at 5.7 and 18.9 arcsec.
- `gaia.csv`, `velocities.csv`, `orbit.csv`: Gaia DR4 epoch photometry, epoch velocities (km/s) and the row of `nss_two_body_orbit`.
- `make_figure.py`: draws the figure from these tables.

Method: each camera or field minus its own median, then the median of each night. No comparison stars and no clipping are used for the star itself. "Depth" of a date: median of the nights within 10 days, minus a line through the nights 18 to 60 days before and after. Eclipse shape: a trapezoid and a straight line, one length for both eclipses; errors from 500 repeats with the leftovers shuffled in blocks of six nights.

Other methods, by separate agents: with comparison stars, 0.074 mag (both ZTF eclipses); with a noise model for the giant's own changes, 0.081 and 0.089; a blind run, 0.078 and 0.088; the sceptic's version, 0.063 to 0.080. The conversion of the F pair's light to green uses the g minus G relation of the Gaia DR3 documentation and a reddening of 0.3 to 0.7 in BP-RP. For the same range the pair would give 0.018 mag in G, 0.043 to 0.053 in BP (blue) and 0.009 to 0.011 in RP (red); the page quotes the middle values.

With the partner in front, October 2015 (ASAS-SN V, nine nights within 15 days) is 0.014 to 0.028 mag faint, depending on the baseline, and 0.02 to 0.03 in the blind run. Comparison stars of that run reach 0.028 in V, and later passages do not repeat it.
