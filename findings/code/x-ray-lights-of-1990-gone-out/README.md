# Which X-ray lights of 1990 have gone out? Files, rules and tests

`python3 check.py` counts the numbers of the entry again from these tables (plain Python, a second).

| File | What it holds |
|---|---|
| `all_260.csv` | The 260 sources that looked gone at first: what ROSAT's photons say, what stands there, whether they pass the strict bar, whether a hot white dwarf stands there (41 by the list, one by SIMBAD), whether a fast star had only moved away, how many galaxies stand at the four places beside. Without places: only the galaxies are published one by one |
| `candidates.csv` | The 44 bright and 27 fainter galaxies with place, center, time in ROSAT's view, photons, color and the light left today |
| `looked_again.csv` | ROSAT's later pictures of ten of them, 1992 to 1998 |
| `hot_white_dwarfs.csv` | The 44 hot white dwarfs of one list among the 9,015, with the light left by both bars |
| `weights.csv` | The 63 sources that lasted for days, lost 95% or more, and were above the brightness limit. One of them stands for so many on the whole sky |
| `chart.csv` | The numbers in the chart |
| `check.py` | Counts again |

- `color_hr1` is ROSAT's color: minus 1 means only soft X-rays (0.1 to 0.4 kiloelectronvolts), plus 1 only hard ones (0.5 to 2).
- `group`: `bright` up to magnitude 17.5 in red light, `fainter` below. Of the 46 fainter galaxies the table has the 27 whose place eROSITA still shows.
- `left_today_at_most_percent`: eROSITA's light within 90 arcseconds against the usual. "Today" means the end of 2019 to 2021.
- `chance_of_unrelated_galaxy`: how likely a galaxy that bright and that near stands there by accident, for one place.

## The rules

The plan was written down and frozen on 30 December 2026, before the 260 were opened.

1. **The group.** ROSAT's second survey list (2RXS) has 13,100 sources with a likelihood above 20 in eROSITA's German half of the sky. Left out: 473 with a warning mark, 571 spread out, 2,739 within 15 degrees of the Milky Way's plane, 12 at the edge of the half, 60 in holes of eROSITA's list, 230 at the Magellanic Clouds. That leaves 9,015. At 8,902 of them a tenth of the light would still show.
2. **Gone.** All of eROSITA's light (0.2 to 2.3 kiloelectronvolts, first three passes over the sky) within 90 arcseconds is below a tenth of the usual. The usual is eROSITA's rate for one ROSAT photon a second. It goes from 4 to 11 with ROSAT's color, in seven steps. It comes from strong ROSAT sources with a partner in eROSITA's list, in the two softest steps from 327 soft galaxies. If eROSITA lists nothing, the faintest light it lists in that part of the sky counts.
3. **The strict bar.** In the two softest steps (color below minus 0.7) a source that isn't a galaxy counts only if its light is below a tenth of a much lower usual: the low end (16 in 100) of all sources of that color, hot white dwarfs included.
4. **Real, flash or lasting.** ROSAT's photons within 100 arcseconds, pass by pass. Lasting: light in both halves of the time in view. Flash: more than half of the light within 5 hours that hold less than a quarter of the time.
5. **What stands there.** Within 30 arcseconds (35 below 30 photons, 15 round a rest that eROSITA still sees), in this order: known white dwarf or star pair, a star that could do it, a galaxy up to magnitude 17.5, a fainter galaxy or listed quasar, nothing bright.
6. **Chance.** The same rule at four places 5 arcminutes beside each source.
7. **The whole sky.** Bright galaxies that lasted for days, lost 95% or more, and shone above 10⁻¹² erg per second and square centimeter. Each counts as one over the share of the sky in which such a source would be in the group and its loss would show. That is raised a little for lasting sources that rule 4 doesn't recognize (7 of 60) and for galaxies hidden behind a chance star. Chance is taken off. The range is the luck of 14 found galaxies, 95 in 100.

## Hot white dwarfs and fast stars: found after the look

The first count had 260 gone and 198 that lasted. The plan's strict bar had been left out of it. With the bar, 206 and 151 stay.

