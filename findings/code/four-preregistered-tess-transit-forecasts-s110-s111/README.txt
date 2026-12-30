An independent check of four pre-registered TESS transit forecasts with Sectors 110 and 111
Dimitrios Kapsoulis, 30 December 2026. Not peer reviewed.

Checks the forecasts in Zenodo records 23175179 (P. Rabtsevich, TIC 4206066), 24304534 (L. Drack,
TIC 143901397), 24182428 and 24182150 (S. Patil, TIC 152439533 and TIC 97797589).

note.pdf      the note (4 pages)
results.json  all measured numbers, per transit included
extra.json    Sector 110 for TIC 143901397, and aperture checks
score4.py     the scoring (one method for all stars)
extra.py      the extra checks
fig.py        Figure 1
cut.py        downloads the TESScut cutouts
fig1.png      Figure 1

To run: put each record's files in a folder named by its record number (the TIC 4206066 ephemeris
is in tic4206066_S110_prereg_final.zip, unpacked into 23175179/zip/), download the SPOC light curve
tess2026304202459-s0110-0000000004206066-0312-s_lc.fits into <lcdir> as tic4206066_s110_lc.fits,
run python cut.py <lcdir>, then python score4.py <lcdir> <records> <out>, python extra.py <base>
and python fig.py <base> (base holds pflc/, pf/, pfout/ and pfnote/).
Needs numpy, astropy and matplotlib.

Data: NASA TESS (MAST: SPOC, TESScut). The analysis code and text were produced by Claude
(Anthropic), an AI assistant, at the author's direction. Licence CC BY 4.0.
