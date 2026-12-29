# The star at 18h 43m 00.76s, -03° 47' 53.7" (J2000): light, forecast and numbers

`python3 numbers.py` recalculates the repeat, the window for the next flare and the chances from `light.csv` and `forecast.csv`, and counts the colors in `colors.csv`. It needs Python 3 and nothing else.

**light.csv** (58 rows): `year`, `telescope`, `band_um` (micrometers), `magnitude` (Vega), `error`, `kind`, `note`.
- "measured" is ours. For WISE it is the middle of the single exposures of one visit.
- "corrected": WISE's camera was burnt out in 2020 and once in early 2021. The value is corrected with NASA's table and uncertain. The value before the correction stands in the note.
- "listed": WISE in 2010, from the half-yearly star list of unWISE (called unTimely). In that list the quiet star of 2018 and 2019 stands at 10.62 and 9.66. The entry's "0.08 fainter" and "0.00" compare values of this list only.
- Spitzer's bands differ a little from WISE's. In quiet times the star stands near 10.2 at 3.6 micrometers.
- SPHEREx: narrow colors added up to what WISE would have seen. The error is the scatter of 14 comparison stars.

**forecast.csv**: the brightest and faintest value the repeat allows, published on 25 December 2026. It is the flare of 2020, moved by 8.4 to 8.7 years. It is wide for 2028, because WISE looked only twice a year: quiet in April 2019, risen in September 2019, brightest in April 2020.

**colors.csv** (108 rows): this star, 10 known Wolf-Rayet stars of the carbon kind, 22 of the nitrogen kind and the 75 ordinary stars of the same picture whose color is within 0.4 of ours. `h_minus_k`: brightness at 1.6 micrometers minus that at 2.2. `k_mag`: brightness at 2.2. `distance_from_giants`: how far the star lies from the path of the ordinary stars at 1.3 micrometers, in magnitudes; minus means bluer. `word`: "bluer" at -0.30 or less, "between" up to -0.15, "like a giant" up to +0.45, "too red" above. The words were given before rounding.

**Numbers in the entry that this script does not recalculate**, all from our studies of this star:
- the predictions and marks for 2004 and 2005, which were written down before the pictures were loaded
- the chances of the single tests (35 of 100, and 18 to 43 of 100), which the script takes from the plan. The second range allows for something known beforehand: Spitzer's star list has a hole at this place, which fits a very bright star
- the 36 and 79 times from the list unTimely (star at 6.72 and 4.92 in April 2020, middle of two values each)
- the 34, 62 and 17 of 100 for gaps that differ by a year, half a year and two years, from the program of another agent
- the pictures of 1996, 2011 and 2012, the carbon light of 2006, the young stars, and every number in the table of tests that belongs to them
- the colors themselves, which `colors.csv` takes from our study, and the blind value -0.80
- everything on SPHEREx's search for a line, the X-ray source and the radio sources

## Smaller tests and details

**The repeat**
- If both flares had to be equally bright, only gaps of 8.38 to 8.46 years would fit. The next flare would then begin between mid-August 2027 and early March 2028. The best fit, 8.53 years, needs a difference of 0.06 magnitudes.
- Seen only afterwards, so no test: each of Spitzer's three values alone gives a gap of 8.5 years.
- By another agent's program, of 100 stars with roughly regular flares 39 would pass the first value of 2004 alone and 34 all five. So the five values are nearly one test.
- Spitzer photographed the star in June and December 2014, too, when WISE was watching. The step between the two telescopes came out as expected on the star itself (-0.41, +0.04 and +0.02 magnitudes, expected -0.44 and +0.08).
- The flare of 2011 began between October 2010 and August 2011, that of 2020 between April and September 2019. Hence 7.6 to 9.0 years. If the slightly brighter star of October 2010 was the beginning already, it is 8.5 to 9.4.
- The window: a star that flares only roughly every 8.5 years would begin in it in 29 of 100 cases, one with random flares in 6. Counting that SPHEREx saw no flare up to October 2026, it is 33 and 8.
- At 2.2 micrometers the star had 12.05 to 12.15 in 1999 (2MASS, DENIS), a quiet time if it repeats, and 11.83 in June 2005, when it should still have been fading. The filters differ a little, so this proves nothing.
- If the flares are alike, the star stands near 8.9 at 2.2 micrometers on some day between mid-June 2028 and early January 2029. We worked this out after the pictures of 2011 were opened.

