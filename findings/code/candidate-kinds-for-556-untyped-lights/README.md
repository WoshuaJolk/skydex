# Tables, programs and details

- `kinds.csv`: the 556 lights with a candidate kind and the 12 with a smooth glow.
- `known.csv`: the 1,193 known lights of the test.
- `pictures.csv`: every answer to "is there a galaxy?".
- `later-flares.csv`: did a light come back? Alerts of the ZTF survey.
- `numbers.py`: counts the numbers of the entry again from these four tables. Plain Python 3. It was written by an AI agent that had no part in the search.
- `chart.py`: draws the picture (matplotlib, pillow).

## Columns that need a word

- `brightest_G`: magnitude at the brightest moment Gaia saw. A higher number is fainter.
- `lead`: how far the kind is ahead of the best other kind in the first program, in units of chi squared. We ask for at least 20. A high lead is no guarantee: the two mistakes in the test had 67 and 30, and suspected stars reach 468.
- `redshift_from_the_spectra`: read from the small spectra together with the kind. The scale ends at 0.08. 24 type Ia stand at this end and may be farther away.
- `galaxy_arcsec`, `galaxy_redshift_measured`: the galaxy in GLADE+ within 15 arcseconds that has a measured redshift. `true_brightness_by_galaxy`: absolute magnitude, if the light belongs to it.
- `kind_given_before_by`, `guess_of_Gaias_own_program_in_the_alert`: earlier work. `typed_in_the_register_since`: from Brandon Lang's public table of 30 December 2026.
- `suspected_in_the_star_list_VSX`: what VSX suspects ("UG" is an erupting double star, "SN" a supernova, ":" means uncertain). `galaxy_in_the_picture`: what a judge without names saw there.
- `known_from`: who says what the known light was. `our_word`: what our programs said.
- In `later-flares.csv`, `days_first` and `days_last` count from the report to the first and last alert. `alerts_with_new_light_then` counts alerts with added light more than 100 days before or 400 days after the report. Alerts of missing light don't count.

## The lights

30,094 reports from July 2014 to early 2020 were compared with all sources of Gaia DR4, within 1.5 arcseconds. A light counts if Gaia saw it in at most three half-years, in at least two periods, and at a mean magnitude of 19.8 or brighter: 6,401. Left out: lights of our earlier studies, lights with a kind in the register, in Gaia's alert list, in ZTF's Bright Transient Survey or in published tables, reports for which Gaia has several sources, and lights that VSX calls stars for certain. That leaves 3,268, among them 28 that had a kind from Brandon Lang alone. Read were those with a peak of 19.0 or brighter, seen on two nights or more: 1,889. The register's list was that of 22 December 2026.

## The method

Two programs, written separately, fit all spectra of a light together. Both use the same model spectra of supernovae (Vincenzi and others 2019, Hsiao and others 2007, SALT3 by Kenworthy and others 2021, P. Nugent, loaded with sncosmo) and a plain glow, in steps of redshift, dust and age. The first asks that the light also rises and fades like the model, within 30 in 100, and adds light of the galaxy behind (spectra of Coleman, Wu and Weedman 1980 and Kinney and others 1996). The second averages over all models and takes the usual brightness of each kind into account. Its redshift stands in the table. The place of a light is used only for the dust of the Milky Way. No program is given the distance of a galaxy.

A light is called "type Ia" or "collapsed star" only if both programs agree and the lead is 20 or more. It stays "unclear" if the dust makes no sense, or if it would be so near that it could be a nova of our own galaxy. "Smooth glow" means that a plain glow fits best. All else is "unclear", too. Programs and limits come unchanged from our earlier studies. The models aren't included here.

## The tests in full

The plan with all marks was fixed on 30 December 2026, before any of these spectra was opened. Known and unknown lights went through in an order drawn by lot. Test and answer ran once.

"At most" means: 95% certain.

| Known lights | Type Ia right | Wrong at most | Collapsed right | Wrong at most |
|---|--:|--:|--:|--:|
| peak up to magnitude 18 | 198 of 198 | 1.5 in 100 | 68 of 70 | 8.7 in 100 |
| 18 to 19 | 145 of 145 | 2.0 | 54 of 54 | 5.4 |
| of these 18.5 to 19 | 54 of 54 | 5.4 | 15 of 15 | 18 |

