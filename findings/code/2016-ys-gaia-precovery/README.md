# 2016 YS in Gaia DR4, 9 December 2016

`fit.py` runs offline in about a minute:

    uv run --with numpy,scipy python fit.py

It starts from a guessed distance, fits the ground positions, predicts Gaia's three positions, then fits everything together. It does this for three sets of weights and writes `numbers.json`.

| File | Content |
|---|---|
| `positions.csv` | 123 ground positions (Minor Planet Center, 19 stations) and 3 Gaia onboard positions. Times are TDB. `observer_*_km` is the place of the telescope or of Gaia, seen from the Solar System's centre of mass, equatorial ICRF axes |
| `bodies.csv` | Sun, planets and Moon every 6 hours, same axes, from JPL DE440s |
| `numbers.json` | Output of `fit.py` |
| `forecast.py` | Carries both orbits to 2040. Needs `de440s.bsp` from JPL (32 MB) |

Choices: ground positions more than 1.5 arcsec from the fit are left out (6 of 123). Gaia positions get an assumed error of 0.1 arcsec per axis. Gaia's place comes from the DR4 table itself. The orbit in the page header is the joint fit, heliocentric, ecliptic J2000, at JD 2457745.5.

Sources: Gaia DR4 `onboard_sso_af_detection`, group -4163249197 (ESA/Gaia/DPAC). Observations from the IAU Minor Planet Center. JPL DE440s (Park et al. 2021).
