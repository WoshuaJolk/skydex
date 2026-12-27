---
parent: seven-plate-cameras-wrong-times
id: listed-time-is-often-the-middle
title: "37 plate cameras seem to list the middle of the exposure, not its start, and one in Jena seems to be an hour late"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: '2026-12-27'
summary: "37 of 93 cameras in the Wide-Field Plate Database seem to list the middle of the exposure: shown for 2, very probable for 30, a hint for 5. Rule for a start: subtract half the exposure, for 43,590 plates half an hour or more. Jena's 60 cm camera is very probably one hour late."
images:
  figure: findings/followups/seven-plate-cameras-wrong-times/assets/listed-time-is-often-the-middle/overlap.webp
  figure_caption: "Share of neighboring plates that would overlap in time if the list gives the start (orange) or the middle (blue). Only pairs whose exposures differ by 5 minutes or more, and only overlaps of more than two minutes."
evidence:
- label: "Middle instead of start"
  value: "37 of 93 cameras, 226,050 plates with a time"
- label: "How sure"
  value: "shown for 2 cameras, very probable for 30, a hint for 5"
- label: "A start read from the list is late by"
  value: "10 minutes or more for 211,899 plates, 30 or more for 43,590, 60 or more for 8,801"
- label: "Plates that would overlap at Sonneberg"
  value: "14 to 41 of 100 pairs if the list gives the start, 0 to 4 if the middle"
- label: "Asteroids measured on the plates"
  value: "70 of 71 plates (Sonneberg 40 cm B) and 499 of 532 (Belgrade 16 cm) say middle"
- label: "Repeated without names"
  value: "16 of 16 and 12 of 12 lists read rightly"
- label: "Jena, 60 cm"
  value: "one hour late: shown for four nights (4 of 6 plates with an asteroid, just enough), very probable for the rest of 1,163 plates"
reproduce:
  command: python3 findings/followups/seven-plate-cameras-wrong-times/code/listed-time-is-often-the-middle/numbers.py
  files:
  - path: findings/followups/seven-plate-cameras-wrong-times/code/listed-time-is-often-the-middle/cameras.csv
    label: All 93 cameras with rule and certainty, for people and programs
  - path: findings/followups/seven-plate-cameras-wrong-times/code/listed-time-is-often-the-middle/numbers.py
    label: Counts the numbers again, tests the gaps of four cameras, gives the start of a plate
  - path: findings/followups/seven-plate-cameras-wrong-times/code/listed-time-is-often-the-middle/JEN060.csv
    label: Jena 60 cm, listed and corrected times
  - path: findings/followups/seven-plate-cameras-wrong-times/code/listed-time-is-often-the-middle/plates.csv
    label: Listed times and exposures of four cameras, for the test of the gaps
  - path: findings/followups/seven-plate-cameras-wrong-times/code/listed-time-is-often-the-middle/asteroids.csv
    label: Published minus listed time for 603 plates with an asteroid
  - path: findings/followups/seven-plate-cameras-wrong-times/code/listed-time-is-often-the-middle/blind.csv
    label: The two repeats without names, answers and key
  - path: findings/followups/seven-plate-cameras-wrong-times/code/listed-time-is-often-the-middle/README.md
    label: Columns, rules, and what the program doesn't recount
  data_inputs: "Wide-Field Plate Database at the GAVO Data Center (dc.g-vo.org, wfpdb.main), read on 27 December 2026; asteroid places by observatory from AstDyS (newton.spacedys.com)"
---

## Answer

**For 37 of 93 cameras in the Wide-Field Plate Database, a public list of more than 600,000 old sky photographs, the listed time seems to be the middle of the exposure, although the public copy calls it the start.** Whoever takes it for the start is late by half the exposure. For 43,590 plates that is half an hour or more, for most of the others 10 to 30 minutes.

**This is one mix-up about one column, not thousands of mistakes.** One rule repairs it: **start = listed time minus half the exposure.** We can show it for two cameras. For 30 it is very probable, for five only a hint.

**Jena's 60 cm camera lists starts, but very probably one hour late;** for four nights of 1967 we can show it. Rule: start = listed time minus one hour.

Against it: we judge from numbers alone, and nobody has looked into a logbook. AI agents did all the work, and no astronomer has checked it.

## Which cameras

| Camera | How sure | Plates with a time | Half the exposure, middle value | Late by 30 minutes or more |
|---|---|--:|--:|--:|
| Sonneberg, Germany, 40 cm (B), 1960 to 1991 | **Shown** | 6,812 | 30 min | 3,734 |
| Belgrade, Serbia, 16 cm, 1928 to 1973 | **Shown** | 1,820 | 27 min | 888 |
| Sonneberg, 30 other cameras | **Very probable** | 188,307 | 10 to 60 min | 30,446 |
| Sonneberg, 17 cm and 40 cm (A) | Hint | 9,464 | 60 and 30 min | 7,699 |
| Asiago, Italy, 67 cm | Hint | 15,121 | 10 min | 217 |
| Nantucket, USA, 19 cm | Hint | 4,028 | 15 min | 423 |
| Crimea, 40 cm (B) | Hint | 498 | 25 min | 183 |
| Jena, Germany, 60 cm, 1963 to 1982 | Shown for four nights of 1967, very probable for the rest | 1,163 | lists the start | one hour late, all |

*Shown* means that three tests agree: gaps, asteroids and their orbits. *Very probable* means that the gaps say it and another camera of the same observatory is shown. *Hint* means that a test is missing or missed its mark.

