# QLP times in sectors 83, 85 and 105

Run `uv run --with numpy,astropy python check.py` here: it prints our measurements on the page from the tables (no download) and writes `chips.csv`.

**To repair a file:** `uv run --with numpy,astropy python qlp_clock.py hlsp_qlp_tess_ffi_s0085-..._v01_llc.fits out.csv`. It is made for version 1 files and refuses others, because repaired files have been announced.

| File | What it is |
| :--- | :--- |
| `qlp_clock.py` | the error of a QLP time in these sectors, and the repair |
| `chips.csv` | the verdict for each camera and chip |
| `files.csv` | 294 files: range of the error in the first and second orbit (seconds, QLP minus right time), and what is left after the repair. `same_star`: largest difference to the error found from the star's own SPOC file |
| `samples.csv` | six exposures of each orbit of each file: QLP time and time at the spacecraft, so `check.py` can redo the sum |
| `check.py`, `make_figure.py` | numbers and figure |
| `measure.py` | how the tables were made from the FITS files (not attached) |

## What is weak

- Time at the spacecraft is a straight line through SPOC's own times (22 files in sector 83, 25 in sector 85, 4 in sector 105). It holds to 1.6 s. The chips are read out one after the other, and the Earth stands in for TESS. Normal QLP files therefore come out 0 to 3 s late here.
- Sector 105 has 1 to 8 stars on a chip. The vector in the repair was fitted to the same 43 stars.
- Sector 83, camera 1 CCD 1: all 16 files hold only the first orbit. The script treats the second orbit there as wrong, like most chips; this is a guess.
- The causes are inferred from the times. We have not seen the QLP code.
- Files were downloaded in November and December 2026. For sector 105 we could not check whether they have been replaced since.
