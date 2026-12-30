# Third date for J100200.6+021644

`uv run --with numpy,scipy python check_j1002.py` prints the numbers of the page, except the 500 random placements (`copies.txt`) and the look through the Minor Planet Center's list (about two minutes; saved run in `check_output.txt`).

| File | What it is |
| --- | --- |
| `check_j1002.py`, `check_common.py` | the checks |
| `orbitfit.py` | orbit fitter: Sun, Earth-Moon, Jupiter to Neptune, light time, bound orbits only |
| `roman_positions.csv` | 104 published Roman positions in 14 slow tracks, with exposure, time (middle of the exposure), Roman's place and the source |
| `rubin_alerts.csv` | the Rubin alert detections as broadcast with Rubin's reliability score, times changed from TAI to UTC, Rubin's place |
| `alerts_near_path.csv` | public alert objects within 300 arcsec of the path, December 2025 to November 2026 (ALeRCE lists of 28 December 2026) |
| `rubin_places.csv` | Rubin's place on three later dates |
| `sun_planets.csv` | places of the Sun and planets every three days, JPL DE440s |
| `copies.py`, `copies.txt` | tracks moved to random places of the field; `python copies.py B 250 1` and `python copies.py B 250 2` (about seven minutes each) |
| `make_figure.py` | draws the figure (also needs matplotlib and pillow) |

Coordinates are ICRS, seen from the solar system's centre of mass, in au. Roman's place comes from the headers of public programme 1049 images. For 15 December it was carried forward from the 8 December header with the pull of the Sun, Moon and planets. The same step between earlier dates misses the next header by 64 and 148 km, which does not matter here.

Sources of the positions: Skydex entries `roman-1049-j1002006p021644` (Henry Paradiz), `roman-1091-j1003000p020042` (Nickolas Oberg), `roman-eight-distant-mover-candidates` (@pmcao, Anna Cao, Alex Cao), `roman-cosmos-distant-object-ct1` (@pmcao) and its follow-up `program-1091-dec15-third-epoch` (@jshlthr); other 15 December tracks from Nickolas Oberg's repository https://github.com/obergnick/roman-candidates (CC BY 4.0).
