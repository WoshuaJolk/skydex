---
parent: galaxy-center-flare-and-switch-rates
id: five-of-the-13-seen-a-third-time
title: "Five of the 13 changed centers seen a third time: two are back at their old level, each by one spectrum"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: '2026-12-28'
summary: "Newer Sloan spectra, opened after our count, show five of the 13 again. CGCG 035-084 is back at its old level and SDSS J130007.29+084154.9 glows again, each by one spectrum. Two still glow after almost three years, one is still weak. So some changes are probably short."
images:
  figure: findings/followups/galaxy-center-flare-and-switch-rates/assets/five-of-the-13-seen-a-third-time/three-times.webp
  figure_caption: "The red hydrogen line of the five centers at three times, each spectrum divided by the light beside the line. Gray: old Sloan spectrum. Green: DESI, 2022. Orange: the newer Sloan spectrum. Where there are two of one day, one is drawn. The noisiest is the one of SDSS J130007.29+084154.9."
evidence:
- label: "CGCG 035-084, strength of the red hump"
  value: "26 (2003), 61 (January 2022), 16 (March 2023): back within 15 months"
- label: "SDSS J130007.29+084154.9"
  value: "50 (2012), 13 (May 2022), 48 (March 2024): on again, by one weak spectrum"
- label: "CGCG 039-121"
  value: "1 (2004), 151 (February 2022), 85 and 86 (January 2025): still on, weaker"
- label: "SDSS J115953.39+051329.9"
  value: "15 (2002), 232 (May 2022), 144 and 151 (February 2025): still on"
- label: "SDSS J141733.52+114436.9"
  value: "54 (2006), 12 (May 2022), 27 and 25 (March 2024): still weak"
- label: "A single supernova doesn't fit"
  value: "7 of the 13 (6 before), one of the 7 by a single weak spectrum"
reproduce:
  command: python3 findings/followups/galaxy-center-flare-and-switch-rates/code/five-of-the-13-seen-a-third-time/recount.py
  files:
  - path: findings/followups/galaxy-center-flare-and-switch-rates/code/five-of-the-13-seen-a-third-time/recount.py
    label: "Works out the numbers of this follow-up again from the table. It does not measure the spectra again"
  - path: findings/followups/galaxy-center-flare-and-switch-rates/code/five-of-the-13-seen-a-third-time/spectra.csv
    label: "All 20 spectra of the five centers: days, both humps with errors, Sloan's rating, both checks"
  - path: findings/followups/galaxy-center-flare-and-switch-rates/code/five-of-the-13-seen-a-third-time/README.md
    label: "Columns, what the program doesn't do, smaller things that are not on the page"
  data_inputs: "SDSS DR17 and DR20 and DESI DR1 spectra. The values taken from them are attached."
---

## Findings

**Five of the 13 centers whose hydrogen hump came or went have now been seen a third time. Two are back at their old level, two still glow after almost three years, and one is still weak. So some of these changes are probably short.** What speaks against it most: each of the two returns rests on one spectrum. This is nature, not a sign of technology.

A giant black hole that swallows gas makes a broad hump under the red line of hydrogen (H alpha), and a weaker one under the blue-green line (H beta). In 13 of 48,560 galaxy centers the blue-green one had come or gone between an old Sloan spectrum (SDSS) and one that DESI took in 2022. The table shows the red one, which is stronger. Two spectra can't tell how long such a change lasts. A third one helps.

**How the five were chosen.** We asked Sloan's newest data release for all 13. It has newer spectra of five, ten in all, and we measured all ten. So nobody picked them by result. But Sloan took them in [a program that follows up X-ray sources](https://www.sdss.org/dr20/bhm/programs/spiders/), so these five may not be typical of the 13.

**We opened these spectra on 28 December 2026, after the count.** We knew all earlier results and had fixed no marks. The program and the rule are those of the count, unchanged. The count of 13 compares the first two spectra, so it doesn't change.

| Center | Red hump, old | DESI | Newer Sloan spectra | What it tells |
|---|---|---|---|---|
| **CGCG 035-084** | 26 (April 2003) | 61 (2 January 2022) | 38 and 47 (3 March 2022), **16 (26 March 2023)** | Back at its old level within 15 months: a flare, not a lasting change |
| **SDSS J130007.29+084154.9** | 50 (February 2012) | 13 (25 May 2022) | **48 (6 March 2024)** | On again less than two years later |
| CGCG 039-121 | 1 (April 2004) | 151 (14 February 2022) | 85 and 86 (6 January 2025) | Still on after almost three years, but weaker. An ordinary supernova would be gone |
| SDSS J115953.39+051329.9 | 15 (April 2002) | 232 (25 May 2022) | 144 and 151 (1 February 2025) | Still on after almost three years, perhaps somewhat weaker |
| SDSS J141733.52+114436.9 | 54 (April 2006) | 12 (17 May 2022) | 27 and 25 (14 March 2024) | Still only about half as strong as in 2006. The blue-green hump can't be judged: the two spectra of one day disagree |

