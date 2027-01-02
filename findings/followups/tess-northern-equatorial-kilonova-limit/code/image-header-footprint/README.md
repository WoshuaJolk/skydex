# Input catalogue versus TESS coverage

Run `python3 check.py` next to the tables to verify the accounting offline. To redo the archive work, start in an empty directory with the scripts and images.csv in its parent. Allow roughly 25 MB and a few minutes of serial downloads. Use python 3.12, requests, numpy, pandas, scipy, astropy 7.2.0 and tess-point 0.9.5.post1.

```sh
python3 ../obtain.py
python3 ../footprint.py .
cp ../check.py ../images.csv .
python3 check.py
```

The catalogue query in obtain.py uses the Cape Town VizieR mirror, VII/291/gladep, updated 2022-10-31. We checked the distinct GLADE+ IDs and type counts, including a separate Type G cut. Each entry passes 3 ≤ dL ≤ 150 Mpc and declination ≥ −20°. IDs count catalogue rows, which need not represent distinct physical galaxies. No additional redshift, distance-quality or luminosity selection was made. The chart uses 5° declination bins with the independent number of hits per ID collapsed across visits.

## Reproducing the choice of files

For sectors 14–26 and 40–48, read the STScI full-frame delivery lists, e.g. [sector 42](https://archive.stsci.edu/missions/tess/download_scripts/sector/tesscurl_sector_42_ffic.sh). Parse the 13-digit timestamps in the output filenames without executing the scripts. Sort the distinct timestamps for each sector. For length n take zero-based index floor(n/2), then use the files for each of the four cameras and four detectors. For missing celestial solutions test floor(n/4) and floor(3n/4) and use the earlier solution in the projection. This rule chooses one exposure by sequence index, not the exact temporal midpoint. We found the 8 middle files with absent CTYPE1 also share DQUALITY 18432. Each alternate pair supplies two celestial solutions. No inference of actual usability of the science pixels follows from a solution.

The fixed manifest gives the source filenames and checksums of the first 31,680 bytes, downloaded from STScI's public AWS mirror. Use only the primary header and extension 1 header. The 352 files marked use=1 each supply a TAN-SIP map. In one-based FITS coordinates the active region spans [44.5,2092.5) by [0.5,2048.5). Project all entries within 10° of the CCD centre with distortion included. Check each detector boundary at 41 points per side against this radius and against nominal camera centres from TESS-Point. A separate sky test uses only the catalogue and these 88 nominal axes, with a 20° radius and an even looser 30° radius. These deliberately loose circles allow for optical distortion and modest pointing offsets.

A hit means a projected position inside a science pixel. No masking for saturation, crowded fields, background or time coverage. Select one ID per detector per 2×2 pixel cell, anchored at the science image boundary, choosing the smallest distance then smallest ID. Repeat with an inward margin of 0 to 25 pixels in steps of five. These choices test sensitivity and are not estimates of the original analysis settings. The row cell_0_mid drops the eight alternate fields, cell_0_42to44 retains just those three sectors, and cell_0_G counts retained galaxy entries after cell selection. The tabulated edge and camera radii are in degrees.

## Sources

[Dalya et al. 2022, GLADE+](https://ui.adsabs.harvard.edu/abs/2022MNRAS.514.1403D/abstract) via the CDS VizieR catalogue service. TESS data from the NASA mission and Science Processing Operations Center obtained through MAST at STScI. Funding for the TESS mission is provided by NASA's Science Mission Directorate. Nominal pointing data from [TESS-Point](https://github.com/christopherburke/tess-point). The parent search supplied the selection, comparison totals and sector names. The projected counts were recomputed from the archives. Data accessed 2027-01-02.
