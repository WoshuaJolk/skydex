# 2MASS J18083208-1725549: tables and numbers

`python3 numbers.py` recalculates the brightness changes quoted in the entry from `lightcurve.csv`. It needs Python 3 and nothing else.

**lightcurve.csv** (68 rows): `year`, `survey`, `band` (J, H, K, or 3.4 and 4.6 for micrometers), `magnitude` (Vega), `error`, `kind`, `note`. "published" is a value from the survey's own catalogue. "measured" is ours. "measured, burnt out" means that the star's core was too bright for the camera and its brightness comes from the outer parts, with a larger error. A row without an error is a limit: the star was fainter than that.

**Numbers in the entry that this script does not recalculate**, all from our study:
- the total light in 2006 against 1998 (6 to 9 times) and the share of the light that the dust gives off today
- the temperature of the glow, from 306 SPHEREx measurements of August 2025 to October 2026
- the tests on neighbours and hidden stars
- the picture of 29 July 2022: we measured 17.0 at 2.2 micrometers, but only 12 of 100 planted stars of magnitude 17 came back (82 of 100 at 16.5), so the entry says "about 17 or fainter"

**Pictures.** The 1998 cutout is 2MASS Ks, taken from the CDS HiPS copy. The cutouts of 2016 and 2019 are VVVX Ks tiles from ESO (programme 198.B-2004, files ADP.2021-09-23T09:45:38.401 and ADP.2021-03-12T18:15:38.908). All are turned to north up, 40 arcseconds wide, without marks. The figure is our own (UKIDSS, VVVX, WISE).

## Details that didn't fit on the page

None of the numbers from here on is recalculated by `numbers.py`. They come from our study and two later ones on the same star.

**The night of 2006.** One exposure in each color, all within 20 minutes. Hidden test stars, of which only the brightness wasn't told:

| Color | As bright as ours in 2006 | As bright as ours in 1998 | Our star, 1998 and 2006 |
|---|---|---|---|
| J | 12 of 12 within 0.17 | 8 of 8 within 0.22 | 12.54, 10.25 ± 0.09 |
| H | 12 of 12 within 0.16 | 8 of 8 within 0.14 | 9.98, 7.79 ± 0.11 |
| K | 5 of 5 within 0.12 | 8 of 8 within 0.10 | 8.52, 6.19 ± 0.20 |

- In H, stars with a very wide burnt core come out up to 0.15 magnitudes too bright, and ours is one of them. Two other ways of measuring K gave 6.39 and 6.41. The first helper had 10.13, 7.87 and 6.41.
- The light lies within 0.21 arcseconds of the place of 1998.
- Spitzer never photographed the place. Its nearest picture that we found ends 8 arcminutes away.

**The light since then.**
- In March 2010 our fit puts the light 1.0 to 1.4 arcseconds west of the old place, very probably because the star is burnt out there and has a bright neighbor. In NASA's list 12 pictures lie on average 0.1 arcseconds from it. From 2014 on it lies within 0.6 arcseconds.
- From two colors the dust had 470 to 530 K in 2014 to 2016 (burnt-out pictures), 430 in March 2017 and 370 to 390 from 2019 on.
- Redder from 2014 to 2021: 0.89 magnitudes, 0.38 to 0.42 without burnt-out pictures. NASA's own list gives 0.47, or 0.78 with NASA's correction for burnt-out stars.
- SPHEREx, 2025 and 2026: faint stars that it can't separate give 337 to 357 K, more dust in front up to 378 K. The limit at 2.2 micrometers is 4.1 millijansky, against 262 in 1998. No dip from frozen carbon dioxide at 4.3 micrometers. For water ice at 3.05 the data are too weak.
- In 2010 the star and its dust gave off as much light as in 1998 if the dust in front dims 2.2 micrometers by 1.2 to 2.1 magnitudes.
- If the star is 8 kiloparsecs away and dimmed like its neighbors, it shone like 2,000 Suns in 1998, 17,000 in 2006 and 3,500 in 2010, and the dust gives off 500 to 1,300 today. We don't know the distance. At twice the distance all are four times as large.
- IRAS saw a source of 1.6 jansky at 12 micrometers in 1983, 61 arcseconds away, most likely our star and a second one together. The bright state of 2006 alone would give about 1.9, so the star was very probably not that bright in 1983.

