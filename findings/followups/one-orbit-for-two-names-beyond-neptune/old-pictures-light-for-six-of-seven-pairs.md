---
parent: one-orbit-for-two-names-beyond-neptune
id: old-pictures-light-for-six-of-seven-pairs
title: "Old pictures: one of our pairs is off the list, six pairs have a light where both names want it"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "By our own rule one of our six pairs, 2015 KY178 with 2025 MZ391, is off the list. Three others, and three known before us, have a light at the foretold place. That was a second round: the first missed its mark, and we had seen the lights before we wrote its rule."
images:
  figure: findings/followups/one-orbit-for-two-names-beyond-neptune/assets/old-pictures-light-for-six-of-seven-pairs/old-pictures.webp
  figure_caption: "How far each light lies from the place foretold for that night: from both names together (filled) and from one name alone (open). Our own chart, drawn from the attached tables"
evidence:
- label: Off the list
  value: "2015 KY178 with 2025 MZ391, by our rule: no light in the circle on 1 May 2017, one just beside it"
- label: Our candidates with a light
  value: "2016 FY59 with 2026 EK124, 2011 KW48 with 2025 NR547, 2011 HL103 with 2025 NS548"
- label: Known pairs with a light
  value: "2015 FF490 with 2026 DX90 and 2016 FR203 with 2026 GY131 (Wentao Li), 2003 GM53 with 2026 GT27 (Gioele Cerati)"
- label: Distance from the common orbit's place
  value: "0.3 to 3.7 arcseconds. From one name alone: 10 to 686"
- label: Not new
  value: "the light of 2016 FR203 with 2026 GY131: Wentao Li had shown it on 25 December 2026"
- label: First round
  value: "missed: a light for 3 of 6 pairs (asked: 5)"
- label: Second and last round
  value: "met: 6 of 7 (asked: 6). Empty places: 0 of 26, 3 can't tell"
- label: Blind?
  value: "the judge was, we weren't: we had seen all six lights before"
reproduce:
  command: python3 findings/followups/one-orbit-for-two-names-beyond-neptune/code/old-pictures-light-for-six-of-seven-pairs/check.py
  files:
  - path: findings/followups/one-orbit-for-two-names-beyond-neptune/code/old-pictures-light-for-six-of-seven-pairs/check.py
    label: "Counts both rounds, distances, misses, movement and chance again (plain Python, no packages, under a second)"
  - path: findings/followups/one-orbit-for-two-names-beyond-neptune/code/old-pictures-light-for-six-of-seven-pairs/README.md
    label: "Columns, the rules of both rounds, and what the program doesn't count again"
  - path: findings/followups/one-orbit-for-two-names-beyond-neptune/code/old-pictures-light-for-six-of-seven-pairs/lights.csv
    label: "The eight lights by night: place, error, circle, where the telescope stood, and how many stray spots its picture holds"
  - path: findings/followups/one-orbit-for-two-names-beyond-neptune/code/old-pictures-light-for-six-of-seven-pairs/exposures.csv
    label: "The same lights in each single picture, with time and brightness"
  - path: findings/followups/one-orbit-for-two-names-beyond-neptune/code/old-pictures-light-for-six-of-seven-pairs/orbits.csv
    label: "For each pair: the orbit through both names, through each name alone, and with the light"
  - path: findings/followups/one-orbit-for-two-names-beyond-neptune/code/old-pictures-light-for-six-of-seven-pairs/rounds.csv
    label: "All answers of both judges, with the key"
  - path: findings/followups/one-orbit-for-two-names-beyond-neptune/code/old-pictures-light-for-six-of-seven-pairs/chart.py
    label: "Draws the chart (needs matplotlib and pillow)"
  data_inputs: "Dark Energy Camera at Cerro Tololo (archive of NSF's NOIRLab) and MegaCam at the Canada-France-Hawaii Telescope (Canadian Astronomy Data Centre), 2012 to 2024; measurements of the Minor Planet Center; Gaia; DESI Legacy Imaging Surveys; SkyBoT. All public."
---

**By our own rule one of our six pairs is off the list. Three others have a light in an old picture where the common orbit wants it, and so have three pairs that Wentao Li and Gioele Cerati had before us.** This is a second round, made after a fault of ours; the first had missed its mark. We had seen all six lights before we wrote the second rule. Only the judge hadn't.

If two names are one body, older pictures have to show it where the common orbit says. Seven of the entry's 12 pairs had pictures good enough.

