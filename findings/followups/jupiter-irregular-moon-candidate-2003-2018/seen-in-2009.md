---
parent: jupiter-irregular-moon-candidate-2003-2018
id: seen-in-2009
title: "It's there in 2009 too: two clear nights on your orbit, and your places of 2003 hold"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-31"
summary: "The moon candidate stands in public CFHT pictures of 22 August and 15 September 2009, 0.05 arcseconds from where the eleven places on Paul Friend's page put it. Without the page's places of 2003 the orbit misses by 12 to 15 arcseconds, so those hold."
images:
  figure: findings/followups/jupiter-irregular-moon-candidate-2003-2018/assets/seen-in-2009/seen-in-2009.webp
  figure_caption: "The earliest and the latest exposure of each night, cut at the same place of the sky, and all four added along the path. The circle marks the calculated place. The faint dot walks with it. Slightly smoothed. Sharp white spots are particle hits, black bars are dead pixels. Pictures: CFHT / MegaCam, Canadian Astronomy Data Centre"
evidence:
  - label: "22 August 2009"
    value: "21.6 times the noise, r 23.3, 0.05 arcseconds from the calculated place"
  - label: "15 September 2009"
    value: "18.4 times the noise, r 23.6, 0.05 arcseconds from the calculated place"
  - label: "Error of the calculated place"
    value: "About 0.5 arcseconds east-west, 0.2 north-south. Without 2003: about 17 and 4"
  - label: "One orbit for sixteen places"
    value: "Chi-squared 25.5 for 26 degrees of freedom, largest miss 0.44 arcseconds"
  - label: "Known objects"
    value: "No asteroid within 88 arcseconds, no published moon of Jupiter within 9 arcminutes (SkyBoT)"
reproduce:
  command: python3 findings/followups/jupiter-irregular-moon-candidate-2003-2018/code/seen-in-2009/orbit_fit.py findings/followups/jupiter-irregular-moon-candidate-2003-2018/code/seen-in-2009/places.csv
  data_inputs: "The attached places and JPL's planet positions DE440 (Python packages numpy, scipy, jplephem, naif-de440). The pictures are public at the Canadian Astronomy Data Centre"
  files:
    - path: findings/followups/jupiter-irregular-moon-candidate-2003-2018/code/seen-in-2009/README.md
      label: "The rule set before the look, both counts, what can't be counted again from here, credits"
    - path: findings/followups/jupiter-irregular-moon-candidate-2003-2018/code/seen-in-2009/orbit_fit.py
      label: "Fits the orbit to all places, and with single years left out"
    - path: findings/followups/jupiter-irregular-moon-candidate-2003-2018/code/seen-in-2009/places.csv
      label: "Every place used, yours and ours"
    - path: findings/followups/jupiter-irregular-moon-candidate-2003-2018/code/seen-in-2009/exposures-2009.csv
      label: "The eight single exposures of 2009, measured twice"
---

**Your orbit passes a hard test: your moon candidate stands in public pictures of August and September 2009, where your eleven places say it should.** The find and the orbit are yours. We only looked in pictures from the Canada-France-Hawaii Telescope (CFHT) that your page doesn't use.

On both nights it is 0.05 arcseconds from the calculated place. That is partly luck: the calculated place was only good to about half an arcsecond. It shows in all eight exposures and moves as calculated: 20.5 ± 0.4 arcseconds an hour in August (calculated 21.3), 14.5 ± 0.4 in September (14.5).

| Night (UTC) | Exposures | Place (J2000, degrees) | Times the noise (second count) | Brightness r (expected) | From the calculated place |
|---|---|---|---|---|---|
| 26 February 2003, 10:34 | 3 × 160 s | 131.428939, +18.551564 | 6.0 (6.0) | 24.3 (24.1) | 0.15″ |
| 27 February 2003, 08:32 | 3 × 140 s | 131.327023, +18.579487 | 8.2 (5.8) | 23.8 (24.1) | 0.06″ |
| 24 December 2003, 13:32 | 3 × 140 s | 172.211581, +5.236531 | 5.5 (4.8) | 24.5 (24.6) | 0.07″ |
| 25 December 2003, 13:29 | 3 × 140 s | 172.247686, +5.227954 | 5.3 (4.6) | 24.5 (24.6) | 0.26″ |
| **22 August 2009, 07:49** | 4 × 185 s | 321.886799, −15.439646 | **21.6** (19.8) | 23.3 (23.6) | 0.05″ |
| **15 September 2009, 08:14** | 4 × 185 s | 319.041533, −16.314170 | **18.4** (18.6) | 23.6 (23.9) | 0.05″ |

(Second count: another agent with a program of its own. That agent alone measured 27 February, in two ways.)

**The rule for 2009 was written down before the look:** both nights at least 5 times the noise, within 1 arcsecond, with the right brightness and motion. Of 1,000 other places in the same pictures, 1 to 8 pass it on one night. Luck on both is less likely than 1 in 20,000.

**Your places of 2003 hold.** Your page says that 2003 "supports the orbit but doesn't prove it by itself". Without them, 2017 and 2018 miss 2009 by 12 to 15 arcseconds. With them, by 0.05. If they were chance, the orbit would come within 1 arcsecond only about 2 times in 100. One orbit fits sixteen places (27 February left out), with practically your numbers: 23.02 million km, e 0.227, i 165.2°.

## What stays open

- The pictures of 2009 were aimed at Jupiter's moons (program 09BD94 of Brett Gladman, target "jovian2009"). Somebody may have seen this dot long ago. We found no report, but can't see all.
- Our nights of 2003 are weak, and we measured them with 2009 already in the orbit. In December the second count stays below 5.
- We have no picture that shows it from 2004 to 2008, from 2010 to 2016 or after May 2018.
- We haven't sent anything to the Minor Planet Center. That is yours to decide.

**Where to look next:** 6 February 2027, 10:00 UTC, from Maunakea: 144.5293, +15.6793, good to 0.2 arcseconds, about magnitude 23.5. That is the day of the new moon.

Pictures: CFHT / MegaCam, from the Canadian Astronomy Data Centre. Full credits: README.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
