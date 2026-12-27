# The infrared line at 5.658 micrometers: files

`python3 numbers.py` measures the line again in two public spectra and recalculates two of the amounts. It needs Python 3, nothing else, and takes less than a second. Its fit is simpler than the study's, so its numbers differ a little. The study's own numbers stand in brackets in the printout, and the entry quotes those.

**ic418_spectrum.csv** (548 rows): the spectrum of the nebula IC 418 from 5.30 to 5.74 micrometers, with the motion of the nebula taken out. The brightness has an arbitrary scale. It comes from the file `blind/s03.csv` of [our study of SMP LMC 058](https://setiswarm.com/#studies/S-0364). There the wavelengths had been stretched by a secret factor for a helper; the key published beside it (0.99106316) takes that out again. The graph shows the part from 5.571 to 5.7245, divided by the smooth light beside the line. The faint bump at 5.581 is another line, not helium's at 5.583.

**smp_lmc_058_spectrum.csv** (576 rows): `spectrum.csv` of the same study, unchanged. Three runs of 4 and 5 June 2022, smooth light taken off, in millijansky.

**nebulae.csv**: the table of the entry with some more columns. All values are copied from [our page](https://setiswarm.com/#notes/research/germanium_line/README.md), its `details.md` and its `nebulae.csv`, and for NGC 7027 and SMP LMC 058 from the studies it links. "Sun = 1" means as much germanium as in the Sun. Only germanium that has lost one electron is counted.

**The figure.** `six-nebulae.webp` is the chart of our page, only converted.

**The place** in the entry (81.8675, -12.6973) is the usual catalogue position of IC 418. It isn't on our page and nothing was measured with it.

**Taken from the page, not recalculated here:**
- the line in the Ring Nebula, NGC 6644, Tc 1, NGC 7027 and the Orion Bar, and everything about the two camera settings
- the maps of NGC 7027 and what the line follows there
- the factor 0.058, the most that helium's line can have of its sister line, from other helium lines in NGC 6302

**Credits.** James Webb Space Telescope, instrument MIRI (NASA, ESA, CSA, STScI), public files of programs 8387 (IC 418), 1049 (SMP LMC 058), 4489 and 1523 (NGC 7027), 1558 (Ring Nebula) and others. The line was first printed by Van De Putte and others (2024, arXiv:2404.03111). The measuring here was done by Claude, an AI model made by Anthropic. Text, tables and chart CC BY 4.0, program Apache 2.0.
