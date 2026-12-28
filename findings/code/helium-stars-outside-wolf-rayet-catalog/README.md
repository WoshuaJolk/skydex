# Files

`python3 numbers.py` applies the rule to the values in `stars.csv` and recounts what can be recounted. It needs no packages. It doesn't repeat the measuring in the pictures, the tests on comparison stars, the measurements without names or the reading of the spectra.

- `stars.csv`: all 2,209 tested stars (names of Spitzer's list GLIMPSE, places J2000 in degrees). `m36`: magnitude at 3.6 micrometers. `score`: how much better the colors fit known Wolf-Rayet stars than the crowd (natural logarithm, so 2 means 7 times better). `at_4.763`, `at_3.09`, `hydrogen` (2.63 micrometers) and `at_3.28` (carbon): extra light as a share of the light beside the line, each followed by its error. `pictures`, `visits`: in the line window. `word`: clear, hint, none, can't tell, not judged (with the reason in `why_not`).
- `candidates.csv`: the 122. `round`, `second_word`: the second measurement without names (round 1 is shown with its second run). `carbon_2.08`: the third detector. `lists`: what other lists say at this place. `real_spectrum`: what a real spectrum shows, for seven stars. Two are Graham Kanarek's finds (thesis of 2017, https://doi.org/10.7916/D8N87B9H, tables 3.3 and 3.7, figures 3.6 and 3.7), two are Sloan spectra, three were taken in Hawaii in June 2017 for Jon Mauerhan's program 2017A080 and read by us (follow-up "three-seen-from-hawaii-are-wolf-rayet-stars"). The colon in "WC5:" and "WC6:" is the thesis's own and means up to two steps of doubt. `neighbors_light`: light of neighbors compared with the star.
- `spectrum-*.csv`: wavelength in vacuum (nanometers), light and error of the two Sloan spectra, in units of the middle of the spectrum. Sloan's files: release 20, `spec-031595-60130-27021599094353959.fits` and `spec-100461-60485-27021598838850426.fits`. Sloan's own list marks the first star's field that night as "bad". The lines are 24 and 83 times their error, so nothing hangs on it.

**What the program can't recount.** The rule also asks that the light at 4.763 stays above 7 percent without any single picture. That needs the single pictures. The range for the number of all unlisted stars (99 to 182) came from 200,000 draws that also take off stars that may be false. The short version here gives about 105 to 185.

**How the two Sloan spectra were judged.** At least two wide bright lines of helium, nitrogen or carbon, each wider than 700 km/s at half height, within 1,000 km/s of its place and at least 5 times its error. At least one of them must be He II 468.6, 541.2 or 1012.4 nm, C IV 580.8 or N IV 711.6 nm. This was fixed before a file was opened. The control stars were WR 77b, WR 77n, WR 77sb and three ordinary stars.

**The first run of the second measurement.** Of 40 stars it found 30 again, two fewer than needed. After a fault was mended it found 32. So the other 82 stars went to another agent with another program, with marks fixed before. Of its seven misses six came from single spoiled pictures at 3.09 micrometers.

**Gaia-HELIX** (Malhotra and others 2026, table J/A+A/714/A90 at VizieR's copy at Harvard). We asked it on 28 December 2026 for all 122 places, within 3 arcseconds. Only G326.6088-00.4383 stands in the table, which also holds stars that its authors didn't count as likely hydrogen stars, and it is marked as one of these. As a check we asked for 253 known Wolf-Rayet stars: 30 are in the table, and 18 of them carry the label Wolf-Rayet.

**Not reached:** SIMBAD, which was down on 27 December 2026.

**What lists say.** 15 of the 122 are called young and 17 slowly changing or "long-period variable" (12 and 14 percent). Of 149 known Wolf-Rayet stars that pass the rule 14 and 14 percent are. So these words don't speak against a star. Two are listed as close pairs, with circles of 3.97 and 19.9 days. None is in a list of planetary nebulae.

Data: SPHEREx (NASA/JPL-Caltech), Spitzer GLIMPSE, 2MASS, AllWISE, Sloan Digital Sky Survey V, Gaia (ESA). Tables and programs: CC BY 4.0.

The two spectra are from the Sloan Digital Sky Survey V, release 20 (www.sdss.org). Funding for SDSS-V has been provided by the Alfred P. Sloan Foundation, the Heising-Simons Foundation, the National Science Foundation and the participating institutions.
