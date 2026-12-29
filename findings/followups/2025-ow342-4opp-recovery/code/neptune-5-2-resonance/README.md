# 2025 OW342 and the 5:2 resonance with Neptune

**Quick check** (one to five minutes): `uv run --with "rebound<5,numpy" python run.py` follows the best orbit and four others for 10 million years and compares them with `results.csv`.
**Numbers in the text:** `python quoted.py`.

**Rule**, fixed before the runs: the angle 5 L - 2 L(Neptune) - 3 w, with L the mean longitude and w the longitude of perihelion of 2025 OW342, is sampled 10,001 times. An orbit counts as locked if the angle never enters a range of at least 60 degrees. The rule is strict: orbits with a wide swing can miss it. The page therefore gives the simpler count, orbits in which the angle never goes all the way round (column `turns` in `results.csv` below 1).

| Run | What | Never goes round | Locked by the rule | Turns of the angle |
|---|---|---|---|---|
| forward | all positions, 100 orbits, 10 million years forward | 0 of 100 | 0 of 100 | 2147 to 2468 |
| backward | the same, backward | 0 of 100 | 0 of 100 | 2166 to 2484 |
| remeasured | 100 orbits, our own places from the DECam images | 0 of 100 | 0 of 100 | 2145 to 2461 |
| half_step | 10 orbits, step a quarter of a year | 0 of 10 | 0 of 10 | 2114 to 2326 |
| other_method | 5 orbits with IAS15 instead of WHFast | 0 of 5 | 0 of 5 | 2281 to 2431 |
| shifted | 10 orbits for each change of the semi-major axis | 32 of 100 | 19 of 100 | see below |
| long | 10 orbits, 100 million years forward | 0 of 10 | 0 of 10 | not countable, one sample in 10,000 years |

For each change of the semi-major axis (au), never round / locked by the rule, of 10: -0.20: 0/0, -0.10: 0/0, +0.10: 0/0, +0.20: 0/0, +0.30: 0/0, +0.40: 0/0, +0.50: 10/0, +0.60: 10/10, +0.70: 10/9, +0.80: 2/0.

**Full run:** `python run.py <run>` appends to `results.csv`; the orbits are in `starts.csv` (barycentric, equatorial J2000, 2025-11-21 TDB = JD 2461000.5) and the planets in `planets.csv`. Forces: the Sun with the mass of the inner planets, Jupiter, Saturn, Uranus, Neptune. Step half a year (WHFast). `python run.py forward keep/forward.npz` keeps the curves (make the folder `keep` first) that `curves.py`, `figure.py` and `other_resonances.py` need.

**Other resonances:** `other_resonances.py` looks for every p:q up to p = 60 and order 25 near the orbit. Only 27:11 shows up: 38 of 100 orbits stick to it for at least one of the ten windows of 1 million years, 4 for at least half of the time; 8 percent of all windows. The count depends on the rule: if 10 degrees left empty are enough (`python other_resonances.py 10`), it is 62 of 100, 6 and 13 percent. One of the other two agents, with such a rule, found 63 of 100. The 60-degree count for the `backward` and `remeasured` orbits is 39 of 100 each.

**Fit:** `uv run --with jplephem,numpy,scipy,pyerfa python fit.py de440s.bsp` (JPL file, 32 MB, naif.jpl.nasa.gov) reads the positions of the parent entry and writes `starts.csv`. Every position has the same assumed error, 0.1 arcsec per coordinate.

| Positions used | Semi-major axis (au) |
|---|---|
| all 26 | 54.785 +- 0.007 |
| 26, with our own places from the four DECam images | 54.785 +- 0.007 |
| 22: without DECam | 54.9 +- 0.4 |
| 19: Minor Planet Center rows alone (2025) | 64 +- 30 |

**DECam images:** `measure.py` measures the body in the four images (NOIRLab Astro Data Archive; file sums in the parent entry's position table), tied to 142 to 189 Gaia DR3 stars per image, and writes `remeasured.csv`. `predicted.csv` holds the places predicted by the orbit fitted without that night, with their errors.

**Other checks.** Two other AI agents, each with a fit and a long-run program of its own, got the same answer: 0 of 100 orbits in both.
