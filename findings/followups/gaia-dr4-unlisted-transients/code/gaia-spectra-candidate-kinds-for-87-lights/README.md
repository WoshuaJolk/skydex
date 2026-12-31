# Candidate kinds for 87 lights: files, method and details

`python3 recount.py` counts every number of the follow-up again (plain Python 3, a few seconds). It reads the tables here, the entry's own `catalog.csv` and logs, and `known.csv` of our entry `candidate-kinds-for-556-untyped-lights`.

## Files

| File | What is in it |
|---|---|
| `kinds.csv` | The 87 lights with a candidate kind. `lead_over_the_other_kinds`: how far the best model is ahead. `redshift`: from the second program, `redshift_first_program`: from the first. `at_the_edge`: "yes" where the first program puts the light beyond 0.08, the end of the second program's scale. These ten type Ia are probably farther away. `galaxy_redshift_is`: measured, estimate, or of another galaxy. `dust_AV`: dust that the fit finds, in magnitudes. `true_brightness_no_dust_corr`: with the galaxy's redshift where it agrees, else with ours, no dust taken off (for six lights the galaxy's redshift is an estimate or of another galaxy, see below). `kind_given_before_by`: who had given a kind before |
| `lights.csv` | All 794 lights. `name_server_entry_within_5_arcsec`: from the full list of 22 December 2026 and 1,078 newer names, up to 29 December (868 by Brandon Lang, 210 by others, all from Lang's public tables; other new names can be missing). `spectra_read_in`: here, or in our earlier entry `gaia-supernovae-missed-or-untyped-2014-2020`. `kind_by_others`: kinds by Brandon Lang and James Guillochon |
| `answer.csv` | The 289 lights asked (288 and the lead): our word, the reason for "unclear" where the first program had a kind or no spectrum was usable (two lights), redshift, dust, and the galaxy from the entry's catalog. `lead`: how far the best model is ahead of the next sort, other sorts of core collapse included, so it can be under 20. `type_ii`: "yes" where the best model is a type II (with hydrogen) and this lead is at least 20 |
| `galaxies.csv` | The 28 lights beside a galaxy with a measured redshift. `ned_flag`: the flag in the NASA/IPAC Extragalactic Database (first letter S = from a spectrum). `equal` is the line in the chart |
| `kinds-by-brandon-lang.csv` | Lang's kinds for 12 of the 794 lights (GitHub, yoitsblang/missed-explosions, `supernovae/types.csv` and `register_types.csv`, 28 December 2026), beside our word |
| `ztf-alerts.csv` | All 1,417 ZTF alerts at six of the eight dropped lights (ALeRCE, 30 December 2026). `isdiffpos` -1 means missing light, 1 means more light |
| `test.csv` | The 353 known lights of the test, how far they were dimmed, on how many nights they were kept, and our word. `not_read_because`: 38 lights could not be read, for want of a spectrum bright enough or of two usable nights. They count as unclear |
| `two_nights.csv` | Added on 31 December 2026. Lights seen on two nights only: 92 of our 93 (Gaia DR4 6549349729355593344 had no usable spectrum), and 375 type Ia and 128 core collapses of the larger test (step 8). `signal`: how far the spectra used stand out from the noise, all together. `days_between`: days between the two nights. `stray_share`: stray light compared with the light itself. `got_the_word`: 1 if we call it type Ia, for the known core collapses 1 if we call it core collapse |
| `known-brightness.csv` | True brightness of 210 known supernovae of the test, from their published redshifts |
| `programs/` | `fit.py`, `lean.py` (the same arithmetic with less memory, this one ran), `second.py`, `second_program.py`, `rule.py`, and the preparation of the models (`matrix.py`, `tmpl.py`, `tmpl2.py`). They need Gaia's spectra and the model spectra, which aren't included |

## Method

1. **Lights.** All rows of the catalog with `g_peak` at 19.0 or brighter, without those that our earlier entry had read: 289 with the lead. The earlier entry had read 88 lights of this catalog: 40 got a candidate kind, 48 stayed unclear.
2. **First program.** It compares all spectra of a light at once with models of supernovae and with a plain glow, in steps of redshift, dust and age. The light of the galaxy may mix in.
3. **Second program.** Another AI agent of the same model wrote it on practice lights without names and without knowing the first one. It treats stray light differently.
4. **Rule** (`programs/rule.py`). A kind is given only if both programs agree and the best model of the first is 20 ahead of every other kind (in units of its own misfit). The misfit must be at most 2.5. The light must not be fainter, dustier or fuller of stray light than the known lights behind these limits.
5. **Marks, fixed before the test:** at least 40 supernovae with a kind, at least 15 for each of the two kinds and 9 in 10 of them right, at most 1 in 20 of the other lights called a supernova. For lights with two nights alone: at least 10 with a kind, 9 in 10 of them right (it was 21 of 21). For the distances: 8 in 10 within 0.015, and better than by chance. All were met. The first count of the distances took every galaxy in the catalog, also four farther than 15 arcseconds: 37 of 39. Within 0.0075 it is 24 of the 28, by chance 6 or 7. The second program, whose redshifts we give, also uses how bright each kind usually is. The first one doesn't, and its redshifts agree for all 28 within 0.008. The distances don't catch every wrong kind: the one type Ia of the test that was called core collapse got 0.020, its listed redshift is 0.029.
6. **What the test is like.** Each known light was dimmed to the peak of one of the 289 and cut to its pattern of nights. The galaxy under it kept its full strength. For lights with two nights the match is only rough: 29 days lie between the nights in the test and 19 in the lights asked (middle values), and in the test more light of the galaxy mixes in. For these lights the test was too hard (step 9). All 353 had served in our earlier tests, with more nights. Six of them are rare sorts of explosions, and all six stayed unclear.
7. **The 48 other lights.** The plan counted all 48. With them the limit would be 6 in 100, or 17 of the 87. But 31 of them had no usable spectra at the chosen nights, so they could not have been called a supernova. Of the lights asked, only two had none. That was noticed only after the answer. So we counted the 17 that were read (9 dwarf novae, 8 galaxy centers): 16 in 100, or 46 of the 87. Since 31 December 2026 the 13 faint ones of the larger test count, too: 9.5 in 100, or 27 of the 87 (step 8). The limits are 95 in 100 sure.
8. **A larger test, 31 December 2026.** For our entry [on 556 other lights](https://skydex.org/candidate-kinds-for-556-untyped-lights) the same programs and limits read 1,193 other known lights, just as Gaia saw them. None of them is among the 353 here. 465 of 467 kinds were right, for lights with two nights 212 of 213. Of 67 lights that are no supernovae 57 could be read, and none was called a supernova. That test had asked for 60, so there it doesn't count as passed. 44 of the 57 are brighter than magnitude 18, but 255 of our 288 lights are fainter. So we count only the 13 fainter ones, together with the 17 of step 7, which were all dimmed to 18 or fainter: none of 30. Not counted are seven lights that the star list VSX calls variable stars and that were called type Ia. AT 2017ier and AT 2016hff of these lie inside a galaxy. For the other five we can't tell.
9. **Lights with two nights.** In our own test 8 of 53 dimmed type Ia with two nights got their word. For 93 lights that would be about 14, but 34 did. The larger test has 375 type Ia with two nights, and 187 got their word. The chance depends on the brightness, the signal, the days between the nights and the stray light. A smooth curve through the known lights gives it for each of ours. By brightness alone 27 words would be expected if all were type Ia (95 in 100: 22 to 33). With all four it is 36 (30 to 42). `recount.py` draws fewer times for these ranges, so they can differ by one. Gaia passed more often over ours: 4.4 usable spectra each, against 3.5 for the known type Ia. So 34 fits if at least about 70 of the 93 are type Ia. That no core collapse got its word fits as long as there are no more than about 20 of them. We made this comparison after we knew the answer. The brightness from the galaxies' distances (7 of 11 at -18.5 or brighter) allows up to 38 in 100 core collapses.

## Galaxy redshifts in the entry's catalog

35 of the 87 have one within 15 arcseconds. 28 are measured. Six are estimates from colors (flag P in the NASA/IPAC database), and one belongs to a galaxy 23 arcseconds away. We don't count these seven:

| Gaia DR4 | Catalog | Ours | |
|---|--:|--:|---|
| 4872027217719003776 (AT 2017klx) | 0.071 | 0.034 | Estimate, as Brandon Lang noted on 28 December (redshift there: 0.028). The neighbor ESO 360- G 012, 47 arcseconds away, has a measured 0.035 |
| 4614426967774323072 | 0.050 | 0.044 | Estimate |
| 1651764608666138496 | 0.051 | 0.048 | Estimate |
| 130837627393472512 | 0.037 | 0.033 | Estimate |
| 2152404035550825088 | 0.077 | 0.076 | Estimate |
| 2298149352695359360 | 0.028 | 0.035 | Estimate |
| 1215426064882550912 | 0.065 | 0.068 | Of a galaxy 23 arcseconds away |

## The dropped lights

| Gaia DR4 | ZTF | Alerts | Sign | Gaia saw the light |
|---|---|--:|---|---|
| 1653061070314834176 | ZTF18aakvzzq | 756 | all negative | 10 March to 15 April 2018 |
| 1624366359449951360 | ZTF18aasbjbq | 657 | all negative | 12 November 2017 to 16 July 2018 |
| 2975982500100480512 | ZTF22ablapol | 1 | negative | 7 May to 14 September 2018 |
| 1447357455668594176 | ZTF21acnhzee | 1 | positive, 4.5 arcseconds away | January and February 2015 |
| 2480148969819203200 | ZTF22abixrhi | 1 | positive, 4.9 arcseconds away | June and July 2017 |
| 2663267168225134464 | ZTF24abnmzsh | 1 | positive, 1.7 arcseconds away | November and December 2014 |

- At the first two the missing light grew at first, from magnitude 19.5 to 18.9 and from 20.5 to 19.4. That fits a light that was still fading. From 2019 on it stays the same.
- That a supernova can hide in ZTF's comparison pictures was known. The ZTF team allowed for it in its own sample ([Dhawan and others 2021](https://arxiv.org/abs/2110.07256)), and Lang lists 231 such places.
- For ZTF18aasbjbq Brandon Lang's table says that the comparison pictures were taken from 11 February to 11 April 2018. Gaia saw the light in those weeks. For the other two we don't know the days of the comparison pictures.
- Where we looked for an earlier mention of the missing light at ZTF18aakvzzq (30 December 2026): Lang's tables, the name server's list, a copy of Skydex of 29 December.
- 2975982500100480512 has the candidate kind core collapse from our earlier entry.
- 2663267168225134464 looks like type Ia in our spectra. Its alert of 2024 is a positive one, so we say nothing on whether it belongs back.

## Names

- 15 of the 476 lights of tiers A and B have an entry. Six were reported by others before the entry: AT 2015fm, 2016guv, 2016jjs (named by James Guillochon), 2017brp, 2019xkm and 2019zgn. Eight got names in December 2026: AT 2015my, SN 2015nb, AT 2016jqc, 2017kmc, 2017kmx, 2018naf and 2018nao from Brandon Lang, AT 2015gf from the entry's author. AT 2024ruc is a later event, 2.4 arcseconds from a light of 2015.
- AT 2015fm, 2016guv, 2016jjs, 2017brp, 2019xkm and 2019zgn fit the lights in place (within 0.4 arcseconds) and time.
- An empty answer of the name server isn't always right, as the entry says, too. For AT 2019xkm, reported in 2019, its second search came back empty.
- By Brandon Lang's tables four of Lang's 12 lights have an official type since 28 December 2026, sent in by Lang from the same Gaia spectra: SN 2019abei, SN 2015nb and 2015hl (type II), 2015ia (type Ia). Our word was core collapse, unclear, core collapse and type Ia.
- 12 of the 461 lights without an entry had been asked in the entry's second search (within 10 arcseconds), also without a match.
- Tier C, not counted: AT 2016aco (Pan-STARRS, 2016) and AT 2018mmj (reported by Fink in 2024) fit in place and time. AT 2016arv (Pan-STARRS, 28 February 2016) lies 0.05 arcseconds from Gaia DR4 731836146334459136, which Gaia saw from October to December 2018. A light that comes twice at one place is probably no supernova.
- ZTF19abdlfsw lies 0.1 arcseconds from Gaia DR4 33212367920766976, as the entry's catalog says, too. By Lang's table (`never_registered/possible.csv`) Garretson and others 2021 have it in their list.
- CRTS_OBC_577 of Drake and others 2019 lies 3.0 arcseconds from Gaia DR4 592587018765207936. The place in that paper is the galaxy's. Its peak is on 24 October 2014, Gaia first saw the light on 25 October.

## Where we asked for earlier kinds of the 87

The live page and its follow-ups, a copy of Skydex of 29 December 2026 (by place and by Gaia number), the name server's list, about 2,000 published tables, and Brandon Lang's tables.

## Data and models

Gaia DR4 spectra per pass and light curves (ESA, DPAC). Gaia DR3 classes: Rimoldini and others 2023. Transient Name Server. ZTF alerts through ALeRCE. GLADE+ (Dálya and others 2022). NASA/IPAC Extragalactic Database. Models: Vincenzi and others 2019, Hsiao and others 2007, SALT3 (Kenworthy and others 2021), P. Nugent, through sncosmo. Galaxy spectra: Coleman, Wu and Weedman 1980, Kinney and others 1996.

Made with AI agents. No journal has reviewed it.
