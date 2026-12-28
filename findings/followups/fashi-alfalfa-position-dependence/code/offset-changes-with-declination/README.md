# Files

- `check.py`: prints the quoted numbers from the tables. Standard library only: `python3 check.py`.
- `offsets.py`: the full measurement; writes the three tables here and `chance_rings.csv` of the follow-up `galaxies-near-three-dark-halos`. Needs numpy, scipy, about 1.5 GB of memory and the catalogues below.
- `offsets_by_declination.csv`: medians and their errors in 16 declination bins, in arcsec. Positive is north or east of the FASHI DR2 position. "single" columns use only sources with one possible galaxy.
- `galaxy_distances.csv`: how far away the galaxy is, for signal-to-noise 14 to 35 and Dec -15 to 15. "South quarter" means within 45 degrees of south.
- `counts.csv`: number of sources at each step.
- `make_figure.py`: draws the figure.

# Input catalogues

- FASHI DR2 Table 2: zcp521.github.io/fashi
- ALFALFA alpha.100 Table 2: egg.astro.cornell.edu/alfalfa/data
- Galaxies below redshift 0.09 without a redshift warning: DESI DR1 `zpix` and SDSS DR17 `specObj`, from the Astro Data Lab (datalab.noirlab.edu). Save them as csv with columns ra, dec, z.

# Rules

- Match: the nearest galaxy within 50 km/s and 170 arcsec (ALFALFA: 60 km/s and 150 arcsec).
- Left out: FASHI positions within 1.5 arcsec of an ALFALFA hydrogen position (copied, as the parent entry found) and those within 1 arcsec of a galaxy, which look like optical positions.
- Errors come from resampling the galaxies in each bin.

# Checks

- Only sources with one possible galaxy: north-south medians change by at most 0.7 arcsec.
- Only sources with signal-to-noise above 25, or only one half of the sky (spring or autumn): the same trend. These runs are not attached.
- A second program, written separately, gives the same table.
