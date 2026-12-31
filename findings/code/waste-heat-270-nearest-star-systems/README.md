# How much heat could hide at the 270 nearest star systems

`python3 check.py` counts the numbers of the entry again from the tables here (plain Python 3, no packages, no network).

## The method

1. **The list.** All systems with a star or a white dwarf in the list of C. Reylé and others (2021, VizieR J/A+A/650/A201, version of August 2023): 270 systems with 374 stars, chosen by distance only. By their measured distances two lie a little beyond 10 parsecs: Ross 440 (10.01) and G 100-28 (10.25, give or take 0.3). Without them it is 212 of 268.
2. **The star's own light.** Its infrared light is foretold from its brightness and color (2MASS, Gaia). The rule comes from practice stars 10 to 20 parsecs away, about 1,200 at 11.6 micrometers and 800 at 22.
3. **The measured light.** WISE at 11.6 and 22 micrometers, AKARI at 9 and 18, IRAS at 12 and 25. All entries of a list within 14 arcseconds are added up, so that no heat gets lost. For each light one color was chosen before the light was seen: the one that should give the best limit.
4. **The limit.** Measured light above the foretold light (never less than nothing), plus 1.645 times the error. That is a limit that holds in 95 of 100 cases.
5. **From light to watts.** The heat glows like a black body of one temperature and leaves evenly in all directions: watts = 4 pi x distance squared x light / K, where K is the light that a black body sends to us for each watt. K is in the column `jansky_per_1e-14_watts_m2`.
6. **Counting.** A system counts once, with its worst star. It counts for a size only if we expected to see half of that size. "Excluded" means that its limit is below the size. Humanity's use is taken as 2 x 10^13 watts.

Dust isn't taken away. Its glow counts as heat, so dust makes a limit weaker or puts a system under "not excluded". It never makes a system "excluded".

## The mistake in the forecast, and what it changed

The forecast was too high for 27 systems, and a forecast that is too high makes a limit too good. We found this after the result was open. In 11 close pairs the second star may be in the forecast twice. Nine systems have stars so bright that Gaia's color is off, one of them is also such a pair. Eight others got less light than foretold, for example because the list of WISE holds the wrong star there. All 27 are taken out, also where the limit would hold. By the rule fixed beforehand 230 systems would be excluded at 1,000 million, without the 27 it is 213. The column `foretold_too_high` names the reason.

## The 13 lights far above the forecast (5 errors or more)

They belong to 12 systems, because GJ 338 A and B are one. No cause changes how a system counts. That rule stood from the start.

| Star | All WISE entries, times the star's own light | Its own entry alone | AKARI, 18 micrometers | AKARI would need, for heat of 27 °C | Cause | How the system counts |
|---|--:|--:|--:|--:|---|---|
| HD 119850 (GJ 526) | 1.42 | 0.99 | 0.94 | 1.30 | the list splits the star into two entries | excluded |
| HD 191849 | 1.49 | 1.00 | 0.96 | 1.35 | split | excluded |
| HD 157881 | 1.41 | 0.96 | 1.03 | 1.29 | split | not excluded |
| 61 Ursae Majoris | 1.48 | 0.93 | 0.90 | 1.34 | split | can't be judged |
| Gamma Pavonis | 1.64 | 1.12 | 1.08 | 1.45 | split | can't be judged |
| GJ 338 A | 3.20 | 1.08 | 0.94 | 2.55 | its partner, 17 arcseconds away, was added in | not excluded |
| GJ 338 B | 1.56 | 1.56 | 0.94 | 1.39 | GJ 338 A runs into it | not excluded |
| GJ 66, a pair | 1.78 | | 1.03 | 1.55 | the two run together | not excluded |
| G 154-44 | 1.49 | 1.13 | too faint | | split, WISE marks the second entry as doubtful | excluded |
| UCAC4 379-100760 | 1.51 | 1.08 | too faint | | another star, known to 2MASS | excluded |
| SCR J1546-5534 | 10.75 | | too faint | | a red giant 9 arcseconds away, known to 2MASS and Spitzer | not excluded |
| SCR J0630-7643, a pair | 1.93 | 1.93 | too faint | | the forecast took half the light, with both stars it is 0.98 | excluded |
| HD 102365 B | 1.24 | 1.24 | too faint | | glare of a bright star 23 arcseconds away | can't be judged |

