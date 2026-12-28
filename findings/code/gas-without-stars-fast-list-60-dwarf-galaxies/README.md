# Tables and programs for the entry on gas without stars

`python3 numbers.py` counts the numbers of the page again from the tables here. It needs only the standard library.

| File | What it holds |
|---|---|
| dwarfs.csv | The 60 dwarf galaxies that stand in none of the lists we asked. `arcsec_from_radio_place`: distance from the place in FASHI DR2. `how`: why gas and galaxy belong together. Brightness g and r as measured in an opening on the Legacy Survey pictures, dust of our galaxy not taken out. `log_gas`, `log_stars`: tens logarithm of the mass in suns |
| known.csv | 25 more dwarfs at such signals that others had listed, with the list |
| fields.csv | All 82 places. `alone`: no bright galaxy at that speed within 200 kiloparsecs, no stronger gas within 15 arcminutes. `found_at_a_known_galaxy`: integration area of exactly 3.5 by 3.5 arcminutes; these 11 are counted out. Answers: G a galaxy, E empty, U can't decide, N no picture. `picture_limit_g_mag_arcsec2`: how faint the picture goes (3 errors, boxes of 10 arcseconds) |
| tests_first_reader.csv, tests_second_reader.csv, third_reader.csv | The test pictures of the three readers with their answers: known dwarfs, known clouds, random sky, invented dwarfs, and places another team (Nazarova and others 2026) had found empty |
| test_of_the_lists.csv | 45 dwarfs that have a name, and which list recognized them |
| READ.md | What the readers were told |
| load.py | Makes the pictures for the readers, from the Legacy Surveys' own numbers |
| guided.py | Counts the entries of FASHI DR2 with an area of 3.5 by 3.5 arcminutes, their distance from HECATE galaxies, how many of Wentao Li's entries near a galaxy have this area, how many of the 60 dwarfs were probably looked for at that galaxy, and the share of such entries by distance from the galactic plane |

**Not recalculated by numbers.py:** the counts of guided.py (it needs the tables of FASHI DR2 and HECATE as fashi_dr2.csv and hecate.csv in this folder, both public, and two tables of the Skydex entry fashi-alfalfa-position-dependence, by Wentao Li), the comparison with the tables of Brian McCallion (10.5281/zenodo.23173038), Paul Barbaste (10.5281/zenodo.24118368) and David Jiménez Alba (10.5281/zenodo.25465403), the brightnesses, the mass at which half of the invented dwarfs were found (450,000 suns, between 350,000 and 630,000), and the look at spectra.

**Far distances from DESI.** For two dwarfs of known.csv (our fields G050 and G115) DESI gives a clean far distance, although their spectra show hydrogen light at the speed of the gas. So a "far" value doesn't rule out a near dwarf.
