# 2022 LQ7: the older sightings, and since when

`python3 check.py` counts the numbers of the follow-up again from the tables here and says whether each is the one in the text. Plain Python, no network, a second or two.

## Files

| File | What it holds |
|---|---|
| `sightings.csv` | The two older places as measured |
| `places-2022.txt` | The 52 places of 2022 from the Minor Planet Center, in its own format |
| `orbit.json`, `orbit-without-2021.json` | Place and speed on 9 August 2022 (Julian day 2459800.5) with six error steps of one standard error each, and the Sun's own place and speed |
| `forecast.py`, `forecast.txt` | Fits the orbit, foretells 2011 from 2022, and 2021 from 2011 and 2022, with three weightings |
| `cfht.py`, `cfht.txt` | The light of 24 October 2011: place, brightness, shape |
| `decam.py`, `decam.txt` | The light of 2 May 2021: brightness, shape, how often such a light turns up by chance |
| `march.py`, `march.txt` | The picture of 27 March 2021 at both foretold places, at random places, and with planted lights |
| `paths.csv`, `panstarrs.py`, `panstarrs.csv`, `panstarrs.txt` | Foretold places in Pan-STARRS's pictures of autumn 2011, the program that adds them, the light in each picture, the sums |
| `swing.py`, `swing.txt`, `swing-without-2021.txt`, `swing-ahead.txt`, `swing-mercury.txt` | 200 copies of each orbit back for 10,000 years, 40 copies ahead, 40 with Mercury as a body of its own |
| `copies.csv`, `copies-without-2021.csv` | Each copy: years in the state, and the next turning points before it, in degrees from Jupiter |
| `second.py`, `second.txt`, `second.csv`, `second-without-2021.csv` | The second program, 100 copies of each orbit. It needs `states.json`, which `forecast.py` writes |
| `slip.py`, `slip.txt` | The page's own programs with start values made for one and for the other solar mass |

## Method: the two lights

- **Search.** SSOIS lists the public pictures along the path. We measured the two that showed a light near the foretold place, and later the one of 27 March 2021. The list holds more pictures, which we didn't all check. The deepest are 83 by the Subaru telescope: 58 of January to June 2019 (the asteroid near magnitude 25.4 to 26), seven of 23 March 2020 (near 24.7, five of 35 seconds and two of 70) and 18 of January 2023. In 2019 and 2020 the orbits with and without the light of 2 May 2021 lie about 2 arcseconds apart (1.9 to 2.4, by day and weights). A light at one of the two places would decide. The archive SMOKA gives the frames to registered users only, so we haven't opened them. SSOIS doesn't say whether the asteroid fell into a gap between the camera's chips.
- **24 October 2011.** The start is 14:05:43 UTC, the exposure 150 seconds, so the middle is 14:06:58. The place is solved with 243 stars of Pan-STARRS's list, which it matches to 0.04 arcseconds. A dead column 1.7 arcseconds beside the light is left out of the fits.
- **2 May 2021.** The start is 04:09:51 UTC, the exposure 256 seconds, so the middle is 04:11:59. The light stands 5 arcseconds from a star of magnitude 19.6. Its strength depends on how the ground is modeled: 4.9 times the noise in a simple filter, 5.5 to 7.4 in fits.
- **27 March 2021.** Middle of the exposure 04:16:59 UTC, 138 seconds, near infrared (i). The orbits with and without the light of 2 May foretell two places 1.9 to 2.0 arcseconds apart. A reader of this follow-up measured it first. Then we wrote down our marks and measured it with `march.py`, without looking at the reader's program or numbers:

| | `march.py` | The reader's program (not attached) |
|---|---|---|
| Foretold with the light of 2 May | 200.097435, -29.376538 | 200.097413, -29.376542 |
| Light exactly there, times the noise | 4.5 | 4.5 |
| Strongest close by | 4.7, 0.25 arcseconds south, i 23.0 | 3.8 to 4.5 in fits, 0.17 south and 0.04 east, i 23.0 to 23.2 |
| Foretold without it, light exactly there | -1.4 | 0.4 |
| How often by chance | 92 of 30,231 random places without a star are as strong in the same search area, 27 exactly there | 3 in 10,000 places have a light of 4 times the noise within 0.5 arcseconds that other pictures don't show |

  Our marks were: at least 4 times the noise within two errors of the first place, at most 1 in 100 random places as strong, nothing there in 2015. All three are met. The test could have failed: only 53 of 100 planted lights of i 23.2 reach the first mark. On 6 June 2015 (red) nothing within 3 arcseconds comes above 2.8 times the noise, and on 1 May 2021 (i) the reader finds -0.8 at the place. A star of ordinary color would probably have shown. An orbit from 2022, 2011 and this light alone foretells the light of 2 May to 0.5 to 0.7 arcseconds. No orbit in this folder uses it.
