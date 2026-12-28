# Which known asteroids could hit the Moon by 2100?

`python3 strike_odds.py` works out the odds for 2008 JL3 in a few seconds. `python3 strike_odds.py "2023 VP3"` does it for any other name on the list. It needs a C compiler and the Python packages numpy, scipy, jplephem and naif-de440 (the planet positions, about 100 MB). The first run builds the orbit program and its tables.

| File | What it is |
| :--- | :--- |
| `moon_risk_list.csv` | The 52 asteroids: date, odds, sampling error, speed, rough size, when it was seen, NASA's Earth odds |
| `strike_odds.py` | Repeats the odds for one asteroid on the list |
| `orbits_listed.jsonl` | NASA's orbits and their stated errors for the listed asteroids (JPL Small-Body Database, 27 December 2026) |
| `strikes.json` | Full numbers behind each strike |
| `moonhit.c`, `mh.py`, `export_eph.py` | The orbit program: Sun, planets, Moon, relativity, Earth's flattening, pushes from sunlight |
| `risk.py`, `deep.py` | Find the thin set of orbits that hits, then sample it |
| `scan.py`, `fetch.py` | The first pass over all 3,098 asteroids, and the download of their orbits (one request at a time) |
| `detail.py`, `sky.py`, `look.py` | Strike time, sky positions and the January 2027 test for 2008 JL3 |
| `brute.py`, `plain.py` | Plain counting with no shortcuts |
| `horcheck.py`, `horizons_check.jsonl` | The same strike orbits sent to NASA Horizons. Distances are in km from the Moon's centre; its radius is 1,737 km |
| `indep.py` | The same with ASSIST and REBOUND (also needs `pip install assist rebound`) |
| `val.py` | Comparison with NASA's published Earth odds |
| `yr4.py` | 2024 YR4 from its sightings up to May 2025. Needs the Minor Planet Center's observations saved as `yr4.json` and its station list as `obscodes.json` |
| `figure.py` | Draws the graph (matplotlib and pillow) |

## Method

1. All 2,284 asteroids on NASA's Earth risk list, plus every other one in NASA's close-approach tables that could pass about as near as the Moon: 3,098 in all.
2. Each is flown to 2100 along at least 250 random orbits allowed by NASA's errors, or 1,500 if any come near. The closest get 4,000 or more.
3. For each near miss, the program finds the line of orbits that ends in the Moon and samples around it in all six orbit numbers. The last 12 to 45 days are flown in full.

## Checks

| Test | Result |
| :--- | :--- |
| 2024 YR4 in 2032, sightings to May 2025 | 3.9% here, 4.3% from NASA |
| NASA's Earth odds, ten direct passes | nine agree within 7%, one is 17% low |
| 2008 JL3 and the Earth, 1 May 2027 | 0.92 to 0.98 of NASA's odds |
| NASA Horizons, 14 likeliest strikes | 13 end inside the Moon, 2025 DB15 misses the surface by 144 km |
| Plain counting, 2008 JL3 | 18 strikes in 460,000 orbits, 1 in 25,600 |
| Plain counting, 2023 VP3 | 20 strikes in 60,000 orbits, 1 in 3,000 |
| ASSIST, 2008 JL3 | same answer on all 39 orbits tried |
| Sky positions, January 2027 | within 1 arcsecond of NASA Horizons |

## Known gaps

- Close to complete only above about 1 in 30,000. Below that, some are missing.
- Orbits that swing past the Earth several times first can be missed. For the slowest asteroids the Earth odds here differ from NASA's by up to a factor of 2, or miss dates.
- 1979 XB was skipped because its orbit is dated before the tables start.
- Sizes assume that the surface reflects 14% of sunlight. They can be off by a factor of 2.
- Odds rest on NASA's orbits and errors. Many of these asteroids were seen for only a few days.