**When did it flare?** Between August 1998 and March 2010. AKARI passed over about 24 September 2006 and 22 March 2007 (dates calculated from its path). Its list gives 2.32 jansky with an error of 7.4%, and that error comes from how far four passes lie apart. If the light was steady within each season, it stepped by 26 or 30%.
- Test: of 812 steady giants under 1% show an error of 5% or more, of 7,341 pulsing giants (Miras) 71%.
- One bad pass: 2 of 91 clean sources seen in one season only have an error as large, at most 7 in 100.
- WISE in March and September 2010: 3.39 and 3.48 at 12 micrometers. Can't tell, the camera itself shifts by up to 0.25.
- A deep-red plate of 1980 lists nothing there, which says nothing: half of the equally red stars that are as bright as ours was in 2006 are missing, too.
- Pictures that don't help: CTIO of 19 October 2005 ends 5 arcminutes beside the star, against its archive's outline. ESO of 9 September 2007 and Pan-STARRS of 2009 are in green and red light, where the star is far too faint. The Japanese archive (SMOKA) and Gemini's weren't asked.
- Two public pictures by the telescope UKIRT are measured now, in the follow-up of 27 December 2026: UWISH2 of 14 August 2010 near 2.1 micrometers and UWIFE of 26 July 2012 near 1.6. They can't date the start of the flare, because WISE saw the star bright in March 2010 already.
- An echo of the flare on gas clouds would be too faint for the VVVX pictures, unless the star stands in a dense cloud. We worked that out and searched no pictures.

**Which lists could have the star or its flare.**

| List | Reaches the place? | What it says |
|---|---|---|
| A copy of SIMBAD, VSX, GCVS, Gaia EDR3 | yes | nothing |
| AllWISE | yes | nothing within 33 arcseconds, though the star was bright in 2010. So lists built on it can't have the star |
| unTimely, millions of changing WISE sources | built on names from AllWISE | nothing, which says little |
| Lucas et al. 2024, Navarro et al. 2020 (survey VVV) | no. VVV covers longitudes -65 to +10 (Minniti et al. 2010, arXiv:0912.1056), the star is at 12.6. The later extension VVVX covers the place, but these lists keep to the first area | nothing, which says nothing |
| Transient Name Server | no. It is the official place for such reports since 1 January 2016 (arXiv:2007.05546), ten years after the flare | nothing within 0.3 degrees |
| Masers, 37 tables, of 42 planned | in part. One is a survey of the whole strip from longitude 5 to 45, within 3 degrees of the middle plane, 92% of it covered (Sevenster et al. 2001, astro-ph/0011259). We didn't check each of the other 36. Most hold chosen stars, and four have no source of their own within 5 degrees of the star | nothing. BAaDE published 13,218 spectra, about 70% of the stars it looked at with that telescope. Ours fits its rule for choosing stars, so a spectrum may exist |
| MeerKAT's list of the plane | yes, nearly everything above 0.25 millijansky | nothing |
| VLASS, NVSS, TGSS, RACS-low and RACS-mid in several versions, RACS-high | yes, less deep | nothing. These are nine lists, but only four surveys |
| X-rays: ROSAT's list of the whole sky | yes, but far too short | nothing |
| X-rays: Chandra, XMM-Newton, NuSTAR, NICER, Swift | only what they pointed at. Swift looked for 13 minutes by chance, the others never | nothing |
| X-rays: eROSITA's public list | no, it covers the other half of the sky | not asked |
| Spectra: ESO, Keck, MAST, the Canadian archive, APOGEE | only what somebody pointed at | nothing. Three of 13 Keck instruments and NASA's infrared archive didn't show our test source, so they count as not asked |

**How far would radio light of a slow nova show?** With MeerKAT, if as bright as today: RR Telescopii 16 kiloparsecs, RX Puppis 9, HM Sagittae 7 to 11, AG Pegasi 3. V1016 Cygni 8 or more with VLASS. RT Serpentis, V1329 Cygni, PU Vulpeculae and V2110 Ophiuchi can't be told. Our star's flare was 12 to 14 years old when MeerKAT looked, or older, and most of these novae were older when they were measured.

