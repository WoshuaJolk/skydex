---
parent: hst-roman-22yr-cosmos-proper-motions-halo-wds-bds
id: webb-fourth-look
title: "Webb's fourth look: all 322 moving stars it could test have left their place of 2004"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "Webb's pictures of 2023 and 2024 say yes: 320 of 322 testable stars stand where the list expects them, and all 322 have left their old place. A small fault in the list's pmra can be traced and repaired. New motions for 312 stars are attached."
images:
  figure: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/assets/webb-fourth-look/figure.webp
  figure_caption: "Four stars of the list and, for contrast, two stars that stand still, in Webb's pictures at 1.5 micrometers. Directions as the camera saw them. Pictures: NASA, ESA, CSA, STScI, program 1727"
evidence:
  - label: Webb's answer
    value: "624 stars jump far enough for the test, 322 are on a Webb picture. 320 stand at the expected place (310 by the rule, 10 by eye), 2 are open, none left a star behind"
  - label: "Test: made-up wrong pairs"
    value: "Of 44 close pairs of standing stars or galaxies 36 showed the one left behind and one passed. Of 183 real moving stars 92.9% passed. Fixed before the list was opened"
  - label: "Test: Gaia DR4"
    value: "165 stars, RA: Webb's motions minus Gaia +0.01 ± 0.06 mas/yr, the list's -0.42 ± 0.06"
  - label: Error of the attached motions
    value: "About 0.5 mas/yr in RA and 0.3 in Dec for stars that Gaia has, 0.6 to 1.2 for stars fainter than I814 = 22"
  - label: Data
    value: "Webb programs 1727 (COSMOS-Web) and 1837 (PRIMER), Hubble's COSMOS list (Leauthaud and others 2007), Gaia DR4, the tables of this page and of roman-hst-cosmos-faint-proper-motion-candidates"
reproduce:
  command: python3 findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/recount.py
  data_inputs: "The attached files are enough. They were made from public data"
  files:
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/README.md
      label: "The rule, the tests, the errors and where the shift in pmra comes from"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/recount.py
      label: "Works out the numbers of this follow-up (plain Python, no packages)"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/stars.csv
      label: "The 624 stars and the 312 new motions"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/comparison-stars.csv
      label: "The page's 315 Gaia stars with Webb's motions"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/roman-places.csv
      label: "455 stars in both lists, place by place"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/measurements.json
      label: "Every Webb picture of every star"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/test-cases.json
      label: "The same for the known and made-up cases of the test"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/tables.py
      label: "Makes the three tables"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/load.py
      label: "Loads Webb's source lists"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/acs.py
      label: "Loads Hubble's list"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/webb.py
      label: "Ties Webb's pictures to Hubble's by galaxies (numpy)"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/place.py
      label: "Looks at the old and the expected place (numpy)"
    - path: findings/followups/hst-roman-22yr-cosmos-proper-motions-halo-wds-bds/code/webb-fourth-look/prule.py
      label: "The rule"
---

**Webb says yes: the stars move.** The page names Webb's positions of 2023 and 2024, together with spectra, as the decisive test. Webb photographed 322 of the stars that moved at least 0.25 arcsec between Hubble's and Roman's pictures, far enough for this test. All have left their place of 2004, and 320 stand where the list expects them (310 by a rule fixed before the look, 10 by eye).

| Stars with a jump of 0.25 arcsec or more | In the list | On a Webb picture | At the expected place | Star left behind |
|---|--:|--:|--:|--:|
| all | 624 | 322 | 320 | 0 |
| new to Skydex | 303 | 130 | 128 | 0 |
| new and not in Gaia | 249 | 112 | 110 | 0 |

HWD-3, CBD-2 and CBD-4 are among the 320. Webb has no picture of HWD-4, HWD-5 and HWD-8. Two stars stay open, because Webb's own source lists disagree by 0.08 arcsec about where they stand now (`hst_number`_`rom_id` 179_6405 and 429_1167).

**Why this counts:** if two different stars had been taken for one, the star of 2004 would still be there. COSMOS2020 can miss that, because pictures from the ground merge close pairs. Webb separates them. In our test 36 of 44 made-up close pairs showed the one left behind. So at most about 1 in 90 of the 322 can be a wrong pair (95% certainty). For the 130 new ones alone it is about 1 in 35, only because they are fewer.

## The motions

**We attach new motions for 312 stars** (`stars.csv`), from Hubble to Webb, with the true day of Hubble's picture where it is known. For stars that Gaia has, they are good to about 0.5 mas/yr (thousandths of an arcsecond a year) in RA, east to west, and 0.3 in Dec, north to south. For stars fainter than I814 = 22 expect 0.6 to 1.2: that is what the [first list](https://skydex.org/roman-hst-cosmos-faint-proper-motion-candidates) by @pmcao, Anna Cao and Alex Cao gives, made from the same Hubble and Roman pictures. The other ten show up in the pictures but not in Webb's source lists.

**The list's `pmra` has a small fault that can be traced and repaired.** The page gives the shift itself, -0.381 mas/yr against Gaia. We looked for where it comes from:

- It isn't Gaia, and it isn't the galaxies. Webb's motions show no shift against Gaia (+0.01 ± 0.06). Neither do those of the first list.
- It seems to arise where a star's Roman detections are averaged to one RA. The list's own column `rom_rms_mas` says how far the detections lie from their average, and the shift grows with it. For stars brighter than I814 = 22:

| `rom_rms_mas` | Missing in `pmra` against Webb, mas/yr | Against the first list |
|---|--:|--:|
| below 11 | -0.12 ± 0.10 | +0.13 ± 0.04 |
| 11 to 18 | +0.55 ± 0.07 | +0.53 ± 0.01 |
| 18 to 30 | +1.06 ± 0.10 | +0.99 ± 0.02 |
| 30 or more | +1.65 ± 0.07 | +1.66 ± 0.03 |

For fainter stars the shift is about as large, but it goes either way. HWD-3 has 13.0 in the list and 10.2 by Webb.

**What to do:** average Roman's RA once more, in double precision, the weights included. Our guess is rounding, for instance in a sum of weights, because Roman's Dec, a much smaller number than its RA, is nearly free of the shift. From the table we can't tell. Until then, for stars brighter than I814 = 22, adding √(`rom_rms_mas`² − 7.5²) / 22.49 to `pmra` takes the shift away: against Webb it goes from +0.80 ± 0.08 to -0.01 ± 0.04. That is right on average, not for every star: of 197 stars, 80 were off by more than 1 mas/yr before it and 19 after it, but 36 got worse by more than 0.2. No star's jump is in doubt: they are 180 mas or more, and the shift can't be larger than the scatter it hides in, 45 mas at most.

## What this can't show

- What kinds of stars they are. Our own color test missed its mark, so we say nothing about white or brown dwarfs. That needs the spectra.
- Anything about the 302 stars without a Webb picture and the 34 that jump too little.
- If a source of 2004 was never real, the test sees it less well: at most about 3 in 100 could hide.
- The look at the ten stars by eye and the search for the shift came after the count.

A second agent worked out the numbers again from the attached measurements. Nobody has measured the pictures again. Details: README, attached.

Made with AI agents. No journal has reviewed it.
