# TGLC light curves: times of the chip centre

Run `uv run --with numpy,astropy python check.py` here: it prints the numbers on the page from the tables (no download), except the 1.4 s explained under What is weak.

**To repair a file:** `uv run --with numpy,astropy python tglc_clock.py hlsp_tglc_..._llc.fits out.csv`

| File | What it is |
| :--- | :--- |
| `tglc_clock.py` | the error of a TGLC time, and the repair. Needs `chips.csv` |
| `chips.csv` | direction of the centre, pixel (1068, 1024), and the sky mapping of all 880 chips in sectors 1 to 55, from the headers of the TESS image cubes in the public Amazon bucket |
| `check.py` | the numbers on the page |
| `pairs.csv` | 968 light curves of stars that have a TGLC and a TESS-SPOC file in the same sector: the time difference over all shared exposures, and what is left after the repair. Five exposures of each are listed, so `check.py` can redo the repair |
| `stars.csv` | all 2,798 TGLC files read. `chipmates`: other files from the same chip and sector. `largest_gap_s`: largest time difference to them at the same frame number |
| `early.csv`, `spoc_frames.csv` | 777 TGLC files of sectors 1 to 13, and SPOC's own times and light-travel corrections |
| `flux_lags.csv` | the brightness test: 10 star-sectors with smooth changes of 2% or more and a shift measured to 6 s |
| `collect.py`, `collect_spoc.py`, `match_flux.py` | how the tables were made from the FITS files (not attached) |
| `make_figure.py` | the figure |

## What is weak

- The stars were not picked at random: they are stars we had files for. That is why the page also gives the figures for stars spread evenly over the chips (geometry only).
- Sectors 1 to 13 have no TESS-SPOC full-frame files. There the time of each frame comes from 2-minute SPOC files, which is good to about 2 s, because the chips are read out one after the other.
- The Earth stands in for TESS. With 9 exposures of each TESS-SPOC file instead of the 3 listed here, SPOC's correction and the Earth's position differ by up to 1.4 s. In the repair most of this cancels: 0.17 s is left at most.
- In one of the ten brightness tests (TIC 31780848, sector 29) the shift differs from the time error by 8 s, twice its uncertainty.
- An earlier, looser brightness test also took fainter variations (from 0.3%). In 9 of its 25 best-measured cases the brightness is shifted by more than 50 s by frame number too, so there the two pipelines do not measure the same brightness changes. The page uses only the clear, smooth cases.
- We read version 1 files only. All files we found are version 1.
