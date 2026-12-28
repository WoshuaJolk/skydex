# Which bright stars will asteroids hide, and from where?

Run the steps from one empty folder, in this order, for example `python3 path/to/get_data.py`. They need a C compiler and Python with numpy, scipy, pandas, astropy, jplephem, naif-de440 (planet positions, about 100 MB), geonamescache, matplotlib and pillow. To skip the first three steps, copy `events.jsonl` into the folder and start at step 4 after `get_data.py`.

| Step | File | What it does |
| :--- | :--- | :--- |
| 1 | `get_data.py` | Downloads the inputs and builds the orbit program |
| 2 | `scan.py` | Flies 17,244 asteroids from 2027 to 2051 and finds each pass in front of 942 stars (about 10 seconds) |
| 3 | `refine.py 3.0 99 0` | Rechecks events with stars brighter than magnitude 3 against NASA Horizons, with errors (about 2 minutes). Writes `events.jsonl` |
| 4 | `table.py` | Writes `bright-star-vanishings.csv` |
| 5 | `towns.py 50000 0.05 36188` | Odds for each town. The last number is the star's Hipparcos number |
| 6 | `spots.py`, `houston.py` | Odds at named spots, and for areas along the Alnilam line |
| 7 | `robust.py` | Where the two lines cross, and how far they move with older star positions |
| 8 | `past.py` | Test on Regulus in 2014 and Betelgeuse in 2023 |
| 9 | `map.py` | Draws the map |

`stars.py` reads the star catalogues, `star_choice.csv` says which position is used for each of the 41 stars, `ground.py` turns shadows into latitudes and longitudes, and `occ.c` with `export_eph.py` is the orbit program (Sun, planets, Moon, relativity).

## Reading the table

- `width_measured`: "no" means the width is a guess from brightness, with 8% of light reflected.
- `light_lost`: "all" if the asteroid looks wider than the star. The star's width is estimated from its brightness and colour, which gives 20 milliarcseconds for Aldebaran, as measured.
- `path_error_km`: one-sigma error across the line, seen from space, from star and asteroid together. On the ground it is larger where the star is low.
- `night_path`: latitude and longitude at the start, middle and end of the part of the line where it is dark and the star is more than 5 degrees up.
- `towns`: up to four towns with their odds of being in the shadow. Cloud is not included.

## Star positions

The USNO Bright Star Catalog (UBSC) has two kinds of entry. Those made with the Flagstaff telescope match Gaia to 1 to 2 milliarcseconds (median, 7 stars), and Gomeisa is one of them. Those that rest on the URAT telescope are off by about 15 (median, 20 stars), more than their stated errors. Alnilam is one of these. For such stars we use Gaia where it is usable, and Hipparcos-2 otherwise.

Gaia DR4's own position for Alnilam is about 500 milliarcseconds off because of one bad visit. [Haden Wasserbaech](https://skydex.org/gaia-dr4-brightest-stars-bad-fortnight) found this and gave a corrected position, which we use. Our own fit of the same five good visits together with Hipparcos agrees to 1 milliarcsecond. The change moves the Alnilam line about 25 km. We give the new position an error of 4 milliarcseconds, because Gaia and UBSC differ by about that much for Elnath and Aldebaran.

## Tests

| Event | Known | Ours |
| :--- | :--- | :--- |
| Regulus and Erigone, 20 March 2014 | Path predicted over New York | New York 2 km from the centre line |
| Betelgeuse and Leona, 12 December 2023 | Path over southern Spain and southern Florida | Córdoba 3 km from the centre line, Miami inside the shadow |

Paths from our own orbit program and from Horizons positions agree to 2 km for both 2027 events. With the older Hipparcos-2 star positions the Gomeisa line moves 1 km and the Alnilam line 13 km (Hipparcos alone allows 25 km).

## Known gaps

- Asteroids are treated as round. Leopoldina's outline may cut the time or shift the edges by some km.
- The width of (24513) 2001 BL35 is not measured. From its brightness it is roughly 8 to 17 km.
- Asteroids fainter than H = 13 (narrower than roughly 10 km) were not searched, so there will be more very short events.
- Double stars are treated as one point. Capella is a pair and would only dim.
- Three stars in the table (HIP 61941, 84012 and 93506) are doubles whose motion is not straight, so their lines are less certain than the error says.
