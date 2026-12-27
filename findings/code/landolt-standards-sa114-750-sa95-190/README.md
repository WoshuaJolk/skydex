# SA 114-750 and SA 95-190

`uv run --with numpy python measure.py` prints every number on the page that comes from the tables here. `make_figure.py` draws the figure (needs numpy, matplotlib, pillow).

## Light curves
- `gaia.csv`: Gaia DR4 epoch photometry of SA 114-750 (Gaia DR4 2654543161934285440), SA 95-190 (3257495135081851904) and Feige 56 (3918811315733520640). `time` is `g_obs_time`: days after JD 2455197.5 at the barycentre, on Gaia's TCB scale. `measure.py` takes off 20.4 s to reach TDB. Magnitudes and errors as published. No quality flag was applied; a passage listed twice with the same time is kept once. Source files at ESA (`gdr4/Photometry/EpochPhotometry/`): `EpochPhotometry_421_001_010`, `_522_001_007`, `_630_001_009`.
- `tess.csv`: our photometry of TESS full-frame images, cut out with TESSCut (21 x 21 pixels). Aperture radius 2 pixels, sky from the faintest 40% of the pixels more than 4 pixels away, only images with quality 0, images with strong stray light left out, 2-hour means. `time` is JD - 2457000 (TDB), `mmag` is relative to the sector's median. The comparison stars were cut out and measured in the same way: Gaia DR4 2654751549451951488 (G 11.9), 3257469189182820352 (G 12.5) and 3918856842386788736 (G 10.5). `make_tables.py` makes both files.

## Fit
A sine plus its first overtone, with one level per Gaia band, and for TESS a level and a slope for each orbit (about two weeks). Points more than 5 robust sigma away are left out: three RP points of SA 114-750, one RP and one TESS point of SA 95-190, one TESS point of SA 114-750. "Half-amplitude" is that of the sine; the full swing includes the overtone. The joint period lets each data set have its own strength but only one time of maximum. Errors: the signs of the residuals are flipped in blocks, 300 times.

Three analyses with separate programs:

| | this folder | second | third (did not know the result) |
|---|---|---|---|
| SA 114-750, period (d) | 3.23520(2) | 3.23524(2) | 3.23521(2) |
| SA 95-190, period (d) | 3.21116(2) | 3.21114(2) | 3.21114(2) |
| SA 114-750, half-amplitude BP / G / RP (mmag) | 9.9 / 11.2 / 14.5 | 10.2 / 11.5 / 14.6 | 10.4 / 11.2 / 13.5 to 14.6 |
| SA 95-190, the same | 6.4 / 7.3 / 7.9 | 6.0 / 7.0 / 7.7 | 6.5 / 7.5 / 7.9 |
| SA 114-750 in TESS | 12.2 to 13.6 | 12.3 to 14.5 | 11.7 to 14.2 |
| SA 95-190 in TESS | 7.5 to 7.8 | 7.7 to 8.1 | 7.3 to 8.2 |
| Maxima in TESS against Gaia alone, largest difference | 0.017 of a period | not done this way | 0.026 of a period |

The second analysis fits sines without the overtone. A sine without overtone fitted to Gaia G alone gives 3.2355 d for SA 114-750, 3 to 4 sigma off; with the overtone, or with the other bands, the difference goes away.

## The same period in other stars
`neighbours.csv`: all Gaia stars with at least 30 G measurements within 1.5 degrees and 1.5 mag of each standard. A sine of period 3.2352 or 3.2111 d was fitted to G; `share` is the share of the variance it explains. The first row of each group is the standard itself.

`shared.csv`: what the steady neighbours do together. Steady are the stars of `neighbours.csv` whose robust scatter in G is below 3 mmag: 362 around SA 114-750 and 466 around SA 95-190. For each passage of the standard, `change_mmag` is the median of their differences from their own median within half an hour, `neighbours` their number. A sine at the standard's period fitted to this has a half-amplitude of 0.07 and 0.40 mmag. The second is larger than at 99% of random periods between 2 and 5 days, so a little of Gaia's own error does fall on 3.2111 d in that field; without it the half-amplitude of SA 95-190 is 6.9 instead of 7.3 mmag, and TESS, with other errors, gives 7.5 to 7.8.

