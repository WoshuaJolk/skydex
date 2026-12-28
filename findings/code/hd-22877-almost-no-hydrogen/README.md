# HD 22877 and five more stars that seem to have almost no hydrogen: files

`python3 numbers.py` recalculates the counts and comparisons of the entry. It needs Python 3, nothing else, and takes less than a second. It does not judge the spectra again.

**hd22877_lines.csv**: the points of the graph, copied from two tables of our study. `missing_light_tenths_of_nm` says how much light is missing at a line; below zero means more light than beside the line, because other lines lie there.

- **HD 22877**: three nights of the telescope LAMOST (26 December 2014, 30 September and 10 November 2016). The table gives the values in order of time.
- **12 ordinary stars**: only the lowest and the highest value are public, so the graph shows these two.
- **Known soot stars**: at 656 nanometers R Coronae Borealis, UV Cassiopeiae and NSV 11154, in an order our tables don't state; at all other lines NSV 11154 alone. At 505 nanometers a carbon band of that star covers the line.
- "711" stands for a group of six lines near 711 nanometers.

**stars.csv**: the 12 stars that passed the rule, with place, brightness, distance, all measured values, published kind and our word. Copied from our study, unchanged. `G`: Gaia's magnitude. `signal`: how many times the light stands above the noise in Gaia's fine spectrum. `calcium`, `cyanogen`, `nitrogen`, `hydrogen`: values from that spectrum. `carbon_band_516nm`: missing light in Gaia's small spectrum, in magnitudes.

**judged.csv**: all 104 stars of the list by their Gaia DR4 number, with the group they were put into before the look and the outcome. Copied from our study, unchanged. Three with the outcome "flagged" had a spoiled spectrum.

**The figure.** `spectra.webp` is our own. We drew it from LAMOST spectra.

**Taken from our study, not recalculated here:** the test of the rule on known stars (45 of 49 recognized, none of 181 others), the 107 ordinary carbon stars, the judge without names, the expected wrong ones for each kind of star, the search for falls in old light.

## Details that didn't fit on the page

None of the numbers from here on is recalculated by `numbers.py`. They come from our study.

**How the lines were measured.** The missing light is the light below a straight line between two pieces of spectrum beside the line, at the star's own speed, in tenths of a nanometer. A carbon mark counted if HD 22877 lay above all 12 ordinary stars and above twice their middle value on all three nights.

| Line, nanometers | Measured from, to | Beside it |
|---|---|---|
| hydrogen 656.28 | 1.0 to each side | 653.5 to 655.0, 657.6 to 659.1 |
| hydrogen 486.13 | 1.0 to each side | 484.0 to 485.0, 487.3 to 488.3 |
| carbon 505.22 | 504.77 to 505.67 | 504.0 to 504.6, 505.8 to 506.4 |
| carbon 538.03 | 537.58 to 538.48 | 537.2 to 537.5, 538.6 to 538.9 |
| carbon, six lines near 711 | 711.0 to 712.1 | 709.9 to 710.9, 712.5 to 713.3 |
| carbon 833.51 | 833.06 to 833.96 | 832.3 to 832.9, 834.1 to 834.7 |

- A fifth carbon line at 658.76 was seen first and is therefore only told: 0.27, 0.25 and 0.25 against at most 0.21 in ordinary stars.
- With the reader's windows hydrogen at 434 and 410 nanometers is weaker than in all 12 ordinary stars, too. At 486 the wider window gives 1.83 to 1.88 against 1.72 to 4.11, though the picture shows no dip at the line itself.
- Carbon bands: the two bands of NSV 11154 let through 0.26 and 0.38 of the light, those of HD 22877 0.80 and 0.87, those of ordinary stars 0.96 to 1.00 and 0.91 to 1.00. Lines of magnesium lie at the same place.
- CH band at 430 nanometers: single lines, but not the broad band of the ordinary stars. We had fixed no measure for it, so this is only told.

**The list and the rule.**
- The table is a neural network's (Palicio et al. 2026, arXiv:2612.03724). Its authors recommend ESA's main table instead. We used it because its error is the signpost: in the half of the known stars with which we built the rule, 18 of 36 soot stars and 7 of 16 dustless sisters have a metal value above 0.8, and none of 183 others.
- By our limits only one of the 12 could be a DY Persei star, J17585400-2936008.
- The judge without names was less certain about four finds, among them J18015465-2814338 and J19114080+1620417.
- The 107 ordinary carbon stars: the closest scores -8.6, a star passes above 0, and the six cooler finds have 27.6.
- A second way of judging, by a reader: it compares each spectrum with 453 known stars, without our rule. 97 of 106 stars almost without hydrogen landed among their own kind, and 1 of 347 others. The 12 finds score 1.56 to 3.95 (1 means equally close to both kinds), ordinary carbon stars up to 1.46. With the 107 carbon stars added the six cooler finds score 1.57 to 2.92 and the warm carbon stars at most 0.54. The same spectra, no mark set beforehand.
- Broad wings of the calcium lines: all six cooler finds have them (0.08 to 0.17), none of the 88 warm carbon stars does (at most 0.04). The 19 others reach 0.08, and ordinary stars rich in hydrogen can have broad wings, too. Looked up afterwards, no mark.
- J18153336-2135032, J18192465-2001477 and J19114080+1620417 are redder than nine of ten of the warm carbon stars.

