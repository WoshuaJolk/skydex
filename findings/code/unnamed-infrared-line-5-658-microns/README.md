# The infrared line at 5.658 micrometers: files

`python3 numbers.py` measures the line again in two public spectra and recalculates two of the amounts. It needs Python 3, nothing else, and takes less than a second. Its fit is simpler than the study's, so its numbers differ a little. The study's own numbers stand in brackets in the printout, and the entry quotes those.

**ic418_spectrum.csv** (548 rows): the spectrum of the nebula IC 418 from 5.30 to 5.74 micrometers, with the motion of the nebula taken out. The brightness has an arbitrary scale. It comes from our study of SMP LMC 058. There the wavelengths had been stretched by a secret factor for a helper. The key (0.99106316) takes that out again. The graph shows the part from 5.571 to 5.7245, divided by the smooth light beside the line. The faint bump at 5.581 is another line, not helium's at 5.583.

**smp_lmc_058_spectrum.csv** (576 rows): from the same study, unchanged. Three runs of 4 and 5 June 2022, smooth light taken off, in millijansky.

**nebulae.csv**: the table of the entry with some more columns. All values are copied from our studies. "Sun = 1" means as much germanium as in the Sun. Only germanium that has lost one electron is counted.

**The figure.** `six-nebulae.webp` is our own chart.

**The place** in the entry (81.8675, -12.6973) is where the telescope pointed for IC 418, from the head of its file. Nothing was measured with it.

**Taken from our studies, not recalculated here:**
- the line in the Ring Nebula, NGC 6644, Tc 1, NGC 7027 and the Orion Bar, and everything about the two camera settings
- the maps of NGC 7027 and what the line follows there
- the factor 0.058, the most that helium's line can have of its sister line, from other helium lines in NGC 6302
- the amounts of germanium against hydrogen, and against argon in the Ring Nebula
- the outcomes in the entry's table of tests and in the tables below, the measurements without names, and the count of 257 kinds of atoms

## Tests that are not in the entry's table

| Test | Mark | Outcome |
|---|---|---|
| Orion Bar: known lines must not fade like afterglow | at most 1 in 20 | passed: 0 of 19. Another 15 can't be judged |
| Orion Bar: known afterglows must fade | if bright enough | passed: 5 of 6, the sixth is too weak |
| Orion Bar: five known lines at their right places | within 25 km/s | passed: at most 16 km/s off |
| Other nebulae: does the line fade from the first to the last exposure? | stays above 0.8 | passed in the Ring Nebula, 1.17 +/- 0.09. IC 418: 1.39 +/- 0.34, hydrogen 1.10 |
| Is helium the main cause? Not if its sister line at 5.583 is weaker than ours | weaker | weaker in IC 418, the Ring Nebula, Tc 1 and the Orion Bar. Stronger in NGC 6644 and NGC 6302, where helium can give at most 20 and 35 percent |
| Count of 257 kinds of atoms: known lines get their right names | none | 10 of 10 in IC 418, 25 of 31 in three nebulae, none wrong. Not independent: one limit was set after seeing this |
| The same count: random places that get a possible name | at most 20 percent | passed: 15.7 percent |
| SMP LMC 058: the two unopened runs agree | within 2.5 errors | passed: 0.6 |
| SMP LMC 058: the line is left after helium is taken off | 5 times the noise | passed: 12.0 |
| SMP LMC 058: not from the empty sky | less than half as strong beside the nebula | passed: 0.10 +/- 0.10 of the line |
| SMP LMC 058: not from one lucky exposure | 3 times the noise without any one of ten | passed: at least 8.7 |
| SMP LMC 058: other peaks without a name | at most one | passed: none in about 420 places |
| NGC 7027: known lines get the right word when their own map is left out | none | nine of nine, in both visits. Argon can't be tested this way |

## The map of NGC 7027

How well the map of our line agrees with the maps of known lines, in two visits (2023 and 2022). 1 is the same picture, 0 is nothing in common.

| Line of | 2023 | 2022 |
|---|---|---|
| Argon, one electron missing | 0.93 | 0.94 |
| Sodium, two missing | 0.88 | 0.86 |
| Hydrogen, two lines | 0.72 and 0.73 | 0.67 and 0.65 |
| Hydrogen molecules, two lines | 0.68 and 0.57 | 0.61 and 0.55 |
| Helium, two missing | 0.42 | 0.29 |
| Magnesium, four missing | 0.29 | 0.14 |
| Iron, one missing | 0.15 | 0.23 |
| Nickel, one missing | -0.23 | -0.05 |