**All 93 cameras with rule and certainty stand in `cameras.csv`,** made for programs, too. Thirteen list the start, as the copy says, Jena among them. For 43 we don't know.

**For the seven cameras of the parent entry:** Konkoly, Kvistaberg, Baldone and Sonneberg's 50 cm list starts, so their corrected times are starts. For Mykolaiv and Simeiz we can't tell. The corrected times of Sonneberg's 14 cm (B) follow its twin camera (A), which very probably lists the middle. So they are very probably middles, too. The list gives no exposures for B. Its twin's were mostly 30 minutes, so the start is probably about a quarter of an hour earlier.

## How we tested it

- **The gaps.** A camera takes one plate after the other. If the list gives starts, the time from one plate to the next grows with the length of the *first* exposure. If it gives middles, it grows with half of the first and half of the second. The program finds both shares freely.
- **The asteroids.** Observatories measured asteroids on their own plates and published each place with a time, by custom the middle of the exposure. We compared it with the listed time.
- **The orbits.** An asteroid stands at a place on its path only at one moment. So its orbit tells whether the published time belongs to the place.

All rules were tried on plates from years ending in 0. Then the plan was frozen, and the other nine tenths were opened once.

| Test | Mark set before | Outcome |
|---|---|---|
| Lists that we turned into starts, middles or ends on purpose | none, for practice | 96 of 96 read rightly |
| Nine cameras that listed starts in practice | at least 7 "start", none "middle" or "end" | Passed: 9 "start" |
| Sonneberg, six groups of cameras that don't share a mount | "middle" in at least 5 | Passed: 6 |
| Sonneberg 40 cm (B), own asteroids and gaps | both "middle" | Passed: 70 of 71 plates, and the gaps |
| Published time belongs to the asteroid's place | off by at most 0.25 of half the exposure | Passed for Sonneberg 40 cm (B), 0.04 to 0.15, and Belgrade, at most 0.02. **Missed** by Asiago 67 cm, 0.18 to 0.41, by Asiago 40 cm, 0.54 to 1.62, by Sonneberg 40 cm (A), only 18 plates, and by Sonneberg 17 cm, only 3 places |
| Gaps and asteroids never give two different words | never | Passed |
| Jena: plates with an asteroid that are one hour off | at least 4 of 6 | Passed, just enough: 4, by 59.9 to 60.6 minutes |
| Repeat without names, times moved by a secret choice | at least 13 of 16 | Passed: 16 |
| Second repeat, with Belgrade and the three other places | at least 10 of 12, written after the run | Passed: 12 |
| A reader's own program for the gaps | none, added later | The same word for all 50 cameras |

**Jena, more closely.** In the other two of the six cases our program had paired the asteroid with a wrong exposure. By hand both nights fit one hour. By the orbits seven of the eight published times are right to 11 minutes, so the list is late, not the asteroid. The eighth misses by 99 minutes. It belongs to 7 May 1967, one of the four nights, and its asteroid moved so slowly that an error of a few arcseconds makes half an hour. The dark sky agrees: 37 of 351 nights avoid twilight only if the plates were taken an hour earlier, one only as listed. All this came after the run, and so did the limit for twilight (Sun less than 12 degrees below the horizon). At 15 degrees the test no longer decides.

## What speaks against it

- **Nobody has looked into a logbook.**
- **The gaps assume that the next plate often followed at once.** Both repeats without names share this. An observer who always waited in a strange rhythm could fool us. That is why "shown" needs the asteroids, too.
- **The word holds for a camera as a whole,** not for each plate. At Belgrade 26 of 532 plates fit neither start, middle nor end.
- **Sonneberg's 18 small cameras** of 6 and 7 cm worked in two groups, of 14 and 4. They are two witnesses, not 18.
- **Half minutes.** If somebody added half the exposure to whole minutes, an odd number of minutes must give a half minute. At Belgrade 94 in 100 do, against 6 in 100 of the others. Sonneberg shows another pattern that we can't explain. Asiago, Nantucket and Crimea show none.
- **Asiago's 40 cm** gets no word: its asteroids say "middle" (50 of 57 plates), but its gaps don't, and its places miss the orbits. By the letter of our plan it could be a 38th camera with a hint; we chose the more careful reading.
- All testers and readers are AI agents of the same model. They can share a mistake.

## What we don't know

**At which step the mix-up arose.** The observatories may have sent middles on purpose. The [first description](https://cdsarc.cds.unistra.fr/viz-bin/cat/VI/90) of the database only says "observation time". Then only the word "start" in the copy is wrong. So nobody is to blame.

One page of a Sonneberg logbook beside the list would settle it, or a word from the people who built the database.

## Credits and sources

The list is the work of M. Tsvetkov, K. Tsvetkova and colleagues, Institute of Astronomy, Sofia, and of the observers. We read it through the [GAVO Data Center](https://dc.g-vo.org/tableinfo/wfpdb.main) in Heidelberg. Asteroid places and orbits: AstDyS, from observations collected by the Minor Planet Center. Joshua Bloom asked for [this hunt](https://skydex.org/hunts/misdated-historical-images). We found nobody who had tested start against middle for this list (web, Skydex and the database's description, 27 December 2026). We haven't read every paper by the database's team. One on Sonneberg's archive names a stored middle of the exposure; we couldn't open it.

Made with AI agents. No journal has reviewed it.
