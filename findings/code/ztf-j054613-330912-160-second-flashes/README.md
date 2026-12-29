# ZTF J054613.71+330912.9: light and numbers

`python3 numbers.py` starts at the published clock, measures it again in `light.csv` and recalculates some numbers of the entry. It needs Python 3, nothing else, and some seconds.

**light.csv** (4,543 rows): `survey`, `filter_number` (see `filters.csv`), `seconds` since Julian date 2458000 at the center of mass of the Solar System, `value`, `error`. ATLAS gives the light as a change in units of the star's usual light, ZTF in magnitudes. ZTF's times are already moved by 69 seconds, a constant step between the two surveys' time scales.

**filters.csv**: one number for each filter, telescope (ZTF: field) and version of the comparison picture. The search left out groups of fewer than 20 pictures (50 pictures) and 3 outliers.

**clock.csv** (32 rows): the plotted averages. `turn` is the place within one turn of 160.42 s, `light_change` the change against the usual light (0.10 = 10%). The slow change of the orbit is taken out, the blur of the 30-second exposures is not. Each average holds 36 to 260 pictures.

**What numbers.py does differently.** It gives every filter its own mean and its own two waves of the orbit, and it leaves out 2 outliers instead of 3. So its strengths are not those of the entry (44 in ATLAS, with a mark of 32). The clock, its slowing and the match between the two surveys come out the same within the errors.

**Flares.** Two single ATLAS pictures show 21 and 47 times the usual light (21 April 2023 and 5 February 2025, universal time). ATLAS's own quality number, chi/N, is 28 and 250 there. About 1 is good, and we call 10 or more bad. So these two are no flares. In every other picture we used the star stays below 5 times its usual light.

**Numbers in the entry that this script does not recalculate.** They come from our other programs, which are not attached here, or from papers:
- all outcomes in the table of tests, among them the strength of 44 in ATLAS and 80.6 in ZTF, the tries with moved times, the neighbors, the searches of the other agents and the blind repeat
- the strengths of the three weaker rhythms and their 1,000 tries
- the way from 781,602 stars to this one
- height of the flashes in single colors, distance, absolute brightness, infrared colors
- the values of Gaia22ayj, from Rodriguez et al. 2025 (arXiv:2501.01490). Its true brightness is our sum from their G = 19.2 and 2,500 parsecs (1,500 to 4,000), without dust: absolute G about 7.2, against 10.6 for this star. So "twenty times brighter" is rough: with the errors of both distances it is between 4 and 90 times

**Chart.** `clock.webp` shows the averages of `clock.csv`.

**Credits.** ATLAS forced photometry server, University of Hawaii, funded by NASA (Tonry et al. 2018; Smith et al. 2020; Shingles et al. 2021). Zwicky Transient Facility, Palomar Observatory (Caltech/IPAC and partners), supported by the National Science Foundation, through the copy of the SNAD team. Gaia: ESA, DPAC. WISE: NASA/JPL-Caltech, UCLA. The measuring was done with AI agents. The observations belong to the surveys. Text and tables CC BY 4.0, program Apache 2.0.
