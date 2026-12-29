# Two outburst stars in Musca: files and method

Star A = Gaia DR4 5861822978284643328 (RA 192.126326, Dec -64.831956). Star B = Gaia DR4 5861099430867828608 (RA 189.172262, Dec -64.842793).

`measure.py` prints every measured number on the page and writes `numbers.json`. `make_figure.py OUT.webp` draws the figure (needs matplotlib and pillow too).

| File | Content |
|---|---|
| `gaia.csv` | Gaia DR4 epoch photometry, clean visits (at least 3 CCDs, no processing flags); BP and RP blank where flagged as blended. MJD is Barycentric Coordinate Time |
| `gaia_comparison.csv` | the same for 15 stars of similar brightness within 17 arcsec of each star |
| `gaia_close_neighbour_starA.csv` | the same for Gaia DR4 5861822978256513792, 1.4 arcsec from star A |
| `vista_ks.csv` | VIRAC2 Ks detections of both stars and 20 neighbours each (ambiguous matches and errors over 0.2 mag left out) |
| `neowise.csv` | NEOWISE single exposures; `dx`, `dy` = arcsec east and north of the star. Star A: within 3 arcsec. Star B: within 7 arcsec, because WISE sees it as one source with a brighter star 5 arcsec away |
| `neowise_detections_starA.csv` | for each NEOWISE visit of star A's field: number of good exposures, and in how many of them star A and two neighbours as bright at 3.4 micron were detected (within 3 arcsec) |
| `decam.csv` | detections in the NOIRLab Source Catalog DR2 (`mag_auto`, blended with faint neighbours in poor seeing) |
| `skymapper.csv` | SkyMapper DR4 detections of star A |
| `spectra_visits.csv` | Gaia DR4 epoch spectra, red half: each visit put on one grid of samples (`s8.0` to `s54.0`) and divided by its mean; `red_flux` = summed flux, `error` = median error of a sample |
| `spectra_controls.csv` | median spectrum of 60 non-variable stars near A and B: 30 as bright and as coloured as the outbursts, 30 as the stars at rest |
| `spectra_known.csv` | the same for V1118 Ori (two Gaia entries) and ASASSN-13db, year by year, and for 21 known cataclysmic variables. These 21 were chosen because their H-alpha is strong, which makes their calcium ratio look low |
| `wavelengths.csv` | sample number to wavelength, from Gaia's DR4 dispersion table in GaiaXPy |
| `vphas_starB_field.csv` | our profile-fit magnitudes (no zero point) in r, i and H-alpha from VPHAS+ images of 9 April 2014, star B and 98 field stars |

**Lines.** Visits of one period are combined by their median. The result is fitted with the median ordinary star times a cubic, plus one bump at 656.5 nm and three equal bumps at 850.0, 854.4 and 866.5 nm. Positive = emission. Errors come from drawing the visits again at random. Ordinary stars are measured the same way, each against the others.

**H-alpha of star A.** With a free centre the bump settles at 655 ± 1 nm in August 2014 to February 2015, on the line (656 nm), but at 649 ± 2 and 648 ± 5 nm in the two later periods. Eight ways to draw the light around it (polynomials of degree 1 to 5, and a straight line between three pairs of side ranges) give 21 to 49, 17 to 40 and 0 to 54 angstroms. In both periods of star B's outburst the bump lies within 3 nm of the line.

**H-alpha of star B before its outburst.** The VPHAS+ image gives an excess of 0.60 mag over field stars of the same colour (largest of 98 others: 0.42). Only one of the three H-alpha exposures is used: in the first a dead detector column crosses the star, and in the second the brightness changes across this part of the chip.

**NEOWISE, star B.** In July 2017 the blended source was 0.54 (W1) and 1.11 mag (W2) brighter than before, and its position moved 2.8 arcsec towards star B. The extra light is the difference to the median of the visits before March 2017.

**Star A at rest in NEOWISE** is too bright by some tenths of a magnitude: a star 4.9 arcsec away is about as bright at 2.1 micron.
