# Where will Apophis pass the TV satellites?

Run the steps in this folder, in order. Each takes a few seconds. They need Python with numpy, scipy and astropy; `--fresh` also needs sgp4, and the picture needs matplotlib and pillow.

| File | What it is |
| :--- | :--- |
| `path.py` | Step 1. Gets Apophis and the Sun from NASA JPL Horizons, minute by minute, and turns them onto axes fixed to the Earth |
| `path.csv` | The result of step 1, so step 2 works offline |
| `belt.py` | Step 2. Closest point to the ring, times and brightness |
| `satellites.py` | Step 3. Distance to each satellite. `--fresh` downloads the current CelesTrak list and rewrites the table |
| `satellites.csv` | 550 satellites with their longitudes on 27 December 2026 |
| `check_horizons.py` | Step 4. Asks Horizons for the distance from a site in the ring; shares no geometry with `belt.py` |
| `horizons.py` | Reads Horizons tables |
| `figure.py` | Draws the picture |

## Check

| Satellite | Our distance | Horizons, seen from the slot |
| :--- | :--- | :--- |
| Eutelsat Konnect (7.2° E) | 6,617 km | 6,617 km |
| Eutelsat 9B (9.0° E) | 6,619 km | 6,620 km |
| KA-SAT 9A (9.0° E) | 6,620 km | 6,620 km |
| Eutelsat 7C (7.0° E) | 6,624 km | 6,624 km |

## Known gaps

- Satellites are treated as fixed points on a ring 42,164.2 km from the Earth's centre. Real ones wander by some tens of km.
- Satellites with inclined or stretched orbits swing around their slots every day, so for them the table gives only a rough middle value.
- Slots are those of December 2026. Satellites get moved and replaced.
- "Steady" means an orbit tilted by less than 0.2 degrees. It does not prove that a satellite is working.
- Brightness uses H = 19.09, G = 0.24 and a width of 375 m. Apophis is long and tumbling, so it can differ by a few tenths of a magnitude.