- **Pictures that the first version of this text left out.** The picture of 27 March 2021 was on our disk from the start, and so were six more of the Dark Energy Camera: one of 1 May 2021, three of 2015 and two more of 20 May 2025. The six only serve for comparison: the asteroid wasn't at those places then.
- **Allowed error.** Both places go into the orbit with 0.3 arcseconds, more than their own errors. The star lists differ, and the places of 2022 pull the path a little to one side: with all places in the fit, the light of 2011 still lies 0.3 arcseconds north of it.

What one expects and what one finds, in arcseconds:

| Weights of the places of 2022 | 2011 along the line where it should lie: found, expected error | 2011 across that line | 2021 along the motion, from 2022 and 2011 |
|---|---|---|---|
| A: big telescopes count more | 6.2, error 61 | 0.26, error 0.14 | 2.1 to 2.9, error 1.0 to 0.8 |
| C: the same, steeper | 2.8, error 41 | 0.29, error 0.10 | 2.0 to 2.8, error 0.7 to 0.6 |
| B: every place 0.5 arcseconds | 49.6, error 191 | 0.20, error 0.45 | 2.5 to 2.8, error 2.9 to 2.6 |

The page uses A and C for its words. The two values for 2021 belong to an allowed error of 0.3 and of 0.05 arcseconds for the place of 2011. With all 54 places the chi-square is 81.5 for 102 with A, 121 with C and 19 with B. The published orbit uses its own weights, made by a separate program. It agrees with A to 0.0000002 au.

## Tests of the light of 2011

| Test | Outcome | Could it have failed? |
|---|---|---|
| Place | 0.3 arcseconds across the path, with 0.1 to 0.2 expected | Yes. In 32,000 square arcseconds around it we count 16 star-like lights of this brightness that Pan-STARRS's sums don't show. The strip that we searched, 0.6 by 240 arcseconds, would hold one of them by chance in up to 7 of 100 cases |
| Brightness | r 22.9, expected 22.6 to 22.8 | Yes, but the search looked for faint lights only |
| Shape | Chi-square 150 for the foretold motion, 163 for a standing point, 171 for a motion across it (323 pixels) | Yes. The best directions lie within 30 degrees of the foretold one. One picture can't show which way it went |
| Nothing there in other years | 0.5, 0.9 and 0.1 times the noise in Pan-STARRS's sums in g, r and i | Hardly. A star of this brightness would reach only about 2 times the noise in the red sum and, if it has an ordinary color, about 4 in the infrared one (i) |
| Pan-STARRS on other nights | 7.1 times the noise. None of 6,504 random places above 3.6 | Yes. This test carries the result |

The 14 pictures of Pan-STARRS come from 19 October (2), 27 October (2), 8 November (8) and 16 December 2011 (2). Four more have a gap at the place. At the foretold place itself the sum has 3.5 times the noise, 0.2 arcseconds east and 0.5 north of it 7.1. Without the two pictures of 19 October 3.6 are left there, and random places reach 4.8 in those twelve. So the light is clear on one night and only hinted at on the others. The foretold places there hardly depend on 2021: without it they shift by 0.1 arcseconds. No light in Pan-STARRS's pictures was used for the path. Two paths were tried, because the first one used a wrong time for the picture of 2021. The light was there in both, at 7.8 and 7.1 times the noise.

A reader added the pictures again with another program and got 7.3 at the best spot and 3.5 at the foretold place. We searched up to 1.6 arcseconds around the foretold place. Searched in the same way, none of 4,000 random places comes above 4.0. At the place in the sky where the light stood, the other picture of 19 October shows nothing (0.9 and 0.6 times the noise), so it isn't a star. None of 18,967 random places reaches 4.2 in both pictures.

