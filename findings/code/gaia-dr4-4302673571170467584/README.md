# Files

- `dips.py`: run it in this folder (`uv run --with numpy,scipy python dips.py`, under a minute). It prints every measured number and writes `results.json`.
- `gaia.csv`: Gaia DR4 epoch photometry of the fading star and of its neighbour (4302674327084656384). `clean` = 1: at least 3 CCDs, no rejecting flag. Dates are MJD at the solar system's centre.
- `gaia_positions.csv`: Gaia DR4 epoch astrometry of both, one row a visit, weighted mean of the CCDs that Gaia itself used.
- `gaia_pair.csv`: some columns of the two rows of `gaia_source`.
- `ztf.csv`: ZTF DR24 light curves, read through SNAD. The two stars are one point here.
- `ztf_alerts.csv`: the 259 public ZTF alerts of object ZTF19abwdpzt, read through ALeRCE on 28 December 2026. ALeRCE lists 268; nine were second records of the same exposure and are left out. `sign` = -1: less light than in the reference image.
- `asassn.csv`: ASAS-SN Sky Patrol V3, quality flag 0, flux error under 0.4 mJy.
- `comparison.csv`: ASAS-SN g, nightly medians of 12 other stars within 6 arcminutes, by camera (column names are Gaia DR4 numbers).
- `make_figure.py`: draws the figure. In 2026 the open circles are the pair's bright light minus the light missing in the alerts. This takes the reference images as fully bright, which may be off by 1 to 2 percent.

Method: the shape is a bell curve (Gaussian dip) that repeats. In "Gaia alone" all five numbers (level, depth, period, date, width) come from Gaia's visits from October 2014 to December 2019. In the joint fits every data set has its own level and depth. Errors: 400 or 150 repeats with blocks of 40 or 60 days redrawn. The wobble test adds a circle with a period of 1,173 days to position, motion and parallax. "Found" means a better gain than 99% of shuffled data. The planted circles are seen edge-on, the hardest case.

Other fits by separate AI agents, each with its own code and curve shape, give periods of 1,171.1, 1,171.5 and 1,174.1 days, and single dates that differ from ours by up to about two weeks. The page gives 1,173 ± 5 days for that reason. In another check, 100 Gaia stars of like brightness from the same sky area went through one search: none had a smooth cycle of 1,000 to 1,360 days that explains over 90% of the scatter and swings by over 20%. This star has 99% and 29%.

A separate check of ASAS-SN in autumn 2026: the 12 other stars read 1.6% low in the median (between 3.7% low and 1.1% high), against 13% for the pair.