## GJ 570, the case that stays open

| Telescope | The orange star A | The pair B and C, 25 arcseconds away |
|---|---|---|
| WISE, 22 micrometers | 1.24 times its own light, 4.3 errors, with a warning mark in the list | 1.18 times |
| AKARI, 18 micrometers | 1.02, give or take 0.09. Heat needs 1.17 | 1.50. Heat needs 1.13 |
| IRAS, 25 micrometers, all three stars together | 0.93, give or take 0.14. Heat at A needs 1.14, at both 1.20 | |

AKARI and IRAS speak against heat at the orange star. The pair is too bright for AKARI and WISE, but not for IRAS. In 2012 H. Avenhaus and others saw an excess at the pair, too, and blamed a faulty value in WISE's first color ([arXiv:1209.0678](https://arxiv.org/abs/1209.0678), section 3.6.1). That can't explain our values, because we don't use that color.

## The test with made-up heat

Heat of six temperatures and three sizes was added to the numbers of 2,004 systems farther away, and the same program worked out the limits. In 17 of the 18 cases the limit lay above the true heat for 97 to 99 of 100 stars. The lowest case, 92.9, rests on 14 stars. The heat was added to the numbers in the lists, not to pictures. And this test didn't show the mistake with the close pairs, because it asks whether heat gets lost and not whether each near star's own light is right.

## Ten near stars with a second limit

These limits aren't part of the 213. All are for heat of 27 °C, in millions of times humanity's use.

| Star | Light-years | Telescopes | Limit | From brightness alone |
|---|--:|---|--:|--:|
| 61 Cygni A | 11.4 | LBTI | 62 | 1,650 |
| Tau Ceti | 11.9 | LBTI | 67 | not reliable |
| Groombridge 1618 | 15.9 | LBTI | 82 | 209 |
| Sigma Draconis | 18.8 | LBTI | 90 | 1,480 |
| Lalande 21185, a red dwarf | 8.3 | Keck | 115 | **59** |
| Epsilon Eridani, has known dust that shows | 10.5 | LBTI | 166 | not reliable |
| 107 Piscium | 24.6 | LBTI | 187 | 446 |
| Gliese 105 A | 23.4 | LBTI | 491 | **298** |
| Pi3 Orionis | 26.3 | LBTI | 675 | not reliable |
| Alpha Centauri A | 4.3 | Webb | 24 | 2,770 |

"Not reliable": the star is so bright that our forecast of its own light is too high. For Lalande 21185 and Gliese 105 A the brightness alone gives the better limit.

