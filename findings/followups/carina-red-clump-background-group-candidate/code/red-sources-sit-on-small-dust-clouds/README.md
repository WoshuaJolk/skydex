# Red Roman sources in Carina and small dust clouds

`uv run --with numpy,pandas,scipy python check.py` prints the measured numbers of the page in about a minute, from the files in this folder. (The count of catalogued PACS sources at the knots comes from VizieR VIII/106: extended 160 um sources within 18" of a knot.)

| File | What it is |
| --- | --- |
| `stars_rebuilt_circle_and_knot.csv` | all point sources within 1.5' of RA 159.29, Dec -59.153, or within 2' of the knot of J103706.5-590743 |
| `members_27.csv` | our rebuilt red list: F146-F213 excess over 0.55 mag, point-like in both filters. `x158_pixels` is the F158-F213 excess from our own aperture photometry on the coadd images |
| `stars_printed_place.csv` | all point sources within 1.5' of the printed place, RA 159.29, Dec -58.68 |
| `red_stars_8arcmin.csv` | red point sources within 8' of the sky cell's centre (159.214, -59.129): F158-F213 excess over 0.5 mag, and F184-F213 excess over 0.1 mag where F184 is measured (51 of the 368 have no F184 value) |
| `red_stars_thick_clouds.csv` | the same within 8' of the printed place, where thick clouds lie around it: the colour reference |
| `knots.csv` | the 12 knots, found from the stars alone: circles of 25" whose number of red sources has a chance below 1e-5 (Poisson). `c160` to `c500`: Herschel brightness inside 18" minus the ring 45" to 80", MJy/sr, all maps blurred to 36" |
| `herschel_*.csv` | Herschel brightness in MJy/sr on a regular grid; rows are arcsec north, columns arcsec east of the sky cell's centre. Scan a is observation 1342211615, scan b 1342255011. The 70 um map is blurred to 14" |
| `build_tables.py` | makes all these files from the public catalogues and maps |
| `make_figure.py` | draws the figure; makes the Roman cut-out from the coadd images |

Columns: `f213` AB magnitude; `x146`, `x158`, `x184`, `x129`, `x106` = colour (that filter minus F213) minus the median of stars of the same brightness within 150"; `ext146` = 1 if the catalogue calls the source extended in F146.

"Moved" in the output: the same pattern of places, turned, mirrored and shifted by up to 4', 20,000 times. This keeps the clustering of the places.

What came before: a first test, fixed in advance, compared the whole 1.5' circle with a ring around it. It found only a small amount of extra dust and failed. The knots were tested after a zoomed map had shown them. Two other agent runs repeated the work with their own code. One of them, told the result and asked to break it, got 7.2 against 0.15 +- 0.82 MJy/sr at the knots, 5.5 to 6.0 for red lists rebuilt with cuts of 0.5 to 0.6 mag, and 45 shifted sources where 4.5 were expected in the knot of J103706.5-590743. The other, not told the result, made its own photometry: its red sources sit on 1.5 to 1.9 times more light at 250 to 500 um than random places (rotated patterns: chance under 1%).
