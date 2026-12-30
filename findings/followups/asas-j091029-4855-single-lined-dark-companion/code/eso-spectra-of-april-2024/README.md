# Two series of ESO spectra of ASAS J091029-4855.5

`python3 recount.py` counts every number of the follow-up again from the tables here and from the page's `gaia_epoch_rv.csv` (plain Python, no packages). "The page" is the Skydex entry that this follows up.

## The numbers in full

| | First series | Second series |
|---|--:|--:|
| Middle of the exposure (BJD, TCB) | 2460413.60184 | 2460413.60539 |
| Speed of the star (km/s, error about 3) | +146.0 | +140.2 |
| Predicted before the look | +165 | +157 |
| Predicted with both shifts (error about 9) | +151 | +142 |
| Width of the metal lines, v sin i (km/s) | 87.2 | 83.8 |
| Hydrogen line (H-alpha) too shallow by (angstroms) | 0.38, 0.80, 0.45 | 0.38, 0.79, 0.45 |
| Lines at 3,300 to 3,900 angstroms too shallow by, more than in the red | 0.253, 0.247, 0.253 | 0.252, 0.250, 0.253 |
| the same in errors | 4.5, 4.5, 4.9 | 4.4, 4.4, 4.7 |

Three numbers in a cell: against HD 192310, HD 130322 and HD 150281.

## Speed: four predictions

All use the page's 42 Gaia speeds of 2014 to 2020 (`prediction.py`).
- **A, fixed before the look: +165 and +157.** The page's light clock, with the 0.0275 of a turn by which the dimmest moments came early in 2023 and 2025 (page: 0.027 and 0.028). The programs print 158 for the second series: the 157 was worked out for the blue camera, whose exposure had its middle half a minute later. The speeds come from the other camera.
- **B, put in after the look: +151 and +142, error 9.** The same, and in addition the 0.019 (+- 0.003) of a turn by which Gaia's speeds run ahead of its light curve. The number stands in the page's `logs/odd_mass.log`; our own fit gives 0.0185. We noticed it only after the look. B takes for granted that the dimmest moments came early because the period is slightly shorter (0.3383371 instead of 0.3383382 days), and that the speeds still run ahead of the light curve by as much as in 2014 to 2020.
- **C, speeds alone, period left free, no light curve at all: +169 and +162, error 13.** The measured speeds lie 1.7 errors below.
- **D, if only spots on the star have shifted the dimmest moments: +169 and +163, error 6.** Then the page's period still holds, and only the 0.019 counts. The measured speeds lie about three errors below.

B fits best. So the measured speeds speak mildly for the shorter period. One moment can't settle it.

## Comparison stars

Slow, calm stars taken with the same instrument. A star may speak only if its green and red metal lines (5,000 to 6,450 angstroms) are as deep as the target's within 0.20.

| Name in the programs | Star | Difference in depth | Speaks |
|---|---|--:|---|
| hd | HD 192310 | 0.16 | yes |
| hd13 | HD 130322 | 0.03 | yes |
| hd15 | HD 150281 | 0.14 | yes |
| tau2 | tau Ceti (poor in metals) | -0.34 | no |
| hd21 | HD 218566 (rich in metals) | 0.39 | no |

HD 218566 is the metal-rich star of the text: against it the extra shallowness in the blue is 0.07 +- 0.04. In an earlier round of the rehearsal the same star, taken as the target, faked 0.22 with no white dwarf there (`marks.md`).

## Other details

- **Hydrogen.** Two calm stars differ by 0.55 angstroms between themselves. A glow counts above twice that, 1.1 angstroms.
- **Error of the width (4 km/s).** The four pieces of the spectrum scatter by 3 to 4 km/s. Another darkening at the star's edge (0.4 to 0.8 instead of 0.6) shifts it by -2 to +3, another sharpness by -2, another comparison star by up to 2.
- **Sharpness of the spectra.** 8,750, from the lines of our air. The header says 6,505, the value for a full slit, but the star didn't fill it.
- **Stretched star.** `shape.py` works out how much wider its lines look at this phase than those of a round star of the same volume: 1.8 to 3.7 percent, for the phases with both shifts (0.848 and 0.858). `masses.py` takes 1.8 to 3.6.
- **Masses.** `masses.py` draws the width (86 +- 4), the swing (215.7 +- 7), how full the star's room is (0.90 to 1.00) and the tilt. The room is the Roche lobe, by Eggleton's formula. The swing is the page's value. `masses.py 209` tries one that is an error lower (215.7 - 7). That is our own trial, nobody measured 209. With it the partner's lower limit falls from 0.56 to 0.52 Suns. With a star that fills all of its room (`masses.py 215.7 1`) it is 0.54, with both (`masses.py 209 1`) 0.50. That is why the title says half a Sun.
- **Second star.** `second_star.py` plants one that turns as fast as the first. With 10 percent of the light it comes back as 0.053 to 0.090, above everything found in the real spectra (0.034). With 5 percent it doesn't always.

## Order of things (30 December 2026, UTC)

Limits fixed at 00:52, the star's files loaded from 00:53 to 00:55 and opened at 00:56. The part of `measure.py` that prints the star's numbers was written between loading and opening; it only calls what had been rehearsed. After the look came the stretched shape, the fast second star and predictions B, C and D.

## Files

- `measure.py` measures: `measure.py test` is the rehearsal (writes `tests.json`), `measure.py star` the star (writes `star.json`). It needs numpy, scipy, astropy and the spectra in `data/`; `load.sh` fetches them from ESO, 14 files.
- `spectrum.csv` holds the two stretches of the figure, made by `figure.py`.
- `marks.md`: the limits as they were fixed.

## Where the spectra come from

Based on observations collected at the European Southern Observatory under ESO programmes 113.26R8.001, 60.A-9022(C), 189.B-0925(A) and 189.B-0925(C). Based on data obtained from the ESO Science Archive Facility with DOI: https://doi.org/10.18727/archive/71

- 113.26R8.001: ASAS J091029-4855.5, principal investigator Anna Francesca Pala.
- 60.A-9022(C): HD 192310 and tau Ceti. 189.B-0925 (X-shooter Spectral Library): HD 130322, HD 150281, HD 218566.

ESO's data are under the license CC BY 4.0 (https://archive.eso.org/cms/eso-data-access-policy.html). `spectrum.csv` and the figure are changed pieces of them: shifted to the star's rest, put on even steps, divided by the middle brightness, and for the comparison star also smeared.
