# 2025 ND190 and the 5:2 resonance with Neptune

**Quick check** (one to five minutes): `uv run --with "rebound<5,numpy" python run.py` follows the best orbit and four others for 10 million years and compares them with `results.csv`.
**Numbers in the text:** `python quoted.py`.

**Rule**, fixed before the runs: the angle 5 L - 2 L(Neptune) - 3 w, with L the mean longitude and w the longitude of perihelion of 2025 ND190, is sampled 10,001 times. An orbit counts as locked if the angle never enters a range of at least 60 degrees.

| Run | What | Locked | Smallest empty range (deg) |
|---|---|---|---|
| forward | all positions, 100 orbits, 10 million years forward | 100 of 100 | 142 |
| backward | the same, backward | 100 of 100 | 151 |
| no_author | 100 orbits, without positions measured by the entry's author | 100 of 100 | 123 |
| mpc_only | 50 orbits from Minor Planet Center rows alone | 2 of 50 | 0 |
| half_step | 10 orbits, step a quarter of a year | 10 of 10 | 142 |
| other_method | 5 orbits with IAS15 instead of WHFast | 5 of 5 | 143 |
| neptune_massless | 20 orbits, 100 million years, Neptune without mass | 0 of 20 | 0 |
| shifted | 10 orbits for each change of the semi-major axis | 40 of 100 | 0 |
| random | 300 orbits, same shape and tilt, random angles, within 1.5 au | 27 of 300 | 0 |
| long | 10 orbits, 100 million years forward | 10 of 10 | 143 |

Locked of 10 for each change of the semi-major axis (au): -0.50: 0, -0.30: 0, -0.20: 0, -0.10: 10, -0.05: 10, +0.05: 10, +0.10: 10, +0.20: 0, +0.30: 0, +0.50: 0. The rule is strict: at +0.20 the angle still never goes round, but its swing leaves less than 60 degrees empty.

A second sign of the lock: the 100 orbits start with semi-major axes spread by 0.004 au, but over 10 million years every one averages 55.389 au (55.3892 to 55.3894).

**Full run:** `python run.py <run>` appends to `results.csv`; the orbits are in `starts.csv` (barycentric, equatorial J2000, 2025-11-21 TDB = JD 2461000.5) and the planets in `planets.csv`. Forces: the Sun with the mass of the inner planets, Jupiter, Saturn, Uranus, Neptune. Step half a year (WHFast). `curves.py` says which runs to keep for the figure (make the folder `keep` first), `figure.py` draws it.

**Fit:** `uv run --with jplephem,numpy,scipy,pyerfa python fit.py de440s.bsp` (JPL file, 32 MB, naif.jpl.nasa.gov) reads the positions of the parent entry and writes `starts.csv`. Every position has the same assumed error, 0.1 arcsec per coordinate.

| Positions used | Semi-major axis (au) |
|---|---|
| 32 (all but one) | 55.378 +- 0.004 |
| all 33 | 55.378 +- 0.004 |
| 27: Minor Planet Center rows and the tracklet i724214 | 55.387 +- 0.021 |
| 25: Minor Planet Center rows alone | 57 +- 5 |

Left out: the Rubin position of 2025-07-09 09:05:57 UT, 0.64 arcsec off the orbit and 20.6 mag, against 22.0 to 22.3 mag for the five others in the same filter.

**Other checks.** Two other AI agents, each with a fit and a long-run program of its own, got the same class: 100 of 100 orbits for 10 million years in both, also without the author's positions in one of them, and 100 of 100 for 100 million years in the other. An earlier run of our own with other weights gave 100 of 100 forward and backward.
