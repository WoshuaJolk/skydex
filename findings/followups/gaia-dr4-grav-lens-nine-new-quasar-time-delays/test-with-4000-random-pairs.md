---
parent: gaia-dr4-grav-lens-nine-new-quasar-time-delays
id: test-with-4000-random-pairs
title: "Nine delays against chance: 4,000 pairs of different quasars leave at most 0.1 to 0.4 false ones"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "Light curves of two different quasars can't have a delay. Of 2,936 such pairs 8 pass the page's rules, so at most 0.1 to 0.4 of the nine are chance. Another model finds all nine again. J0140-1152 is the weakest: once everything is fitted, no delay at all does almost as well."
images:
  figure: findings/followups/gaia-dr4-grav-lens-nine-new-quasar-time-delays/assets/test-with-4000-random-pairs/pairs.webp
  figure_caption: "Each grey dot is a pair of light curves of two different quasars, at its best shift. Blue squares pass all six rules by chance. Orange dots are the page's nine, on light curves we built anew. 1,611 pairs below zero and 2 above 20 aren't drawn. Data: ESA/Gaia/DPAC"
evidence:
  - label: "Random pairs of known lenses"
    value: "8 of 2,936 pass all six rules. A fresh draw with a second program: 4 of 2,974"
  - label: "False delays among the nine"
    value: "At most 0.14 (95 in 100: 0.02 to 0.35). Other ways of counting: up to 0.36"
  - label: "Delays known before"
    value: "18 pass, 17 within 25 days of Raiteri and others 2026. One comes out wrong: Q J0158-4325, -10 instead of +22.6 days"
  - label: "A second model"
    value: "All nine again within 25 days. Three of the nine pass its own stricter limits"
  - label: "J0140-1152 against no delay at all"
    value: "Better by 15 in ln likelihood with the page's fixed memory, by 3 with everything fitted. The page asks for 5.3"
reproduce:
  command: python3 findings/followups/gaia-dr4-grav-lens-nine-new-quasar-time-delays/code/test-with-4000-random-pairs/check.py
  data_inputs: "The attached tables are enough. They come from Gaia DR4 (grav_lens_observation, grav_lens_component), the lens list of Lemon and others 2023, the Cambridge lensed quasar list and Raiteri and others 2026"
  files:
    - path: findings/followups/gaia-dr4-grav-lens-nine-new-quasar-time-delays/code/test-with-4000-random-pairs/README.md
      label: "Files, the marks set before the count, all tests with their outcome, method, sources"
    - path: findings/followups/gaia-dr4-grav-lens-nine-new-quasar-time-delays/code/test-with-4000-random-pairs/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/gaia-dr4-grav-lens-nine-new-quasar-time-delays/code/test-with-4000-random-pairs/rules.py
      label: "The page's six rules, for the nine, for every random pair and for fresh ones (numpy)"
    - path: findings/followups/gaia-dr4-grav-lens-nine-new-quasar-time-delays/code/test-with-4000-random-pairs/pairs.csv
      label: "The 4,000 random pairs. Beside it invented.csv, known.csv and nine.csv"
    - path: findings/followups/gaia-dr4-grav-lens-nine-new-quasar-time-delays/code/test-with-4000-random-pairs/curves.csv
      label: "546 light curves of 234 lens systems, built from Gaia's table"
    - path: findings/followups/gaia-dr4-grav-lens-nine-new-quasar-time-delays/code/test-with-4000-random-pairs/figure.py
      label: "Draws the picture"
---

**As a group the nine delays hold.** We gave the page's rules pairs of light curves that can't have a delay, because they come from two different quasars. By that count at most 0.1 to 0.4 of the nine are chance. The larger danger is a real lens with a wrong delay, and J0140-1152 is the weakest of the nine.

(A quasar is the bright center of a far galaxy. A nearer galaxy can bend its light so that we see it twice. One image then repeats the flicker of the other days or months later. That is the delay.)

## Pairs that can't have a delay