Then we took the white dwarfs above 22,000 kelvin and brighter than magnitude 17.5 from the list of Gentile Fusillo and others 2021. 44 of these 2,478 stand within 40 arcseconds of one of the 9,015. By the first bar 41 look gone, and the other three have 11, 14 and 17% left. Hot white dwarfs of this kind keep their light. So it is the telescope's lower edge, not the stars. 26 of the 41 fall by the strict bar. We took the other 15 out, too. That leaves 191 and 137.

Last, a reader who wasn't involved, an agent of the same model, asked SIMBAD for names within 50 arcseconds of the 46 places without a galaxy, and looked for stars that move fast.

- **One more hot white dwarf:** 1E 0354.6−3650. It stands beside a brighter star like the Sun, so the list doesn't have it.
- **Three fast stars.** We ask eROSITA within 90 arcseconds of the place of 1990. These three had left that circle:

| Star | Its motion in a year | Distance from the ROSAT place in 1990 | In 2020 | eROSITA's light there, against the usual |
|---|--:|--:|--:|--:|
| Lalande 21185 | 4.8 arcseconds | 3 arcseconds | 145 | 107% |
| Wolf 359 | 4.7 | 14 | 130 | 205% |
| Epsilon Indi | 4.7 | 9 | 132 | 116% |

Our rule had called the first two places "nothing bright" and the third a "fainter galaxy", because Gaia lists the stars where they stood in 2016. No other of the 260 is a star that left the circle.

Neither step was in the plan. They leave 187 and 133.

**Four of the 133 are doubtful.** None stands at a bright galaxy, and they still count.

- CD−46 1161, a star like the Sun, is very probably a pair with a hot white dwarf. An extreme ultraviolet source stands 8 arcseconds from the X-ray place, Ren and others 2020 list the star as such a candidate, and its photons are as soft as those of hot white dwarfs.
- CD−43 14304 is a star pair with very soft X-rays. It just passes the strict bar (9.6%).
- One source stands 2 arcminutes from the middle of the galaxy cluster Abell 3809. It may be a piece of the cluster's spread-out light.
- One stands at the listed galaxy cluster CIZA J0553.4−0558. Clusters don't go out. Either the light wasn't the cluster's, or eROSITA's list lacks it.

**Could a soft galaxy look gone in the same way?** Of the 44 bright ones hardly any.

- Five of the 44 were as soft in 1990 as most hot white dwarfs (color below minus 0.7): RX J2317.8−4422, 2MASX J04592888−2229546, LEDA 3095728, LEDA 313292 and the bright spot beside 2dFGRS TGS905Z568.
- Their photons differ. Of the photons of hot white dwarfs 10 in 100 lie above 0.28 kiloelectronvolts, of these five galaxies' 30 to 42 in 100. For four of them a white dwarf's light would give that in at most 2 of 1,000 cases. For the spot, with 16 photons, it is 3 in 100.
- We asked how often known galaxy centers in the 9,015 look gone. It is 9 in 100 (11 of 127) in the softest step, below minus 0.9, and only 2 or 3 in 100 at every other color. Of the 44 only the spot is in that step.
- Among the 46 fainter galaxies four are in it: WPVS 007 and three that miss the strict bar. Two of these three have photons like a white dwarf's.

All 44 bright and 46 fainter galaxies stay, because the strict bar isn't for galaxies. Two of the 44 wouldn't pass it: LEDA 313292 and a bright spot 28 arcseconds beside the galaxy 2dFGRS TGS905Z568. Three of the 46 fainter ones wouldn't, either. White dwarfs that no list has can still hide among the 32 places with nothing bright.

| At those that shone for days | First count | By the plan | Without lookalikes |
|---|--:|--:|--:|
| Bright galaxy | 44 | 44 | 44 |
| Fainter galaxy | 47 | 47 | 46 |
| Known white dwarf, star pair or similar | 48 | 18 | 4 |
| Ordinary star that could do it | 13 | 7 | 7 |
| Nothing bright | 46 | 35 | 32 |

## The tests before the opening

| Test | Mark | Result |
|---|---|---|
| Known vanished sources, found again | at least 8 of 12 | 8 |
| Known short flashes, recognized | at least 5 of 8, at most 1 as lasting | 7, none |
| 60 steady sources called lasting | at least 44 | 53 |
| 58 empty places called real | at most 1 | 0 |
| 20 known galaxies and 20 known stars, right kind | at least 16 each | 16 and 19 |

