# The depth of the break in October 2017

`python3 recount.py` works out the numbers of the follow-up from the tables here and from the page's own tables `spectra.csv`, `filter_offsets.csv` and `photometry.csv` (plain Python, no packages). "The page" is the Skydex entry that this follows up.

## Files

- `camera.csv`: the quasar's brightness in the Dark Energy Camera's pictures (NOIRLab Source Catalog DR2, `mag_auto`), after the nights were brought to one scale with 71 stars in the same pictures. Beside it stand the camera's magnitudes minus Pan-STARRS for up to 29 of these stars, with the difference between the two filter sets taken out by real star spectra.
- `decam_gri.csv`: the camera's filter curves (W. Wester 2014, air by T. Li; from the speclite package).
- `ordinary_quasars.csv`: change of color of 118 other quasars (SDSS DR16Q, i below 20.2, redshift 0.5 to 2.5) between the same nights. Empty: not seen in all of them. All are fainter than this quasar (i 16.8), and fainter quasars usually flicker more. Of the 17 below i 19.3, 0 (g-r) and 2 (g-i) became as blue; that is too few to count.
- `spectra_against_camera.csv`: color of Sloan spectra minus color in the camera's pictures, for ordinary quasars. Plate 9145 is the quasar's own plate in 2017. These values are before the tie to Pan-STARRS (subtract 0.12 in g-r and 0.14 in g-i).
- `depth.csv`: the numbers in the chart.

## The correction

The spectrum is multiplied by a smooth curve until its colors are those of the pictures. The depth is then measured by the page's rule.

| Kind of curve | Depth | g-r is then off by |
|---|--:|--:|
| a power of the wavelength (one number, set by g-i) | 0.397 | +0.036 |
| a parabola (two numbers) | 0.420 | 0 |
| a straight line (one number) | 0.393 | +0.045 |
| bending as by air: 1/wavelength squared, and its square (two numbers) | 0.434 | 0 |
| fault only below 5,300 angstroms (one number) | 0.484 | -0.014 |

The 0.45 is the middle between the lowest and the highest of the three curves that make both colors right within 0.02. **Changed after a reading:** at first we took the middle of the first two curves, 0.41. The first one misses g-r, and on known spectra with a fault at the blue end that middle comes out 0.02 to 0.06 too low (see below). What the error of 0.05 holds:

- **The tie to Pan-STARRS, 0.03.** We allow 0.03 mag in g-i, for the parabola. The stars alone would give less than 0.01. In autumn 2018 the camera, tied like this, and the Zwicky survey agree within 0.03 in g-r and 0.02 in g-i.
- **The kind of curve, 0.03.** Half the way from the lowest to the highest of the three.
- **Noise, 0.002** (the page's `numbers.json`).

Together that is 0.05. A sudden step of the fault isn't in it.

## Does the correction bring back a known depth?

`recount.py` damages the spectra of 2010 and 2021, whose depth is known, until g-i is wrong by the 0.125 of October 2017, and corrects them by the same rule.

| Invented fault | The rule used here is off by | The first middle (0.41) was off by |
|---|--:|--:|
| loss that grows toward the blue end, as in this spectrum | +0.01 | -0.03 |
| loss below 4,500 angstroms, soft edge | -0.01 | -0.06 |
| loss below 5,000 | +0.02 | -0.02 |
| loss below 5,500 | +0.05 | 0.00 |
| a power of the wavelength | 0.00 | 0.00 |
| a sudden step at 6,000 | +0.06 to +0.09 | +0.05 |

**Where the fault sits.** Scaled to the same light at 7,400 to 7,900 angstroms, the spectrum of 2017 has 1.07 times the light of 2010 at 4,600 to 5,600 angstroms, but only 0.76 times at 3,700 to 4,100. In the spectra of 2021 both parts have 1.5 to 1.7 times the light of 2010. No state between the two looks like that. So the loss grows toward the blue end, and little of it reaches the break (5,300 to 5,800 angstroms). There is no step near 6,000: just below it the light against 2010 is 1.04 times that just above it (2021: 1.12 and 1.13). A step of the needed size would give about 0.9, and a depth of 0.36.

**Spectrum or color?** The spectra of 2010 and 2021, bent to the colors of October 2017 with the two curves that match both colors exactly, give 0.38 to 0.45. So the corrected depth is mostly a measurement of the colors. The spectrum of 2017 adds little.

## The test with known answers

Spectrum minus pictures, in Pan-STARRS filters by the page's `filter_offsets.csv`: 2010 against the Pan-STARRS mean of 2010 to 2014 -0.014 (g-r) and -0.011 (g-i). DESI spectra of 3 and 20 October 2021 against the Zwicky Transient Facility (medians of 20 September to 20 November 2021) +0.025 and +0.023, and +0.001 and -0.002. Against the Dark Energy Camera of September to October 2013 the spectrum of 2010 is redder by 0.02 (g-r) and 0.07 (g-i). Either the quasar had already become a little bluer by then, or ordinary flicker did it. An earlier program with other filter curves gave -0.006 and -0.001, +0.033 and +0.031, +0.009 and +0.009.

## A second program

A second agent wrote one without reading the first. Colors of October 2017: 1.202 and 1.583, here 1.217 and 1.602. Depth: 0.383 (power), 0.408 (parabola), 0.378 (straight line), 0.423 (as by air), 0.484 (only below 5,300 angstroms). By the rule above that is 0.45, too.

## Not attached: Gaia

24 good passes of Gaia from 2014 to 2020 have both a blue and a red brightness. The yearly change of color before 2017 is -0.090 mag (-0.142 to +0.059), after it -0.013 (-0.066 to +0.027). A planted change of the expected size was found in 1 of 49 comparison quasars. So Gaia can't tell when the change began.

## Sources

SDSS DR17 and DESI DR1 (CC BY 4.0) spectra, read through SPARCL at NSF NOIRLab. NOIRLab Source Catalog DR2 (Nidever et al. 2021), pictures of the Dark Energy Camera. Pan-STARRS1 (Chambers et al. 2016). SDSS DR16Q (Lyke et al. 2020). Gaia DR4. The quasar's five spectra, the survey magnitudes and the filter offsets are the page's tables.
