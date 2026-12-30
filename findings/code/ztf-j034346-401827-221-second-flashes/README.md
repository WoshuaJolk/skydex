# ZTF J034346.21+401827.0: light and numbers

`python3 numbers.py` finds the clock in `light.csv` again and recalculates some numbers of the entry. It needs Python 3, nothing else, and some seconds.

**light.csv** (5,488 rows): `survey`, `filter_number` (see `filters.csv`), `seconds` since Julian date 2458000 at the centre of mass of the Solar System, `value`, `error`, `chi_n`. ATLAS gives the light as a change in units of the star's usual light, ZTF in magnitudes. `chi_n` is ATLAS's own quality number: about 1 is good, and we call 10 or more bad. Ten ATLAS pictures are bad and still in the table; three of them show 11 to 23 times the usual light.

**filters.csv**: one number for each filter, telescope and version of the comparison picture.

Both tables hold only the rows of this star. The study's own files also hold the light of R. S. Waleed's star with 244 seconds (doi:10.5281/zenodo.25634976).

**clock.csv** (32 rows): the plotted averages. `turn` is the place within one turn of 221.45 s, `light_change` the change against the usual light (0.10 = 10%). The slow change of the orbit is taken out. An average holds 259 to 311 pictures of ATLAS or 20 to 79 of ZTF.

**What numbers.py does differently.** It gives every filter its own mean and its own two slow waves, turns ZTF's magnitudes into light, and leaves out the bad pictures and one group of 16. So its strengths (261 in ATLAS, 195 in ZTF) are not those of the study (231 and 209, with a mark of 32). The clock, its slowing, the match between the two surveys and the link to the orbit come out the same within the errors.

**The height in percent is uncertain.** ZTF lists the star only when it is bright enough to be seen, so its average is too high and the share too small. In plain units of light the flash measures 15 to 20 microjansky from bottom to top.

**Numbers in the entry that this script does not recalculate**, all from our study:
- the strengths of 231 and 209, the blind repeat, the neighbour stars, the second agent's search
- height of the flashes in single filters, distance, absolute brightness, colours, the power set free
- the search for outbursts: in 868 nights of ATLAS with at least four pictures the middle value never reached three times the usual light (the brightest night: 2.7), nor did any of the 845 pictures of ZTF. Of ATLAS's single good pictures 33 lie above three times, none by more than 1.6 of its errors. A flare of two days would have met no night with two good pictures in 56 of 100 cases
- the values of the three known stars. Slowing in 10⁻¹² s per second: J2306+2440 0.33 and AR Scorpii 0.73, both by our program; J1912-4410 4.13 ± 0.08 (Hodge et al. 2026, arXiv:2611.34642, a preprint)
- the values of Gaia22ayj, from Rodriguez et al. 2025 (arXiv:2501.01490). Its true brightness is our sum from their G = 19.2 and 2,500 parsecs (1,500 to 4,000), without dust: absolute G about 7.2, against 11.0 for this star. So "thirty times brighter" is rough: with the errors of both distances it is between 6 and 130 times

**Chart.** `clock.webp` is our own and shows the same averages.

**Credits.** ATLAS forced photometry server, University of Hawaii, funded by NASA (Tonry et al. 2018; Smith et al. 2020; Shingles et al. 2021). Zwicky Transient Facility, Palomar Observatory (Caltech/IPAC and partners), supported by the National Science Foundation, through the copy of the SNAD team. Gaia: ESA, DPAC. CatWISE2020: NASA's Wide-field Infrared Survey Explorer. The measuring was done with AI agents. The observations belong to the surveys. Text and tables CC BY 4.0, program Apache 2.0.
