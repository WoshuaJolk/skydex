Six more pre-registered TESS transit forecasts checked with Sectors 110 and 111
Dimitrios Kapsoulis, 30 December 2026. Not peer reviewed.
Companion to doi:10.5281/zenodo.25786529 (same method).

Checks the forecasts in Zenodo records 23293798 and 23957985 (R. Barve: TIC 458191673, TIC 50099421),
24045879 and 24040695 (S. E. Bastidas Acosta: TIC 65973133, TIC 66979777, TIC 49773023) and
23297362 (D. H. Brown: TOI-6284 = TIC 286763141).

note.pdf      the note (4 pages)
results6.json all measured numbers, per transit included
score6.py     the scoring; it loads its functions from score4.py
score4.py     the shared functions (also in doi:10.5281/zenodo.25786529)
fig6.py       Figure 1
cut2.py       downloads the TESScut cutouts
chk2.py       TIC 50099421 without the window on bad data, and aperture checks
fig1.png      Figure 1

To run: put each record's files in a folder named by its record number, download the SPOC light curve
tess2026304202459-s0110-0000000286763141-0312-s_lc.fits into <lcdir> as tic286763141_s110_lc.fits,
run python cut2.py <lcdir>, then python score6.py <lcdir> <records> <out>.
fig6.py and chk2.py take one argument, a base folder holding pflc2/, pf2/, pfout2/ and pfnote2/.
Needs numpy, astropy and matplotlib.

Data: NASA TESS (MAST: SPOC, TESScut). The analysis code and text were produced by Claude
(Anthropic), an AI assistant, at the author's direction. Licence CC BY 4.0.
