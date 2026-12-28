# The naked-eye asteroid nobody noticed, 1 February 1957

Run the steps from one empty folder, in this order. They need Python with numpy, scipy, pandas, astropy, geonamescache, matplotlib and pillow. `own_orbit.py` also needs jplephem and naif-de440 (planet positions, about 100 MB).

| Step | File | What it does |
| :--- | :--- | :--- |
| 1 | `passes.py` | Gets every close pass from 1900 to 2200 from NASA JPL. Writes `close_large.csv` and `candidates.csv` |
| 2 | `night.py` | Brightest each candidate gets for anyone on the Earth's night side (about 2 minutes). Writes `brightness.csv` |
| 3 | `where.py` | Cities that had 2019 CD2 in a dark sky. Writes `cities.csv` |
| 4 | `plate.py` | Where it should be on two Sonneberg plates |
| 5 | `own_orbit.py` | Independent check of the 1957 pass with our own orbit program |
| 6 | `figure.py` | Draws the picture |

## Which passes were checked

JPL's list was asked for all passes within 0.01 au, plus those within 0.2 au by asteroids of H = 21 or brighter: 29,271 past and 31,325 to come. 63 could reach magnitude 7.2 if fully lit, and those were worked out in detail.

## The plates

| | Plate 205 | Plate 218 |
| :--- | :--- | :--- |
| Camera | Sonneberg Sky Patrol, listed as SON 6D | the same |
| Exposure | 3 February 1957, 01:13 to 01:53 UT | 4 February, 23:39 to 5 February, 00:29 UT |
| Plate centre (J2000) | 09 02 33, -00 11 53 | the same |
| 2019 CD2 at mid-exposure | 09 11 34.7, +06 09 11 | 09 13 32.7, +05 25 10 |
| From the centre | 2.2 degrees east, 6.4 north | 2.7 degrees east, 5.6 north |
| 3-sigma error | 74 by 25 arcseconds | 33 by 11 arcseconds |
| V magnitude | 11.9 | 13.7 |
| Trail | 90 arcseconds, north to south | 27 arcseconds |

The plate data are from the Wide-Field Plate Database (VizieR VI/90), whose times are taken as the start of the exposure. The cameras cover 26 by 26 degrees and reach about magnitude 14.5 in blue ([Hippke and others 2017](https://arxiv.org/abs/1609.09290)). In blue the asteroid is about 0.7 fainter than in V.

Also searched without luck: the Palomar survey (that field was taken in 1949), the APPLAUSE archive and Harvard's plates.

## Checks

- Our own orbit program, started from JPL's 2026 orbit and run back 69 years, gives 77,600 km at 12:29 UTC. JPL gives 75,300 km at 12:15 UTC. Ours leaves out the pulls of other asteroids, so JPL's is the one to use.
- The brightness method gives 6.6 for 2012 DA14 in 2013 and 8.9 for Toutatis in 2004.

## Known gaps

- Nobody has looked at the plates.
- The brightness rests on JPL's H = 20.02 and a slope of 0.15. H can be off by 0.3 to 0.5.
- The push of sunlight (Yarkovsky effect) is not measured for 2019 CD2 and not included. It could shift the 1957 time by up to about a minute.
- Widths in `close_large.csv` are guesses from H with 14% of light reflected. Apophis is measured at about 370 metres, not the 540 this gives.
- Passes by asteroids found in future are of course missing, so the list is of known asteroids only.
- 35 future passes, mostly of tiny asteroids with loose orbits, are faint on the best orbit but could be bright for minutes at the 3-sigma edge. Apophis itself in 2116 is one of them.
- Two asteroids of about 90 metres or wider have such loose orbits that they could have come, or could come, closer than Apophis at the 3-sigma edge: 2020 HC11 in 1940 and 2019 MS3 in 2177.
