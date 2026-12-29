# Eleven eruptions that behave like novae: files

`python3 numbers.py` checks the counts, the places and the brightness changes quoted in the entry and counts the tests. It also gives every picture in `vista_later.csv` its word again by the fixed rule and counts the shares. That takes under a second, without a network.

## eruptions.csv

One row per eruption, the strongest word first. Every value is copied from our study of that eruption.

| Column | Meaning |
|---|---|
| `first_seen_bright` | first day on which a picture shows it bright. Most began earlier, unseen |
| `ra_deg`, `dec_deg`, `place_in_words` | place (J2000), in degrees and in hours, minutes, seconds |
| `brightness_when_first_seen`, `brightest_value_we_have` | magnitude (larger = fainter) and the color of light. The colors differ, so rows can't be compared directly. "Overexposed" values are rough, 0.2 to 0.5 magnitudes |
| `change` | how much it rose or faded |
| `our_word` | our verdict |
| `what_speaks_against_or_is_missing` | the main weak points. "No spectrum" means: none that we know of |
| `already_listed_before_us` | who had the source in a catalog before, and as what |
| `checked_on` | when the lists were asked |

The row for Pavo follows the newer version of our draft paper (version 2, 24 December 2026). That eruption has an entry of its own, `asas-180735-5929-probable-nova-of-2007`.

## tests.csv

The tests of the ten eruptions without Pavo that were made before we looked at VISTA's later pictures, 127 lines, copied from the pages and plans of our studies. The tests that were missed or could not decide are in it, as far as those pages and plans name them. Small checks of the programs that passed are not all listed. Pavo's tests stand in its own entry.

| Column | Meaning |
|---|---|
| `eruption` | constellation and year |
| `test` | what was asked. Where another cause is named (a merger, a lens, a young star), "passed" means that the light met our mark against this cause |
| `mark` | the limit, set before the look unless `result` says something else. "none" or "see result" where no number was set |
| `outcome` | passed, in part, missed, can't tell, withdrawn, or no mark |
| `result` | what came out |

## what_was_seen.csv

122 lines: eruption, date, telescope, light and brightness. Plain numbers are magnitudes, mJy are millijanskys (radio light and spectral lines). The empty pictures are in it, too, with their limits where we have them. Values with "overexposed" are rough. Pavo's light curve is attached to its own entry.

## vista_later.csv

VISTA's pictures of 2021 and 2022: 11 of ours (eight eruptions), 13 of known novae and 20 of dwarf novae, one line each.

| Column | Meaning |
|---|---|
| `group`, `name`, `day` | ours, known nova or dwarf nova; name; day of the picture (UTC) |
| `years_after_eruption` | only for the known novae, counted from the day they were found |
| `light_um`, `ra_deg`, `dec_deg` | color of light in micrometers; the place we measured (J2000) |
| `magnitude`, `strength` | light within 0.6 arcseconds of the place, and how many times it stands above what the fit leaves over. Empty: no light. Strength below 3 doesn't count as light |
| `star_before` | brightest star listed within the circle before, if any |
| `scale_scatter` | how much the comparison stars scatter, in magnitudes |
| `planted_mag15_found` | share of planted stars of magnitude 15 that came back |
| `limit_empty_places` | the light that 2 of 100 empty places of the same picture exceed. The rule uses this one |
| `limit_planted_stars` | the magnitude at which 8 of 10 planted stars came back. "Down to" in the entry means this one. `17.0+` is 17.0 or fainter, `under 14` is brighter than 14 |
| `random_places_passing` | share of random places in the same picture that pass as "still there" |
| `word` | still there, nothing new or can't be used |
| `eso_program` | under which program of the European Southern Observatory (ESO) the picture was taken |

**The rule.** "Can't be used": the comparison stars scatter by more than 0.12 magnitudes, or fewer than 8 of 10 planted stars of magnitude 15 come back, or places are off by more than 0.05 arcseconds in the middle (not in the table, because it was at most 0.04). "Still there": brighter than `limit_empty_places`, strength above 3, and at least 1.0 magnitude brighter than `star_before`, if there is one. "Nothing new": everything else. If a place has several pictures, the word of the earliest at 2.1 micrometers counts.

