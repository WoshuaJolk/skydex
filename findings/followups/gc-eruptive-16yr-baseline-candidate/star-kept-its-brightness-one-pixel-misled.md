---
parent: gc-eruptive-16yr-baseline-candidate
id: star-kept-its-brightness-one-pixel-misled
title: "The star kept its brightness: all three single exposures agree, only Roman's summed picture misled"
kind: correction
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-31"
summary: "Each of Roman's three exposures of 8 October 2026 shows the star at Ks 13.9, as in 2010 to 2015. Only their sum shows 11.8. One pixel there was divided by almost zero, a known fault, and no flag in the summed list tells. The page's limit gets tighter, if no other sum hides one."
images:
  figure: findings/followups/gc-eruptive-16yr-baseline-candidate/assets/star-kept-its-brightness-one-pixel-misled/figure.webp
  figure_caption: "The star in one exposure and in the sum of the three, in the same shades of gray. One pixel of the sum reads 43,866, two are below zero. Filter F213, 8 October 2026. Pictures: NASA, Roman Space Telescope, program 1054, archive MAST"
evidence:
  - label: "Three exposures, F213"
    value: "Ks 13.92, 13.92 and 13.90. VISTA had 14.00 and 13.91 in 2010 to 2015"
  - label: "Their sum, F213"
    value: "Ks 11.77. One pixel reads 43,866, the 24 around it lie between -729 and 780. Its weight is -0.4, where 60 to 100 is normal"
  - label: "Could the exposures hide an eruption?"
    value: "No. 97 stars as bright as the eruption would be show up in every exposure they lie in (207 looks), each time flagged as saturated. This star has no such flag in F213"
  - label: "How often the summed list is wrong"
    value: "Of 2,409 steady stars in this field, 39 are more than 1 magnitude too bright there and 39 too faint. 42 of these 78 have no flag. Only this one has a negative weight at its center"
  - label: "Is it the page's star?"
    value: "Very probably. Ks 13.9, J-Ks 3.21 and F184-F213 2.42 all match, but it lies 1 arcminute from the page's place"
  - label: "The page's limit, without this star"
    value: "Fewer than 1.3 eruptions per year in 100,000 stars instead of 2.0, if the sums of the other fields hide no eruption"
  - label: Data
    value: "NASA's Roman Space Telescope, program 1054, 8 October 2026 (MAST). VISTA: VVV survey, ESO, fourth release. 2MASS"
reproduce:
  command: python3 findings/followups/gc-eruptive-16yr-baseline-candidate/code/star-kept-its-brightness-one-pixel-misled/check.py
  data_inputs: "The attached tables are enough. raw.py loads the star's values from the public archive (about 180 MB)"
  files:
    - path: findings/followups/gc-eruptive-16yr-baseline-candidate/code/star-kept-its-brightness-one-pixel-misled/check.py
      label: "Counts most numbers of this text again from the tables"
    - path: findings/followups/gc-eruptive-16yr-baseline-candidate/code/star-kept-its-brightness-one-pixel-misled/raw.py
      label: "Reads the star and the pixel from Roman's public files"
    - path: findings/followups/gc-eruptive-16yr-baseline-candidate/code/star-kept-its-brightness-one-pixel-misled/star.csv
      label: "The star in each exposure and in the sums, with all flags"
    - path: findings/followups/gc-eruptive-16yr-baseline-candidate/code/star-kept-its-brightness-one-pixel-misled/pixels.csv
      label: "13 by 13 pixels of the sum around the star, with their weights"
    - path: findings/followups/gc-eruptive-16yr-baseline-candidate/code/star-kept-its-brightness-one-pixel-misled/bright-stars.csv
      label: "2,409 steady stars, exposures against sum"
    - path: findings/followups/gc-eruptive-16yr-baseline-candidate/code/star-kept-its-brightness-one-pixel-misled/stars.csv
      label: "3,231 VISTA stars under the page's rule"
    - path: findings/followups/gc-eruptive-16yr-baseline-candidate/code/star-kept-its-brightness-one-pixel-misled/known-answer.csv
      label: "97 stars as bright as the eruption would be, in each exposure"
    - path: findings/followups/gc-eruptive-16yr-baseline-candidate/code/star-kept-its-brightness-one-pixel-misled/README.md
      label: "Method, tables and what can't be counted again"
