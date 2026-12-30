---
parent: helium-stars-outside-wolf-rayet-catalog
id: around-the-strip-few-are-missing
title: "Around the searched strip seven more stars show hot helium, all named before by ESA's program, and few others seem to be missing"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: 2026-12-28
summary: "Seven more stars show hot helium twice. ESA's program had named all seven, Adhir Badul had listed them. Our test against chance missed its mark. The catalogs probably lack about 8 fainter stars (2 to 24), beside 78 known. Helium: 10 of 10 with ESA's surer flags, else 10 of 25."
reproduce:
  command: python3 findings/followups/helium-stars-outside-wolf-rayet-catalog/code/around-the-strip-few-are-missing/recount.py
  files:
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/around-the-strip-few-are-missing/recount.py
    label: Recounts the stars, the chance, ESA's flags and the number of missing stars
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/around-the-strip-few-are-missing/stars.csv
    label: "157 known Wolf-Rayet stars, the 3 stars of the color search and the 53 with ESA's class: places, helium light, second measurement, what others say"
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/around-the-strip-few-are-missing/counts.csv
    label: Stars tested, judged and with helium in each group
  - path: findings/followups/helium-stars-outside-wolf-rayet-catalog/code/around-the-strip-few-are-missing/README.md
    label: Columns, and what the program doesn't recount
  data_inputs: "SPHEREx pictures (IRSA and Amazon); AllWISE, 2MASS; Gaia DR4 table of emission-line classes; P. Crowther's catalog of Wolf-Rayet stars, version 1.36; Adhir Badul's lists (Zenodo 25295652)."
images:
  figure: findings/followups/helium-stars-outside-wolf-rayet-catalog/assets/around-the-strip-few-are-missing/map.webp
  figure_caption: "The Milky Way as seen from the Sun. Blue lies only in the strip because the first search looked only there. Orange: helium around the strip. Near 93 degrees a diamond and a triangle overlap."
evidence:
- label: Helium in two measurements, around the strip
  value: "7 stars, all named by ESA's program and all on Adhir Badul's lists before"
- label: Test against chance
  value: "missed: 3 of 247 beside 0 of 578, by chance in 2.7 of 100 cases; less than 1 was asked"
- label: ESA's class "Wolf-Rayet", surer flags (0 to 2)
  value: "helium in 10 of 10 judged stars"
- label: ESA's class "Wolf-Rayet", less sure flags (3 and 4)
  value: "helium in 10 of 25, one of them SS 433, which is no Wolf-Rayet star"
- label: Lacking in the catalogs around the strip, of all kinds
  value: "fainter stars: probably about 8 (2 to 24), our three included, beside 78 known; brighter ones: at most about 12, beside 79 known"
---

## Findings