**The same in plain words.** "Still there" means: light within 0.6 arcseconds of the place that only 2 of 100 empty places in the same picture exceed, and at least 1 magnitude brighter than any star listed there before. By chance about 2 of 100 random places pass, in Norma's picture 5. "Down to" is the magnitude at which 8 of 10 planted stars came back.

**The tests.** All marks were fixed before, and our own places were loaded only after the test on known eruptions had passed. Dwarf novae are the smaller relatives of novae.

| Test | Mark | Outcome |
|---|---|---|
| 13 known novae, 0.3 to 2.9 years old | at least 6 still there | Passed: 7. Four had nothing new, two pictures can't be used |
| 20 dwarf novae | at most 2 still there | Passed: 1. Seventeen had nothing new, two can't be used |
| Random places | at most 4 of 100 still there | Passed: 2.1 |
| Pictures that can be used | at least 28 of 33 | Passed: 29 |
| A second agent with 12 pictures without names | same word at our places and at 6 of the 8 others, brightness within 0.3 | Passed: 12 of 12, within 0.18 |
| Is the light the old star? | at most 0.10 arcseconds apart for yes, at least 0.20 for no | **Can't tell** for Sagittarius 2021 (0.14) and Norma (0.09 to 0.12) |

**The places of the two lights,** sharper than from WISE: Sagittarius 2021 at 17 58 26.461 -24 49 10.12 (15 August 2021), Norma at 15 48 09.868 -53 59 54.94 (2 August 2022). They rest on VISTA's star list. Two halves of the exposures, measured apart, agree within 0.01 arcseconds for Sagittarius 2021 and 0.03 for Norma. `ra_deg` and `dec_deg` in the table are the places where we looked.

**How the pictures were made.** Only raw pictures of these years are public. We loaded the rows around each place and put 2 to 6 short exposures together into one picture. Brightness and places come from older star lists: VIRAC2, made from VISTA's own pictures until 2019, and UKIDSS where VIRAC2 has none. One program measured all pictures under shuffled numbers, and names were joined afterwards. Two faults were found and repaired before a test picture was judged: 89 of 393 raw files gave their pointing as 0, 0 and had been dropped, and the program had read older copies of the list of places. Six of the 13 known novae stood at wrong or rounded places in the list we had used, so we took those of Gaia or VSX.

## norma_2020_wise.csv

The eight visits of the WISE satellite shown in the graph: middle magnitude and scatter of the good exposures at 3.4 and 4.6 microns. The error bars in the graph are this scatter. In February 2020, half a year before the first of them, WISE listed nothing at the place.

## The figure

`argon-line.webp` is our own. We drew it from our measurements of public SPHEREx pictures. Its numbers are not attached.

## The light we used

| Source | Light | What for |
|---|---|---|
| WISE, two visits a year, 2010 and 2014 to 2024 | 3.4 and 4.6 µm | all eruptions but Pavo |
| VISTA | 1.25 to 2.1 µm | before and after, eight places again in 2021 and 2022 |
| ASAS-3, Pan-STARRS1, SkyMapper, ZTF, ATLAS, Gaia | visible | rises, limits, Gaia's coarse spectra for Scutum |
| SPHEREx, 2025 and 2026 | 2.4 to 5.0 µm | the lines in Norma |
| ASKAP, MeerKAT, VLASS | radio | Norma. Nothing at Sagittarius 2014 and 2021, Scorpius 2016 and Ara 2020 |
| Webb, 2022 | 2.0 to 4.4 µm | what is left in Serpens |

## Not recalculated here

The program reads the tables and counts. It does not measure anything again. The strength of the lines, the comparison with 1,011 ordinary places and 30 known novae, the radio light, the comparison with other novae, young stars and mergers and every "at least" come from our studies. Of the VISTA pictures only the results are attached. The nameless measurements, the distances between light and old star, the times that a lens would have needed and the split of the dwarf novae into bright and faint outbursts are not recalculated either. The data and programs of our studies are not attached.

## Small things that are not on the page

