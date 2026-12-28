# The 11.01-minute star Gaia DR4 4103649803175021696

`uv run --with numpy python check.py` prints every number on the page and writes `numbers.json` (about 15 seconds).

| File | What it is |
|---|---|
| `check.py`, `numbers.json` | the numbers |
| `search.py` | every period from 2 minutes to 1 day, all light curves together (needs finufft, about a minute) |
| `make_figure.py` | the figure (needs matplotlib and pillow) |
| `gaia.csv` | Gaia DR4 G, one row per CCD, for the star and its four nearest Gaia neighbours (A to D: 1.83, 2.22, 2.81, 3.00 arcsec) |
| `ztf.csv` | ZTF g and r |
| `ps1.csv` | Pan-STARRS single exposures |
| `positions.csv` | Gaia DR4 along-scan position of the star, one row per visit |
| `bands.csv` | the star's brightness in six bands; the u band twice, with both zero points |
| `colours_field.csv` | u - g and g - r of the star and 373 others in the same field without close neighbours, from VPHAS+ images |
| `dust_stars.csv` | parallax and dust (Gaia DR4 A_G) of stars within 5 arcmin with a parallax above 5 errors |
| `models.csv` | brightness of model stars behind dust E(B-V) 0 to 1.4 (arbitrary common zero); the rows with log g 3 are swollen stars, for comparison |
| `known_subdwarfs.csv` | 13 pulsating hot subdwarfs: temperature from spectra (Bradshaw et al. 2026) and Gaia DR4's automatic value |
| `make_inputs.py` | how the tables were made from the public files |

Times are BJD (TDB) minus 2457000. Gaia's clock (TCB), ZTF's heliocentric times and Pan-STARRS's TAI times were converted.
