# Where are the missing pieces of the 1739 comet?

`python3 search_map.py` rebuilds the search table in under a minute. It needs a C compiler and the Python packages numpy, scipy, rebound, assist, jplephem and naif-de440 (planet positions, about 100 MB). The first run builds the orbit program and its tables. `fit.py` and `fit2.py` also need astropy.

| File | What it is |
| :--- | :--- |
| `search_map.csv` | The map: sky date, arrival date at the Sun, place (J2000), half-width, angle from the Sun, distances |
| `search_map.py`, `cal.py`, `strip.py` | Make the table and the search calendar |
| `split.py`, `split2.py` | Drift speed needed for a 38-day gap, by split date, for a 288-year and a 5,000-year orbit |
| `blind.py` | The blind test, and how near fresh dust comes to the Earth |
| `fit.py`, `fit2.py` | Orbits of both pieces from their sightings, made to pass the Sun in June 1739 |
| `alt.py` | The same with periods of 1,200, 5,000 and 30,000 years |
| `orbits.json`, `orb.py` | The fitted orbits, and how to read them. In `alt_` names the first number is the period in years; the last is 1 if an outward push was allowed |
| `obs_W1.json`, `obs_X2.json`, `getobs.py` | Sightings from the Minor Planet Center (27 December 2026) and how to fetch them |
| `comets.jsonl` | JPL's orbits of the two pieces |
| `lp.py`, `zan.py`, `mh.py`, `dust.c`, `export_eph.py` | The orbit program: Sun, planets, Moon, relativity |
| `check_horizons.py` | Compares places in the sky with NASA Horizons, and paths with ASSIST |
| `figure.py` | Draws the picture (matplotlib and pillow) |

## Method

1. Both pieces are fitted to their sightings with their last visit to the Sun fixed at 17 June 1739, then again with much longer periods.
2. Nine of these fits are traced back beyond 40 au, where the planets hardly matter. That gives the shared path.
3. Test pieces are sent in on that path with other arrival dates, with the pull of all the planets. The half-width is the largest difference between the nine fits. When a piece passes near the Earth it grows, up to 9 degrees.

## Fits

| Piece | Period | Push | Chi-squared / points | Push (1e-8 au/day2 at 1 au) |
| :--- | :--- | :--- | :--- | :--- |
| W1 | 288 years | none | 480 / 173 | 0 |
| W1 | 288 years | outward | 167 / 172 | 1017 |
| W1 | 1,200 years | outward | 171 / 172 | 616 |
| W1 | 30,000 years | outward | 174 / 172 | 390 |
| X2 | 288 years | none | 597 / 209 | 0 |
| X2 | 288 years | outward | 103 / 208 | 806 |
| X2 | 1,200 years | outward | 104 / 208 | 440 |
| X2 | 30,000 years | outward | 105 / 208 | 235 |

The Sun's own pull at 1 au is 29,600 in the same units, so the push is 0.8 to 3.4% of it. Part of it may be the bright spot sliding along a debris cloud rather than a real force.

## Known gaps

- The period is not measured. Any of the ones above fits.
- The map says where a piece would be, not that one exists.
- Later pieces are assumed to feel no push until they are close to the Sun.
- The main-body limit assumes brightness falls as in most comets (absolute magnitude 3.3 in 1739, 10 log r).
- Not searched: the Minor Planet Center's file of unmatched sightings. Public Rubin alerts do not cover the southern part of the path. Public ZTF alerts miss X2 itself, so they cannot be used to rule pieces out.
