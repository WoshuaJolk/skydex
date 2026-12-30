# The dot of December, and the lens models

`python3 check.py` counts the numbers of the follow-up again from the tables here and says whether each is the one in the text. Plain Python, no network, a second or two.

## Files

| File | What it holds |
|---|---|
| `dot.csv` | Place and light of the older dot and of the explosion in four pictures. First by `dot.py` and `light.py` (output in `dot.txt`), then by a second program that isn't attached |
| `leftover.csv` | Light at the explosion's place at 3.0 micrometers on 3 December 2026, and in four colors on 29 November 2025. Made by `leftover.py`, whole output in `leftover.txt` |
| `brightness.csv` | The explosion in eight colors: light in a circle of 0.16 arcseconds, share of a star's light in that circle, magnitude, the page's magnitude |
| `lens.csv` | Images and magnification in each lens model, taken from `rebuilt.txt`, `jack.txt`, `small.json` and `models.txt` |
| `kinds.csv` | 66 observed supernovae and an average type Ia against the explosion, by two programs |
| `cut.py`, `dot.py`, `light.py`, `leftover.py`, `december.py` | The pictures, in this order: fetch, lay on each other, measure, look at 3.0 micrometers, draw. Need numpy, scipy, astropy and matplotlib |
| `rebuilt.py`, `refit.py`, `extras.py`, `jack.py`, `many.py`, `families.csv`, `small-galaxies.csv`, `refit.json` | The model of Furtak and others 2024 rebuilt, fitted again, with small galaxies added, and tested by leaving images out |
| `partner.py` | Looks for a second new light in January where the oldest lens model wants one. Output in `partner.txt` |
| `relics.py`, `again.py` | The search for all images in the RELICS models and in ours. The RELICS maps go into a folder `maps/` beside them |

## Method: the pictures

- **Pictures.** The public combined NIRCam pictures of GO 4573 (15 January 2024), GO 6882 (29 November 2025 and 3 December 2026) and GO 6796 (16 January 2026). GO 1567 (2023) wasn't used.
- **Laid on each other** by eight compact objects near the place, which agree to about 0.005 arcseconds. The second program used 26 to 49 objects, with 0.003 to 0.004.
- **Light.** Two star images at fixed places, the explosion's and the dot's, on a flat ground. The shape of a star is the explosion itself in January. The second program took the shape from real stars.
- **Errors** come from the same fit at random places around. Beside the picture's edge the second program found 6 to 8 nJy for December minus November, `light.py` prints 6. The page takes 7.
- **Limit.** Two errors above the measured value: 13 + 2 × 7 = 27 nJy, which is 27.8 magnitudes. The page's 39 nJy lie 3.8 errors above 13. Of 1,014 random places none came out at 39 or more. The fade of 2.7 compares F210M with January's F200W, so it takes the two neighboring colors as equally bright. On ordinary objects here they are (ratio 1.01).
- **The page's own way**, F210M minus F200W in a circle of 0.14 arcseconds, gives us 27.5 to 27.75 magnitudes. So its measurement can be repeated.
- **The edge.** In the F210M picture of November the explosion's place lies about 0.11 arcseconds from the edge, the dot about 0.21. The dot's middle is about five light-sensitive pixels from the detector's edge. The quality marks of that exposure (jw06882024001_10101_00003_nrcb2) are clean there. Four full exposures cover the place in F200W on that day.
- **A fault of the combined picture that doesn't hit the explosion.** In the F200W picture of January 2026 bright stars have 10 to 25 in 100 less light than in 2024 and 2025. The four single exposures (jw06796010002_02107, nrca3) show them unchanged, so the combining took it away. The explosion has 262 nJy within 4 pixels in the combined picture and 259 to 275 in the single ones.

## The hint at 3.0 micrometers

An early version of our fits held a rough value for F300M, 17 ± 8. We took a close look only after everything else was known, with no mark set before. So take it as a hint.

| | Explosion's place | Older dot |
|---|---|---|
| F300M, 3 December 2026 | 16.6 ± 4.0 nJy | 4.2 ± 4.0 |
| F277W, 29 November 2025 | 0.4 ± 2.8 | 7.2 ± 2.7 |
| F356W, 29 November 2025 | -0.7 ± 3.0 | 7.4 ± 2.9 |
| F300M minus the mean of the other two | 16.7 ± 3.9 | -3.1 ± 3.7 |