- **The first test is weaker than it looks.** The plan didn't say which bar it uses. By the strict bar for all, 5 of the 12 pass. One of the eight is a white dwarf of 40,000 kelvin that hasn't faded. The four that failed shine today with 11, 23, 31 and 103% of the usual light, so our method didn't miss them.
- **Second measurement.** Another agent of the same model got the photons of 72 places without names, mixed with 53 steady sources, 8 flashes and 35 empty places, and used its own rule and program. All 72 came out as real and lasting. Of the 96 others 93 were right. One flash was called lasting.
- **Second count.** One more agent wrote its own programs for the lists, photons and later pictures before it opened ours. It got the same 9,015 sources, 258 of the 260, the same word for 241 of the 260 light curves, the same 44 galaxies, 3.5 by chance (2.8 to 4.1, from 30 other places beside each source), and 56 (29 to 96) for the whole sky. This count found the hot white dwarfs, but not the fast stars.

## The whole sky, compared with 2002

| | Number | Range |
|---|--:|---|
| Our 14 bright galaxies | 58 | 30 to 100 |
| With the fainter galaxies | 101 | 60 to 155 |
| The 6 of the 14 with a color below 0 in 1990 | 23 | 6 to 53 |
| The 2 of the 14 with a color below minus 0.4 | 5 | 0 to 24 |
| The 5 of the 14 without a known active center | 21 | 4 to 54 |
| Donley and others 2002, two methods | 52 or 119 | 18 to 240 (90 in 100) |
| The same, without active centers | 43 or 58 | 12 to 158 |

- The questions differ. Donley's galaxies lost 95% between ROSAT's survey and its own pictures from months before to about four years after. Ours had about thirty years. Three of our 14 were seen again in the 1990s, and all three still had about 15% or more. Donley and others also left out SBS 1620+545, because its X-rays were hard and gas had probably moved in front. 8 of our 14 were hard (color above 0).
- One photon a second stands for 5.5 × 10⁻¹² erg per second and square centimeter for soft sources (color below minus 0.4) and 16 × 10⁻¹² for the others, as in Donley and others 2002. The second value rests on a single source there. With 12 × 10⁻¹² the number is about 40 (18 to 74), with 20 × 10⁻¹² it is 67 (36 to 114). These and the 5 for a color below minus 0.4 need the full lists, so `check.py` doesn't repeat them.
- The 21 counts every galaxy with weak lines or without a usable spectrum as not active, so it is an upper value for quiet ones.

## The galaxies

- **Kinds** were set by hand after the opening, from spectra of Sloan, DESI, 6dF and 2dF, from SIMBAD and from papers. Sloan's own label agrees for 13 of the 15 active galaxies with a Sloan spectrum. It calls LEDA 3455843 an ordinary galaxy and 2MASX J08002690+1013088 one that forms stars. Those two rest on other lists. Three of the 44 are far quasars or blazars (redshift 0.53, 0.56 and 0.82).
- **Up and down.** Among the 9,015 are 15 that were ten times brighter around 2020 than in 1990. Swift saw the active galaxy at right ascension 90.319, declination −58.557 in December 2007 with 0.027 photons a second. The light of 1990 would give 0.015 to 0.020. 2MASX J05503948−2311173 had half to three quarters of its light of 1990 left from 2010 to 2012. XMM-Newton passed 2MASX J08002690+1013088 in October 2011 and saw about 60%. It passed the blazar PMN J1241−1456 on 27 June 2024 and saw 2.6 × 10⁻¹² erg per second and square centimeter (0.2 to 2 kiloelectronvolts). eROSITA's list has 0.5 × 10⁻¹² for 2020, and the light of 1990 would give 5.3 × 10⁻¹². So this one was dim in 2020, not gone for good. ROSAT's team wrote in 1999 that such survey lists are "biased towards sources with extreme variability" (Voges and others, section 3.3.4).
- **WPVS 007,** a well-known case that faded, is among the 133. It counts as a fainter galaxy, because our lists give no brightness for it.
- **2MASX J04592888−2229546.** Soft in 1990, only starlight in two spectra of the 1990s (Beuermann and others 1999). Swift caught no photon in 19 minutes in June 2014, where 8 to 13 were expected. eROSITA saw nothing in 2020, at most 3%. Then a second agent, asked to break it, found it at the edge of a ROSAT picture of 6 to 9 March 1993, about as bright as in 1990. ROSAT's own list has it as 2RXP J045924.2−222840. We had missed it: at the edge of a picture places are off by one to two arcminutes, and we had searched within one. A picture of 8 February 1993 can't tell. An active center that went out, a far star pair in the same direction or a torn star that shone for years would all fit.
- **LEDA 3095728.** As soft, and dark for Swift (2010, 2013), Chandra (2011) and eROSITA. Beuermann and others 1999, Véron and others 2010 and SIMBAD call it active. The only spectrum we know of missed its center and shows starlight, so our table says "unknown".
- **LEDA 435029.** 191 photons in September 1993, where 37 circles beside it hold 218, give or take 24. So it wasn't seen, and at most about half of the light of 1990 was left.
- **The later pictures** near an edge lose light. The 80 to 100% for March 1993 is corrected for that (71% without). A repeat with other circles gave 30, 18, 72, 33, 22, 25 and 40% where the table has 41, 15 to 30, 80 to 100, 37, 26, 27 and 45. So single values are good to about a quarter.

