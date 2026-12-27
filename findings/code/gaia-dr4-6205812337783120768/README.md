# Gaia DR4 6205812337783120768: eclipses every 192.43 minutes, faint from 2015 to 2018

`check_numbers.py` recomputes every number on the page from the four tables below (half a minute; numpy and scipy) and writes `numbers.json`.

| File | What it is |
|---|---|
| `tess.csv` | TESS light curve, sectors 11 (2019, 30 min exposures), 38 (2021, 10 min) and 65 (2023, 200 s); light relative to a running median, in electrons per second |
| `gaia.csv` | Gaia DR4 brightness on each of the 57 visits; times turned from TCB into TDB |
| `panstarrs.csv` | the 14 single Pan-STARRS1 detections (DR2) |
| `images.csv` | our own photometry on every SkyMapper DR4 image (g, r, i, z) and DECam image that shows the place; magnitudes on the Pan-STARRS scale; empty `mag` = not seen, see `limit_3sigma`. One DECam image (2019-06-06) is missing because the star falls off the detector |
| `check_numbers.py`, `numbers.json` | period search, eclipse fit, tests, brightness ranges |
| `make_figure.py` | draws the figure |
| `prepare_tess.py`, `prepare_catalogues.py`, `prepare_images.py` | how the tables were made; these need the raw files from MAST (TESSCut, Pan-STARRS DR2 detection table), the Gaia archive (DataLink epoch photometry), the SkyMapper image service, the NOIRLab archive and ATLAS-REFCAT2 from VizieR |

All times are BJD(TDB). Mid-eclipse: BJD(TDB) = 2459336.3200(2) + 0.13363122(3) E. The two errors cover the spread between four separate reductions of the TESS data; the script's own errors are smaller.