- Of 700 random places, galaxies included, 10 are as high in the last row. In the second program it was 18.2 ± 4.1, and 1 or 2 of about 1,350 empty places were as high.
- One point of light, placed freely, falls 0.04 arcseconds west of the explosion's place and 0.08 from the dot's. Of planted stars at the explosion's place 1 in 100 lands that far off, with 7 nJy from the dot beside them 15 in 100. Of planted stars at the dot's place 1 in 100 comes so near to the explosion. So the light isn't the dot's alone, and a little of the dot is probably in it.
- Light of the home galaxy's knot, 0.54 arcseconds away, doesn't explain it: of 396 places as far from 58 objects about as bright, none is as high.
- Each of the four exposures shows some light there: 16, 6, 13 and 13 nJy, each ± 4.
- Glowing gas that shines steadily inside F300M would also give about 9 nJy in F277W, which covers the same colors. That isn't seen, but it is only 2 to 3 errors away.
- What January foretells for December: most supernova templates that fit January's colors at redshift 2.4 to 3.1 would still have more light, 25 nJy and up in F210M. The fast fading ones (SN 1994I, SN 2007ru, SN 2009bb) go down to 6 to 10 there and to 4 to 10 in F300M. So 13 ± 7 and 17 ± 4 would suit a fast one.

## What the older dot may be

About 8 nJy at 1.2 to 1.5 and at 2.8 to 4.4 micrometers, about 23 in F200W, about 48 in F210M. A narrow bright line near 2.1 micrometers, as glowing gas makes it, would look like that. We didn't test it. A spectrum would show it.

## The explosion in January

Magnitudes 0.04 to 0.21 fainter than on the page, in seven colors. About 0.05 of it comes from our smaller reference circle. F115W is compared with January 2024 instead of November 2025.

In blue light (0.44 micrometers at the source) the page's range -17.4 to -19.0 goes from redshift 2.4 and 6 times magnified to redshift 3.1 and 3 times. In green light it is -17.9 to -19.2. Dust isn't corrected. Averages in blue light, each at its brightest day, from Richardson and others 2014: Ia -19.25, Ib -17.45, Ic -17.66. Single ones scatter by 0.5 (Ia) to 1.2.

## Method: the lens models

- **Images.** A place is sent back through the lens to its source. Then every place in the picture that comes from the same source is searched for with small triangles. A round lens with a known answer gives the right images.
- **Rebuilt.** The four big halos and 19 galaxies that Furtak and others print in their tables. The other 480 or so galaxies aren't printed. With the angles as the paper counts them the magnification is 3.0 to 3.2. (That is the first reading in `rebuilt.txt`.) All four readings give 2.65 to 4.17, each with one image. This model misses the paper's image places by about 6 arcseconds in the middle.
- **Fitted again** to the paper's 52 images of 20 families with known distance: 24 free numbers, twelve starts, ten of them end at nearly the same fit. Middle miss 0.6 arcseconds, 3 of 52 by more than 3. The second program, with its own choice of free numbers, gets 3.9 to 4.35 times.
- **Small galaxies.** 31 near the explosion, with 0.5 to 1.5 times their usual mass. Close to single small galaxies the model then has small lines of its own, 11 to 14 arcseconds north of the explosion.
- **How firm.** Leaving out one family after the other gives 3.3 to 3.5 times. Leaving out all images within 60 arcseconds gives 5.2. No image with a known distance lies closer than 19 arcseconds to the explosion.
- **The line along which close pairs appear** ("critical line") runs 23.5 to 25.9 arcseconds north of the explosion in our fit, 22.3 to 24.5 in the second program. In the two new studies it is 14 to 17, for redshift 10 (Allingham and others, Fig. 11) and 9 (Oguri and others, Fig. 1). For a nearer source it runs still farther away from the explosion. This speaks only against a close partner. A far image is excluded only by the search through the models.
- **Other distances.** The rebuilt model, the fitted one and glafic v3 keep one image from redshift 1.5 to 10, lenstool v1 never has fewer than three. In glafic v3 a second image would appear if the explosion lay 10 to 14 arcseconds nearer to the main galaxy.
- **RELICS lenstool v1** was fitted to six groups of images, five with known distance (so Furtak and others 2024). Its third image: 87 to 91 arcseconds west, 71 to 76 north, 1.8 to 1.9 times brighter, 386 to 439 years earlier. Its partner in the west would come 6 to 46 days later and be 0.8 to 0.9 times as bright, about 190 nJy in the circle that `partner.py` uses. In January minus November the highest value around those places is 18 nJy in F200W, 14 in F150W and 8 in F277W. A partner that had only just begun to shine, or not yet, would have been missed. We asked this at the end, with no mark set.

