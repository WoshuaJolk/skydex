# Files for 41 candidate moons of Jupiter

Copyright (c) 2026 Mars Projects LLC. Text, tables, positions and pictures: CC BY 4.0, please credit Eric Michael Magvas. Programs: MIT License.

| File | What it is |
|---|---|
| `positions_blanco.psv` | The 286 positions from the Dark Energy Camera (ADES) |
| `positions_cfht.psv` | The 158 positions from the Canada-France-Hawaii Telescope (ADES) |
| `positions_subaru.psv` | The 32 positions from the Subaru Telescope (ADES) |
| `tracklets.csv` | The 57 tracklets of other observers, compared with the orbits |
| `images.csv` | The names of the 470 exposures behind the positions |
| `fit_orbits.py` | One orbit for each object, from the position files alone |
| `leave_one_season_out.py` | The test with one season left out |
| `jupiter_orbit.py` | The orbit calculation used by both programs |
| `start.csv` | Rough starting points for the fits |
| `output.txt` | What the two programs printed |
| `orbits.csv` | The 41 orbits |
| `chart.csv` | The numbers in the chart |
| `acknowledgments.txt` | Acknowledgments that the archives ask for |

## How to repeat the calculation

1. Python 3.9 or later with numpy, scipy, astropy and jplephem (`pip install numpy scipy astropy jplephem`).
2. JPL's planet file `de440s.bsp` (33 MB) from https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp
3. Put all files into one folder and run `python fit_orbits.py`, then `python leave_one_season_out.py`. Each takes a few minutes.

The programs use nothing but the position files, the planet file and the rough starting points. They don't connect to the internet.

## What to know about the numbers

- **Positions:** the rows are unchanged from the files that went to the Minor Planet Center on December 30 and 31, 2026. They are measured against Gaia DR3. Most come from several exposures added up along the motion of the object (note K). The time is then the middle of the exposure named in `obsSubID`, and the position is for that time. The last letter of a label is the night. One position is less certain than its row says: the first one of EMv49e (May 12, 2018). A stationary source of magnitude 24.0 is under it, so its error should be 0.3 arcsec instead of 0.12.
- **Sightings by others:** `tracklets.csv` compares tracklets from the Minor Planet Center's isolated tracklet file of December 30, 2026 with the orbits, says what each one was used for, and counts the positions that come from exposures I measured too. None of them is in an orbit. The name jcc8sep stands for two nights; the one of September 3, 2021 probably shows another object. The name 118a12 is also used for an unrelated object of 2006, which is left out.
- **Not repeated here:** the search, the adding up of the images and the measuring of the positions. They need the images, which are public (see `images.csv`).
- **Other orbits:** I also searched for other orbits from several thousand starting points, with all positions and with one season left out. With all positions there is only one for each object. With one season left out, others would also fit for EMv21, EMv22, EMv23, EMv24, EMv26, EMv27, EMv30, EMv31, EMv34, EMv44, EMv48, EMv54, EMv55 and EMv57. That search isn't repeated here.