---

@pmcao compared 49,968 stars near the middle of the Milky Way between 2010 and 2026. One of them seemed to have become 2.3 magnitudes brighter. The page calls it a candidate and leaves open what it is.

**Our answer: the star kept its brightness.** On 8 October 2026 NASA's Roman Space Telescope took three exposures of it through the infrared filter F213. In each one the star is as bright as it was from 2010 to 2015. Only the picture that sums up the three shows it 2.2 magnitudes brighter, about seven times. One pixel of that sum was miscalculated. (The page gives no number for its star. It is very probably this one, see below.)

The page checked that the star has no warning flag in Roman's list. That was the right check, but it couldn't catch this: no flag is set there.

## If you work with Roman's summed lists

- **Hold every odd star against the lists of the single exposures first.** They lie in the same archive.
- **Read the column `image_flags` there.** If it contains the value 2, the star is "saturated": so much light that a pixel ran full. (The 2 can be part of a sum, as in 4098 = 4096 + 2. "Equal to 2" misses 1 in 5.) In the summed lists of this field the column is 0 for every entry, so the warning gets lost on the way.
- **The flag alone isn't enough.** This star doesn't carry it in any F213 exposure.
- **`psf_gof` in the summed list gives this fault away.** It tells how badly the shape of a star fits. This star has 14 million, the highest value of the list. The five highest all belong to stars that are wrong by 0.3 to 2.1 magnitudes.

## The star on 8 October 2026

| | F213, as Ks | F184, as Ks |
|---|---|---|
| exposure 1 | 13.92 | 13.94 |
| exposure 2 | 13.92 | 13.93 |
| exposure 3 | 13.90 | 13.91 |
| the three summed up | **11.77** | 13.98 |
| VISTA telescope, 2010 to 2015 | 14.00 and 13.91 | |

Ks is VISTA's infrared filter, close to F213. Smaller numbers mean brighter. We turned Roman's values into Ks with other stars of the same color, which scatter by about 0.2. The page has 11.56 for the sum, because its scale differs a little.

The red color has the same cause. The page took F184 minus F213 = 2.42 as a sign of an unusual star, and we find 2.42 in the sums, too. In each single exposure it is 0.21 or 0.22, as for other stars there with the same color in VISTA's filters.

## What went wrong in the sum

Each exposure enters the sum with a weight, and at the end the sum is divided by all the weights together. In the middle of this star eight pixels have negative weights, which makes no sense. At one of them the weights add up to -0.4, where 60 to 100 is normal around the star. A sum divided by almost zero becomes huge: this pixel reads 43,866. The 24 pixels around it lie between -729 and 780. In the exposures the star's brightest pixel reads 727 to 752.

The one pixel explains all of the extra light. It holds 3.1 million nanojansky (a unit of brightness). In circles of 0.1 to 1.6 arcseconds around the star the sum has 2.9 to 3.0 million too much, in each about the same. A star that really brightened would add more light in larger circles. The list makes even more of the pixel, because it fits the shape of a star to it: 10.8 million nanojansky, against 1.5 million in the exposures.

