# How often galaxy centers flare, and how often their broad hydrogen line comes or goes: files

`python3 numbers.py` recalculates the counts and both rates of the entry. It needs Python 3, nothing else, and takes less than a second.

**rates.csv**: every rate quoted in the entry, ours and those of others, with the number of cases, what was searched, the range and a note. Empty cells: the source or our study gives no number.

**flares.csv**: the 18 galaxies whose infrared light curves passed, copied from our study. `pgc`: number in the catalogue PGC. `times_usual_light_w2`: light at the brightest visit at 4.6 micrometers, usual light = 1. (For PGC 1211392 it says 1.8 and the program prints 1.9; the value is 1.85.) `main_count`, `quiet_before_count`, `five_visits_count`, `too_early_to_say`: 1 if the galaxy belongs to that count. `why_not_or_note`: why a galaxy is left out.

**light_six.csv**: the infrared magnitudes of the six flares, one row a visit, 2010 to 2024. `w1`: 3.4 micrometers, `w2`: 4.6 micrometers. `nan`: no usable measurement at that visit (one of PGC 94170). The graph shows `w2` from 2014 on, divided by the middle value of 2014 to 2020.

**switches.csv**: the 13 centers, copied from our study. `old_Ha`, `new_Ha` and so on: strength of the broad hump at H alpha and H beta in Ångström, with errors. `..._against_old_light`: the new hump measured against the light of the old spectrum. `who_knew_it`: earlier reports.

**Taken from our studies, not recalculated here:** how long the flare search would have to run to see the same with nothing missed (1.48 years, from planted flares); the known switches that our search finds (20 of 55); the ranges 0.7 to 4.3 and 19 to 68 with 2.1 to 7.8, which include the errors of these two; 4.1 per 100,000 a year, which uses the time between the two spectra of every pair; all rates of others.

**Which lists could have had the three flares that stand in none?** Only lists that reach into the months of a flare can tell. Three galaxies: PGC 286995 (declination -68, galactic longitude 325), whose flare began between March and August 2021, PGC 2220972 (+43, 113), May to December 2021, and PGC 12318 (+38, 153), January to August 2022. None of the lists names these flares.

| List | What it holds | Could it have had them? |
|---|---|---|
| Masterson 2024 | infrared flares that began in 2014 to 2018 | no |
| MIRONG (Jiang 2021) | 137 infrared flares, published early in 2021 | no |
| Nair 2026 | infrared flares, the last first seen in 2019 | no |
| M. Wang 2026 | 99 infrared flares, none first seen after 2020 | no |
| Necker 2025 | 823 infrared flares, 7 of them begun after June 2021, the last in June 2022 | hardly. South of declination -30, where PGC 286995 lies, it searched far fewer galaxies |
| VarWISE (Paz 2026) | infrared light that changes, whole sky, to the end of 2023 | yes, but it has only 6 of 23 known flares |
| Transient Name Server (copy of 22 December 2026) | new lights, nearly all seen in visible light, whole sky | yes, if the flare had shown in visible light |
| ALeRCE | visible light of the Zwicky Transient Facility | the two northern ones |
| Quintin 2025 | 19 overlooked visible flares from the same telescope | the two northern ones |
| WISE Transients Project | 50 million infrared alerts | very probably all three. We couldn't get it yet (27 December 2026) |

Other lists tell only what was known of the galaxies before. X-rays: ROSAT covers all three, eROSITA's public half only PGC 286995 (in 2020), both before the flares, and XMM-Newton and Chandra see only where they were pointed. None names the three. Radio: PGC 12318 (NVSS, VLASS) and PGC 286995 (RACS) are weak sources. At PGC 2220972 there is nothing above 0.4 millijansky in VLASS pictures of 2019, 2021 and 2024, and nothing in FIRST and LoTSS DR2.

**Distances.** `flares.csv` has those of the list HECATE. `switches.csv` has luminosity distances from the redshift alone (Hubble constant 70, matter 0.3), the kind that turns brightness into true brightness. These are larger than the plain distance by a factor of 1 + redshift, 1 to 6 percent. So PGC 94170, which stands in both, has 505 there (510 in the entry, rounded) and 525 here. The plain distance from its redshift is 507. It is the same galaxy with the same redshift.

For the 13 changed centers: we asked the lists in the collection VizieR whose titles fit. We give no number, because the copies of that collection leave out some lists without saying so, and most lists know a galaxy from one time only. The public half of eROSITA covers nine of them, not UGC 8829, IC 3808, SDSS J165525.91+251522.3 and MCG+09-19-078. Of the ten lists behind the public database of changing centers, two (Hon 2022, Amrutha 2024) reach only the sky south of the equator, where none of ours lies.

