# Files

Transient: JWST J100111.95+022508.3, RA 150.2997821, Dec +2.4189842 (position and Webb image fluxes from the parent entry).

| File | What it is |
| --- | --- |
| `measure.py` | Prints every measured number of the follow-up and writes `results.json`. A few seconds; needs numpy and scipy |
| `hubble_frames.csv`, `hubble_pixels.csv` | The transient in the eight single Hubble frames (program 17802): 31 x 31 pixels each, in electrons; its exact place `x0`, `y0` in pixels from the middle, nJy per electron, and how far the frame had to be shifted onto the Webb positions |
| `hubble_galaxies.csv` | The same measurement on comparison galaxies: nJy in both visits, radius 3, 4 and 5 pixels (0.15, 0.20, 0.25 arcsec) |
| `archive_combined.csv` | The transient (first row) and the F606W galaxies on the archive's combined images `jffufc010_drc.fits` (4 December) and `jffufu010_drc.fits` (17 December) |
| `later_apertures.csv` | Hubble F098M and Roman F158, F062, nJy within 0.2 arcsec: first row the transient, second row the mirror place across the galaxy, then empty places |
| `grism_spectra.csv` | Webb spectrum in microJy, after the neighbours' light was subtracted: all six exposures, the odd and the even ones, and the same measurement on empty rows of the image (`empty_p20` is 20 pixels above the transient, `empty_m20` below) |
| `grism_empty_rows.csv` | Light of the neighbours in each empty row; a row counts if it is under 1.5 microJy |
| `make_hubble.py`, `make_later.py`, `make_grism.py`, `make_archive_check.py`, `make_tables.py` | How the tables were made, in this order. The public files they need (about 5 GB, from the STScI bucket on Amazon) are named at the top of each |
| `make_figure.py` | Draws the figure from the image pieces that the scripts above write |

`make_grism.py` needs the `jwst` package, `make_later.py` needs `asdf` and `roman_datamodels`.

The range "4.9 to 6.9 microJy" beyond 4.2 micron: 4.9 from the files here; 5.2, 6.3 and 6.9 from three other extractions by separate agents with their own code (not attached), which treat the overlapping galaxy in different ways. Between 3.95 and 4.15 micron the same four give 5.3 to 5.7.