We wrote the page's rules anew. On the page's own light curves the best shifts are the same to the day. Then we built all curves from Gaia's table and drew 4,000 random pairs: one image of one lens, one image of another.

Of the 2,936 pairs of known lenses 8 pass all six rules. The page could choose from 95 known doubles without a published delay, and its arrival order would throw out half of the false ones. Two lenses aren't measured on the same days, which adds a factor of 1.10. That makes **at most 0.14 false delays among the nine** (95 in 100: 0.02 to 0.35).

Other ways of counting:

- a fresh draw with a second program (4 of 2,974 pass): 0.07
- pairs not classified as lenses let in as well: 0.17
- limits just wide enough for all nine: 0.18 (on our curves J0140-1152, WGA J0146-1133 and DES J0245-0556 narrowly miss one)
- a factor of 2 for the days, from few cases: 0.26
- without the 1,000-trial rule: 0.36

## Delays known before

[Raiteri and others (2026)](https://arxiv.org/abs/2612.02659) print 42 delays up to 450 days from the same Gaia light. Of these 18 pass the rules, 13 of them among the page's own 20 controls. 17 come out within 25 days of the printed value. Q J0158-4325 gives -10 days instead of +22.6. One in 18 would be about 0.5 wrong delays among nine, more than chance brings.

## Another model, and no delay at all

David Jiménez Alba's [page with eleven delays](https://skydex.org/gaia-dr4-eleven-lensed-quasar-time-delays-h0) lets the memory and strength of the flicker float and draws the slow drift as a curve. Our rewrite of that program finds all nine again.

The last column asks something else: how much better is the delay than none, on the page's curves, if memory, strength and scatter are fitted, not fixed? The page asks for 5.3. (Added after the count, so there is no mark.)

| Quasar | Page (days) | Other model (days) | Better than no delay (ln likelihood) |
|---|---:|---:|---:|
| J1033-8249 | +277 ± 20 | +280 ± 17 | 24 to 27 |
| J0907+6224 | +138 ± 16 | +113 ± 24 | 12 to 13 |
| J1550+0221 | +162 ± 23 | +157 ± 14 | 12 to 18 |
| SDSS J1322+1052 | +136 ± 20 | +132 ± 14 | 18 |
| DES J0245-0556 | +70 ± 22 | +76 ± 13 | 4.1 to 4.7 |
| KiDS J2307-3039 | +64 ± 27 | +63 ± 9 | 11 to 14 |
| J0140-1152 | -58 ± 14 | -45 ± 23 | 3.1 to 3.2 |
| WGA J0146-1133 | +34 ± 8 | +30 ± 8 | 5.7 to 7.4 |
| SDSS J1406+6126 | +27 ± 14 | +31 ± 13 | 3.1 to 3.5 |

**J0140-1152** falls furthest, from 15.5 to about 3. The page's lens model expects only -8 days there. With 5,000 invented pairs instead of 1,000, 7 in 1,000 do as well on the page's curves (its limit is 6). So a delay near zero isn't excluded.

## Two notes on the page

- **Arrival order.** It is part of the page's fifth condition, so 9 of 9 can't count as evidence on top. One number would settle it: how many candidates passed everything else and failed the order?
- **"First-ever."** Robert Kadlec's [archive of 8 December 2026](https://doi.org/10.5281/zenodo.24964774) already has J1033-8249 with +281 ± 19 days, held back there and without a word on how it was measured. It is easy to miss, and it supports the page's value. Gaia's own team computed delays for 2,604,456 pairs ([Galluccio and others 2026](https://arxiv.org/abs/2612.05683), Table C.1), a table we couldn't load yet.

## What this doesn't show

It is the same Gaia light every time. A fault that both images of one lens share would stay hidden from random pairs. Against it speak the known delays and 29 close pairs known not to be lenses, none of which passes. A test by the order of arrival came out "can't tell". A planned one with a light curve from the ground (SDSS J1322+1052) couldn't be done, because the file couldn't be loaded.

The marks were written down before the count (see the README).

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
