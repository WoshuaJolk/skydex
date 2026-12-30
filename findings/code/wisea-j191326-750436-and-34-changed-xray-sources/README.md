# Tables and program

`python3 findings/code/wisea-j191326-750436-and-34-changed-xray-sources/recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a few seconds).

An empty cell means: not measured, or it doesn't apply. X-ray light ("flux") is in 10^-14 erg per square centimeter and second, 0.2 to 2.3 keV, as in eROSITA's list: one eROSITA photon a second is 9.31 x 10^-13. This conversion assumes the ordinary spectrum of eROSITA's list, so for a source with an unusual one it can be off. Times are UTC.

## sources.csv: the 35

| Column | Meaning |
|---|---|
| `name`, `change`, `kind` | `change` is brighter, fainter or "not in the first list". "Active galaxy" means a galaxy with a feeding black hole. For eight of the 17 that rests on infrared color alone |
| `ra_deg`, `dec_deg` | For the bright ones the middle of their X-ray light now, for the faded ones eROSITA's place. The photons of listed sources were counted around eROSITA's place, those of the other seven around the first place that our program gave. These lie at most 17 arcseconds from the ones here |
| `day`, `observation`, `picture` | The Einstein Probe's picture. `picture` is the number in pictures.csv |
| `photons`, `sky`, `seconds` | Photons of 0.5 to 2 keV within 45 arcseconds, both cameras. How many of them come from the sky. Exposure of both cameras added, loss of light toward the edge included |
| `arcmin_from_middle`, `scale` | Distance from the middle of the picture, and the photons of the Einstein Probe that an unchanged source gives per eROSITA photon in equal time |
| `erosita_name`, `erosita_photons`, `erosita_seconds`, `erosita_likelihood` | From eROSITA's first list (eRASS1) |
| `times_2020`, `times_low`, `times_high` | Light now over light in 2020, with its range. For the seven that aren't in the first list: over the list's limit of 12 photons |
| `sure_factor` | "Clearly at least": see the rule below |
| `bright_enough_to_show_a_fading` | yes: belongs to the 759. One of the ten faded ones does not, because our picture of it was a little too short |
| `flux_2020`, `flux_now`, `flux_now_low`, `flux_now_high` | X-ray light, see above |
| `second_list_name`, `second_list_photons`, `flux_second_list` | From eROSITA's second list, an average of three passes, December 2019 to June 2021 |
| `second_list_over_first`, `now_over_second_list` | That average over the first pass, and our value over that average |
| `second_measurement_sure_factor` | `sure_factor` as the second measurement without names gave it |
| `seen_before` | What others had seen or measured |

Two sources have no name. J055836-3804 is at RA 89.64992, Dec -38.06444, J124223-3948 at RA 190.59654, Dec -39.80181.

## The other tables

- **galaxy.csv:** the galaxy's X-ray light from 2011 to 2024. XMM's value is measured from 0.2 to 2 keV (1.00 ± 0.20) and was raised by 8 in 100 to match eROSITA's band. It rests on 2013. In the same band the picture of 18 September 2013 alone gives 1.22 ± 0.24 (53 photons, likelihood 24), that of 30 April 2011 alone 0.77 ± 0.54 (about 12 photons, likelihood 1.3), which is no sure sighting. These numbers are from XMM's fifth list, joined pictures (5XMM-DR15, table xmmstack at HEASARC). XMM's older joined lists (4XMM, VizieR J/A+A/641/A137) give nearly the same: 53 photons with likelihood 21, and 11.5 with 1.1. The errors come from the photons alone. The two eROSITA points aren't independent: the average holds the first pass. Year 2012.52 stands for the two XMM observations 0675471501 and 0720251001 together.
- **comparisons-1.csv, comparisons-2.csv:** the 12,018 comparisons. `erosita_name` without its "1eRASS". 99 sources lie in two pictures, so there are 11,919 different ones.
- **pictures.csv:** the 320 pictures. `sources_compared` is the number of comparisons in each.
- **older-x-rays.csv:** older X-ray light of 16 of the 35, mostly from STONKS, which joins the lists of XMM, Swift, Chandra and ROSAT. In erg per square centimeter and second, in the band of the column `band_keV`. `highest_lower_end` is the highest single older value minus its error. `ours_in_that_band` is our value turned into that band. `does_the_place_fit` says where the older place is too far off to be sure. One entry beside CHX 18N, 26 arcseconds off, is probably another source.
- **other-pictures.csv:** 17 places that lie in more than one picture. `times_main_picture` is the light over that of the picture in sources.csv. Stars flare: 2MASS J03270237-3818179 was nearly gone a day later, and WISEA J112809.58-243733.6 shone on 22 April 2025, but hardly a day before or after. Most galaxies keep their light for days or weeks. IRAS 05472-2426 didn't: it was ten times fainter a month earlier and 14 times fainter six weeks later.
- **weaker-changes.csv:** 74 more changes that aren't counted in the entry: 46 weaker ones (clearly two to three times) and 28 at or near a picture's target. 24 of them were measured a second time, one failed. `kind_by_rule` comes from an automatic rule and wasn't checked by eye.
- **second-measurement.csv:** 130 numbered places. Columns with `their_` are the second measurement. `stays` is our mark, see below.
- **chance.csv:** what ordinary restlessness alone would give, from made-up samples.
- **visible-light.csv, visible-light-test.csv:** the galaxy's visible light, and the test of it without names. See "The galaxy's visible light" below.
- **dust.csv:** the infrared light of 161 galaxies. See "The warm dust of 20 galaxies" below.

## The rule

1. **Light now:** the photons minus the sky (from a ring 90 to 180 arcseconds around), over the exposure, over the scale.
2. **Scale:** 0.060 out to 22.5 arcminutes from the middle, 0.049 at 27.5, 0.040 at 32.5, 0.035 at 35, straight lines between. Three quarters of that for soft sources, where 35 in 100 or more of eROSITA's photons lie below 0.5 keV. It was fitted to 3,357 sources with 12 eROSITA photons or more, together with their restlessness.
3. **Limits:** for each count the value that chance passes in 2.3 of 100 cases, downward and upward. The upper limit of the light now is at least 3 photons.
4. **`sure_factor`:** the lower limit of the brighter value over the upper limit of the fainter one. 3 or more counts here.
5. **Fainter** also needs a likelihood of 10 or more in eROSITA's first list.
6. **Not in the first list:** 15 photons or more, a chance below one in a billion that the sky makes them, no listed source within 60 arcseconds, and a lower limit of at least three times 12 eROSITA photons.
7. **Bright enough to show a fading** (759): likelihood 10 or more, and `sure_factor` would reach 3 if the source had gone out altogether.

**Left out:** sources within 4 arcminutes of the target or the middle (10 for fresh alerts), extended ones and everything within 5 arcminutes of them, sources that eROSITA's team marks for visible light, clusters, remnants or bright neighbors, everything within 3 arcminutes of a source of 1,000 photons or more, strong glow, sources that only one camera sees, a neighbor with three times the photons within 90 arcseconds, marks of two pictures on the same spot of a camera, and everything farther than 35 arcminutes from the middle.

**One place passed and is still not counted.** Its light lies 44 arcseconds beside the listed source, so it is a different one.

**The second measurement:** a marked source stays if its `their_sure_...` is 2.5 or more (1.7 for the weaker ones) and the best values differ by a factor of 1.5 at most. As first computed 47 of 60 stayed, because the other AI agent had left the ratio empty for sources that the first list lacks. We worked these 12 out from its own counts. The same mark then holds for 59.

## What the program doesn't count again

- The photons themselves. They need the Einstein Probe's files, which are public at ESA's archive but not ours to pass on.
- The 270 square degrees in which a source missing from the first list could have been found.
- The ordinary change by a factor of 1.8 (1.7 to 1.9; 1.8 and 1.7 in the two halves of the pictures), and the made-up samples in chance.csv.
- The tests before the look: 576 of 665 invented new sources found, their light right to 1 in 100 in the middle. 273 of 292 risen ones and 68 of 74 vanished ones called so. None of 640 unchanged ones called changed, which checks the program and not the method. 13,519 empty places beside sources and 960 empty skies without a false find. The scale in 20 other pictures: 0.81 ± 0.11 of ours, 0.75 to 1.33 allowed.

## Notes on chance.csv and the zero point

- `ordinary_factor`: two of three sources lie within it, up or down. `share_that_jump`: a group that changes far more. "At most" is the limit that chance passes in 2.5 of 100 cases.
- `true_scale_over_ours` 0.81 means: the true scale is 19 in 100 lower than ours. `judged_with` says with which scale the made-up sources were then counted. "ours": compare with our 18 brighter and 10 fainter. "the lower one": compare with the 24 and 6 that the program counts with that scale.
- `share_that_jump`: the fit that gave the factor of 1.8 also wanted a group of 6 in 100 that jump far more (badly known, 3 to 10). Six in 100 would make about 63 brighter ones. We found 18, so a group that large isn't there.
- **The zero point can be wrong both ways.** Too high: in 20 other pictures the scale came out at 0.81 ± 0.11 of ours. Too low: eROSITA's list holds restless sources that it caught in a bright moment, by our estimate 10 to 30 in 100 above their usual light, and a scale fitted to them takes that in. The program counts again with other scales:

| Scale | Brighter | Fainter | Of the seven not in the first list | The galaxy, clearly at least |
|---|--:|--:|--:|--:|
| 19 in 100 lower | 24 | 6 | 7 | 4.2 times |
| as we used it | 18 | 10 | 7 | 3.4 times |
| 10 in 100 higher | 16 | 14 | 4 | 3.1 times |
| 23 in 100 higher | 9 | 21 | 2 | 2.8 times |

With the lower scale six more sources pass as brighter, with the higher ones none does. The last column is against 2020. Against 2011 and 2013 the galaxy stays far above three times with each of these scales. With the lower scale chance gives up to 6 faded ones (9 at an ordinary change by a factor of 2.0) and up to 7 brighter ones (17 at 2.0). So it explains a part of the ten that faded, but makes the brighter ones harder to explain.

## The galaxy's visible light

Measured on 17 public pictures of the Dark Energy Camera, with the light within 2.0 arcseconds of RA 288.361854, Dec -75.076711 (its place in VISTA's list) minus the sky in a ring from 6 to 9 arcseconds. The archive lists 23. In six of them the galaxy fell into a gap between the detector's chips. Days are UTC.

**Method.** Each picture is compared with earlier ones in the same color. A smooth fit through all lonely stars and galaxies takes out clouds and blur. `error` is the scatter of the same number among the galaxies nearest in brightness (12 or more), never below 0.015. It doesn't hold a flicker of the galaxy itself. A picture counts as changed from 8 in 100 and four errors on.

**visible-light.csv,** one row for each picture:

| Column | Meaning |
|---|---|
| `picture`, `day`, `light` | Name in NOIRLab's archive, day, and color (filter) |
| `brighter_by`, `error`, `against` | Our measurement in magnitudes (plus means brighter), and the pictures it is compared with. 0.55 magnitudes is 1.66 times the light. For the pictures of June and July 2016 it says how far each lies from the others of these months |
| `neighbors_middle`, `neighbors_largest`, `neighbors` | The same number for the galaxies around: middle, largest change, how many |
| `their_brighter_by`, `their_error`, `their_reference` | The measurement without names. It used one picture as reference, so for the table in the entry we subtract its mean of June (red light: June and July) 2016 |

- One picture is missing in the table, the near-infrared one of 31 May 2021: it shows only three galaxies to compare with.
- **How sure are the changes in blue?** The two nights of June 2016, our reference, differ by 0.07 magnitudes, more than any of the 30 neighbors did (0.05 at most). So the galaxy may flicker from night to night. That isn't sure: the measurement without names has 0.04 for these two nights, with an error of 0.035. We count it in twice: 0.033 magnitudes for the mean of the two June nights and 0.047 for the one later night. Added in squares to `error`, that makes the changes of 2017 and 2022 9 to 10 times the error, that of 2025 about 4 times, right at our mark of four. The bars of the later nights in the picture show this error. With only the June nights counted in it would be about 15 and 6 times. The measurement without names, against the first of these nights alone and without flicker, has 13 to 17 times and 8 times.
- **In near-infrared light** the galaxy was the same on 1 November 2020 as in September 2019, and 1.09 times as bright on 23 May 2021.
- **The new light,** what is there beyond June 2016, on SkyMapper's scale: blue magnitude 20.8 in June 2017, 20.7 in May 2022, 21.7 in July 2025, red 21.1 in June 2017. Blue minus red is about -0.3, unsure by about 0.2. The galaxy as a whole is red.
- **The neighbors:** of 23 galaxies seen on both late blue nights 22 stay within 4 in 100. One was 21 in 100 brighter in 2022 and 55 in 100 brighter in 2025. Its infrared color is that of an active center, so it probably changes itself.
- **Order of work:** the plan was fixed before the galaxy was measured. It wanted to compare 2022 and 2025 with 2016 and 2017 together, and said beforehand what to write if these early years disagree: "it changed before 2018 already, can't tell". They do. The numbers here were then made with the same program. After the plan was fixed we repaired two faults that don't touch the measuring.

**visible-light-test.csv:** another AI agent got small cutouts of 24 galaxies from 16 pictures, without names, dates or purpose. `added_light` is the share of the galaxy's own light that we had added at its middle on the days in `added_on`. `called_changed` is its answer. The marks, fixed before: at least 7 of the 9 with added light, at most 1 of the 11 quiet ones, and for the galaxy itself at most 0.10 magnitudes off ours. The other three are neighbors that our own rule had called changed.

## The warm dust of 20 galaxies

**Question.** If the X-rays of a galaxy's center jump, did the center grow stronger, or did gas move out of the way that had hidden it? The dust around knows: it is warmed by the center and glows in the infrared, months to a few years later.

**dust.csv,** one row for each galaxy:

| Column | Meaning |
|---|---|
| `number`, `group`, `ra_deg`, `dec_deg` | 20 galaxies whose X-rays jumped, and 141 ordinary ones whose X-rays changed by less than a factor of 1.5 |
| `partner_of` | For an ordinary one: the galaxy that it was picked for, by brightness, color and size in the infrared |
| `table`, `name` | Where to find one of the 20 here: nine are in sources.csv, eleven in weaker-changes.csv. Three of these have no name there because the first list lacks them |
| `name_in_transient_list` | Name in the Transient Name Server's list, within 5 arcseconds, if somebody reported its visible light as changing |
| `magnitude_2020`, `magnitude_2026` | At 4.6 micrometers: NEOWISE, December 2019 to August 2020, and SPHEREx, 2026 |
| `change`, `error` | Magnitudes, plus means brighter. SPHEREx sees all galaxies about 0.1 brighter, so only the difference between the groups counts |
| `magnitude_2020_minus_2014_to_2019` | Plus means: fainter in 2020 than on average before |
| `second_change`, `second_error` | The measurement without names or groups, by another AI agent with its own program |

- **The 20** are what is left of 33 galaxies that had grown brighter in X-rays. Left out: 8 with radio jets, 2 too bright for the camera and 3 that look very large. The galaxy WISEA J191326.74-750436.2 isn't among the 20.
- **The result:** 0.216 against 0.111 magnitudes, so 0.105 more (0.062 to 0.227). Luck alone does that in about 1 of 2,000 tries. Five of the 141 could not be used.
- **The rule,** fixed on 29 December 2026 at 17:43 UTC, before any of the 161 galaxies was loaded: "brightened more" if luck puts the group so far above the ordinary ones in less than 2 of 100 cases (one-sided rank test). A galaxy counts with at least one visit of NEOWISE, 10 good pictures of SPHEREx from 2026 and an error of at most 0.12 magnitudes. SPHEREx: up to 20 pictures in each of two half-yearly visits, 4.42 to 5.0 micrometers, brought to 4.6.
- **The tests before:** at least four of five published galaxies had to show their known change, and four did. The fifth, AT 2019qiz, had grown brighter where we expected it to fade, so it counts as missed. We also gave ordinary galaxies made-up rises of 20 to 60 in 100. The rule says "brightened more" in 2 of 100 tries if no galaxy rises, in 16 if 20 of 100 do, in 46 if 40 of 100 do, and in 79 if 57 of 100 do.
- **Without galaxies that others had noticed,** also worked out after the answer: seven of the 20 and nine of the 136 stand in the Transient Name Server's list. Without AT 2024qor alone the difference is still 10 in 100 (4 to 20, luck 1 in 900). Without all named ones in both groups 13 and 127 galaxies remain, and it is 9 in 100 (2 to 12, luck 1 in 35). That just misses the rule above, 1 in 50.
- **The second measurement,** marks fixed before its values were seen: at least 90 in 100 galaxies within 0.15 magnitudes of ours, once the middle difference is taken out, and less than 5 in 100 for luck between the groups. It gave 55 of 56, and 1 in 600.
- **Worked out after the answer:** counted from the years 2014 to 2019 instead of 2020 the difference is 0.056 (0 to 0.189, luck 1 in 70). So up to half may be a return to the older level.
- **A slip:** the plan allows an error of at most 0.12 magnitudes for each galaxy, but the program checked that only for SPHEREx. With the limit as written 19 and 131 galaxies remain, and the difference is the same.
- **Single galaxies:** four of the 20 rose more than 95 in 100 of the ordinary ones, where luck gives one. The second measurement finds two of the four, and hardly any rise in SB13 (0.09 magnitudes). All four stand in the Transient Name Server's list for changing visible light: AT 2018lmj (S109), AT 2021vgx (SB08), AT 2023rkf (SB09) and AT 2024qor (SB13). In SB08 Gaia had seen a flare in August 2017 already (on Skydex: flares-in-galaxy-centers-2014-2020). The infrared glow of AT 2024qor is on Skydex since 27 December 2026, measured by Ruturaj Bhosale (https://skydex.org/at2024qor-nuclear-flare-xray-dust-echo).
- **A first try** with NEOWISE alone, which ended in July 2024, failed one of its own tests and stopped before anything was seen.

## More things to know

- **The galaxy's fiftyfold:** 49 is the best value. Photons alone make it uncertain by 24 in 100, the scale of the two telescopes by about 20 more. Together 25 to 90 times fit in 19 of 20 cases.
- **The galaxy's place in the Einstein Probe's picture:** 15.5 arcminutes from the middle. 1,676 seconds of both cameras together, loss toward the edge already taken off.
- **V1221 Tau** is less sure among the six that had been as bright before: ROSAT's place lies 27 arcseconds off.
- **SDSS J083237.44+365613.9** is less certain than its number says: four in five of its photons of 2020 were softer than the light we compare.

## Where the data come from

- **Einstein Probe:** pictures of its Follow-up X-ray Telescope from ESA's open archive, CC BY-NC 3.0 IGO, credit: CAS, ESA, MPE, CNES. None of them is here.
- **eROSITA:** first list by Merloni and others 2024 (arXiv 2401.17274), second by Ramos-Ceja and others 2026 (arXiv 2607.27772). eROSITA is the main instrument aboard Spektr-RG, a Russian and German mission. The lists are public (eROSITA-DE).
- **Older X-ray light:** STONKS by Quintin and others 2024 (arXiv 2405.13630), XMM's fifth list at NASA's HEASARC, ROSAT's survey by Boller and others 2016 (arXiv 1609.09244), Junkes and others 1995.
- **What the sources are:** Gaia, AllWISE, the Million Quasars catalog, GLADE+, NED, SIMBAD, VizieR, and sky pictures of the Legacy Surveys.
- **Visible light of the galaxy:** Dark Energy Camera at the Blanco telescope, Cerro Tololo, from NOIRLab's Astro Data Archive. Brightness scale: SkyMapper DR4. Place: VISTA.
- **Infrared light:** NEOWISE and AllWISE (NASA/JPL-Caltech, IRSA) and SPHEREx (NASA/JPL-Caltech, IRSA and the public copy at Amazon). Radio lists for the jets: NVSS, SUMSS, RACS and VLASS.

Our tables, program, picture and text: CC BY 4.0.

Made with AI agents. No journal has reviewed it.
