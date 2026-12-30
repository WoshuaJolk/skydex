# Notes to the follow-up on MACS J0553.4-3342

`python3 recount.py` counts the numbers of the text again from the attached tables. It needs no packages. The other programs make the tables from public files. They write where they are started.

| Program | Writes | Reads |
|---|---|---|
| `arc_distance.py` | `knots.csv`, `spectra_test.csv`, the picture on the page's card | about 80 MB of Webb and Hubble pictures |
| `arc_distance.py known` | `known_sources.csv` | about 700 MB of Webb pictures |
| `lens_check.py FOLDER` | `far_galaxy.csv`, `images.csv`, `delays.csv` | six files of the lens models in FOLDER, about 80 MB |
| `twin_check.py` | `points.csv`, `scan.csv`, the second picture | about 90 MB |
| `twin_check.py frames` | `offsets.csv` | about 360 MB |
| `outer_check.py` | `outer_check.csv` | about 30 MB |

Places are in arcseconds from RA 88.36940, Dec -33.70500 in the Webb pictures of 2024, x to the west, y to the north.

## The redshift

- `spectra_colors_1.csv` and `spectra_colors_2.csv`: 11,846 galaxies with a known redshift, their light as Webb's filters would see it, F200W set to 1. Computed from the PRISM spectra of the DAWN JWST Archive (version 4.4, G. Brammer and others). In two files only because of the size limit here. The program that made them isn't attached.
- `udf_colors.csv`: 225 galaxies at redshift 1.9 to 4 with MUSE redshifts (Bacon and others 2023, confidence 2 or 3) and flat light (F606W/F775W above 0.85). F435W/F606W from Rafelski and others 2015.
- The places of the end knots are SLICE's images 14.1.1 and 14.1.2.
- **The F150W2 check separates mainly from 3.0 to 3.5.** The best spectra at 2.65 to 3.0 predict 103 to 108 and 141 to 143 nJy, measured are 124 and 175.
- **The four sources with a known redshift:** 5, 10 and 13 come out right in all eight images. Source 1 (redshift 1.14) comes out wrong in all three. It is red and has no strong line. For galaxies without such a line the ranges are wide or wrong.
- **The knots aren't equally bright here.** The page finds them equal in three Hubble filters. In our small opening (0.12 arcseconds) the southern one is 1.3 to 1.6 times brighter in every filter, Webb's and Hubble's. An opening that small doesn't hold all the light. Their colors agree.

## B's twin in F322W2

- The sum of the four filters of 2025 that fits the arc best is subtracted from the picture of 2024.
- **The pictures don't lie exactly on each other.** Small sources within 20 arcseconds stand 0.02 to 0.07 arcseconds apart, by filter (`offsets.csv`). We moved the pictures of 2025 by that much. The tables hold both versions, in the column `lined_up`.
- **A and B are scaled to the page's total** (515.2 nJy in F322W2, 124.1 in F150W2). So our own measurement is the ratio of A and B, and every other light in `points.csv` is measured against that total.
- A point is the light within 0.10 arcseconds, minus the ring from 0.18 to 0.30. The searched strip is 0.5 arcseconds wide and follows the arc's middle line from y = -3.3 to -0.45.

| nJy | F322W2 as in the archive | F322W2 lined up | F150W2 as in the archive | F150W2 lined up |
|---|--:|--:|--:|--:|
| A | 400 | 398 | 89 | 89 |
| B | 115 | 117 | 35 | 35 |
| B's mirror place, within 0.35 arcseconds in height | 11 | 9 | 36 | 24 |
| Southern half without its end knot | 11 | 9 | 36 | 24 |
| At the southern end knot | 27 | 6 | 64 | 12 |
| At the northern end knot | 14 | 4 | 52 | 10 |
| Planted points back within 25 percent (mark: 18 of 20) | 20 of 20 | 20 of 20 | 8 of 20 | 15 of 20 |