**UKIRT, 2011**
- In August and September 2011 only the rim of the light was measured, 1.2 to 2.4 arcseconds from the middle: 8.74 and 8.77 (15 August, blind 8.94 and 8.92), 8.91 (6 September, blind 9.00), against 11.84 in June 2005 (blind 11.85). The error is about 0.15. The survey had thrown out its own sum of the August pictures.
- Passed before the star's value was shown: 103 of 103 steady stars "as in quiet times", 2,400 of 2,400 invented flares of magnitude 9.0 to 10.6 recognized, 36 bright neighbors off by 0.00 with a scatter of 0.07 (marks 0.06 and 0.13). The light stands within 0.02 arcseconds of the star's place in 2005.
- UKIRT's own public list holds the brighter star, with 10.22. That is too faint, because it counts the burnt-out middle.
- The forecast missed because our guess of how the warm dust shines at 2.2 micrometers was wrong: the dust was probably hotter, or the flare brighter.

**CFHT, 10 August 2012**
- The mean of two narrow filters (2.122 and 2.218 micrometers). 97 other stars agree with 2MASS within 0.02 on average, the scatter is 0.02 to 0.03. The value is good to about 0.06.
- Passed: 12 of 12 nameless stars came out within 0.05 (mark: 10 within 0.12), ours within 0.02 of our own value. The two pictures differ by -0.35 (allowed -0.40 to +0.10). None of the 12 stars differs that much, of 354 others seven do.
- It was a weak test: a plain straight fading had about an even chance to end in the same range. As it came out, the star was 0.9 magnitudes fainter than such a fading.

**MSX, 1996**
- Our program gives 6.58, the blind measurement 6.33, a reader's program 6.83. The place is brighter than 98 of 100 places without a known star.
- The twelfth empty place lies beside a very bright star that spoils it. We had not said beforehand what to do with such a place, so the miss stands. The blind measurer knew that old infrared surveys were being checked for this star, but not the forecast or which cut was which.
- MSX's own list has no entry here. It holds 6 to 7 of 10 stars as bright as 6.58 in this area, half of those at 6.7, one in eight at 7.5.
- Even passed, the picture would have counted only about 3 to 1 against random flares and 1.5 to 1 against roughly regular ones.

**SPHEREx, 2025 and 2026**
- 10.66, 10.62, 10.68 at 3.4 micrometers (quiet 10.69) and 9.44, 9.46, 9.55 at 4.6 (quiet 9.71). The star thus looks 0.16 to 0.27 brighter than quiet at 4.6. That is probably our method, as the four red comparison stars near it are off to the same side there, by 0.07 to 0.36.
- Three quarters of seven red comparison stars means six. Five came out within 0.35, the other two missed by 0.01 each. All other parts of this test passed.
- "Not in a flare" was added after the result. The worst of 14 comparison stars was off by 0.36, a flare like that of 2020 is ten times as large. A short or small one could have been missed. A star with random flares would also be quiet two years after April 2024 in about 3 of 4 cases.
- The plan was changed once, before our star was opened, after 5 of 162 ordinary stars had shown false lines, all between 2.67 and 2.77 micrometers.
- The bump at 4.05 micrometers is 22 and 31% of the light beside it, on two visits. 1 in 40 to 1 in 100 ordinary stars has one like it. The fixed program said that 16 of 20 known Wolf-Rayet stars would have passed our mark. That was too high, counted at the wavelengths of our star's own pictures it is 11 to 14.
- Fixed before the pictures exist: if the bump is 15% or more again in about March to May 2027, chance is an unlikely cause. Below 5% it was chance.

**Carbon light, 5 May 2006**
- Extra light in magnitudes: carbon (2.081 micrometers) 0.35 ± 0.03, blind 0.33 and 0.34, a reader who knew the answer 0.33. Helium (2.062) 0.26 ± 0.05. Hydrogen (2.169) 0.03 ± 0.04 and hotter helium (2.192) 0.00 ± 0.04, so it is no broad hump. That was seen only afterwards.
- All six pictures were taken within 30 minutes, when the star was nearly quiet. In the seven single exposures the carbon light is 0.35 to 0.41.
- In other pictures the method recognized 18 of 20 known carbon stars without dust, but only 1 of 12 wrapped in dust. WR 122-14, which makes dust on and off and is as faint and nearly as red as ours, shows 0.45.
- Planted lines: of 367 red stars, 0.52 found in all, 0.30 in 95 of 100.
- The first blind measurer found that one nameless set held two different stars. We repaired that for the second round, after we had seen the first table, but not which row was our star.
- One of the two ordinary stars that show the light has a broad hump and no line.
- Less than 15% of the light in our circle comes from other stars.
- Our prepared sentence spoke of a pair of massive stars. A reader found that filters can't say so much, so we name only the Wolf-Rayet star.

