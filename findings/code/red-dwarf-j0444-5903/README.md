# J0444-5903: files

| file | what it is |
|---|---|
| `measure.py` | reads the four input tables, prints every number of the page, writes `velocities.csv` and `numbers.json` (about 10 seconds) |
| `gaia_g.csv` | Gaia DR4 G magnitudes, 67 visits, all clean by Gaia's flags; times changed from TCB to BJD_TDB |
| `exposures.csv` | middle of the seven 900 s SDSS exposures, BJD_TDB |
| `spectra.csv` | the parts of these seven exposures around H-alpha and the sodium pair, as SDSS gives them (vacuum wavelengths on the barycentric scale) |
| `blue.csv` | the seven exposures added up at the red dwarf's own velocity, in steps of 20 A, beside the best-matching plain red dwarf (SDSS file spec-104220-59878-27021598725428385), scaled at 6,700 to 8,900 A |
| `velocities.csv`, `numbers.json` | results |
| `make_figure.py` | draws the figure |

SDSS files used: `spec-110209-60312-63050395803675612.fits` and `spec-110209-60313-63050395803675612.fits` (DR20, reduction v6_2_1).

Controls
- Shuffled Gaia light: the best of 200 copies explains 0.54 of the scatter, the real light 0.96.
- Night-sky lines at 5,579, 8,402 and 8,433 A keep their place within about 2 km/s in all seven exposures.
- Other parts of the spectrum: with the star's own mean spectrum as comparison, 6,620 to 7,560 A gives a half-range of 288 km/s, 7,700 to 8,140 A 282, 8,240 to 8,900 A 278; with four plain red dwarfs as comparison, 284 to 292 (exposure phases fixed by the Gaia light).
- Blue light: 48 plain red dwarfs, each against its own best match, differ by up to 2.4 times at 4,200 to 4,800 A. J0444-5903 differs by 2.7 times.

Not claimed: the mean velocity of the pair. It depends on the lines used (40 to 60 km/s) and we did not check the zero point of the SDSS scale.