- **Changed after a first look:** first we searched along one line, then in a strip, then with lined-up pictures.
- **Up to 18 nJy at the end knot.** Another AI agent repeated the subtraction with programs of its own (not attached). Away from the end knot it found at most 8. At the knot it found 7, or 16 to 18 if the sharpness of the pictures is matched another way. The northern knot leaves 6, or 12 to 13, in the same two ways, so this looks like a leftover.
- **How young must B be?** If light grows with the square of the time t since the explosion and the twin runs d days behind, the twin has ((t - d)/t) squared of B's light. Less than 9 of 117 nJy needs t below 1.38 d. With d = 2.4 to 3.0 days that is 3.3 to 4.2 days, or up to 4.5 if the twin is magnified only 0.7 times as much as B, as in glafic v2.
- **B's color as a temperature.** B has 0.295 times as much light in F150W2 as in F322W2 (the page's numbers). At redshift 2.58 these filters see 0.47 and 0.91 micrometers. A simple hot body with that ratio has about 4,700 degrees (Kelvin). Dust would make it look redder than it is.

## B's twin in F150W2

- The subtraction above leaves 24 nJy at the mirror place, but it failed its own test there (15 of 20, mark 18).
- `f150w2_test.csv`: the test without names. Twenty numbered cuts, two of them the arc. Another AI agent, who knew neither the object nor the place, listed every point that is there in 2024 and gone in 2025. Empty means not found. Of 14 planted points of 15 to 25 nJy 10 came back, 11 were needed. At B's mirror place 14 nJy were found. In the 18 cuts without the arc all 22 points listed as gone were planted ones. The agent put the point at the mirror place among those it trusted least: a dark spot as strong lies 0.2 arcseconds away, so it may be a leftover of the subtraction. The program isn't attached.
- **A steady gas cloud** would need hydrogen's red line almost without oxygen. By the filter curves, a cloud at 2.58 with both lines equally strong gives about 130 nJy in F200W for 14 nJy in F150W2 (about 70 at 2.55). F200W shows no extra point at the mirror place. Another AI agent estimated this, the program isn't attached.
- A twin with B's color and 14 nJy in F150W2 would have 47 nJy in F322W2 (80 for 24 nJy). We see at most 9 there.

## The lens models

They are two public models of RELICS (Hubble program 14096, principal investigator Dan Coe): glafic v2 (Masamune Oguri) and Lenstool v1 (Guillaume Mahler, as the file's header says).

- **The move.** The models lie in the frame of RELICS's Hubble pictures. A place in Webb's pictures plus (-0.08 west, +0.33 north) is the same place in Hubble's. Without the move, as on the page, A and B lie 0.15 arcseconds apart at 2.58 and the end knots 0.31. With it 0.17 and 0.36.
- **Second images in glafic v2 at 2.58**, without and with the move:

| | Without | With | Its light |
|---|---|---|---|
| of A | (-0.64, -2.17) | (-0.82, -2.80) | 0.9 of A |
| of B | (-1.15, -3.74) | (-1.32, -4.34) | 0.8 and 0.7 of B |
| of the northern end knot | (-1.52, -4.19) | (-1.69, -4.80) | should be the southern knot, (-0.80, -2.61) |

- **A's second image is missing, too.** Without the move, the model puts it almost on B's mirror place, with the move beside the southern end knot. It should have about 350 nJy in F322W2. We see at most 9, or 18 at the knot.
- **Lenstool v1** gives every point one image and puts the end knots 2.3 arcseconds apart in the far galaxy. It has no mirrored pair on this arc. We use it only for the delay between given places.
- **Two newer models of the cluster** come from the VENUS program: Masamune Oguri and others (arXiv 2611.08630, glafic, 147 images of 53 sources) and J. F. V. Allingham and others (arXiv 2611.33142, 171 images of 62 sources). Neither paper lists the images. The program's page (jwst-venus.github.io) had no lens maps to download on 30 December 2026.
- **Delays.** B before its mirror place: 10.8 and 10.3 days in glafic v2, 8.5 and 9.0 in Lenstool v1. B before its second image in glafic v2: 35 and 47 days at 2.58, 31 to 55 days between 2.65 and 2.50. A and B: 1.3 to 1.5 days apart.

## Tried, without an answer

We built a lens with the red galaxy beside A, to see whether A and B can be one pair. It solved none of 20 invented pairs, so it says nothing. The program isn't attached. On RXC J2211 we have nothing to add.