## Kinds

Seven colors of January, the limits of 29 November and 13 ± 7 nJy in December, against 66 supernovae from massive stars (templates of Vincenzi and others 2019) and an average type Ia (Hsiao and others 2007). Redshift (0.3 to 6), day, dust and brightness were free, and 7 in 100 was allowed for the templates. Nothing fits below redshift 2. "Fits" means a misfit below 1: chi square, the sum of squared misses in units of the error, below the number of points.

| | Without hydrogen (Ib, Ic, Ic-BL, IIb) | With hydrogen (II, IIn) |
|---|---|---|
| Any redshift | 14 of 37 | 8 of 29 |
| Redshift 2.4 to 3.1 | 9 of 37 | 0 of 29 |
| Second program, 2.4 to 3.1, 5 to 8 in 100 allowed | 9 to 13 | 0 or 1 |

The average type Ia fits best at redshift 3.2. There it is off by 0.20, 0.22 and 0.19 magnitudes in F115W, F150W and F200W. Single ones differ from the average by as much. So "fits" only means "not excluded".

## Numbers that can't be counted again from these files

| Number | Where it comes from |
|---|---|
| The second program's values | Written before its author opened the first ones. Only its results are here |
| 1,014 random places, 10 of 700 | Printed in `dot.txt` and `leftover.txt`. Running the programs gives them again |
| One free point at 3.0 micrometers (0.04 and 0.08 arcseconds), 396 places beside 58 objects, stars in single exposures, images at redshift 1.5 to 10 | Counted by a reader after the results were known, with a third program (for the rebuilt and the fitted model with the programs here). Only the results are here |
| 14 to 17 arcseconds in the new studies | Read off the printed figures by eye |
| 48.1 and 49.7 arcseconds, 27.41 magnitudes, redshift 2.4 to 3.1 | The page |
| 33.6 ± 3.4 arcseconds, both radii for redshift 2 | Furtak and others 2024 |
| 173 images of 58 sources, 209 images of 67 | Allingham and others, Oguri and others |
| 56 hours of spectra, 7 to 18 February 2027 | Webb's visit page for GO 6796, read on 30 December 2026: 22.15 + 22.19 + 11.79 hours |
| Knot 0.41 arcseconds east and 0.34 south, 0.54 away | The second program. The first has 0.46 and 0.35. Southeast in all seven colors |
| The fits to the 66 supernovae, the misses of type Ia, the forecast for December | Only the results are here. The templates are public, see below |

## Not shown

The redshift is the page's estimate, and lens, brightness and kind hang on it. We didn't repeat the page's reduction of the pictures or its estimate of the distance. The lens models of VENUS weren't public on 30 December 2026. They will be better than ours.

## Sources

- The explosion: Lance Skarada, https://skydex.org/macs0600-c01
- Pictures: NASA/ESA/CSA James Webb Space Telescope, NIRCam, programs GO 4573, GO 6796 and GO 6882 (VENUS), from the Mikulski Archive for Space Telescopes (MAST) at STScI
- L. J. Furtak and others 2024, https://arxiv.org/abs/2404.03286
- RELICS: D. Coe and others 2019, ApJ 884, 85. Models at https://archive.stsci.edu/missions/hlsp/relics/. On the lenstool models: C. Fox and others 2022, ApJ 928, 87
- J. F. V. Allingham and others 2026, https://arxiv.org/abs/2611.33142
- M. Oguri and others 2026, https://arxiv.org/abs/2611.08630
- D. Richardson and others 2014, https://arxiv.org/abs/1403.5755
- M. Vincenzi and others 2019, MNRAS 489, 5802. E. Y. Hsiao and others 2007, ApJ 663, 1187

AI agents of one model made and checked this. No astronomer has checked it.