## What was changed after the opening

- One of the 260 places had an empty star list. We asked again and judged all 260 anew: 44 bright galaxies instead of 45.
- The kinds of the galaxies were set by hand.
- ROSAT's later pictures were counted after the second agent's find. That rule was written down before the counts.
- The strict bar was put back in, and the hot white dwarfs and three fast stars were taken out.
- Three of the first 198 were in view for 3 to 8 hours only, not for days. Nothing bright stands beside them. One of them is 1E 0354.6−3650, which we took out.

## Data and thanks

- **ROSAT:** second survey list (Boller and others 2016, VizieR J/A+A/588/A103), second list of pointed pictures (IX/30), photons from HEASARC. This work has made use of the ROSAT Data Archive of the Max-Planck-Institut für extraterrestrische Physik (MPE) at Garching, Germany, and of data and software provided by the High Energy Astrophysics Science Archive Research Center (HEASARC), which is a service of the Astrophysics Science Division at NASA/GSFC.
- **eROSITA:** This work is based on data from eROSITA, the soft X-ray instrument aboard SRG, a joint Russian-German science mission supported by the Russian Space Agency (Roskosmos), in the interests of the Russian Academy of Sciences represented by its Space Research Institute (IKI), and the Deutsches Zentrum für Luft- und Raumfahrt (DLR). The SRG spacecraft was built by the Lavochkin Association (NPOL) and its subcontractors and is operated by NPOL with support from the Max Planck Institute for Extraterrestrial Physics (MPE). The development and construction of the eROSITA X-ray instrument were led by MPE, with contributions from the Dr. Karl Remeis Observatory Bamberg & ECAP (FAU Erlangen-Nuernberg), the University of Hamburg Observatory, the Leibniz Institute for Astrophysics Potsdam (AIP), and the Institute for Astronomy and Astrophysics of the University of Tübingen, with the support of DLR and the Max Planck Society. The Argelander Institute for Astronomy of the University of Bonn and the Ludwig Maximilians Universität Munich also participated in the science preparation for eROSITA. The eROSITA data shown here were processed using the eSASS/NRTA software system developed by the German eROSITA consortium.
- **Swift:** This work made use of data supplied by the UK Swift Science Data Centre at the University of Leicester.
- **Lists:** This research has made use of the VizieR catalogue access tool and the SIMBAD database, CDS, Strasbourg, France. White dwarfs: Gentile Fusillo and others 2021, Ren and others 2020 (VizieR J/ApJ/905/38). Galaxies and stars: Gaia (ESA), GLADE+, 2MASS, Milliquas, Pan-STARRS, SkyMapper, the Variable Star Index (AAVSO). Spectra: Sloan, DESI, 6dF, 2dF.

Our tables and the picture: CC BY 4.0. The program: Apache 2.0.

Made with AI agents. No journal has reviewed it.