**The carbon light again, with SPHEREx.** Passed: 7 of 9 known carbon stars recognized, 4 of 186 ordinary stars wrong (mark 6 of 100), planted light found in 78 of 100. Missed: enough pictures at 13 of 20 stars around ours (mark 15), and only 15 of 78 red stars told apart as giants (mark 35 of 100). So our star was not opened. The next pictures are due in about April 2027. That SPHEREx can see this light was shown before us by Crowther and Smith (arXiv:2609.28640).

**Young stars**
- 72 of the 186 had erupted, 18 changed strongly in another way, the rest are protostars. For the erupted ones alone the limit is 6 of 100. The same reading recognized 49 of 50 known carbon stars.
- The missed mark: 65 of 83 hydrogen lines fitted the paper's own table, at least 80 of 100 were asked. In nine spectra the tip of the line touches the edge of the figure, and the program gave no number. After the repair it was 71 of 83. By the letter of the plan the study would have ended there.
- A second fault, found later, gave wrong colors to 19 files. Corrected, no star shows the light either.
- 33 of these stars were called young partly because of their spectrum. A star with strong carbon light might have been sorted out there.
- Of the strongly changing infrared stars that Lucas et al. 2017 found, about 60% are probably young, and most of them change over years, as ours does.
- Spitzer's faint value at 24 micrometers (7.3 in October 2005) leaves little room for cold dust, which a young star would have. WISE's lists give 5.5 or 6.3 at 22 micrometers, perhaps because its picture is coarser. We didn't check that.
- Of 11 old giants none shows the carbon light, but one reaches 0.26. Eleven are too few to say much about a red giant with a companion.

**The color, Roman's pictures of 28 September 2026**
- *Our star.* 14.62 ± 0.06 at 1.6 micrometers and 12.05 ± 0.02 at 2.2 (2MASS, 1999), so 2.57 apart. Roman has 18.97 at 1.3 micrometers (filter F129, AB magnitudes), 6.92 above the value at 2.2. The path has 7.80 for a star so red. The difference, -0.88, is a factor of 2.2 in brightness.
- *The path* comes from 3,062 red ones among 7,964 ordinary stars in the 18 detectors of the same picture. 68 of 100 ordinary stars as red as ours lie within 0.26 of it.
- *The known stars* stand near the center of the Milky Way, in pictures of Roman's program 1054, each measured against the ordinary stars of its own field. Of 16 carbon stars six could not be used, because a neighbor stands too close or too few ordinary stars are as red. We counted that before any color was printed. All four without dust of their own came out bluer (at least three were asked). The 22 nitrogen stars were practice. Near the center of the Milky Way, where the ten stand, 21 of 100 very red ordinary stars are bluer, too, not 6 of 75 as around our star. (Very red: more than 2.2 magnitudes between 1.6 and 2.2 micrometers, as seven of the ten are. For ordinary stars like the three others it is 4 or 5 of 100.)
- *WR 102-1,* the one that did not pass, came out at +0.66, too red to judge. Its brightness may change, and its published values may come from different years. We cannot tell why it failed.
- *Ordinary stars.* One of the six bluer ones, a much brighter star, lies at -1.44, the next at -0.67. Of the 33 that are also about as bright as ours two are bluer, the lower one at -0.50. Some may be hot, young or dusty stars themselves.
- *With other values.* From 1.3 and 1.8 micrometers of the same day the distance is -0.72; the old values then only tell how much dust there is. With the values of 2005 it is -0.91. At 1.8 micrometers the star is 0.20 brighter in 2026 than the old values let expect. If it simply became brighter by that much, the distance is -0.68.
- *How sure the word is.* A star as faint as ours whose true distance is -0.50 would come out bluer in 76 of 100 cases, between in 13 and like a giant in 10.
- *The blind measurement.* Another agent got six stars under numbers: ours, three known carbon stars and two ordinary ones. It wrote its own programs and fixed its rule first. The four came out bluer, the two ordinary ones like a giant. It used the same tables of NASA and 2MASS, so it checks our programs and not the tables.
- *A star in front?* Roman's red picture (0.62 micrometers) shows no light at the place. An unrelated star bright enough to fake the color would stand so close in about 1 of 1,200 cases. Both were looked at after the result.
- *The missed check* on the star's places: by our own text a miss meant "can't tell". Its limit was wrong: 54 of 100 ordinary stars as bright as ours miss it, too, and a pass would have meant nothing either. Because dropping it helps our own guess, another agent, who had read the plan, decided. The result stays.
- *The order.* Plan, limits and programs were fixed before the look. The points of a second reader came 37 seconds after it. With its stricter rule for close neighbors 7 of 7 usable carbon stars are bluer.
- *We had expected the opposite.* An older value at 1.25 micrometers had seemed to put the star near the giants. Our estimate of their path was wrong by 0.7 magnitudes.
- *Left out before the look:* a second set of pictures, seven minutes later. In it ordinary stars come out up to 1.6 magnitudes too faint.
- We know of nobody who had looked at this star's color in Roman's pictures.

