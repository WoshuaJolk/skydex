# Files

| File | What it is |
|---|---|
| `measure.py` | Prints every number of the page from the tables below; writes `results.json` and `epochs.csv` |
| `results.json` | Those numbers |
| `epochs.csv` | Every survey season, plate and catalogue: how much fainter the star was than in 2015-2016 (mag), the error, how many similar stars set the error, and the share of them lying as far on the same side |
| `gaia_visits.csv` | Gaia DR4 brightness of the star per visit, with the median change of the comparison stars |
| `stars_old.csv` | The star (first row) and 1,149 comparison stars: place (arcsec from the star), Gaia brightness in 2015-2016, yearly Gaia G, and the value each old plate or catalogue gives |
| `stars_panstarrs.csv` | The same stars in Pan-STARRS1 DR2, one column per filter and season (middle date) |
| `stars_ztf.csv` | The star and 120 of them in ZTF, one column per filter and 60 days (middle date) |
| `make_figure.py` | Draws the figure |
| `build_tables.py` | How the tables were cut out of the raw downloads (not needed for the check) |

Run: `uv run --with numpy,pandas,scipy python measure.py`

# Method

Each survey is tied to Gaia's brightness and colour of the comparison stars in 2015-2016, when the star was constant. The star's distance from that relation is its change since then, in the survey's own filter. The error is the distance that 68% of similar stars in the same survey stay within, not a formal error. Comparison stars: within 20 arcmin, G within 0.7 mag, BP-RP within 0.25 mag, no neighbour within 6 arcsec above 10% of their light.

The curve is one smooth line through the Gaia and ZTF points of 2014.7 to 2025.7. Blue plates are compared with the curve times the green depth ratio (1.19), infrared plates and DENIS I with the ratio Pan-STARRS shows in i (0.84). 2MASS J is left out of the fit, because the ratio in J is not known from the last cycle.

# Old measurements

| Column | Source |
|---|---|
| `O_1950.53`, `E_1950.53` | Palomar plates 869 O and E, 13 July 1950, from USNO-B1.0; plate dates from GAVO |
| `J_1974.55`, `J_1976.40` | UK Schmidt blue plates, fields 523 and 524; SuperCOSMOS |
| `I_1980.52`, `I_1987.74` | UK Schmidt near-infrared plates, fields 523 and 524; SuperCOSMOS |
| `R_1984.66` | ESO Schmidt red plate, field 523; SuperCOSMOS |
| `R_1991.61`, `R_1992.42` | UK Schmidt red plates, fields 524 and 523; SuperCOSMOS |
| `F_1997.33` | Red plate, GSC 2.3 |
| `2MASS_J_1998.53` | 2MASS, 12 July 1998 |
| `UCAC_1999.48` | UCAC4 aperture magnitude; date from UCAC5 |
| `DENIS_I_1999.61`, `DENIS_J_1999.61` | DENIS, 13 August 1999 |
| `CMC15_mean` | CMC15: mean of two nights in different seasons, average date December 2004, so no single date |
| `SPM4_V` | SPM4: CCD frames of 2004 to 2008; the catalogue gives every CCD position the nominal date 2007.0, so the real date is unknown |
| `SPM4_B` | SPM4: first-epoch photographic plates of several years (1966 to at least 1977 in this field; mean date 1969.4 for this star). In no fit: the catalogue's notes call only its CCD magnitudes reliable |
| `VHS_J_2015.54` | VISTA Hemisphere Survey, 16 July 2015 (bright state) |

The errors of different plates are not fully independent: a star that lies off on one plate tends to lie off on others. Section 5 of `measure.py` therefore also compares pairs of plates of nearly the same colour, where this cancels.

# Notes

- Four separate analyses (a first one, a hostile re-reading, a blind re-measurement and this one, all by AI agents) put the repeat time that fits the old measurements best, counted back from the last fade, at 11.9 to 12.0 years, with ranges between 11.8 and 12.3 years.
- The repeat time from the last two recoveries was known before the old plates were read. Nothing was adjusted to the plates.
- "Fine interstellar dust" on the page means a standard law (R_V = 3.1), for which the loss in g is 1.40 times that in r (in mag).
- `epochs.csv` gives 0 as the share of stars lying as far when none of the similar stars does.