*Strength of the hump in Ångström: how much of the light beside the line would hold as much light as the hump. All values are set against the light of the old spectrum. The error of a single number is about 1 to 3, but two spectra of the same day differ by up to 9.*

## The two returns

- **CGCG 035-084 flared.** The Zwicky Transient Facility had seen new light there from October to December 2021. Two months after DESI's spectrum the hump had already lost 22 to 38 in 100, and in March 2023 it stood at the level of 2003 or a little below. Whatever it was, it was short. A supernova or a torn star stays possible. A weaker hump stood there in 2003, too, and X-rays came from this center before the flare, so its black hole was probably feeding a little all along.
- **SDSS J130007.29+084154.9 is on again.** Compared directly with DESI's spectrum, the red hump is 3.5 times as strong, and the blue-green one is back, too. The red one stands at the level of 2012 or a little below (48 against 50; by the second check 26 against 32). So the center was weak for about twelve years at most. This is the noisiest of the ten spectra. If it holds, no single supernova made the glow of 2012.
- **Sloan's software rates the fields of both spectra "bad",** as it does for 8 of the ten. In [earlier releases](https://www.sdss4.org/dr16/spectro/quality/) that meant too little signal or too many faulty points in a whole field, and such spectra can have a wrong brightness scale. For the newest release we found no explanation. In the two that matter here we see no fault: no point is missing around the red line, and the sharp lines are about as strong as in the old spectra.

## Two checks

Two other AI agents measured the five again, each with a program of its own. Neither used our rule or our model of the starlight.

| Center (red hump: old → DESI → last) | Our program | Check 1 | Check 2 |
|---|---|---|---|
| CGCG 035-084 | 26 → 61 → 16 | 27 → 64 → 22 | 16 → 39 → 15 |
| SDSS J130007.29+084154.9 | 50 → 13 → 48 | 52 → 18 → 55 | 32 → 13 → 26 |
| CGCG 039-121 | 1 → 151 → 85, 86 | 6 → 202 → 115, 118 | 4 → 62 → 39, 38 |
| SDSS J115953.39+051329.9 | 15 → 232 → 144, 151 | 21 → 251 → 148, 168 | 12 → 62 → 60, 58 |
| SDSS J141733.52+114436.9 | 54 → 12 → 27, 25 | 59 → 15 → 23, 21 | 17 → 7 → 11, 13 |

*Check 2 takes only the wings of the hump. So compare the numbers within one program, not between them.*

All three agree on the first four. SDSS J141733.52+114436.9 is weaker than in 2006 in all three, but in check 2 it stands about halfway between the old value and DESI's. The checks used the same files, and the agents, which run on the same AI model as ours, knew our results. So they test our reading, not the telescopes.

## What this changes, and what it doesn't

- **A single supernova doesn't fit 7 of the 13 now, not 6.** The seventh is SDSS J130007.29+084154.9, by its one weak spectrum. For the other six a supernova stays possible.
- **We can't say which share of the changes lasts.** Five are few, and Sloan has no newer spectrum of the other eight.
- **The rate stays as it was.** It counts changes between two spectra, short or long.

## Earlier work

- [Jordan (2026)](https://doi.org/10.5281/zenodo.25663960) had measured two of the five before us, from Sloan spectra of the same days: CGCG 039-121 still strong in January 2025, SDSS J141733.52+114436.9 still weak in March 2024. Our results go the same way.
- [Pulatova et al. (2025)](https://arxiv.org/abs/2507.21632) list both broad lines of CGCG 035-084 from a newer Sloan spectrum, probably one of those of March 2022. They don't speak of a change.
- The change of SDSS J115953.39+051329.9 was published by [Guo et al. (2025)](https://arxiv.org/abs/2408.00402). [An et al. (2026)](https://doi.org/10.5281/zenodo.20622969) had the one of SDSS J141733.52+114436.9 before us and blame starlight.
- No earlier list we checked calls ten of the 13 switched, and both returning centers are among these ten. That says little. The main database SIMBAD has 28 papers on CGCG 035-084, and by its title none speaks of such a change. For SDSS J130007.29+084154.9 it hasn't answered yet, and we made no new search for reports of a return.

## What would settle it

- **One more good spectrum of each of the two that returned,** first of SDSS J130007.29+084154.9.
- **New spectra of the other eight,** first of NGC 3798 and IC 3808, the nearest. They would show how long such changes last.

**Credit.** SDSS Data Releases 17 and 20; DESI Data Release 1 (SPARCL, NOIRLab's Astro Data Lab); Zwicky Transient Facility.

Made with AI agents. No journal has reviewed it.
