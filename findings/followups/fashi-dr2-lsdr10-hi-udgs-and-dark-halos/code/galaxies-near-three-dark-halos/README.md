# Files

- `check.py`: recomputes the quoted numbers from the tables. Standard library only: `python3 check.py`.
- `galaxies.csv`: galaxies near the five candidates, with positions, velocities (cz, relative to the Sun) and the entry's values for the gas. Names starting with "LS J" are only positions. Red magnitudes and photometric redshifts: Legacy Surveys DR10.
- `all_23_clouds.csv`: every cloud checked, the Skydex entry it comes from, and the result. "Not testable" means that a galaxy in or near the beam has no redshift, or that the field has none. `redshifts_in_the_area`: "yes" means at least three DESI DR1 or SDSS DR17 redshifts below 0.09 within 20 arcmin.
- `chance_rings.csv`, `galaxy_distances.csv`: made by `offsets.py`, attached to the follow-up `offset-changes-with-declination` of the entry `fashi-alfalfa-position-dependence`.
- `make_figure.py`: draws the figure (needs Legacy Surveys DR10 cut-outs).

# Rules

- Same velocity: within 100 km/s. In the beam: within 87 arcsec (FASHI, ALFALFA) or 60 arcsec (WALLABY) of the listed position.
- Redshifts: DESI DR1 (`zpix`, no warning), SDSS DR17 (`specObj`, no warning), NED.
- "No galaxy found": none brighter than r = 20 in the beam at the velocity. Fainter ones may exist; two are named in the table.
- Galaxies near these clouds had been seen in pictures before the rules were written.
- One rule failed: a match should lie no farther out than 95 percent of ordinary WALLABY hosts (about 20 arcsec). J123905-022950 and J130810+044441 lie farther, because their listed positions are averages of two gas patches. Their gas maps decided.

# Chance

Gas and galaxies cluster, so random sky positions give too low a chance level. `chance_rings.csv` instead counts galaxies within 100 km/s in rings round FASHI DR2 sources, for two choices of sources in areas with many redshifts. `check.py` turns this into the number expected in the 87 arcsec circles of the 12 FASHI and ALFALFA clouds in such areas: 0.2 to 0.3 if the count stays as in the innermost ring, and 0.8 to 1.1 if it goes on rising inwards as it does further out. Three or more then have a probability of 0.1 to 11 percent. The clouds were chosen as isolated, so the true level is probably below the upper end.

# Line width of J021718.17+093239.2

The expected width uses the baryonic Tully-Fisher relation, M = 47 V^4, with 1.33 times the hydrogen mass plus the red light, and the tilt from the galaxy's axis ratio (0.69). It is a rough guide.