**The color of the rise.** The star rose by the same step in J, H and K. Among 30 pulsing giants 4 in 10 steps look like that, among larger steps 2 in 10. So the color doesn't speak against a pulsing giant.

**Why a merger is no longer our closest match.** Forés-Toribio and Kochanek (arXiv:2604.05019, tables 6 and 7) give the light of eleven merged pairs before and after their flare.

| Pair | Years after the flare | Light then, compared with before |
|---|---|---|
| M31-LRN-2015 | 10 | 10 times |
| V4332 Sgr | 13 | 123 times |
| V838 Mon | 17 | 32 times |
| OGLE-2002-BLG-360 | 18 | 23 times |
| Seven more | 0.3 to 6 | 4 to 370 times |
| **Our star** | **16 to 20** | **0.25 to 0.67 times** |

- Can our number be that wrong? Hardly. If no dust dimmed the star in 1998, a rough sum gives 0.7 for a glow of 349 K and about 2 for 290 K. A dusty disk seen from its edge can hide up to three times more light, says the same paper. All three together would make about 6 times, still below 10, but not by much.
- Was 1998 really "before"? We can't show it. In 1996 and 1997 the satellite MSX detected the place (0.42 jansky at 8.3 micrometers with its best quality mark, 0.61 at 14.7 with a poor one), but that is mostly the light of warm dust. In the near infrared 1998 is the oldest look. If the star was then already shining about 15 times above its normal light, today's 0.67 would be 10 times "before", and a merger would fit. We have no sign of this and can't rule it out.

**Four more causes, and what speaks against them.**

| Cause | Against it |
|---|---|
| A dying star that flared up once more, like Sakurai's object | such stars are faint before, ours was bright in 1998. The dust of Sakurai's object had cooled to 206 K after ten years, here it has 350 K after at least 15 |
| A star that hides in soot now and then (R Coronae Borealis kind) | they don't flare up before, and usually come back after months or years |
| A cloud or disk that moved in front | it wouldn't make the star brighter first, nor the dust brighter in 2010 than in 1997 |
| An error in the pictures | three exposures and a satellite show the flare, three cameras the fall |

More on the causes on the page: 18 of the 21 known giants that dim behind their own dust lie close to the center of the Milky Way, ours doesn't. In the slow nova HM Sagittae dust dims the giant by about 1 magnitude at 1.2 micrometers. Ours lost 7.8 at 2.2. For a young star there is too little cold dust: 0.13 jansky at 70 micrometers, an eighth of the value at 22. Collapsed stars shone like 100,000 Suns or more. WISE J1810-3305 gave off hot dust already in 1998. The range for a merger holds for a flare like that of OGLE-2002-BLG-360.

**Our mistakes on the way, all corrected.**
- A temperature fit without weights gave 336 K instead of 349.
- The first limit at 2.2 micrometers, 0.9 millijansky, was too good. It is 4.1.
- "Half as much light as in 1998" was too sure. It is a quarter to two thirds.
- "Flared up for years" was never measured. Only one night was.

**Papers read for the comparison:** Tylenda et al. 2013 (arXiv:1304.1694), Steinmetz et al. 2025 (arXiv:2502.18365), Kamiński and Blagorodnova 2026 (arXiv:2605.17005), Forés-Toribio and Kochanek 2026 (arXiv:2604.05019), Evans et al. 2020 (arXiv:2002.00907), De et al. 2024 (arXiv:2410.14778), Beasor et al. 2026 (arXiv:2601.05317), Gandhi et al. 2012 (arXiv:1204.5745), Clayton 2012 (arXiv:1206.3448), Zijlstra 2006 (astro-ph/0605097), Jiménez-Esteban et al. 2021 (arXiv:2105.05122), Lucas et al. 2024 (arXiv:2401.14471), Kang et al. 2026 (arXiv:2511.22071).

The measuring was done with AI agents. The observations belong to the surveys.