**How many are wrong, how many are missing.**
- 17 in 100 is 1.4 of the eight finds that no list explained: the six and the two close doubles. Half of it comes from the listed spotted star alone. Without it 12 in 100, with OGLE's red giant 19 in 100.
- The second carbon test hides one weakness: a deep band leaves little light and so a large error. All three ordinary carbon stars in it lie far above the limit, but their errors were too large to count.
- About 7 in 100 calls of "carbon" by the second carbon test would be wrong, at most 22.
- If the finds are of the known kind, the catalog lacks about 18 such stars (8 to 38) bright enough for a good Gaia spectrum. With the listed carbon stars 25 (12 to 49). This way finds about 4 in 10 of them.

**Close doubles, "can't tell".** J17585400-2936008: Gaia sees two stars 0.6 arcseconds apart, so the spectrum can hold light of both. It has warm dust, and in Gaia's light it fell from 12.1 to 13.2. J18363760-1456027: its light jumps between 13.02 and 13.21 with nothing in between, as it does when a second star stands very close.

**Dust.** K minus W3 (the brightness at 2.2 against 12 micrometers) is 2.18 for HD 22877 and at most 1.86 for 31 known sisters without dust. J18192465-2001477 has 3.30, J17585400-2936008 3.39, J18105610-3014256 1.35. HD 22877 was seen by IRAS (0.30 jansky at 12 micrometers), MSX (0.94 near 8), AKARI (0.57 at 9, 0.26 at 18) and WISE. More on the change:
- AKARI against WISE gives 1.38 times, and none of 541 steady stars is as far off. That is a hint only: a hump of light near 8 micrometers that never changed can make it.
- Among the 40 known soot stars the middle of 1996 against 2006 lies at 1.12, and six stand as high as HD 22877. Among steady stars with as much dust the chance is 4.5 in 100, over our limit of 1.
- Steady spectra of odd shape reach 1.09 to 1.27 in our sums, we see 1.57. If 1.25 of that were shape, 1.2 in 100 steady stars would be as far off, outside the limit.
- Before us: Kraemer and others (2003, AJ 126, 1423, table J/AJ/126/1423 at VizieR) list HD 22877 among MSX's sources toward the Pleiades, with 0.874 ± 0.044 Jy at 8.3 micrometers. That is a little less than the 0.94 of MSX's own list, which we used. We haven't redone our comparison with it. Clarke, Oudmaijer and Lumsden (2005, arXiv:astro-ph/0508453) listed the star's extra infrared light. Their table 6, stars in regions where stars form, gives the same 0.94 and an excess of 2.80 magnitudes. Stars counted from 0.40 on. The star only lies in the direction of the Pleiades, far behind them.
- Two neighbors within 60 arcseconds give under 1% of the light. The Pleiades with their clouds are 1.5 degrees away, and 3 of 11 stars within 6 degrees disagree between MSX and AKARI.
- A reader counted again from the lists: 884 steady stars, 1.57 times, two as far off.
- Two mistakes on the way, both with the filter curves: we first took the filters for boxes, then multiplied AKARI's curve by the wavelength twice. The measured values never changed.

**Speeds.**
- The 12 speeds were taken on 11 visits over 4.6 years. The two of 2018 lie 3 km/s above the others. The scatter is 3.2 times what the errors allow, 4.2 for a usual soot star. It changes its light a little every 19 to 26 days.
- "Double" also has to beat any rhythm of 10 to 50 days. The nights of LAMOST differ by 5 and 0 km/s.
- By the rule alone a partner like the known ones would hide in 2.5 of 100 cases, as quiet as the star really is in 0.1. A partner lighter than about 0.1 Suns with rounds below 1,000 days, or lighter than about 0.3 Suns with eleven years, could stay hidden.
- Three known doubles were called quiet. We didn't look into them. The planted orbits were added to finished speeds, so they don't show that Gaia reads a real shift in so odd a spectrum.
- DY Centauri, a hydrogen-poor star, had a partner reported in 2012 (arXiv:1210.4199). Spectra of 2020 didn't confirm it (arXiv:2002.03931).
- Gaia's third release: middle speed -40.7 km/s, range 3 km/s, no partner marked.
- Before us: Reis and others (2018, arXiv:1711.00022) saw a single peak when they compared APOGEE's spectrum with a model, "suggesting it is not a binary star". Kounkel and others (2019, arXiv:1903.10523) give -38.1, -37.9 and -39.5 km/s for the three visits of 13, 17 and 20 October 2011, with errors of 1.4, 1.6 and 8.0. That is far below both of their limits for a change, but one week is short. On a second set of lines they give no verdict: the star has their code 0, "Undeconvolvable cross-correlation function". Their fit gives it 6,970 kelvins, and their even search for partners stops at 6,000.

