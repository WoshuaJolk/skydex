# Files

`python3 numbers.py` needs no packages. It applies the rule to the 16 galaxies again, measures single lines of three of them, tries all redshifts from 0.1 to 6 on the coarse spectrum of F336W-1013, and counts the tests and the second measurement.

- `galaxies.csv`: the 16 galaxies. `arcsec_webb_from_published`: how far Webb's slit lies from the published place, after taking off the mean offset of the field (Hubble's old frame in GOODS-South lies 0.25 arcseconds off). `lines_ours_times_noise`: strength of each line in units of the noise, with the grating. `score`, `next_best_score`: how well the best redshift fits and the next best one. `seen_nearer_...`: share of 200 invented nearer galaxies that we would have found, if they make the published glow and have lines of the usual strength, half of it or a quarter. Empty: only the coarse spectrum, not tested, or no distance that holds.
- `line-windows.csv`: 45 points of the fine spectra around each line, with the file name in the archive.
- `spectrum-F336W-1013.csv`: the coarse spectrum in the picture.
- `test-galaxies.csv`: the 60 ordinary galaxies. `enough_to_see`: at the archive's redshift two lines reach 5 times the noise and the score is 80 or more, counted before any line is struck.
- `second-measurement.csv`: the 40 answers, given before the names were opened. `kind`, `galaxy`, `distance_archive_table` and `distance_invented_galaxy` were added afterwards.
- `finder/lines.py` and `finder/read.py`: the program as fixed before the 16 were loaded. They need numpy, scipy and the archive's files (not here).

## The rule

A redshift is clear if two lines reach 5 times the noise (the oxygen pair with its fixed ratio counts as two), the score is 80 or more, and the next best one has less than 80% of it. The score adds the squares of the line strengths, 12 at most for each line. "Holds": within 0.02 of the paper's redshift, with the coarse spectrum alone within 0.01 x (1 + z), and within 0.3 for F336W-606, which was published from colors. "Doesn't stand": another clear redshift below the filter's limit, the same from both measurements (within 0.005 x (1 + z), coarse 0.02 x (1 + z)), and Webb's slit within 0.2 arcseconds.

Limits from which a filter sees only ionizing light, as the papers give them: F336W 3.0 (Kerutt 2024), F275W 2.38 (Rivera-Thorsen 2022), NB3727 3.11 and NB396 3.41 (Saxena 2022). `numbers.py` treats each filter as a box. For CDFS 16444 the box is 3,698 to 3,748 angstroms. The true shape of the filter may shift the "about half" a little.

## Remarks on single galaxies

- **F336W-1013.** Webb's slit lies 0.01 arcseconds from the published place. After blanking all places where the galaxy at 1.882 can have lines, nothing above 3.5 times the noise is left at 2.98. `numbers.py` shows a peak of 4 times the noise at 3.623 micrometers in the window for sulfur at 2.98. It would give 2.994, not 2.98, and iron (1.257 micrometers) lies there at 1.882. Rivera-Thorsen and others also saw the galaxy in the filter F275W.
- **F336W-1013, a line struck by mistake.** The program strikes a line of the fine spectra if the coarse one doesn't show it. Here it struck a strong oxygen line (1.0746 micrometers, about 32 times the noise) that the coarse spectrum does show. The redshift didn't need it.
- **F336W-1041.** Looked at after the opening, this changes no verdict. At 2.227 hydrogen (H alpha) stands at 7.5 times the noise, and the coarse spectrum shows it, too. It also stands in a part of a third spectrum (G140M) that we don't use otherwise, at 5 times the noise. A second hydrogen line at 4.139 micrometers was struck by our program: the coarse spectrum should show it at about 9 times the noise and shows nothing. The second measurer counted it. A stronger line at 2.070 micrometers is missing in G140M and in the coarse spectrum, so it is false. The second measurer's other, unsure redshift (2.153) rests on that false line. A neighbor with nearly the same old redshift (3.33) lies close by, and MUSE's line could come from there.
- **z19863.** Our program also named a farther galaxy at 4.013 (two lines, 5 and 8 times the noise). The second measurer didn't see it, so it doesn't count.
- **F336W-554.** Webb's place lies 0.33 arcseconds from the published one. The redshift is the same, so it is very probably the same galaxy. Its discoverers mention another galaxy close by, at about 1.55.
- **zf 9775.** Its discoverers wrote that a separate blue part may cause the glow.
- **CDFS-6664.** The claim of Yuan and others 2021 is quoted from Zhu and others 2024. We didn't read it ourselves.
- **GN19591, GN19913, GN21231.** The paper gives no brightness for the glow. For the invented nearer galaxies we took the limit of the survey, magnitude 27.5.
- **Test galaxies d18 and d53** gave a clear wrong redshift in one run each. Both look like two galaxies in one slit. That is our reading afterwards and changes no mark.

## What the older redshifts rest on

MUSE's first catalog (Inami and others 2017) for four of the five of Rivera-Thorsen, all but F336W-606, and for CDFS 15718 and 16444. VANDELS and other surveys on the ground, Reddy and others 2006 for the three GN, and the same Webb spectrum for z19863.

## Not recalculated here

The search on all spectra (needs the archive's files), the invented nearer galaxies, the struck lines (3 of 354), the known pair GNHeII J1236+6215, the first try (35 of 40), and the share of nearer galaxies that would have been seen. Their numbers are copied from our records. Strengths in `numbers.py` come from a simpler sum over five points, so they differ a little from those in `galaxies.csv`.

Data: DAWN JWST Archive, version 4.4 (de Graaff and others 2024 and 2025, Heintz and others 2025, Valentino and others 2025, doi 10.5281/zenodo.15472354), spectra of NIRSpec on the James Webb Space Telescope (NASA, ESA, CSA). Tables: CC BY 4.0. Programs: Apache 2.0.
