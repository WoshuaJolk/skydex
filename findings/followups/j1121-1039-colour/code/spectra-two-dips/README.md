# J1121+1039 in 96 single SDSS spectra

`python check.py` (numpy, scipy; about a minute) prints every number in the follow-up, except the row on other white dwarfs (`neighbours.csv`).

- `exposures.csv`: middle of each exposure (barycentric, MJD in TDB) and the mean light in green (4,100 to 5,500 Å) and red (5,700 to 7,300 Å), in 1e-17 erg/s/cm2/Å.
- `wide_15A.csv`, `dips_5A.csv`: each exposure in bins; one row for the light, one for its error (0 = no data).
- `dip_depths.csv`, `dips_by_phase.csv`: written by `check.py`.
- `neighbours.csv`: the two dips measured in every exposure of 11 other white dwarfs on the same plates (15 Å bins, places and widths fixed to those of J1121+1039). `wave` is the half range of the difference in depth at the star's period.
- `ztf_parent.csv`: copy of the parent entry's ZTF table, by Xinghang Yu.
- `files.txt`, `build_tables.py`: the 25 SDSS DR20 files (data.sdss.org) and the step from them to the tables.
- `make_figure.py`: the figure.

Period search: 90 of the 96 exposures (signal-to-noise above 8 in 15 Å). Each is divided by the mean spectrum times a smooth curve; the main change (first component) is searched from 0.2 to 50 cycles a day. The quoted error of 0.002 minutes covers the scatter between nights (0.001) and between three separate analyses (117.404 to 117.406 minutes).

Zero point of the turn: HJD 2458500, as in the parent entry. Made with AI agents (Claude).
