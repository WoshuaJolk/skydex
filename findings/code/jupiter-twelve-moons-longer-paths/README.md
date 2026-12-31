# Files for the twelve candidate moons of Jupiter that others have published too

Copyright (c) 2026 Mars Projects LLC. Text, tables, positions and pictures: CC BY 4.0, please credit Eric Michael Magvas. Programs: MIT License.

| File | What it is |
|---|---|
| `positions_blanco.psv` | The 92 positions from the Dark Energy Camera (ADES) |
| `positions_cfht.psv` | The 40 positions from the Canada-France-Hawaii Telescope (ADES) |
| `positions_subaru.psv` | The 34 positions from the Subaru Telescope (ADES) |
| `published.csv` | The 96 positions of others, compared with the orbits |
| `images.csv` | The names of the 302 exposures behind the positions |
| `fit_orbits.py` | One orbit for each object, from the position files alone |
| `leave_one_season_out.py` | The test with one season left out |
| `jupiter_orbit.py` | The orbit calculation used by both programs |
| `start.csv` | Rough starting points for the fits |
| `output.txt` | What the two programs printed |
| `orbits.csv` | The twelve orbits |
| `chart.csv` | The numbers in the chart |
| `acknowledgments.txt` | Acknowledgments that the archives ask for |

## How to repeat the calculation

1. Python 3.9 or later with numpy, scipy, astropy and jplephem (`pip install numpy scipy astropy jplephem`).
2. JPL's planet file `de440s.bsp` (33 MB) from https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp
3. Put all files into one folder and run `python fit_orbits.py`, then `python leave_one_season_out.py`. The first takes about a minute, the second a few minutes.

The programs use nothing but the position files, the planet file and the rough starting points. They don't connect to the internet.

## What to know about the numbers

- **Positions:** the rows are unchanged from the files that went to the Minor Planet Center on December 30 and 31, 2026. They are measured against Gaia DR3. Most come from several exposures added up along the motion of the object (note K). The time is then the middle of the exposure named in `obsSubID`, and the position is for that time. The last letter of a label is the night. The two positions of EMv60g (September 1, 2019) are less certain than their rows say, because the field is crowded: the error should be 0.3 arcsec instead of 0.11 for the first one, and 0.2 instead of 0.07 for the second.
- **Positions of others:** `published.csv` compares them with the orbits. They come from https://github.com/thunkii/jovian-moon-hunt, https://skydex.org/moonsearch-iii-jupiter-2003-2026 and https://skydex.org/jupiter-irregular-moon-candidate-2003-2018, read on December 31, 2026. None of them is in an orbit. The five that are far off, two of JMRD231 and three of JMRD243, are from February 12, 2003. Some of the same sightings are also in the Minor Planet Center's file of isolated observations, which helped me to find the objects in other years.
- **Not repeated here:** the search, the adding up of the images and the measuring of the positions. They need the images, which are public (see `images.csv`).