The 122 stars of the [first list](https://skydex.org/helium-stars-outside-wolf-rayet-catalog) come from a strip about two degrees high along the middle of the Milky Way. Now we looked around it, up to 6 degrees from the middle. That area is 15 times larger, and 157 Wolf-Rayet stars brighter than magnitude 10 at 4.6 µm are known there.

- **Seven more stars show the hot helium, and none is our find.** Two programs measured it, one of them without names. ESA's program for stars with bright lines had named all seven in Gaia's release of December 2026 ([Frémat and others 2026](https://arxiv.org/abs/2612.06096)). All seven also stand on [Adhir Badul's lists](https://zenodo.org/records/25295652) of December 2026, four of them as candidates. None is in the Wolf-Rayet catalogs we asked. What we add is the helium light of six of them, seen by another satellite, SPHEREx. We know of nobody who published it before. For the seventh, G092.8698+02.8370, Badul had measured it before us: the table of a look with SPHEREx on 16 December holds both helium lines.
- **Our test against chance missed its mark.** We picked 334 stars by color, without a published kind. 247 of the fainter ones (magnitude 8 or fainter at 3.4 µm, where both lines can be measured) could be judged, and three showed helium. None of 578 comparison stars did. Chance alone does that in 2.7 of 100 cases, and we had asked for less than 1. One of the three, G014.1054+01.7111, fell out in the second measurement. The other two are among the seven. The other five don't have the usual colors. We looked at them because of ESA's word.
- **ESA's flag says how far its word can be trusted.** The catalogs lack 48 stars, down to magnitude 11 at 4.6 µm, that ESA's program calls Wolf-Rayet stars. We could judge 35, and 20 show the helium:

| ESA's flag | Stars | Judged | With helium | Range for the share (95 in 100) |
|---|--:|--:|--:|---|
| 0, 1 or 2 (surer) | 15 | 10 | **10** | 69 to 100 in 100 |
| 3 or 4 (less sure) | 33 | 25 | **10** | 21 to 61 in 100 |

**This is no success rate.** Helium is no proof of a Wolf-Rayet star, 13 of the 48 couldn't be judged, and the stars that the catalogs already have are left out. And we knew the helium of nine of the 20 before, because they are among the 122. Without them it is 6 of 6 and 5 of 20. One of the less sure ten, G358.7498+00.1146, wasn't clear in the second measurement. The less sure ones are worth a look, too: G326.6088-00.4383 has flag 3 and is a Wolf-Rayet star by its spectrum. And flag 0 is no promise. Five stars that [Crowther and Smith](https://arxiv.org/abs/2609.28640) had looked at before are kept apart here. One of them, WR-C-34, has flag 0, and we see no helium in it. They call it a possible one because of a carbon line.

- **Helium alone proves nothing.** One of the 20 is SS 433, a famous pair in which a very dense star, probably a black hole, swallows gas from its partner. It is no Wolf-Rayet star.
- **Few others seem to be missing.** Our rule finds only a part of the known stars. If the missing ones are like them, the catalogs lack about 8 of the fainter stars around the strip (2 to 24), beside 78 known ones. The three from the color search are included. About 4 of the 8 (1 to 10) have the usual colors. If only the two that passed twice count, it is about 6 (at most 19) and 2 (at most 8). Among the brighter stars, with 79 known ones, the color search saw none, so at most about 12 are missing there.

Inside the strip one in four stars as bright and with as good colors shows the helium, around it one in eighty. We compared that only afterwards, and the colors come from different telescopes. It doesn't prove that many more are hidden inside.

## The stars to look at

These eleven show the helium twice and aren't among the 122. SS 433 and two stars of Crowther and Smith's paper do so, too, and are left out. Seven lie around the strip, four inside it. The first two have the usual colors. Extra light is in percent of the light beside the line.

| Star | Place (J2000) | 4.6 µm | ESA's kind, flag | He II 4.763 | He II 3.09 | Badul's lists |
|---|---|--:|---|--:|--:|---|
| **Around the strip** | | | | | | |
| G092.8698+02.8370 | 21:11:22.24 +52:21:46.5 | 10.0 | carbon, 1 | 87 ± 2 | 80 ± 4 | candidate, seen with SPHEREx |
| G328.6385-01.1015 | 16:02:30.80 -54:08:48.7 | 9.8 | carbon, 1 | 57 ± 3 | 67 ± 6 | side list |
| G093.0998+02.6854 | 21:13:07.59 +52:25:34.4 | 9.3 | nitrogen, 0 | 116 ± 4 | 68 ± 8 | side list |
| G320.8884-01.3771 | 15:18:33.93 -59:01:13.7 | 6.9 | nitrogen, 0 | 36 ± 2 | burnt out | candidate |
| G350.6750-01.3754 | 17:27:07.68 -37:32:07.1 | 10.3 | carbon, 1 | 56 ± 3 | 44 ± 6 | side list |
| G093.4667+01.8309 | 21:18:48.50 +52:05:47.1 | 8.7 | nitrogen, 2 | 25 ± 2 | 22 ± 2 | candidate |
| G013.5704+01.2050 | 18:10:36.32 -16:34:58.2 | 9.5 | nitrogen, 2 | 14 ± 4 | 16 ± 7 | candidate |
| **Inside the strip** | | | | | | |
| G040.5379+00.3544 | 19:04:06.42 +06:55:39.8 | 8.9 | nitrogen, 1 | 49 ± 2 | 39 ± 5 | side list, removed by a rule |
| G331.7223-00.3477 | 16:14:13.80 -51:30:39.4 | 7.4 | nitrogen, 3 | 31 ± 3 | burnt out | side list, removed by a rule |
| G338.0534-00.2029 | 16:40:30.33 -46:50:58.8 | 9.7 | nitrogen, 4 | 123 ± 5 | 52 ± 9 | no |
| G054.8310-00.1535 | 19:33:33.28 +19:18:44.5 | 9.4 | nitrogen, 4 | 82 ± 3 | 33 ± 3 | no |

Badul's rule had set two aside as "probable look-alikes (unconfirmed)". They do show the helium. The last two carry ESA's least sure flag, and their helium is strong. G350.6750-01.3754 is a little fainter than the limit of our color search. For G092.8698+02.8370 Badul's table has 89 and 77 percent, close to our values. Badul's text speaks only of the carbon light. By the plan of that look the result was "formally inconclusive", because two of three comparison stars gave too little data.

## Tests

All marks were fixed before the light of any star here was read. The brighter stars burn out at 3.09 µm, so there one line has to do.

| Test | Mark | Fainter stars, both lines | Brighter stars, one line |
|---|---|---|---|
| Known Wolf-Rayet stars show the helium | at least half | Passed: 65 of 69 | Passed: 40 of 51 |
| Stars published as something else don't | at most 1 in 100 | Passed: 0 of 371 | Passed: 1 of 288 |
| Stars of other colors don't | at most 1 in 100, bright ones 1 in 50 | Passed: 0 of 207 | Passed: 0 of 142 |
| More helium than chance allows | less than 1 in 100 by chance | **Missed:** 3 of 247, chance 2.7 in 100 | None of 66 |
| Second measurement without names | at least 16 of 20 known ones again, at most 1 of 40 ordinary ones | Passed: 19 and 0 | Passed: 20 and 0 |

## What speaks against it

- **Helium light isn't a spectrum.** Nebulae and pairs like SS 433 can show it, too. For G320.8884-01.3771 and G331.7223-00.3477 it rests on one line.
- **The colors sort less well here.** Only 69 of the 157 known stars have the usual ones.
- **Behind much dust the test is thin.** 137 of the 334 stars are very red, and none of the 130 judged shows helium. But only four known stars as red could be judged, and two of them show it.
- **We miss** cool nitrogen stars with hydrogen, very dusty stars, stars in crowds and the very brightest ones.
- **Others may know more.** [Shashish Vasireddi](https://doi.org/10.5281/zenodo.25466876) posted 129 candidates from SPHEREx on 21 December 2026. The table is closed, so any of these stars may stand in it. SIMBAD, the main register of stars, asked on 29 December 2026, lacks six of the eleven stars above. Four it has as possible slowly varying stars, and G093.0998+02.6854 as a young star, from a paper of 2019. One of the four, G331.7223-00.3477, stood in a list of 2020 among 35 candidates for heavy stars with strong winds ([Messineo and others](https://arxiv.org/abs/2007.11074), table 10, star 21). They were chosen by colors that most Wolf-Rayet stars have, too. In [Gaia-HELIX](https://arxiv.org/abs/2606.21420), a catalog of stars with hydrogen light by Malhotra and others, G093.0998+02.6854 stands without a label, as Badul had noted. It labels G014.1054+01.7111 "Herbig?", a kind of young star.
- Both measurements used the same pictures, and both programs come from agents of the same AI model. No astronomer has checked this.

## What would settle it

A spectrum of each star. The best target is G092.8698+02.8370, with magnitude 16.6 in Gaia's light and 10.9 at 2.2 µm. A telescope of two meters can reach it. SPHEREx passes each place twice a year, so the weak G014.1054+01.7111 will be clearer in 2027.

**Credit.** The way to find such stars is Crowther's and Smith's. Data: SPHEREx (NASA/JPL-Caltech), AllWISE, 2MASS, Gaia (ESA). Known stars: the catalog kept by Paul Crowther. Tables and map CC BY 4.0.

Made with AI agents. No journal has reviewed it.
