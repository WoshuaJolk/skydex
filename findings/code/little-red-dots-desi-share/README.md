# Little red dots that DESI's first release misses: files

`python3 numbers.py` counts the numbers of the entry again. It needs Python 3, nothing else, and takes about 15 seconds.

**dots.csv**, the 27 dots that Lin and others (arXiv 2605.21574) found in DESI's first release.
- `survey_part`: the program that took the spectrum. Only dots from the main program in dark nights count.
- `on_flicker_list_by_mark`: DESI's own mark on the spectrum. `on_flicker_list_by_place`: our check by place, within 1 arcsecond.
- `color_rule`: which of DESI's color rules picked the dot, or none. `counted`: 1 for the 21 dots of magnitude 17.5 to 23 in red light.

**comparison-dots.csv**, the eight point-like dots that others found in spectra of SDSS. `desi_passes_dark_nights`: how often DESI passed over the place in its first release. The three on the flicker list: J1022, J0923, J0928.

**chances.csv**, 38,299 point-like DESI targets in 140 random fields: why they were picked, how often DESI passed over the place, and how many got a spectrum. The passes "5" mean five or more. From this comes the chance of a spectrum.

**known-quasars.csv**, 68 red and 720 ordinary quasars of the SDSS list DR16Q in the same fields. They stand in for the dots in the test with a known answer. The table gives no places, and the program needs none.

**How the count works.** The mark is DESI's list of 3.3 million point sources that seem to flicker in infrared light (WISE_VAR_QSO). For every possible share of dots on the list the program asks how well it fits both groups. Then it draws how many dots were missed, on the list and off it. The range runs from the 5% point to the 95% point of these draws. The lower end lies almost exactly between 28 and 29 dots, so with other random numbers 1.33 can come out instead of 1.38. For the eight dots alone the upper end is 7.6 here and 7.7 in the first count, for the same reason.

**The split of the missed dots** (chosen but without a fiber, or on no list) comes from draws of the same kind. It was worked out afterwards and wasn't part of the plan.

**Not recounted here:** the search for places on the flicker list, the choice of the known quasars and their marks, the shapes, the share of the sky with one, two or more passes (its five numbers stand in the program), the test on invented skies, how far away each dot could have been seen, the check of the program for odd colors, and the numbers per volume, which are those of the papers.

**Credits.** DESI Data Release 1 and its target lists (DESI Collaboration, CC BY 4.0), Legacy Surveys DR9, SDSS quasar list DR16 (Lyke and others 2020) through VizieR. Dots: X. Lin and others (2507.10659, 2605.21574), R. Lin and others (2412.08396), Seyberlich and Bosman (2608.05267). Rule for red quasars: Casey and others (2606.26098). Our text and tables CC BY 4.0, program Apache 2.0.