**Carbon, iron and sulfur in the infrared.** From APOGEE's spectra of three nights (1.51 to 1.70 micrometers, public since 2017). Sun = 1, in brackets the range that each measurement couldn't exclude.

| | Carbon for iron, ours | second | published | Carbon for sulfur, ours | second | published |
|---|---|---|---|---|---|---|
| HD 22877 | 3.2 (1.8 to 5.6) | 19 (6.5 to 48) | none | 1.7 (1.4 to 2.0) | 7.9 (4.5 to 14) | none |
| UV Cassiopeiae, soot star | 13 (0.7 to 280) | 36 (15 to 100) | 23 | 3.2 (2.3 to 5) | 11 (7 to 21) | 8 |
| Cepheids | 0.2 to 1.0 (15 stars) | 0.5 to 0.7 (4 of them) | 0.3 to 0.8 | 0.3 to 0.6 | 0.4 to 0.7 | 0.3 to 0.7 |

- Rules fixed before the star was opened: at least 7.4 times the Sun's carbon for its iron over the whole range means "as much as soot stars", at most 3.7 "speaks against a soot star", a range wider than 2.5 times "can't tell". Ours is 3.1 times wide.
- The second measurement had to agree within 2 times. It misses that for HD 22877 (5.9 for iron, 4.8 for sulfur) and for UV Cassiopeiae (2.8 and 3.4), and meets it for four Cepheids (at most 1.7).
- Ours treats the outer gas as one layer and fits stars without hydrogen badly. In the second one two groups of iron lines contradict each other, and its measurer widened the ranges by hand after seeing them, to 4.7 to 74 for HD 22877.
- Both say that HD 22877 has more carbon for its iron than ordinary yellow giants.
- **The hydrogen lines in these spectra stay unread.** Our way of reading them had to show hydrogen in 40 of 42 Cepheids and found it in 37, twice. A known star without hydrogen, HD 182040, missed its limit as well. Reis and others (2018, section 5.7 and figure 7) looked at the same spectra before us and write "there is no H-Br absorption". That is their finding. We couldn't repeat it by measuring.

**Which lists could have the twelve stars.**

| List | Reaches the places? | Worth of its silence |
|---|---|---|
| Known soot stars and sisters (Tisserand et al. 2022 and November 2026, Crawford et al. 2022) | whole sky | collections of what was found, not searches of every star |
| Carbon stars (III/227), VSX, GCVS, Skiff's spectral types | whole sky | the same. Of 137 bright warm carbon stars only 7 stand in III/227 |
| Helium stars, hot subdwarfs, stripped double stars | whole sky | the same |
| Gaia's labels | whole sky | none that we know of for missing hydrogen. Its labels by spectrum (third release) call HD 22877 and the two CD stars F, J18192465-2001477 a carbon star. Its labels for changing stars know soot stars (type RCB, 153 stars picked by eye, Rimoldini et al. 2023, arXiv:2211.17238), but steady sisters are not what they look for |
| OGLE | the center and two thirds of the disk of the Milky Way and the Magellanic Clouds (Udalski et al. 2015, arXiv:1504.05966). HD 22877 is 24 degrees off the disk | lists J18015465-2814338 as a small red giant, says nothing about HD 22877 |
| ESO's archive | only what somebody pointed at | no spectrograph at Paranal or La Silla was pointed at one of the 12 |
| Spitzer's source list | only pointed pictures | nothing at HD 22877, which says nothing |
| OpenAlex, 33 forms of the names | papers by title and abstract | none. But Reis and others (2018) name HD 22877 only inside the text and in table A1, as 2M03411288+2453344, and this search missed them. It could miss others |
| SIMBAD (its copy at Harvard, state of October 2026) | whole sky | HD 22877: type G0 and 12 papers, among them Reis and others 2018, Clarke and others 2005, Kounkel and others 2019, Ting and others 2019. No entry within 10 arcseconds for J18105610-3014256, J17585400-2936008, J18153336-2135032, J18363760-1456027 and J19255315+0426021. J18163358-2322017 without a paper. J18015465-2814338 and J18192465-2001477 as pulsating stars (the second with a question mark), one paper each, which we haven't checked. For the two CD stars and J19114080+1620417 it was too busy on 28 December 2026 |
| GALAH's spectra, one paper of November 2026 (aa62934-26, perhaps the printed form of arXiv:2610.37404, which names none of the twelve) | | closed to programs |

**The list of 1972** (bibcode 1972POAN....2...59S): seven of its 3,143 stars are labeled "Ge" in some form, among them CD-55 7274, CD-51 11237 and J19444060-3454422, a known sister without dust. We looked after the finds were known, so the overlap has no chance number.

**Credits.** This work uses data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). LAMOST (Guoshoujing Telescope) is operated by the National Astronomical Observatories, Chinese Academy of Sciences. Also used: APOGEE (release 17 of the Sloan Digital Sky Survey), 2MASS, WISE, ASAS, APPLAUSE, VizieR and VSX. Funding for the Sloan Digital Sky Survey IV has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science, and the Participating Institutions. The measuring was done with AI agents. The observations belong to the surveys. Text, tables and chart CC BY 4.0, program Apache 2.0.