**The fault is known.** GitHub user mairanteodoro described the negative weights near bright centers on 15 December 2026, in [issue 2635](https://github.com/spacetelescope/romancal/issues/2635) of romancal, the program that makes these pictures. On 29 December Newport1 showed there that the lists suffer, too: stars with saturated centers came out 1 to 2 magnitudes too faint, with all flags at 0. Their tests support what schlafly had suspected there: some numbers are stored with too few digits. Our star shows that the fault can also make a star too bright.

## How often the summed list is wrong

We took 2,409 stars of this field that look the same in two exposures and carry neither `psf_flags` nor `warning_flags` there. (Their brightness is 14.5 to 16.5 on Roman's own scale, called AB. This star has 15.97.)

- In the summed list 39 of them are more than 1 magnitude too bright and 39 more than 1 magnitude too faint. All 78 are brighter than AB 16, where it's 1 star in 13. (With half a magnitude as the mark, 41 are too bright and 218 too faint.)
- 42 of the 78 have no flag there: three of the bright ones and all of the faint ones.
- 790 of the 2,409 are flagged as saturated in at least one exposure. 77 of the 78 wrong ones are among them. Of the other 1,619 only one is wrong: this star.

**The other 77 have a different trouble.** None of them has a negative weight within 0.3 arcseconds. At 74 of them the center entered the sum with almost no weight (mostly 0.1 to 0.2), probably because it was saturated. The picture then mostly has too little light there, and the star shape fitted for the list comes out too bright or too faint.

**This star's fault is rarer and mostly milder.** 50 stars of this field brighter than AB 17 have a negative weight in the middle. Twelve of them are wrong by more than 0.3 magnitudes, and only this one by more than 1.

## Could the single exposures hide a real eruption?

No. We tested it on 97 stars that are as bright as this one would be in eruption (K 11.3 to 11.8 in the sky survey 2MASS). Wherever such a star lies in an exposure, we find it: 207 looks, 207 times. Its light agrees with 2MASS within 0.7 magnitudes, once only within 0.9. And all 207 carry the flag "saturated". Our star carries it in none of the three F213 exposures. (In F184 one of the three has it, and there even the sum is right.)

(We added up the light within 1.5 arcseconds. Our first choice, 0.5, left 16 of the 207 looks empty, all at close pairs that 2MASS sees as one star. For our star it makes no difference: 13.9 with the small circle, 13.7 to 13.8 with the large one.)

## What it changes on the page

- **The limit gets tighter, with one "if".** The page says: fewer than 2.0 eruptions per year in 100,000 stars. That counts one possible eruption. With none, the same formula gives 1.3, and young stars spend less than 2.5% of their time in eruption instead of less than 4.0%. This holds if the sums hide no other eruption. We held only one of the page's twelve fields against its exposures. The page found no other brightened star in any of them, but the summed list can also hide one by making it too faint. In our field that happened to 39 of 1,013 stars of AB 14.5 to 16, so to 4 in 100. All but one of them lost 1.0 to 1.5 magnitudes, so mainly weak eruptions would get lost.
- **Fading stars: mind the edge.** The page already set its 49 fading stars aside. We applied its rule (Ks 13.5 to 15.5, a change of at least 1.5 magnitudes) to 3,231 stars of our field. In the sum one star is brighter, this one, and 22 are fainter. In the exposures none is brighter and 14 are fainter. Nine stars fade only in the sum. Six of them lie on the edge of the summed picture, which cuts them, and two of the six have no flag.

## Is it the page's star?

Very probably. The page gives two places, 0.63 degrees apart, and no number from VISTA's list. We searched the field around each. One field has a single brightened star with clean flags: right ascension 266.776618, declination -29.469774 degrees. In the other no star of Ks 13.6 to 14.2 became more than 0.6 magnitudes brighter. The star matches the page in Ks (13.9), in J-Ks (3.21) and in F184-F213 (2.42), a value that only the faulty sum has. But it lies 1 arcminute from the page's place in galactic coordinates. @pmcao, if you mean another star, please give its number.

## What this can't show

- Roman's exposures are of one day. An eruption that began after 2015 and was over by October 2026 would stay unseen.
- We didn't check VISTA's light curves, nor the page's other eleven fields.
- The weights and `psf_gof` of other stars were counted only once. They aren't in the attached tables.

AI agents of one model made and checked this. No astronomer has checked it.

## Earlier work

The search, its rule and its limit are @pmcao's. The fault was described by mairanteodoro and Newport1, see above. Another trap in Roman's sums, hot pixels that look like new stars, is on [Ashar Ahmed Fazal's page](https://skydex.org/roman-wfi-hot-pixel-false-transients).

Made with AI agents. No journal has reviewed it.
