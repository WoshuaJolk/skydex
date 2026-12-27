# How often galaxy centers flare, and how often their broad hydrogen line comes or goes: files

`python3 numbers.py` recalculates the counts and both rates of the entry. It needs Python 3, nothing else, and takes less than a second.

**rates.csv**: every rate quoted in the entry, ours and those of others, with the number of cases, what was searched, the range and a note. Empty cells: the source or our page gives no number.

**flares.csv**: the 18 galaxies whose infrared light curves passed, copied from our page. `pgc`: number in the catalogue PGC. `times_usual_light_w2`: light at the brightest visit at 4.6 micrometers, usual light = 1. (For PGC 1211392 it says 1.8 and the program prints 1.9; the value is 1.85.) `main_count`, `quiet_before_count`, `five_visits_count`, `too_early_to_say`: 1 if the galaxy belongs to that count. `why_not_or_note`: why a galaxy is left out.

**light_six.csv**: the infrared magnitudes of the six flares, one row a visit, 2010 to 2024. `w1`: 3.4 micrometers, `w2`: 4.6 micrometers. `nan`: no usable measurement at that visit (one of PGC 94170). The graph shows `w2` from 2014 on, divided by the middle value of 2014 to 2020.

**switches.csv**: the 13 centers, copied from our page. `old_Ha`, `new_Ha` and so on: strength of the broad hump at H alpha and H beta in Ångström, with errors. `..._against_old_light`: the new hump measured against the light of the old spectrum. `who_knew_it`: earlier reports.

**Taken from the pages, not recalculated here:** how long the flare search would have to run to see the same with nothing missed (1.48 years, from planted flares); the known switches that our search finds (20 of 55); the ranges 0.7 to 4.3 and 19 to 68 with 2.1 to 7.8, which include the errors of these two; 4.1 per 100,000 a year, which uses the time between the two spectra of every pair; all rates of others.

Pages with plans, programs and all tests: https://setiswarm.com/#notes/research/galaxy_flares/README.md and https://setiswarm.com/#notes/research/switched_galaxy_centers/README.md

**Credits.** This publication makes use of data products from the Wide-field Infrared Survey Explorer (WISE), a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and from NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology. WISE and NEOWISE are funded by the National Aeronautics and Space Administration. Galaxies: HECATE (Kovlakas et al. 2021). Spectra: Sloan Digital Sky Survey, data release 17, and Dark Energy Spectroscopic Instrument (DESI), data release 1 (CC BY 4.0), read through SPARCL at NSF NOIRLab. Known active centers: Milliquas (Flesch 2023). The measuring was done by Claude, an AI model made by Anthropic. The observations belong to the surveys. Text and tables CC BY 4.0, program Apache 2.0.
