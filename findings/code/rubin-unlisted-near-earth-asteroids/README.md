# 19 unlisted near-Earth asteroids in Rubin's public alerts

## Files

| File | What it holds |
| :--- | :--- |
| `catalog.csv` | The 19 objects: orbit, first and last place, brightness, width guess, closest distance, and how strong the link between nights is |
| `detections.csv` | All 1,852 dots with Rubin's own measurement numbers, unchanged places, times in TAI (UTC = TAI - 37 s) |
| `controls.csv` | The dots of three known asteroids in the same data |
| `refit.py` | Refits every orbit from the two files above and compares with the catalog and with NASA. About 10 seconds on 6 cores |
| `ne03-path.csv` | Where NE03 should be from 29 December 2026 to 10 January 2027, with errors |
| `single-night-leads.csv` | 18 more fast tracks seen on one night only. Leads, not counted |
| `lost-asteroids.csv` | Lost asteroids that cannot be ruled out, because their orbits are too rough |
| `search/` | The search itself |

`orb.py` fits orbits with the pull of the Sun, Earth, Moon, Venus and Jupiter. `kep.py` places known asteroids.

## The search, step by step

1. `pully.py` takes every alert that Rubin did not match to a known object from ALeRCE's open database, night by night (3.9 million alerts, February to December 2026).
2. `linkall.py` with `link.py` joins at least five dots that move in a line within a night.
3. `fast.py` keeps tracks faster than 0.45 degrees a day. `mpcb.py`, `mpcrun.py` and `mpcread.py` ask the Minor Planet Center's checker about each one.
4. `chain.py`, `chain3.py` and `orball.py` join tracks from different nights if one orbit fits both. `final.py` makes the final orbits and `near.py` the closest distances, within 40 days of the sightings.

The scripts are as we ran them. They were run by hand in this order and pass files to each other, and a few small steps in between are not included. `refit.py` is the part meant to run on its own.

## How often would unrelated tracks pass?

`falselink.py`, `longlong.py` and `weak.py` take two real tracks that do not belong together, put the second at a random place inside the search circle, and fit one orbit to both. A link passes if the typical miss is under 0.25 arcseconds and the shift between nights under 0.07.

| Tracks | Wrong pairs inside the circle by chance, per search | Wrong pairs tested | Passed | False links expected |
| :--- | :--- | :--- | :--- | :--- |
| Both longer than 20 minutes | 4.4 | 169 | 0 | under 0.08 |
| One shorter than 20 minutes | 1.6 | 110 | 4 | about 0.06 |

15 objects have tracks longer than 20 minutes on at least two nights. NE02, NE06, NE09 and NE18 rest on one track of 6 to 10 dots in 7 to 10 minutes, and are marked as weaker. In the shortened fit used for this test NE02 just misses the cut (0.078 against 0.07). It passes in the full fit.

This test uses thinned tracks, and it was made after the 19 were found.

## Other checks

- `refit.py`: 2006 XO4 gives a 0.838, e 0.302, i 8.46 (NASA 0.839, 0.301, 8.47). 2026 DY42 gives 2.613, 0.472, 24.25 (NASA 2.613, 0.472, 24.24). 2026 DA28 gives 1.840, 0.144, 25.02 (NASA 1.841, 0.144, 25.04) and correctly comes out as not near-Earth.
- `scram.py` shuffles the times of the pictures. Long false tracks are rare but do occur on crowded nights, so objects seen on one night are not counted.
- `trail.py` compares streaks with the motion. NE08 should leave streaks 3.17 arcseconds long. They measure 3.20 and point along its path to 1 degree.
- The Minor Planet Center's checker was asked about all 43 tracks and the 18 leads on 29 December 2026 (`search/recheck.py`). None has a known asteroid within 12 arcminutes at its speed. The same requests carried recently found near-Earth asteroids as a control. All but one turned up, two of them only after asking at the exact place NASA gives. The one missing, 2026 YY2, had only just been listed.
- **A trap in that checker:** it loads its orbits for the date of the first line in a request. If one request mixes months, it silently skips known asteroids on the other dates. Our first pass mixed dates, so every check was repeated with one date per request.
- All 19 were compared with NASA JPL's list of 43,750 near-Earth asteroids as of 29 December 2026, by orbit and by place, with the errors that JPL gives (`search/lostcheck.py`). No asteroid with a usable orbit fits.
- The places were compared with 2,299 rows of places and times in other Skydex pages and tables. None matches.

## Known gaps

- Some lost asteroids cannot be ruled out. They were seen for five days at most, nearly all of them years ago, and their orbits are too rough to say where they are now. `lost-asteroids.csv` lists each one that could fit.
- The Minor Planet Center's file of isolated tracklets was not checked.
- Rubin's team may already have some of these internally.
- Two nights fix the kind of orbit but not where most of these will be next year. The size of the orbit is uncertain by about 0.04 au for NE03, 0.07 for NE04 and 0.08 for NE02.
- `H` assumes a normal brightness change with angle. Widths assume 14% reflectivity and can be off by a factor of two.
- `closest_million_km` covers only 40 days on either side of the sightings.