**Smaller things that did not fit into the entry**
- *Flares, the range.* Two times in three the true number should lie between 1.2 and 3.2. If flares prefer bright galaxies, as Masterson's do, 2.0 becomes 1.8.
- *Against the years 2014 to 2018.* Masterson's cases foretell 4.6 to 5.9 for our main count. With their full correction for missing galaxies it is 11 against our 6, and a gap like that comes up by chance about once in four times.
- *Too early to call.* One such case among 15,245 test galaxies (PGC 316840) foretells about 13 in the whole list, but anything from none to 75 fits. We have six. One of them, PGC 847, is a candidate for a torn star in Quintin et al. (2025).
- *A seventh flare,* in PGC 14813, is left out because a published list already has an earlier flare there.
- *PGC 286995.* The dust cooled from about 950 to 710 kelvin, as after a single flash. The dust of a supernova would do the same.
- *PGC 2220972.* Its dust gave off 1.8e50 erg until 2024, less than half of the weakest of Masterson's flares (4e50 to 9e51), which leans toward a supernova. Compared with four neighbor galaxies, visible light shows no change above 0.04 magnitudes in any month since 2021, but there are few nights between September 2021 and February 2022. The spectrum of 2004 has weak lines of old stars or of a weakly feeding black hole. We can't tell which.
- *Torn stars without much dust that the search missed:* AT 2022dbl, AT 2022bdw, AT 2022dsb, AT 2023clx.
- *A mistake.* Our study first said that nobody seems to have taken an old spectrum of PGC 1211392. DESI took one in September 2021, before the flare, with gas at about 3,000 kilometers per second. The count did not change.
- *Changes without matching by the sharp lines.* The growth would be clearly smaller in four centers (IC 3808 9 to 27, NGC 3798 11 to 41, SDSS J131030.49+090121.7 12 to 41, CGCG 039-121 1 to 117). Every change holds either way.
- *Infrared light of the 13.* In 7 of the 11 that switched on WISE saw 1.1 to 2 times the light of 2014 to 2016, in 36 unchanged galaxies none was clearly brighter. No mark had been set, so this decides nothing.
- *Third spectra.* SDSS J141733.52+114436.9 was still off in March 2024 and CGCG 039-121 still on in January 2025, both measured by Jordan 2026 (doi 10.5281/zenodo.25663960, CLAGN-DR20-039 and -004). SDSS J115953.39+051329.9 still seems to be on (February 2025).
- *Starlight or a real change at SDSS J141733.52+114436.9?* An and others 2026 (doi 10.5281/zenodo.20622969) have it among 647 centers whose kind differs between SDSS and DESI. They put that down to starlight and the narrower opening of DESI's telescope (1.5 instead of 3 arcseconds). Their table says that a measurement of its lines is still needed. By ours the hump's own light fell to 0.13 of the old value, and starlight can't take light away. DESI caught 0.44 times the light beside the red line and 0.56 times the light of the sharp lines. So against the light beside them the sharp lines stand out more: oxygen (O III) 1.44, sulfur (S II) 1.39, nitrogen (N II) 1.10 times. The broad red hump stands out 0.28 times as much (54 to 15 Ångström, each in the light of its own spectrum). Only the sharp part of H alpha goes the other way (0.86); it is hard to part from the hump. Starlight would have weakened sharp lines and hump alike. Jordan's spectrum was taken through a narrower opening than the old one, too (2 arcseconds), so it can't settle this alone.
- *SDSS J131030.49+090121.7* is still restless and is an X-ray source of eROSITA. Its brightest time was spring 2024.
- *Earlier papers* found a broad red line in the old spectrum of NGC 3798, UGC 8829, CGCG 035-084, SDSS J101640.57+025125.0 and SDSS J141733.52+114436.9 (Stern and Laor 2012, Woo et al. 2014, Oh et al. 2015, Reines and Volonteri 2015, H.-Y. Liu et al. 2019). There "switched on" means that the hump grew and the blue-green line became visible.
- *"On" alone:* the true number would be 30 (15 to 59), one center in 1,600. For "off" the share we find is a guess.
- *54 weaker cases* do not count: 8 fell in the second measurement, 10 had an H beta hump that grew or shrank a lot, and in 36 only the red hump came or went. Nobody measured the last 46 a second time.

**Credits.** This publication makes use of data products from the Wide-field Infrared Survey Explorer (WISE), a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and from NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology. WISE and NEOWISE are funded by the National Aeronautics and Space Administration. Galaxies: HECATE (Kovlakas et al. 2021). Spectra: Sloan Digital Sky Survey, data release 17, and Dark Energy Spectroscopic Instrument (DESI), data release 1 (CC BY 4.0), read through SPARCL at NSF NOIRLab. Known active centers: Milliquas (Flesch 2023). The measuring was done with AI agents. The observations belong to the surveys. Text and tables CC BY 4.0, program Apache 2.0.