- **The two mistakes:** SN 2017byb and SN 2018kbe, both type Ia, were called collapsed stars.
- **Lights that are no supernovae.** 67 known ones, nearly all erupting double stars. None was called a supernova. But 10 of them couldn't be read by both programs, so only 57 say something. Before the opening, but after the plan was fixed, we added the rule that only readable ones count, and that fewer than 60 is too few. So this test isn't passed. 0 of 57 allows up to 5.1 in 100. 29 of the 57 are brighter than magnitude 17, only 13 fainter than 18. Torn stars, flares in galaxy centers and lens events were too few to test.
- **Same brightness.** In four steps of brightness (to 17, to 18, to 18.5, to 19) and for each kind alone, the share of mistakes was carried over to the 556: 1.3 mistakes expected, 12 at most.
- **Distance.** A fit means that both redshifts agree within 0.015. "By chance" is the average over all ways to deal the galaxies out among the lights. Within 0.0075: type Ia 71 of 80 (chance 20), collapsed stars 10 of 10 (chance 5). The three that don't fit: AT 2016rr, AT 2019mo, AT 2019vnr. Known lights: 78 of 79 and 29 of 29.
- **Second measurement.** Another AI agent got 210 numbered lights by lot: 120 with a kind from us, 30 unclear, 60 known. It saw spectra, days and brightness, but no name, place or date. It trained small neural nets on 645 other known lights and wrote its method down first. It gave the same kind for 109 and said "can't say" for 11. Of the known ones it had 57 right and said "can't say" for 3. All 60 known ones were supernovae, so this doesn't test other lights. Six of our 36 suspected stars were in the set, and it called all six supernovae, although "no supernova" was allowed. It had only 14 examples of lights that are no supernovae to test its method on.
- **More type Ia among the unknown?** Our program's own numbers were 75 against 63 in 100. With too few known lights that are no supernovae the plan allows no answer, so we claim none.
- **Pictures, round 1 (added later, rule written first).** 35 of the 556 lie within 10 degrees of the Milky Way's middle line. A judge who saw numbers only found a galaxy at 33 of them, at 19 of 20 known supernovae, at none of 20 other known lights and at 3 of 35 empty places.
- **Pictures, round 2 (the same).** 33 suspected stars: 20. Known supernovae, type Ia only: 18 of 20. Other known lights: 10 of 20. The seven doubtful stars: 5. Empty places: 14 of 40, and at most 8 were allowed. The deep pictures show some faint galaxy almost anywhere (14 of 30 empty places), the shallow ones too little (none of 10). So the round clears nobody. Such a gap between 20 of 33 and 18 of 20 comes by chance in 3 of 100 cases. Twelve pictures came from SkyMapper, which the rule didn't name.
- **Later flares (added later).** Asked: all of the 556 north of -27 degrees, 373. At least two alerts with new light, more than 100 days before or 400 days after the report: none. Known erupting stars: 8 of 34, in six cases about as bright as before. Known supernovae: 0 of 60. So 15 to 26 such stars could still hide among the 373. The rule was changed once after a first look. The first one also counted alerts of missing light, and then 36 of the 373 and 8 of the 60 supernovae stood out.

## How many could be wrong

- Among the 1,889 a quarter may be no supernovae (472). This is a guess. 0 wrong of 57 allows 5.1 in 100, that is 24.
- VSX calls 127 lights stars for certain. They were set apart before the test, because VSX is sometimes wrong. Both programs could read 116 of them, and seven were called type Ia: AT 2016hff, AT 2017fzj, AT 2017fzp, AT 2017ier, AT 2018agf, AT 2018cby, AT 2019ccf. Three of them have a lead above 80. AT 2017ier and AT 2016hff lie inside a galaxy. If all seven are mistakes, it is 7 of 173 or 4.0 in 100, at most 7.5. Of 472 that is 19, at most 35. With mixed-up kinds at most about 40.
- VSX suspects 258 of the 1,889. 242 could be read, and 36 of these got a kind: 33 type Ia, 3 collapsed stars. For 14 of the 36 VSX itself says "star or supernova". If 36 of 242 were the true rate of mistakes, "0 of 57" would come up in fewer than 1 of 1,000 cases, or in about 1 of 100 if only the 28 fainter ones count. So hardly all 36 are stars.
- One of the 36, AT 2016iwx, would be brighter than any known supernova here if its redshift were right.
- VSX also has an uncertain mark for 14 of the known lights. Three of these were supernovae (we called two of them type Ia, which is right). The other 11 weren't, and none got a kind. This is no fair sample, because VSX is corrected once a kind is known.

## Earlier work

- Brandon Lang marks AT 2018gfd, one of the 22, as faint for a type Ia.
- Gaia's guesses that differ from ours: AT 2016ity, AT 2017ju, AT 2017jda.
- Programs that read light curves (de Soto and others 2024, and the broker ALeRCE) had the same kind for AT 2019pa, AT 2019eom and AT 2019rpo. Haden Wasserbaech saw late hydrogen in AT 2019hlh, which fits a collapsed star.
- ASAS-SN's list of supernovae for 2018 to 2020 (Neumann and others 2023) has 12 of the 556 as "unknown". For six it gives the galaxy's redshift, and ours agree within 0.007.
- Three of the 556 have another supernova with a known kind 4 to 5 arcseconds away in the same galaxy: AT 2017eem (SN 2022hq), AT 2018chm (SN 2020rlz) and AT 2017hcu (SN 2023tmr). These are other explosions, years later. Their distances agree with ours.
- Two of the 12 with a smooth glow were reported again years later, AT 2018gti (AT 2025gke) and AT 2019hlr (AT 2026zcs). They are probably erupting stars.

## Not as planned

186 of 3,209 lights have no spectrum at ESA (asked three times). One loading program was replaced by a faster one that gives the same values. Two small counting programs that aren't part of the test were repaired.

## Not counted again by `numbers.py`

The steps from 30,094 to 1,889, the 57, 116, 242 and 258 (which lights both programs could read), the second measurement, and the comparison with ASAS-SN. These come from the study's own files.

Pictures: Legacy Surveys / D. Lang (Perimeter Institute), Pan-STARRS, DECaPS and SkyMapper, partly through CDS in Strasbourg. Tables, text and picture CC BY 4.0, programs Apache 2.0.