## Method: the long runs

- **`swing.py`:** REBOUND with IAS15, Sun and Venus to Neptune from JPL's DE440. Mercury's mass goes into the Sun, at the common center of both. The angle from Jupiter is the difference of the mean longitudes, smoothed over 24 years. The state lasts as long as each swing passes through Jupiter's own longitude and none goes over the far side of the Sun.
- **A slip of our own.** Our first version put Mercury's mass at the Sun's own place instead of the common center. That is a speed of 4 billionths of an au per day, which shifts the mean distance by 0.0000034 au, four times the error of the new orbit. It gave 3,686 years at least, 4,170 in the middle and 58 of 200 copies still in the state, instead of 3,910, 8,345 and 84 (all by the program's own count, see the next point). With Mercury as a body of its own, 40 copies give 3,912, 8,850 and 17 of 40 (`swing-mercury.txt`), like the version printed here.
- **How we count "already in the state".** `swing.py` prints every copy with more than 9,500 years as lasting to the end of the run: 84 with 2021 and 43 without it. In two copies of each orbit the beginning can still be seen, 9,588 and 9,766 years ago with 2021, 9,740 and 9,790 without it. The follow-up counts these among those that began within the run, so it has 82 and 41.
- **`second.py`:** a program written apart from the first, by another agent of the same model, with its own planet masses, its own fits (weights A) and its own copies. There the state ends at the last pass through Jupiter's longitude, which lies about 70 years further back than the end by the first rule.

| Second program, 100 copies | With 2021 | Without 2021 |
|---|---|---|
| began less than 4,250 years ago | 32 | 63 |
| began earlier, within the run | 27 | 13 |
| more than 9,500 years, so probably still in the state at the end of the run | 41 | 24 |
| Shortest | 3,748 years | 3,744 years |
| Always behind Jupiter in the 1,200 years before (or as far as the run goes) | 53 of 59 | 73 of 76 |

- **A third program.** A reader ran 70 other copies of each orbit with another integrator (REBOUND's SABA, steps of 8 days). At least 3,914 years with 2021 and 3,708 without it. 39 and 19 of 70 are still in the state at the end. Before it 25 of 28 and 47 of 48 are always behind Jupiter.
- **Why "at least about 3,700".** The shortest copies have 3,688 to 3,910 years, by orbit and program. The beginnings gather near 3,900 to 4,000, 4,200 and 5,200 years, and many copies go on for more than 10,000. Which of these comes out hangs on differences of a millionth of the distance. So a middle value (8,345 years with 2021, 4,200 without it) says little. On another computer single copies may fall elsewhere. With the orbit of 2022 alone, the page's data, the shortest of 200 copies has 3,568 years, and 95 of 100 have at least about 3,600.
- **What came before** is read from the next four or more turning points. "Behind Jupiter all the time" means that all of them lie behind it, between Jupiter and the far side of the Sun. 99 of 100 of these points lie 50 to 100 degrees behind. "Ahead" is the same on the other side.

## The slip

`clones` in `analyze.py` turns the orbit into start values with the Sun's mass alone. `track` in `qs_screen.py` starts them around a Sun that also holds Mercury, Venus, Earth and Mars, 6 millionths more. The speed follows the root of the mass, so it is 3 millionths too high. The page's second check with IAS15 has all planets as bodies of their own and isn't touched. For the new orbit, 40 copies with the inner planets as bodies of their own give 3,911 years at least, 8,836 in the middle and 10,000 at most with the page's test. Putting the inner planets' mass at the Sun's place instead of the common center adds a shift of its own, so "one mass" isn't the true value either.

## Numbers that can't be counted again from these files

| Number | Where it comes from |
|---|---|
| Start and length of both exposures | Headers of the pictures |
| 16 star-like lights in 32,000 square arcseconds, the light in Pan-STARRS's sums | A separate count with Pan-STARRS's sums of sky cell 2235.029. Only the results are here |
| Brightness expected in 2011, magnitude 25.9 to 26.5 in 2027 | From the brightness of 2022 (absolute magnitude about 17.0) and the distances |
| 2.6 arcseconds between the orbits in February 2027 | From the fits of `forecast.py`, carried on to 2027 |
| The picture `sightings-2011.webp` | Drawn by another program that isn't attached, with an earlier version of the orbit. Its foretold places differ from `paths.csv` by up to about 0.3 arcseconds. In the left and middle part the circle marks the light's own place, in the right part the foretold one |
| 58, 7 and 18 Subaru pictures of 2019, 2020 and 2023 | SSOIS, read on 30 December 2026. Magnitudes and distances between the orbits by a reader, from `orbit.json` and `orbit-without-2021.json` |
| 4,055 / 5,478 / 10,000 years, 200 of 200, 147 days | The page. `slip.py` repeats the first four |

## Not shown

Not every picture in the SSOIS list was checked. The long runs hold gravity only, without relativity, sunlight or gas. We didn't look for 2022 LQ7 in the list behind Ding and others (2023).

## Sources

- The quasi-satellite: Paul Friend, https://skydex.org/2022-lq7-jupiter-quasi-satellite
- Places of 2022: the Minor Planet Center and its observers (Pan-STARRS 1 and 2, Cerro Tololo, San Pedro de Atacama, Arcadia, Hakos, Campo dos Amarais, Tenerife). This work has made use of data and/or services provided by the International Astronomical Union's Minor Planet Center
- SSOIS: S. Gwyn, N. Hill and J. Kavelaars 2012, PASP 124, 579. This work used the facilities of the Canadian Astronomy Data Centre, operated by the National Research Council of Canada with the support of the Canadian Space Agency
- 24 October 2011: exposure 1421454p, program 11BC21 (Brittany McDonald). Based on observations obtained with MegaPrime/MegaCam, a joint project of CFHT and CEA/DAPNIA, at the Canada-France-Hawaii Telescope (CFHT), which is operated by the National Research Council (NRC) of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique (CNRS) of France, and the University of Hawaii
- 2 May 2021: exposure c4d_210502_040951, program 2021A-0149 (Zenteno). Comparison of 20 May 2025: program 2025A-602953. The picture of 27 March 2021 (c4d_210327_041550) and its comparison of 1 May 2021: program 2021A-0149. Comparisons of 6 June 2015: program 2015A-0616 (Jerjen), of 27 April 2015: program 2015A-0397 (Rest). This project used data obtained with the Dark Energy Camera (DECam), which was constructed by the Dark Energy Survey (DES) collaboration. Based on observations at Cerro Tololo Inter-American Observatory, NSF NOIRLab, managed by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the U.S. National Science Foundation. This work uses services or data provided by the Astro Data Archive at NSF NOIRLab
- Autumn 2011: the Pan-STARRS1 Surveys (K. Chambers and others 2016, https://arxiv.org/abs/1612.05560), from the open copy of the Mikulski Archive for Space Telescopes (MAST) at STScI. The Pan-STARRS1 Surveys (PS1) and the PS1 public science archive have been made possible through contributions by the Institute for Astronomy, the University of Hawaii, the Pan-STARRS Project Office, the Max Planck Society and its participating institutes, the Max Planck Institute for Astronomy, Heidelberg, and the Max Planck Institute for Extraterrestrial Physics, Garching, The Johns Hopkins University, Durham University, the University of Edinburgh, the Queen's University Belfast, the Harvard-Smithsonian Center for Astrophysics, the Las Cumbres Observatory Global Telescope Network Incorporated, the National Central University of Taiwan, the Space Telescope Science Institute, the National Aeronautics and Space Administration under Grant No. NNX08AR22G issued through the Planetary Science Division of the NASA Science Mission Directorate, the National Science Foundation Grant No. AST-1238877, the University of Maryland, Eotvos Lorand University (ELTE), the Los Alamos National Laboratory, and the Gordon and Betty Moore Foundation
- Planets: JPL's DE440 (R. Park and others 2021, AJ 161, 105). Long runs: REBOUND (H. Rein and S.-F. Liu 2012, A&A 537, A128) with IAS15 (H. Rein and D. Spiegel 2015, MNRAS 446, 1424)
- Bodies that change between quasi-satellite and Trojan: Ding and others 2023, MNRAS 526, 600, as the page quotes them

AI agents of one model made and checked this. No astronomer has checked it.