The Large Binocular Telescope Interferometer (LBTI: S. Ertel and others 2020, [arXiv:2003.03499](https://arxiv.org/abs/2003.03499)) and Keck (B. Mennesson and others 2014) link two telescopes so that the star's light cancels. They looked for dust. We turned their values into watts for heat spread in a ring where a body has 27 °C by itself. That depends on the model: with a simpler ring of our own the values for the eight LBTI stars move by up to about a third.

Webb would have seen dust with 8.3 parts in 10 million of the light of Alpha Centauri A clearly, 21 times above the noise (C. Beichman and others 2025, [arXiv:2508.03814](https://arxiv.org/abs/2508.03814), model ABA 3). For a star of 1.5059 Suns that is 24 million times humanity's use. It holds for a belt in the plane of the two stars.

## Counted again

`recount.csv` comes from a second program, written by a reader who hadn't made the search. It has its own color curves of the telescopes, its own rule for the star's light, and uses WISE and AKARI only. The program itself isn't attached, only its limits. All 213 systems stay excluded. The middle ratio of the two limits is 0.98, and 0.86 to 1.09 for two thirds of the systems. At 1,000 million its verdict differs for six systems, all of them outside the 213. Four are close to the edge (Tau Ceti, GJ 66, 61 Ursae Majoris, AT Microscopii with AU Microscopii), and for two only one of the programs has a usable light (HD 100623 and GJ 667). The AI agents that made and counted this use the same model, so they may share blind spots.

## Against earlier limits for the same stars

**D. Huang and others 2025** ([arXiv:2505.07602](https://arxiv.org/abs/2505.07602), table at VizieR J/A+A/698/A246) used the same list of stars and WISE at 11.6 micrometers, and looked for warm dust. For each star they give a limit of 3 errors, as a share of its own light. `check.py` turns it into watts for heat of 27 °C:

| | At 3 errors, their mark | At 1.645 errors, our 95 in 100 |
|---|--:|--:|
| Systems of our 270 below 1,000 million times humanity's use | 151 | 170 |
| Of these among our 213 | 150 | 166 |
| The same if the extra light that they measured is added | 149 | 167 |
| Middle limit of 185 single stars | 253 million | 139 million |
| Ours for these stars | | 77 million |

A system counts here only if each of its stars has a row in their table. If one row may stand for a close pair that WISE can't separate, 183 and 205 systems are below 1,000 million (with the extra light added). They didn't test their limits with made-up heat, and we didn't check their forecasts.

**H. Avenhaus and others 2012** ([arXiv:1209.0678](https://arxiv.org/abs/1209.0678)) looked at 85 red dwarfs and close groups of them. Their typical limit is 7.0 in 100 of extra light at 22 against 12 micrometers, at 3 errors. By our sum that is 1 part in 4,400 of the star's light at 27 °C if the star is a black body of 3,300 K, and 1 in 5,200 with the measured light of our 57 red dwarfs. Ours is 1 in 2,500 for the middle one, at 1.645 errors. So for many red dwarfs theirs is the deeper limit. They name 1 in 10,000 for Barnard's Star, at the temperature where they see best, about 150 K. For GJ 526 (HD 119850) they name 6 in 100,000 there, about half as deep at 27 °C. Ours is 1 in 1,200, because we count this star's second entry in WISE's list, too.

## The files

- `systems.csv`: 270 systems at six temperatures. `kelvin`: temperature of the heat. `expected_limit_million`: the limit we expected before the light was seen. `limit_million`: the limit, both in millions of times humanity's use. `band`: the color used (W3 and W4: WISE, 11.6 and 22 micrometers. S09 and S18: AKARI. F12 and F25: IRAS). `errors_above_star`: measured minus foretold light in errors. `worst_star`: the star that sets the limit. `foretold_too_high`: why it was taken out.
- `lights.csv`: the 296 lights at 300 K with foretold and measured light in jansky. Stars that the lists don't separate share a light. `way`: "star taken off" (273), "all light counts" (14, no forecast possible, so all light is taken as heat), "two colors" (8, the brightest stars, from the ratio of two colors) or "none" (1). `usual_error_share`: the extra scatter seen in practice stars. `kept_at_worst`: the smallest part of the light that the list keeps if the heat is spread around the star.
- `planted.csv`: the 18 cases with made-up heat.
- `red-dwarf-shares.csv`: limits as a share of the star's light, for 57 single red dwarfs with a measured total light (A. Mann and others 2015).
- `huang-2025.csv`: the 374 stars of our systems, 291 of them with a row in the table of Huang and others: their distance, the star's light at 11.6 micrometers by their forecast (millijansky), the share of extra light that they measured, and their limit as a share.
- `warm-lights.csv`, `linked-telescopes.csv`, `recount.csv`: see above.
- `chart.py`: draws the picture (needs matplotlib and Pillow).

## What check.py doesn't count again

The forecasts of the stars' light, the test with made-up heat, the "two colors" limits of the eight brightest lights, the linked telescopes' values in watts, the ratios of the warm lights, the 183 and 205 systems with close pairs, and the 1 in 5,200. These are taken from the tables.

Data: AllWISE, AKARI, IRAS and 2MASS from NASA's Infrared Science Archive, Gaia (ESA), the lists of Reylé and others and of Huang and others at VizieR. Tables, text and picture: CC BY 4.0. Programs: Apache 2.0.

Made with AI agents. No journal has reviewed it.
