# J0155+7644: files

Run `uv run --with numpy python measure.py` (about a minute). It prints every number of the page and writes `numbers.json`.

- `measure.py`: orbit, eclipse, wrong-period control, humps, and the same for two listed pairs.
- `make_figure.py`: draws the figure (`uv run --with numpy,matplotlib,pillow python make_figure.py figure.webp`).
- `numbers.json`: the numbers as printed.
- `images.csv`: 194 single ZTF pictures (116 green, 78 red). `ratio` is the star's light divided by that of a steady star 21 arcsec away, `check_ratio` the same for a second steady star, `blank_ratio` for empty places 9 arcsec from the star. `file` is ZTF's picture number.
- `ztf.csv`: ZTF catalogue light curves (DR24, via SNAD). `gaia.csv`: Gaia DR4 light curve, flagged visits removed.
- `ztf_listed_stars.csv`: ZTF light curves of ZTFJ0011-2033 and ZTFJ0151+0456, two pairs from J. van Roestel's list (doi:10.5281/zenodo.15007293), used as controls.
- `photometry.py`, `prepare.py`: how the tables were made from the public files.

All times are BJD in TDB.

## Method
Each colour has its own mean level (one per ZTF field) and a smooth curve of two waves (one and two per orbit). The eclipse is one flat-bottomed drop with a common time and width. Orbit, time and width come from the green pictures, the red catalogue points and Gaia G together. Ranges come from 300 redraws of whole nights. The red pictures show the same nights as the red catalogue points, so they are a check only.

"Hump strength" is the size of the two-per-orbit wave divided by the mean light, with the eclipse left out. The green strength expected for a steady hidden source is the red star's own strength in red light, times its share of the green light. This assumes that the red star changes by the same share in green as in red.

## Further checks
- Smooth curves with three or four waves: green loss 75% and 76%, red 28% and 28%, Gaia G 15% and 17%.
- Green light measured in circles of 1.5 and 3 pixels in place of 2: loss 73% and 75%, hump strength 34% and 33%. With empty places near the star as zero: 77% and 31%.
- Two points of the red catalogue were left out as outliers, both outside the eclipse.
- The ZTF catalogue lists almost only the brighter green moments (the star is near its limit), so its green hump strength is a low estimate.
- An AI agent that was not told the result used its own code and pictures: loss 69 to 77% in green, 26 to 30% in red, 16% in Gaia G; width 17.6 minutes; green hump strength 44 +- 7% when its picture table goes through `measure.py`.
- The same pictures-based method gives green hump strengths of 11 +- 2% for ZTFJ0011-2033 and 5 +- 3% for ZTFJ0151+0456, as expected for steady white dwarfs.
- The automatic rule of our search wanted a strength of 8 in ZTF's catalogue data and a lead of 2.5 over the best upside-down signal; this star reached 7.9 and 2.2. The cuts were not moved. The star was measured separately in pictures and with Gaia.
