# Type Ia supernovae in galaxies with radio jets: files

`python3 numbers.py` counts the numbers of the entry again. It needs Python 3, nothing else, and takes about ten seconds.

**supernovae.csv**, 455 Type Ia supernovae of the ZTF Bright Transient Survey in our galaxies, by either choice of galaxies.
- `redshift`, `galaxy_ra`, `galaxy_dec`, `log_mass` (base 10, in Suns), `place` (alone, center or member of a group): the galaxy.
- `radio_W_per_Hz`: radio light at 144 MHz, empty if none was found. `jet_galaxy`: 1 with a jet, 0 in the comparison. Supernovae in galaxies whose radio light young stars may make are left out (25 of them by the main choice).
- `by_shape`: 1 if the galaxy is of early type (the main count). `without_young_stars`: 1 if it makes hardly any new stars (the second count).
- `kpc_from_center`: distance from the galaxy's center on the sky, in thousands of parsecs.

**jets.csv**, 2,587 jet galaxies by either choice. `by_our_rule`, `by_older_list`: how the jet was found. `older_lists_sky`: 1 where LoTSS DR2 exists.

**lights-without-class.csv**, 113 bright lights of the same survey without a class, or called an active center (`called`), in our galaxies.

**cells.csv**, all galaxies compared, grouped: `galaxies` with nearly the same mass (0.05 dex), redshift (0.01), place and size of the group, and the `supernovae` and `lights` without a class in them. `jet`: 1 with a jet. `log_members`: size of the group, base 10.

**The curve.** Supernovae per galaxy without a jet = exp(a + b m + c m² + d z + e z² + f if center + g if member + h x log_members), fitted in each part of the sky alone. The study fitted single galaxies, the program fits groups of them. So it gets the study's numbers only to about 2 in 100: it prints an upper limit of 2.36 (entry: 2.37), 2.19 without the lights (2.18) and 9.5 expected above 10^11.3 Suns (9.7).

**The upper limit** is the upper end of the 95% range, with the lights above the expected number counted as supernovae, times 1.15 (older stars and faint supernovae) and times 1.064 (missed and false jets).

**The 2.42.** The table of 2005 lists 9.5 supernovae in radio-loud, 4 in radio-faint and 7.5 in quiet galaxies, with control times of 2199, 1770 and 7127. The program mixes the last two as they are mixed among our comparison galaxies.

**Not recounted here:** the choice of the jets, the test for false jets, the pictures, the ten twins, the row with the older radio list alone, the test with the known answer, the rehearsals and the second count without names.

**Credits.** ZTF Bright Transient Survey (Fremling, Perley and others 2020), LOFAR Two-metre Sky Survey (Shimwell and others; Hardcastle and others 2023), Sloan Digital Sky Survey, GSWLC-2 (Salim and others), Tempel and others 2017. Our text and tables CC BY 4.0, program Apache 2.0.