- Our rule gives the word "edge of the hot gas" in both visits. That word hangs on sodium alone. Without sodium the same rule says "can't tell". That argon fits best doesn't depend on it.
- A helper who sorted 13 maps without names put our line together with argon and sodium and nothing else. With a stricter limit the line stands alone.
- The two visits share one camera, so their agreement rules out noise and not a fault of the camera.
- The rule failed its rehearsal in the Ring Nebula and in IC 418, so those maps don't count.

## The amount of germanium

| Nebula | Against hydrogen, the Sun = 1 | Against argon, the Sun = 1 |
|---|---|---|
| IC 418 | 0.11 | 0.5 to 1.2 |
| Ring Nebula, position 1 | 0.55 | 1.2 to 2.9 |
| Ring Nebula, position 2 | 0.41 | 1.3 to 3.2 |
| NGC 7027 | 0.7 to 1.1 | 4 to 21 |
| Orion Bar | about 0.06 | not worked out |

- Nobody has published how easily electrons excite this line. Astronomers give that as a number, the collision strength. The entry calls it the excitation number. We guess 6 against hydrogen and 4 to 10 against argon. In thin gas, as in IC 418 and the Ring Nebula, the amounts rest on this guess.
- Gas as dense as that of NGC 7027 limits how strong the line can get, however large that number is. `numbers.py` takes 19,000 to 186,000 electrons in a cubic centimeter (Zhang and others 2005, arXiv:astro-ph/0507155, Table 5), 8,000 to 16,000 degrees, 4 to 16 for germanium and 2.2 to 3.8 for argon. That gives 3.6 to 20.8 times the Sun's share.
- Why 4 to 16? Three atoms with the same outer electrons have published numbers: 4.9 (bromine), 7.7 (selenium), 12.3 (krypton). 16 is the highest plus its error of 30 percent. Sources: bromine, Madonna and others 2018, ApJ 861, L8. Selenium, K. Butler 2005, private communication, in the public data of the program PyNeb. Krypton, Sterling and others 2017, ApJ 840, 80.
- The density counts, too:

| Electrons in a cubic centimeter | Least share, numbers up to 16 | Least share, any number at all |
|---|---|---|
| 19,000 | 3.6 | 0.8 |
| 48,000 | 4.5 | 1.9 |
| 186,000 | 7.9 | 5.8 |

- We can't choose one density. Iron and silicon that have lost two electrons live in argon's gas, and so does oxygen that has lost one. Oxygen gives 48,000, silicon 35,000. Iron alone gives 19,000, 32,000 and 186,000, from three pairs of its lines, so the thinnest value rests on one pair.
- The count of 257 kinds of atoms gives 0.45 for IC 418 and 5 for NGC 7027. It treats all atoms alike, with 10 for germanium and one density for each nebula. The other elements that fit the wavelength need at least 1,200 times the Sun's share in IC 418 (praseodymium) and 32,000 times in NGC 7027 (samarium that has lost three electrons).
- Argon that has lost one electron lives where light has 15.8 to 27.6 electronvolts, germanium that has lost one between 7.9 and 15.9. So the true share is larger than the numbers against argon. By how much, we haven't worked out.
- If the line of NGC 7027 came from the cool shell instead, that would need a very large amount of warm gas.

**How exact is a strength?** For IC 418 we give 0.385 of hydrogen's line. A helper got 0.446 from the same spectrum. Our program gives both lines one width, 88 km/s. With their own widths (90 for our line, 82 for hydrogen) it is 0.41 to 0.43. The rest is how the background under hydrogen's line is drawn. So the errors in the entry are noise only.

**Credits.** James Webb Space Telescope, instrument MIRI (NASA, ESA, CSA, STScI), public files of programs 8387 (IC 418), 1049 (SMP LMC 058), 4489 and 1523 (NGC 7027), 1558 (Ring Nebula) and others. The line was first printed by Van De Putte and others (2024, arXiv:2404.03111). The measuring here was done with AI agents. Text, tables and chart CC BY 4.0, program Apache 2.0.