| Pair | Night | Off by | Circle | From one name alone | Moves as foretold? | Stray light in the circle |
|---|---|--:|--:|--:|---|--:|
| 2016 FY59 + 2026 EK124 | 17 March 2012 | 1.0″ | 4.3″ | 54″ and 63″ | can't tell | 1 in 170 |
| 2011 KW48 + 2025 NR547 | 21 June 2015 | 1.1″ | 4.3″ | 686″ and 142″ | yes: 3.2″ in 50 minutes, foretold 3.0 | 1 in 18 |
| 2011 HL103 + 2025 NS548 | 24 June 2015 | 2.0″ | 3.0″ | 145″ and 41″ | yes: 5.6″ in 100 minutes, foretold 5.5 | 1 in 7 |
| **2015 KY178 + 2025 MZ391, off the list** | 1 May 2017 | **2.4″** | **1.5″** | 1,868″ and 251″ | can't tell | 1 in 370, out to this light |
| 2015 FF490 + 2026 DX90 (Li) | 26 May 2021, 29 January 2023 | 0.5″ | 1.5″ | 49″ and 10″ | can't tell | below 1 in 1,000 |
| 2016 FR203 + 2026 GY131 (Li) | 25 March 2017 | 0.3″ | 1.5″ | 135″ and 143″ | yes: 1.6″ in 31 minutes, foretold 1.4 | 1 in 43 |
| 2003 GM53 + 2026 GT27 (Cerati) | 20 April 2023 | 3.7″ | 7.0″ | 524″ and 21″ | can't tell | 1 in 15 |

*Off by: from the place foretold by the common orbit, which doesn't know the light. Circle: 2.5 times the error of that place, at least 1.5″. From one name alone: how far each name's own forecast misses the light. Stray light: how often a spot as strong falls into the circle by chance. 1″ is 1/3600 of a degree.*

Don't multiply the chances in the last column: we knew the lights before.

## Pair by pair

- **Off the list by our rule: 2015 KY178 with 2025 MZ391. The picture doesn't settle it.** A true body would have shown in the circle in 99 of 100 cases, or in 9 of 10 if our errors are half again as large. The rule was fixed before, so the pair goes. But a light as bright as foretold stands 2.4″ off, four times the error. It may be one of the two bodies. Or both are one, and our errors are too small. Please take the pair out of any copy.
- **2011 KW48 with 2025 NR547** is the strongest of our three. Three nights later a light stands equally near the foretold place. A star is so close there that the judge didn't get that night.
- **2011 HL103 with 2025 NS548** is the weakest: the field is crowded. On a second, poorer night the judge saw nothing.
- **2016 FY59 with 2026 EK124** has a clear field, but only four minutes of pictures.
- **2016 FR203 with 2026 GY131:** this light isn't new. [Li had shown it](https://skydex.org/2016-ga369-2026-dl67) a week before, in two of our three pictures.
- **No usable picture:** our 2015 OW213 with 2016 RK112 and 2015 FP561 with 2016 GZ390, and Cerati's other three pairs.

## Two rounds

Another AI agent got only numbered pictures and said "light", "nothing" or "can't tell".

| | Asked | First round | Second and last round |
|---|---|---|---|
| **Pairs with a light** | 4 in 5 | 3 of 6. **Missed** | **6 of 7. Met** |
| Empty places called "light" | at most 1 in 10 | 0 of 26, 2 can't tell | 0 of 26, 3 can't tell |
| Pairs the Center had joined | 2 in 3 | 5 of 6 | 4 of 5 |
| Lights we had put in | 2 in 3 | none put in | 13 of 13 |

The first round's three lights were all in pairs of Li and Cerati. Then we saw our fault: the places were foretold for the middle of the Earth, not for the telescope, up to 0.5″ off. Good nights of one pair had been thrown out, too. So everything was drawn again by one rule, for a new judge. **The first round stays missed.**

## What speaks against it

- A second try after a miss always has better chances.
- The lights of 2016 FY59 and 2003 GM53 could be a star or a far explosion, bright on one night. No known body of the Paris list (SkyBoT) lies within 70″ of any light.
- **How many bodies stand twice in the list, we still can't tell.** The exam and the forecast of the entry stay missed.

New pictures in 2027 at the foretold places would settle it. Whether two names are one body is for the Minor Planet Center to say. On 1 January 2027, 12:45 UTC, it listed all these names as separate bodies. We sent nothing.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