**What the catalogs have.** Six of the sources stand in star catalogs, none of them as an eruption.
- Norma: a source without a kind. RACS has the radio light, SkyMapper the visible light of March 2021, VIRAC2 the faint star of before.
- Pavo: the star, as a strong variable and as an eclipsing pair (Mowlavi and others 2021, Gaia DR4).
- Scutum: the star, as a slow red variable (Gaia's catalog of 2022, and after it the AAVSO's list). As an eruption it stands in no catalog, but Brandon Lang published it as [a probable nova](https://github.com/yoitsblang/missed-explosions/blob/main/nova-scuti-2013-14/README.md) on 25 December 2026, six hours before us.
- Ara 2010: the light itself, as a source without a word that it vanished (AllWISE; CatWISE probably has a trace of it). Gaia DR4 calls the faint blue star there variable, without a kind.
- Scorpius 2010: the light itself, as a source (AllWISE J173103.69-332302.9).
- Sagittarius 2014: the light itself, as a star (VIRAC2). The list gives it a fast motion that is not real.

**Lists that could not have had these lights.** Not to stand in a list means something only if the list covers the place and the time.
- For Scorpius 2016, Ara 2020 and Sagittarius 2021 ten lists take in the whole sky and the year: the Transient Name Server, the alerts of Gaia and of ASAS-SN, the Central Bureau's page of new objects, the nova lists of Mukai and of Gray, Bishop's lists of new lights, VSX, SIMBAD and Skydex. That still says little, because most of them rest on visible light, which dust hides.
- For Sagittarius 2014 eleven lists could have had it, if somebody had reported it or if it looked like what they collect: the Central Bureau's page, Mukai's two lists (novae and unconfirmed novae), Gray's and Bishop's lists, VSX, SIMBAD, Skydex, and three lists of lens events and strongly changing stars made from VISTA's pictures.
- For Sagittarius 2016 it is eight: VSX, GCVS, the nova lists of Mukai and Gray, the Central Bureau's page, the Transient Name Server and two tables of the most variable stars in VISTA's pictures.
- The list of Zuckerman and others 2023, infrared outbursts seen by the same satellite, takes lights first seen from January 2015 to July 2020. That fits Scorpius 2016 and Sagittarius 2016. Its table has one of 30 September 2014, so Sagittarius 2014 is at the edge. None of the three is in it. By its rules it leaves out overexposed sources (brighter than about magnitude 8, though its table goes up to 6.5). The two of 2016 were overexposed, at about 6.3 or brighter, so it could hardly have had them, and we don't count it above. We asked it on 23 December 2026 for Sagittarius 2016 and on 27 December 2026 for all eleven: none is in it, and its nearest entry is 37 arcminutes from one of them.
- The Transient Name Server hardly covers the early years. Of its 217,109 entries 24 were found in 2009 to 2011 and 113 in 2014.
- OGLE looked at the places of Sagittarius 2014 and 2016 only now and then, in light that dust weakens a lot. It was closed from March 2020 to August 2022, so it saw neither Ara 2020 nor Sagittarius 2021. For Scorpius 2010 and 2016 we could not find out whether it watched the place. The northernmost nova in its atlas stands at declination -17.4 degrees, Serpens at -13.8.
- KMTNet's alerts begin in 2016. None of those up to 2024 lies within 50 arcminutes of Sagittarius 2014 or 40 of Sagittarius 2016, and it does not look at the place of Ara 2020.
- The largest list of strongly variable stars from VISTA's pictures (Lucas and others 2024) ends in 2019, before Ara 2020 and Sagittarius 2021. Scorpius 2016 was too bright for it and seen on two dates only.
- The list of Palomar Gattini-IR, an infrared survey, ends in November 2020, before Sagittarius 2021. That survey could have seen it, and we know of no public list of its later finds.
- Gaia began to look in 2014 and VarWISE uses WISE pictures from December 2013 on, so neither could see Ara 2010. For Scutum the alerts of Gaia began months after the outburst, ZTF began in 2018, and CRTS does not look into the band of the Milky Way.
- SIMBAD was asked in a copy of April 2026. The Astronomer's Telegram and the alerts of MOA could not be asked. The one list made from all of WISE's pictures, that of the WISE Transients Project, could not be had by 27 December 2026.

**X-rays: who looked where.** An empty list says something only if the telescope looked at the place.
- Norma: eROSITA covers this half of the sky. Its list of July 2026 has a faint source 5.5 arcseconds from ours. We can't tell whether it belongs to the eruption: its place is uncertain by 3.5 arcseconds, and a faint star stands closer to it. XMM-Newton looked here in March 2015 and didn't see it at that strength. XMM-Newton's list has weak sources 2 arcminutes away, and Chandra has sources from 3 arcminutes on, but neither lists ours. Swift's list has nothing within 10 arcminutes, so we can't say that it ever pointed there. Its wide monitor has no source within half a degree. Most of these looks came before the eruption.
- Serpens: XMM-Newton looked three weeks after the flare and saw hard X-rays that a red star 0.8 arcseconds away explains as well. Chandra looked in 2001 and has nothing at the place.
- Sagittarius 2014: no X-ray telescope pointed there between August 2014 and December 2015.
- Sagittarius 2016: Swift looked for 32 minutes on 9 June 2016, between the two bright states, and nothing bright showed. A very bright X-ray star, 1A 1742-294, lies only 59 arcseconds away and hides faint X-rays.
- Scorpius 2010: Swift's monitor and INTEGRAL watched in 2010 and list nothing, but they average over years. Swift pointed near the place in 2012, XMM-Newton in 2014 and 2023, all after the eruption.
- Ara 2010: only outbursts strong enough for the monitors are ruled out, for Swift about 30 thousandths of the Crab Nebula on a single day.
- Scutum: the monitors MAXI and Swift/BAT have no new source within half a degree.
- Scorpius 2016, Ara 2020 and Sagittarius 2021: the lists of Swift, XMM-Newton and Chandra have nothing within 60 arcseconds. They hold only places where these telescopes pointed, and we did not check whether they ever pointed there. The wide monitors see only bright sources. For Ara 2020 and Sagittarius 2021 they would have noticed one like the nine known ones that we compared.

**Radio.** Pictures of the places of Sagittarius 2014, Scorpius 2016, Ara 2020 and Sagittarius 2021 from 2018 to 2026 (VLASS, RACS, MeerKAT) show nothing. For Sagittarius 2014 and Scorpius 2016 that speaks a little against near novae of the usual radio-bright kind. It says little about distant ones. At Sagittarius 2014 and 2021 the deepest picture, MeerKAT's, was not usable, because bright gas around the place hid our planted sources.

**Norma.**
- Two counts that look alike: 0 of 1,011 is our fixed mark, the ordinary places where our program finds a line there. A later table asks how many ordinary places show as much light at exactly this wavelength: 0 of 1,018. In that table a fourth nova counts, WTP24abacpo, which stayed below the threshold of the mark. At 3.934 micrometers it is 0 of 1,016.
- A faint star of magnitude 16.5 (near infrared) stood there before. If it erupted and all dust lies between us, the distance is 11,000 to 22,000 light-years. Then the radio light was 2 to 9 times as strong as the brightest of 13 known novae at that age.
- Radio light of a thick warm cloud would be 3.5 times brighter at 1.66 gigahertz than at 0.89. Here both are about the same, 9 to 11 errors away from that. Colliding shells of gas explain it better. The two pictures were taken 75 days apart.
- On 60 days from November 2022 to July 2026 it faded as age to the power of -2.0 ± 0.3 (if it erupted on 27 February 2020) or -1.8 ± 0.2 (7 August 2020).
- The line of the first visit has 1.1 ± 0.2 times the light of the third. In the three known novae it got 1.8 to 2.6 times weaker. The light beside the lines fell to 0.74 ± 0.04.
- 7 of 30 known novae have any line that our program sees. A line of silicon at 2.48 micrometers that should come with the others is missing, but our limit there is weak.
- At this place the values scatter 1.33 times as much as their errors say. The errors on the page are enlarged by that, the marks were fixed for the smaller ones.
- Our own note before we knew the lines said: an ordinary nova is unlikely if it is farther than about 7,500 light-years, a nova with strong shocks fits best.
- We went through twelve other ideas, among them a planetary nebula, a symbiotic star, a supernova, a black hole here or in another galaxy, glowing carbon monoxide and a dying star that flares up again. All fit worse.

**Serpens.** The rise at 4.6 micrometers was at least 6.7 magnitudes. Webb sees two stars 0.12 arcseconds apart in August 2022, at 4.4 micrometers at least 12 magnitudes fainter than in March 2010. A star as bright as the brighter one lies this close by chance in 3 of 100 cases. Seven mergers were compared, the fastest lost 1.3 magnitudes in half a year, this light 4.2 to 4.5.

**Sagittarius 2014.** The chance that the two telescopes saw two different stars is 0.12% for a single light, and more in a search among many. The color puts a normal supernova no nearer than 400,000 light-years.

**Scorpius 2016.** A red star 1.0 to 1.1 arcseconds away is not the source. If it were, the rise would be only about 400 times. That is less than the 580 times of the largest known rise of a young star, and this argument would go. That nothing was there in March 2016 speaks for a nova, but we found that test only afterwards. The same holds for Ara 2020 and Sagittarius 2021.

**Ara 2010.** The faint blue star at the place fades by 0.115 ± 0.015 magnitudes a year, twelve neighbors by 0.000. That fits what a nova leaves behind. We saw the star before we made our rules and its fading after we had judged, so neither counts. The fastest falls we know from mergers at this wavelength are about half of our mark (1.25 magnitudes in 204 days, 1.1 in 164). The study should have ended when the first test failed. An agent who had no part in the result allowed one repair and one repeat, with stricter limits.

**Scutum.** The light near 496 nanometers grew two- to threefold while the red hydrogen line fell by half, as oxygen does in the thinning shell of a nova. We saw that only afterwards. In infrared light the star became redder from 2014 to 2018, so warm dust may have come later. That is usual after a merger, and many novae make dust, too. A late helium flash has little hydrogen, which speaks against it.

**Sagittarius 2016.** Of 49 known novae 33 lost at least 4.5 magnitudes in a year, the four mergers at most 2.0. Only three of those were measured over a full year. What mergers leave behind speaks against one, too: of four known ones in the Milky Way, three would still have been seen at this place from 2019 to 2024, when we saw nothing. The fourth, V1309 Scorpii, faded much more, and we could have missed one like it. So a merger is less likely, but not excluded. We made this comparison afterwards, without a mark. We have no infrared picture from between March and July 2016. A star 0.4 arcseconds away was there before and is still there.

**VISTA's later pictures.**
- **A star magnified by the gravity of a single one in front** doesn't fit either. If the old star was the one magnified, its light would have changed over at least about 21 years in Sagittarius 2021 and 43 in Norma. Both rose within half a year. We worked this out after the look.
- On 18 August 2022 Sagittarius 2021 still had 15.9 at 2.1 micrometers. That is brighter than the old star of 16.6, but below our mark, so the rule says "nothing new".
- We know of no publication on what these pictures show at our places.
- 12.3 and 12.8 are not too bright for the camera. A simple count of the light in a circle, without any fit, gives 12.28 for Sagittarius 2021 and 12.74 for Norma. It agrees with the older list within 0.1 magnitudes for stars as bright as magnitude 11.2.
- A light as bright as these two stands within 0.1 arcseconds of a random place by chance in 3 of 1,000 cases in Sagittarius 2021 and 1 of 1,000 in Norma.
- Where is the light? Single stars agree with the older list within about 0.01 arcseconds, so 0.14 arcseconds in Sagittarius 2021 and 0.09 to 0.12 in Norma would speak for another star than the old one, if the list has the old star's place right. In such crowded fields it can be off, so the word stays "can't tell". If it was another star, "30 times brighter" in Norma compares two different stars. That the light is new holds either way.
- The third agent's fault: at bright stars its program took a leftover of a few percent for a second star with negative light, so the first came out too bright. One known nova got 11.09 instead of 12.44, and Norma 12.53 instead of 12.78. Repaired, it gives 12.47 and 12.74.
- Nine of the 20 dwarf novae had faint outbursts (fainter than magnitude 17). Of the other 11 one was still there. With 10 or all 11 of them counted, chance alone gives such a difference in 1 of 60 to 1 of 85 cases. The program works out both.
- Three of the known novae were as old as Norma, 2.0 to 2.4 years. V1709 Sco still had 15.7 and V659 Sct 15.2, and at V3730 Oph nothing new was left. Norma had 12.8.
- The places of Scorpius 2010 and 2016 were not photographed deeply. Four of the seven known novae that still shone were fainter than 15.6, so such a rest would have been missed.
- Scutum 2014 shows a faint light in both colors, about 17 at 2.1 micrometers and about 18 at 1.25, so something is probably there. In this picture only 13 of 100 planted stars of magnitude 17 came back, so its brightness is only roughly known. It could be a star that the older list missed. And 2 of 100 random places pass as "still there" (5 of 100 at 1.25 micrometers), so one false alarm among our places would be no big surprise.
- In Ara 2020 there is a trace of light, 17.7. That is fainter than what we can see safely, and we don't count it. All seven known novae that still shone were brighter than 16.8, down to which we would have seen it.
- The twelve nameless pictures held four places of ours (three from this entry, one that isn't among the eleven), four known novae and four empty places.

**Ara 2020 and Sagittarius 2021.** In 2020 the color was that of dust of 800 to 1,200 kelvins. The comparison of these two, Sagittarius 2014 and Scorpius 2016 with 56 known novae, 45 young stars and three pairs that merged comes from our joint study of the four. Rare large outbursts of dwarf novae were not among the known ones that we compared, so for Ara 2020 one is not excluded. VISTA's later picture doesn't change that: nothing new was left in August 2022, as at 17 of 20 dwarf novae and 4 of 13 known novae. For Sagittarius 2021 it would have to stand within 40 light-years, and no near star is listed there. Its light was more than 16 magnitudes fainter in orange light than at 4.6 micrometers.

**Scorpius 2010.** Of 38 known novae followed for three years or more 34 had faded by more than 4.6 magnitudes. V1309 Scorpii, a merger, was down by 2.8 to 4.3, depending on how one counts. Only three mergers were followed to the same age, so up to 63% of all mergers could still lose their dust faster. From May to August 2010 the source got 2.5 times brighter at 1.25 micrometers, and we can't say why. An old supernova is very unlikely: detectors for neutrinos and gamma rays noticed nothing. Two X-ray binaries, CI Cam and GX 1+4, have one similar color.

**Our own mistakes, all corrected.** The "at least" numbers of three studies were too high at first (Ara 2020: 300, now 270; Sagittarius 2021: 950, now 900). NASA's correction for overexposed stars was overlooked at first. Sagittarius 2021 was first given as "6.1 or brighter". For Scorpius 2010 a table that mixes up two stars gave a fall of 7 magnitudes instead of 5.8, and early versions said that two X-ray telescopes had never looked near the place.

## Credits

WISE and NEOWISE (NASA, JPL-Caltech, UCLA; lists from NASA/IPAC IRSA), 2MASS, Spitzer (NASA/IPAC IRSA), Webb and Hubble (NASA, ESA, CSA, STScI), UKIDSS, DECam and NEWFIRM (NOIRLab), CFHT, XMM-Newton (ESA), Chandra and Swift (NASA), VLASS (NRAO), SPHEREx (NASA/JPL-Caltech), VISTA surveys VVV and VVVX (ESO), ASAS-3 (G. Pojmański, Las Campanas Observatory), Gaia (ESA, DPAC), TESS and GALEX (NASA, MAST), Pan-STARRS1 (STScI), SkyMapper, RACS and VAST (CSIRO), MeerKAT (SARAO), ZTF. The later VISTA pictures: based on observations collected at the European Southern Observatory under programs 198.B-2004 (the survey VVVX, D. Minniti and P. Lucas) and 104.20VA.001. Their brightness and places rest on the star lists VIRAC2 (Smith and others 2025) and UKIDSS Galactic Plane Survey (Lucas and others 2008). Known novae: Koji Mukai's list. Dwarf novae: VSX (AAVSO). This research has made use of the SIMBAD database, operated at CDS, Strasbourg, France.

In the words that ATLAS asks for: This work has made use of data from the Asteroid Terrestrial-impact Last Alert System (ATLAS) project. The Asteroid Terrestrial-impact Last Alert System (ATLAS) project is primarily funded to search for near earth asteroids through NASA grants NN12AR55G, 80NSSC18K0284, and 80NSSC18K1575; byproducts of the NEO search include images and catalogs from the survey area. This work was partially funded by Kepler/K2 grant J1944/80NSSC19K0112 and HST GO-15889, and STFC grants ST/T000198/1 and ST/S006109/1. The ATLAS science products have been made possible through the contributions of the University of Hawaii Institute for Astronomy, the Queen's University Belfast, the Space Telescope Science Institute, the South African Astronomical Observatory, and The Millennium Institute of Astrophysics (MAS), Chile.

Our tables, figure and text: CC BY 4.0. Program: Apache 2.0.
