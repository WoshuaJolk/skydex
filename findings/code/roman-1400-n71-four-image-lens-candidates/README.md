# Four-image lens candidates in Roman program 1400

`python3 verify.py` recomputes the quoted fit and control numbers from the tables here. It needs numpy and scipy.

## Method

1. Galaxies in the public level 3 images of program 1400 (97 square degrees, 0.055 arcsec pixels) were ranked by four small neural networks.
2. An AI model (Claude) graded pictures of the high-ranked ones: no, weak, possible or strong. Hidden among them were published lens candidates, ordinary galaxies and repeats. Grades were saved before the key was opened.
3. For the four systems here, the smooth light of the galaxy was fitted and subtracted, and the peak of each of the four images was measured.
4. One singular isothermal ellipse centered on the galaxy, with no external shear, was fitted to the four positions. Eight measured numbers minus five free ones leaves three. A weak prior keeps the axis ratio near 0.8 +- 0.2.
5. The miss is the rms over the eight coordinates. "Miss / ring" divides it by the average distance of the images from the galaxy.

## Files

- `candidates.csv`: angles run from west to north. Redshifts are photometric estimates with 68% ranges (Legacy Surveys DR10).
- `image_positions.csv`: arcsec from the galaxy, x to the west and y to the north.
- `proven_lenses_castles.csv`: four-image CASTLES lenses with one listed galaxy and all images within 3 arcsec of it.
- `review_counts.csv`: only the controls. 147 pictures of published candidates show 91 different systems.
- `n71_arc_color.csv`: arc light over galaxy light in each Legacy Survey band, divided by the same ratio in Roman F158. Above 1 in g means bluer than the galaxy.
- `misses.csv`: the chart. Written by `verify.py --write`.

## Limits

- No spectra. The redshifts of the front galaxies are estimates, and the distances of the images are not known.
- The reviewer was an AI model. No astronomer has checked the four yet.
- Four spots in a galaxy can fit a lens model by chance, and ring galaxies can pass the test.
- The review also flagged other candidates. They are not part of this entry.

## Checks for earlier reports, 31 December 2026

- SIMBAD and NED within 25 arcsec: no lens at any of the four. The same searches do return a known lens (SDSS J0946+1006).
- Skydex: no position within 25 arcsec in the text and tables of all posts.
- 73,037 positions from published lens lists, among them lenscat, SuGOHI, Euclid DR1, DESI and arXiv:2612.29317. The nearest is 271 arcsec from N45.
- arXiv:2612.33956: its fields lie elsewhere on the sky. Its full table was not compared.
- OpenAlex: no paper found with the names of the four.
- Not done: VizieR (did not answer).

## Acknowledgements

This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555. The observations are associated with program 1400.

The Legacy Surveys (legacysurvey.org) provided the ground images and the redshift estimates, the latter through the Astro Data Lab at NSF NOIRLab. Positions of the proven lenses are from the CASTLES survey (C. S. Kochanek, E. E. Falco, C. Impey, J. Lehar, B. McLeod, H.-W. Rix).