**Radio and X-rays**
- VLASS (3 gigahertz) saw nothing in four looks from 2017 to 2025, together below 0.3 millijansky. A twin of WR 140 at 5 to 8 kiloparsecs should have had 1.0 to 3.0 in November 2017, one of WR 125 1.1 to 2.8 if that star is 5.9 kiloparsecs away (0.1 to 0.3 with its older distance of 2). Twins of WR 19 and probably WR 137 would have stayed hidden. We thought of this comparison only afterwards.
- GLOSTAR lists 0.34 ± 0.06 millijansky at 5.8 gigahertz at the star, a candidate source by its authors' own word. One Wolf-Rayet wind at 5 kiloparsecs would give about a fifth.
- The X-ray source (XMM, Swift) fits an ordinary star 3.5 arcseconds from ours better, by about thirty to one.
- We don't know the distance. The dust on the way swallows about 3.3 to 4.4 magnitudes even at 2.2 micrometers.

**The three ways of measuring the flare of 2020:** single exposures corrected with NASA's table for burnt-out stars (54 and 76 times), the same without the correction (87 and 125), and the list unTimely (36 and 79).

**The spectrum we expect,** if we are right: carbon near 2.08 micrometers, roughly 75 Ångström strong, and helium near 2.06, roughly 27. At magnitude 12.1 that is easy for a middle-sized telescope. A radio look near 5 gigahertz before the spring of 2027 would say more about a companion.

**Chart.** `forecast.webp` is our own, drawn from WISE's values.

**Sources.** Williams 2019 (arXiv:1906.11595). Shara et al. 2009, 2012 (arXiv:0905.1967, 1106.2196) and Kanarek et al. 2015 (arXiv:1403.0975): the survey of 2006. Contreras Peña et al. 2014 (arXiv:1401.2336), Lucas et al. 2017 (arXiv:1708.02680). unTimely: Meisner et al. 2023 (arXiv:2209.14327). Spectra of young stars: Connelley and Greene 2010 (arXiv:1009.0547), Connelley and Reipurth 2018 (arXiv:1806.08880), Guo et al. 2021, 2024 (arXiv:2103.13335, 2401.14464). GLOSTAR: Dzib et al. 2023 (arXiv:2210.00560). Colors of Wolf-Rayet stars: Mauerhan et al. 2011 (arXiv:1105.5134). WR 140: Monnier et al. 2011 (arXiv:1111.1266), Dougherty et al. 2005 (arXiv:astro-ph/0501391). WR 125: De Becker and Raucq 2013 (arXiv:1308.3149), Richardson et al. 2024 (arXiv:2405.10454). WR 19: Williams et al. 2009 (arXiv:0902.4105). Known Wolf-Rayet stars: catalog of P. Crowther, version 1.36.

**Credits.** WISE and NEOWISE: University of California, Los Angeles, and Jet Propulsion Laboratory/California Institute of Technology, funded by NASA. Spitzer Space Telescope: Jet Propulsion Laboratory, California Institute of Technology, under a contract with NASA. SPHEREx: Jet Propulsion Laboratory and California Institute of Technology for NASA. UKIDSS Galactic Plane Survey (Lawrence et al. 2007, Lucas et al. 2008) with UKIRT, from the WFCAM Science Archive. 2MASS: University of Massachusetts and IPAC/Caltech, funded by NASA and the NSF. Roman Space Telescope: NASA and the Space Telescope Science Institute, programs 1053 and 1054, public star tables. MSX: from the NASA/IPAC Infrared Science Archive. VLASS: National Radio Astronomy Observatory. Based on observations obtained with CPAPIR at the CTIO 1.5-m telescope (camera: Artigau et al. 2004), and on observations obtained with WIRCam, a joint project of CFHT, Taiwan, Korea, Canada and France, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique of France, and the University of Hawaii. Both from the Canadian Astronomy Data Centre. The measuring was done with AI agents. The observations belong to the surveys. Text and tables CC BY 4.0, program Apache 2.0.
