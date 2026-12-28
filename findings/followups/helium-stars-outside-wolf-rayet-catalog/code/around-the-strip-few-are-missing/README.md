# Files

`python3 recount.py` recounts the numbers of the follow-up from the two tables. It needs no packages and takes a few seconds. It stops with an error if something doesn't fit.

- `stars.csv`: 213 stars. `group`: "known" are the 157 Wolf-Rayet stars around the strip from Paul Crowther's catalog (version 1.36), brighter than magnitude 10 at 4.6 micrometers. "question" are the three stars with the usual colors that showed helium, of 334 tested. "ESA" are 53 stars that ESA's program for stars with bright lines calls Wolf-Rayet stars and the catalog lacks. These were taken down to magnitude 11 and up to 7 degrees from the middle of the Milky Way. The word "ESA" stands for the class in Gaia's fourth release (Frémat and others 2026).
  - `ra`, `dec`, `l`, `b`: place in degrees. `W2`: magnitude at 4.6 micrometers. `part`: "faint" is magnitude 8 or fainter at 3.4 micrometers, where both helium lines could be asked for. "bright" stars burn out at 3.09, so only the line at 4.763 counts there.
  - `usual_colors`: 1 if the colors (2MASS and WISE, dust taken out) fit known Wolf-Rayet stars at least 33 times better than the crowd.
  - `word`: "clear" means helium by the rule of the parent entry. The others are hint, none, can't tell, not judged (with the reason in `why_not`).
  - `extra_4.763`, `extra_3.09`: extra light as a share of the light beside the line, each with its error. `clear_again`: the second measurement without names by another program.
  - `among_the_122`: the star is one of the parent entry, whose name is used here. `ESA_class`: wN is the nitrogen kind, wC the carbon kind. `ESA_flag`: 0 is the surest, 4 the least sure. `Badul_list`: where the star stands in Adhir Badul's lists of December 2026 (https://zenodo.org/records/25295652). `Crowther_Smith`: the name in Crowther and Smith's paper (arXiv 2609.28640). These five stars are kept apart in the counts.
- `counts.csv`: how many stars of each group were tested, could be judged and showed helium.

**What the program can't recount:** the measuring in the pictures, the choice of the 334 stars by color, and the comparison with the inner strip (46 of 187 stars there, 3 of 247 here).

**The first try of the second program** missed its test on planted stars. Two numbers of its error were mended, and it passed with fresh planted stars before a real one was measured.

**What was fixed before.** Rules and marks were fixed on 27 December 2026, before the light of any star here was read. The 334 stars were opened once, on 28 December. The split by ESA's flag was planned, too. The comparison with the inner strip came afterwards.

**Badul's own look with SPHEREx** (16 December 2026, file `ELSWR_v2_spherex_line_table.csv` of the same record) has 0.773 at 3.09 and 0.889 at 4.76 micrometers for G092.8698+02.8370, there called T2. We have 0.802 and 0.870. It also has 1.229 and 1.097 for G346.7521-01.1140, one of the 122, there called T1, with a warning that a star as bright, 10 arcseconds away, blends in, so that the lines beyond 2 micrometers are less secure. We have 1.186 and 0.873 in the parent entry. We give Badul's values without errors, because by Badul's own note the errors there leave out the uncertainty of the light beside the line.

Data: SPHEREx (NASA/JPL-Caltech), AllWISE, 2MASS, Gaia (ESA). Tables, program and map: CC BY 4.0.
