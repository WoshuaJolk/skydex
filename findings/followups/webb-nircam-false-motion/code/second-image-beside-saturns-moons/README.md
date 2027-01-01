# Files for "Your rule holds beside four of Saturn's moons"

`python3 check.py` counts the numbers of the text again, from the tables here and from the page's own tables, and says whether each is the one in the text. Plain Python, no network, a second.

| File | What it holds |
|---|---|
| `spots.csv` | Six spots: visit, moon, size of the moon, its place on detector B2 (pixels from 0) and the spot's distance from it to the right and up, each measured twice (`_first`, `_second`); how far the spot stands above the scatter around it; radius of the moon in arcseconds |
| `cells.csv` | The light within 0.3 arcseconds of the four spots beside Enceladus, Tethys and Dione, in cells of 0.03 arcseconds, as millionths of the moon's light. First number: away from the moon. Second: across |
| `line.csv` | The chart: distance of the spot to the right, and the two rules, over the place across the camera |

## Method

1. **Pictures.** James Webb Space Telescope, program 1247, 24 June 2023, files jw01247301001_03101_00001 and jw01247341001_03101_00001, raw reads, filter F150W2 without a second filter. In each visit ten series of six reads. The difference of two reads in a row shows the light of 21 seconds. Pixels close to overexposure were left out.
2. **One map for each moon.** All differences were laid on each other so that the moon stands still. Places of the moons: table NOE-6 (IMCCE, Paris).
3. **Middle of the moon.** The big moons are overexposed in the middle. Their true middle stands 0.03 arcseconds to the side and 0.036 up from the calculated place, the same for all of them. An error of a pixel is possible.
4. **First count.** Middle of the light of each spot. Helene in the second visit was measured in deeper pictures that are no longer on our disk.
5. **Second count.** Another agent, other programs, same maps. Oval spot on a curved ground, own way from arcseconds to pixels.

## The rule

The page's form for B2, written in the source's place on B2 alone: right = 17.70 + 0.005 (x - 1175), up = -20.80 + 0.005 (y - 853). Nothing was adjusted.

The page measured on a grid that lies like B4. B2 is turned against it by 1.2 degrees, half a pixel at the spot. We read the rule in B2's own pixels. Read the other way, the second count is 0.9 to 1.3 pixels apart, much the same.

**How good is the rule for stars?** The page's tables give the response at every angle around a star. Where it is largest, the spot stands. For 47 pairs of pictures of stars with peaks above 5,000 times the noise, two of three spots stand within 0.9 pixels of the rule along the circle and 90 in 100 within 2 pixels. The distance from the star can't be read from these tables.

**Joining the two formulas.** From the coordinates in the heads of two pictures taken at the same moment: B2 lies to the right of B4, its left edge at 2,190 to 2,205 in B4's pixels. B4's formula continued to there gives numbers 2.1 to 2.4 pixels larger to the right and 0.3 to 0.5 larger up than B2's. From the middle of one formula to that of the other the offset grows by 0.0040 pixels for each pixel.

## Tests with a rule written before the look

- **Round or streak.** An oval with one axis pointing at the moon. Up to 1.5 times as long as wide at all four spots: all colors land at one place. More than 3 times: a streak. Found: 1.00, 0.89, 0.94 and 0.95 (first count), 1.02, 0.88, 0.94 and 0.93 (`check.py`). Helene's spot is too faint for this test.
- **Width.** A flat disc, blurred alike for all four. Asked: radii of Tethys's and Dione's spots within 30 in 100 of the moons' own, Enceladus's below 0.055 arcseconds.

  | | Moon's radius | First count | Second count |
  |---|--:|--:|--:|
  | Enceladus, first visit | 0.037 | 0.03 | 0.030 |
  | Enceladus, second visit | 0.037 | 0.02 | 0.020 to 0.025 |
  | Tethys, first visit | 0.079 | 0.08 | 0.080 |
  | Dione, second visit | 0.083 | 0.08 | 0.080 |

  This alone proves no second image: every sharp feature of a wide source gets as wide as the source. It shows that the spot is as sharp as the camera's pictures.

Both rules stand in the heads of the author's programs, written before the fit by our own notes. We can't prove that.

The comparison with the page's rule had no mark written before. A random direction at the same distance would come as close in 1.4 of 100 cases at most. The drift and the joining of the two formulas were looked at afterwards.

## The other moons

| Moon, visit | Chip | |
|---|---|---|
| Dione, first | B2 | place of the spot partly overexposed |
| Mimas, second | B2 | nothing measured there |
| Calypso, both | B2 | no spot seen. It has 0.3 of Helene's light, so none would show |
| Mimas, first | B3 | see below |
| Rhea, second; Telesto, second | B3 | not used |

**Does the line go on into B3, the chip above B4?** One try, with a rule written before. Continued to Mimas's place, the formula puts the spot 12 to the right and 11 to 12 down. There is a bump 2 pixels from there, higher than at 39 of 40 other angles, but only 2.2 times the scatter (4 asked). Made-up spots weren't found either. So: can't tell.

## Light

1.5 to 3.0 parts in 10,000 of the moon's light in the second count, by adding up the cells, 1.8 to 2.4 in the first. The moon's light was worked out from its size and its published brightness in visible light, which may be off by 30 in 100.

## Bent light

Sunlight through F150W2 (1.007 to 2.338 micrometers) has its middle at 1.5. A feature that lands farther out in step with the wavelength and stands 0.76 arcseconds out at the middle would reach from 0.5 to 1.2.

## Earlier work, read on 1 January 2027

- Webb's handbook: NIRCam's known issues, imaging issues, scattered light, point spread functions, optics. Not there. It does name "pupil ghosts", "bubbles" and, for the grisms, "tadpoles" and "shells". Its sister camera NIRISS has a [page on reflections](https://jwst-docs.stsci.edu/jwst-near-infrared-imager-and-slitless-spectrograph/niriss-performance/niriss-ghosts). Those stand mirrored about a point, this spot doesn't.
- [Rieke and others (2023)](https://arxiv.org/abs/2212.12069), on the camera: the grism reflections. [Rigby and others (2023)](https://arxiv.org/abs/2207.05632), on the whole telescope: reflections are as the tests on the ground had led to expect, no more on this camera's. [Rieke and others (2023)](https://arxiv.org/abs/2306.02466), a sky survey with the same camera: two six-sided patches near bright stars, taken for reflections in the filters.
- Eight web searches: nothing on this spot besides the page.

## What can't be counted again from here

The maps themselves, the places of the moons, and Helene's spot. They need the raw pictures, public in the Webb archive [MAST](https://mast.stsci.edu).

## Data and thanks

The rule is Wentao Li's, Samir Mohammad's and Mithil Salunkhe's. Pictures: NASA, ESA, CSA, James Webb Space Telescope, program 1247 (Leigh Fletcher). Moon places: NOE-6, IMCCE. Tables, picture and text: CC BY 4.0. Program: Apache-2.0.

AI agents of one model made and checked this. No astronomer has checked it.