Close neighbours. The TESS aperture (radius 2 pixels, 42 arcsec) does not separate them from the standard. Gaia lists four stars brighter than G 19 within 60 arcsec of SA 114-750, and none brighter than G 20 near SA 95-190. The same sine fitted to their Gaia G brightness, points further than 5 robust sigma left out:

| Gaia DR4 | arcsec from SA 114-750 | G | half-amplitude at 3.2352 d (mmag) |
|---|---|---|---|
| 2654543088919767808 | 21 | 17.07 | 1.4 +- 1.1 |
| 2654543088919437696 | 51 | 14.42 | 0.4 +- 0.7 |
| 2654543093214257792 | 51 | 16.26 | 1.1 +- 2.7 |
| 2654542985840528256 | 52 | 16.99 | 1.7 +- 1.2 |

The brightest of them gives 10% of the standard's light in G and 19% in RP. It would have to change by at least 7% each way to make the signal seen by TESS.

## Landolt's stars as a group
- `standards.csv`: 943 different stars of Landolt (1992, 2009, 2013) with at least 30 Gaia G measurements. `scatter_mmag` is the robust scatter of G (1.4826 times the median absolute deviation).
- `control_stars.csv`: 11,674 other Gaia stars, up to 20 for each standard, within 0.75 degrees, chosen for like brightness (0.25 mag) and colour (0.2 mag), wider where fewer than 8 were found.
- `follows` = 1 when BP and RP change with G: correlation above 0.4 in both, slope against G between 0.6 and 2.5 (BP) and between 0.4 and 1.6 (RP), and no Gaia star within 2.5 arcsec that is less than 3 mag fainter. `group_scatter.py` measures scatter, correlation and slope from the Gaia files.
- A star "changes by more than 5 mmag" when its scatter is twice the usual one at its brightness, exceeds it by 5 mmag in quadrature, and `follows` is 1. The usual scatter is the median of the control stars. Shares are compared in cells of brightness and colour with at least 10 control stars.
- The rule is strict and misses some real variables, but it treats both groups alike. It was chosen after a first look at the data.

## Prior flags
Maiz Apellaniz et al. (2023), VizieR J/A+A/677/A137: VVV (variable in G, BP and RP) for both stars and for Feige 56. Gaia DR4 `vari_classifier_feature`: `ls_frequency` 0.30907 and 0.31141 per day, no class assigned. ATLAS candidate variables (Heinze et al. 2018, J/AJ/156/241) give three periods for each star: `fp-LSper` 3.233247 d, `fp-lngfitper` 5.779745 d and `ls-Pday` 1.181081 d for SA 114-750; 1.352465, 394.84 and 1.988258 d for SA 95-190. Both are classed "dubious" ("star might not be a real variable"). Green et al. (2023), VizieR J/MNRAS/522/29/table2, the results for every star they searched in TESS for close binaries: 3.225739 d for SA 95-190 (TIC 362028565), score 0, so not among their candidates; SA 114-750 is not in the table. Pancino et al. (2022): VarFlag 0 and HighQual 0 for both. Gaia DR4 `nss_two_body_orbit`: SA 95-190 has a poorly constrained orbit, 1,941 +- 386 days, significance 1.1; nothing for SA 114-750.

## Not checked
Infrared light curves; SIMBAD and the live VSX site (both down on 2026-12-27, tried three times; a VizieR copy of VSX with data to October 2026 was used). A note by Greaves (2021, BAA Variable Star Section Circular 187) compares 48 of Landolt's stars, without naming them, with Gaia EDR3; it says nothing about variable standards.
Journal tables in VizieR were searched at both positions: J/AJ/14 to 17, J/ApJS/24 to 28, J/A+A/63 to 70, J/MNRAS/48 to 53, J/ApJ/9, J/AcA and J/other. IJspeert et al. (2024, J/A+A/691/A242) searched TESS data of both stars for eclipses: score 0, not marked as sine-like, no period listed. Besides the lists named above, one more rates variability: Arevalo et al. (2026, J/A+A/705/A247) class SA 95-190 as a non-variable star from ZTF data, with probability 0.81. The scatter of its light curve there is 15 mmag, twice the half-amplitude found here.
