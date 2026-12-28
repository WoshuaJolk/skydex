---
parent: seven-plate-cameras-wrong-times
id: supercosmos-times-a-day-off
title: "Exact times in the SuperCOSMOS sky archive are mostly a day off: two causes, and right times for 3,291 photographs of Siding Spring and ESO"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: '2026-12-28'
summary: "The archive's column mjd is off by a day or more on 3,348 of the 4,091 photographs we could judge. The archive warned of this in 2020. We found two causes, a step left out and ESO's evening date, and give right times for 3,291 photographs of Siding Spring and ESO."
images:
  figure: findings/followups/seven-plate-cameras-wrong-times/assets/supercosmos-times-a-day-off/times.webp
  figure_caption: "How far the archive's exact time (mjd) is from the right one, for each observatory. In the second Palomar survey the hour in the archive is no record, so the right ones are right by chance."
evidence:
- label: "Archive's exact time is wrong"
  value: "off by a day or more on 3,348 of the 4,091 photographs we could judge (Siding Spring, ESO, first Palomar survey with Donal Hill's days)"
- label: "Right times of our own"
  value: "3,291 photographs: Siding Spring 2,696, ESO 595"
- label: "First cause, a step left out"
  value: "gives the archive's number, to two minutes, for 6,636 of 6,636 rows"
- label: "Second cause, ESO's evening date"
  value: "102 of 105 plates with an asteroid were taken the day after"
- label: "Siding Spring, asteroids on 675 plates"
  value: "our day alone fits on 657, the archive's alone on 2, both on 16"
- label: "Second Palomar survey"
  value: "the archive's day is right on 91 of 92 plates with an asteroid, its hour is no record"
- label: "Wrong year, month or day"
  value: "65 photographs, probably; 4 more can't be decided"
reproduce:
  command: python3 findings/followups/seven-plate-cameras-wrong-times/code/supercosmos-times-a-day-off/numbers.py
  files:
  - path: findings/followups/seven-plate-cameras-wrong-times/code/supercosmos-times-a-day-off/siding-spring.csv
    label: Siding Spring, 2,707 photographs, archive's time and right time
  - path: findings/followups/seven-plate-cameras-wrong-times/code/supercosmos-times-a-day-off/eso.csv
    label: ESO, 606 photographs
  - path: findings/followups/seven-plate-cameras-wrong-times/code/supercosmos-times-a-day-off/palomar-first.csv
    label: First Palomar survey, 814 photographs, days by Donal Hill
  - path: findings/followups/seven-plate-cameras-wrong-times/code/supercosmos-times-a-day-off/palomar-second.csv
    label: Second Palomar survey, 2,449 photographs, times by Thomas Coffy
  - path: findings/followups/seven-plate-cameras-wrong-times/code/supercosmos-times-a-day-off/wrong-dates.csv
    label: 69 photographs whose dates contradict each other, with every witness
  - path: findings/followups/seven-plate-cameras-wrong-times/code/supercosmos-times-a-day-off/coffy-asteroids.csv
    label: 92 plates on which Coffy found an asteroid, beside the archive's day
  - path: findings/followups/seven-plate-cameras-wrong-times/code/supercosmos-times-a-day-off/numbers.py
    label: Counts the numbers again, runs both causes, gives the right time of a plate
  - path: findings/followups/seven-plate-cameras-wrong-times/code/supercosmos-times-a-day-off/README.md
    label: Columns, rules, credits, and what the program doesn't recount
  data_inputs: "SuperCOSMOS Science Archive (ssa.roe.ac.uk), table Plate, read on 27 December 2026; Donal Hill's days (10.5281/zenodo.23677262); Thomas Coffy's times (skydex.org/poss2-plate-dates-and-times)"
---

## Answer

**Don't use the column "mjd" of the SuperCOSMOS Science Archive: it is off by a day or more on 3,348 of the 4,091 sky photographs we could judge.** These are the ones from Siding Spring, ESO and the first Palomar survey, the last with Donal Hill's days. The archive in Edinburgh holds the stars of the big photographic surveys, taken from 1949 to 2002 at Siding Spring in Australia, ESO in Chile and Palomar in California. "mjd" is meant to be the exact middle of each exposure.

**That these times are wrong isn't our find.** The archive itself [warned of it](http://ssa.roe.ac.uk/releasehistory.html) on 27 February 2020 and advised against the column when a few days matter. New, as far as we found, are two causes and the right times of 3,291 photographs, 2,696 from Siding Spring and 595 from ESO. For Palomar our tables use other people's work: Hill's days for the first survey, Thomas Coffy's times for the second.

**Rule: take `right_mjd` from the tables below.** Adding a day to everything is no repair. 126 photographs need two days, and the second Palomar survey needs another hour, mostly not another day.

Against it: we haven't seen the program that made "mjd", and for Palomar we lean on other people's lists. AI agents did all the work, and no astronomer has checked it.

## How wrong, and where the right time comes from

With Coffy's times for the second Palomar survey 6,500 photographs can be judged. On 3,645 of them the archive is off by more than half a day, mostly by one day, and on 1,618 by half an hour to 12 hours.

| Observatory | Photographs | Right to half an hour | Half an hour to 12 hours off | More off | Can't tell | Right time from |
|---|--:|--:|--:|--:|--:|---|
| Siding Spring | 2,707 | 166 | 3 | 2,527 | 11 | the archive's own day and star time |
| ESO | 606 | 52 | 0 | 543 | 11 | the same, plus a day after midnight |
| Palomar, first survey | 814 | 522 | 0 | 278 | 14 | the archive's hour, [Donal Hill's](https://doi.org/10.5281/zenodo.23677262) day |
| Palomar, second survey | 2,449 | 497 | 1,615 | 297 | 40 | [Thomas Coffy's](https://skydex.org/poss2-plate-dates-and-times) times |

**First cause: a step left out.** The archive gives the day and the star time at the start, a clock that follows the stars. Turned into Universal Time, the hours can come out below 0 or above 24, and then a day has to be added or taken off. Without that step we get the archive's number for all 6,636 rows, to two minutes. Australia lies far east, so there it hits 94 of 100 photographs.

**Second cause: the evening's date.** In Chile a night begins at about 23 hours Universal Time. After midnight on that clock the date has to go up by one. ESO's list keeps the date of the evening, and the archive gives the same day. **The parent entry's database has the same list** (camera ESO100): 7,437 of its 7,706 plates began after that midnight, so nearly all of these stand a day early there, too.

**The second Palomar survey is another case.** On 2,439 of 2,449 plates the "star time" is simply the place of the field on the sky, so the hour is no record. The day, though, is right on nearly all: it is the same as in Coffy's list on 2,371 of 2,409 plates.

**Wrong years, months and days.** On 69 photographs dates contradict each other by six days to four years. On 65 the archive's day, its decimal year or both are probably wrong. One example: red plate 12146 of Siding Spring stands under September 1989, but its number and its stars say 1987.

**Why it matters.** For the motions of stars only a wrong year counts. But an asteroid can move by half the Moon's width in a day, and a flare or a nova can come and go.

## What was known before

- **The archive**, 2020: "mjd" two days off on 113 plates, one day on 2,800, a quarter of a day on 3. It says that a repair for Siding Spring is being worked on, and names no cause.
- **Two searches for the distant world 2026 ED138**, October and November 2026: [E. A. Puerto](https://doi.org/10.5281/zenodo.23765290) and [Joseph Murtagh and colleagues](https://arxiv.org/abs/2611.02371) found plates of all three observatories a day early, with asteroids as the proof. Puerto's program [SpaceRockSuite](https://doi.org/10.5281/zenodo.24085995) adds a day and also tries the days nearby. We found no cause in either.
- **First Palomar survey**, 2026: [Ryan P. Burke](https://github.com/RyanPBurke/historical-plate-transient-analysis) and [Justin Omps](https://doi.org/10.5281/zenodo.23420179) described and showed that dates in the picture headers are mostly the evening's. Hill corrected the days of all its red plates.
- **Second Palomar survey**, 27 December 2026: [Thomas Coffy](https://skydex.org/poss2-plate-dates-and-times) corrected 2,635 plates in the list of the Space Telescope Science Institute. We only set these times beside the archive's.
- [Joshua Bloom](https://doi.org/10.83295/ehmw-cvvn) dates pictures from the sky itself and found five plates of the Digitized Sky Survey with a wrong year.

We found nobody who names the missing step or the evening's date in ESO's list (Skydex, Zenodo, web, 28 December 2026).

## How we tested it

| Test | Mark set before | Outcome |
|---|---|---|
| Siding Spring: asteroids measured on 675 of these plates | none, added later | our day alone fits on 657, the archive's alone on 2, both on 16 |
| Siding Spring: the observatory's own list, 2,010 plates | none, added later | 1,998 agree with our times, 121 with the archive's |
| Siding Spring: 40 cases without names, a helper picks the day | none, added later | our day 40 of 40 times |
| ESO: asteroids measured by its own observers | at least 10 plates, 90 in 100 for the day after | Passed: 102 of 105 |
| ESO: order of the plate numbers, 1984 to 1991 | none, added later | the date goes back at midnight in 96 of 102 pairs |
| Six plates that others dated with asteroids | none, five known before | our day agrees on all six. The asteroids prove the day, not the minute: Murtagh's times for five of them agree with ours to a minute, but both come from the plate logs and the star time, so that is one record read twice |
| Was it dark? | none, added later | At every time we give for Siding Spring, ESO and the second Palomar survey the Sun stood more than 18 degrees below the horizon in the middle of the exposure |
| Second Palomar survey: our own check of the day with asteroids | right on 8 of 10 practice plates | **Missed:** 2 of 5, then stopped |
| Second Palomar survey: asteroids that Coffy found | none, added later | the archive's day is right on 91 of 92 plates |
| Wrong dates: plate number against the drift of the stars | at least 10 plates that both can decide | **Missed:** only one. That is why we say "probably" |
| Wrong dates: drift on 60 Palomar plates drawn by chance | planned | **Not done:** the archive's server stopped answering |
| Wrong dates, repeated without names | at least 90 in 100 agree | Passed: 64 of 65 invented cases, one unclear. On 25 real ones only 10 verdicts, none against ours |
| Wrong dates, second Palomar survey: archive against Coffy, 22 plates six days or more apart | none, added later | the plate numbers speak for Coffy's day 22 times |

**Counted again.** A second agent recounted the comparison of the archive with Coffy's list from Coffy's own files, with a program of its own, and got the same numbers.

**Changed on the way.** Our first version trusted ESO's list and got ESO wrong, until a reader noticed that its plates run backward at midnight. Our first search blamed the picture header for plates 5861 and 6925 of the second Palomar survey; with Coffy's list and the plate numbers it is the archive's date. The list also added 16 of the 69 photographs and decided one.

## What speaks against it

- **The missing step is a reconstruction.** It fits every row, but we haven't seen the program.
- **ESO's asteroids are from 1976 to 1982, and one from 1991.** For the years between we have only the order of the numbers. A few in 100 of ESO's times may be a day too late.
- **Both Palomar surveys rest on other people's lists.** Coffy's and the archive's days both go back to Palomar's records, so the 2,371 aren't two independent witnesses. The 92 plates with an asteroid are.
- **69 is a lower limit.** A mistake that stands alike in all records stays unseen.
- **We don't say that star motions in the archive are wrong.** We don't know which date was used for them.
- Ten fields of the first Palomar survey are missing in the table, because another search of ours needs them untouched.
- All testers and readers are AI agents of one model. They can share a mistake.

## What would settle it

A look at the program behind "mjd". For ESO, asteroids on plates of 1984 to 1990. For the 69 photographs, the envelopes of the plates.

## Credits and sources

Archive: SuperCOSMOS Science Archive, Wide Field Astronomy Unit, University of Edinburgh. Photographs: UK Schmidt Telescope, ESO, Palomar Observatory. Observatories' lists: Wide-Field Plate Database, Institute of Astronomy, Sofia, through the GAVO Data Center. Days of the first Palomar survey: Donal Hill (CC BY 4.0). Times of the second: Thomas Coffy (CC BY 4.0), from the list of the Space Telescope Science Institute. Asteroids: AstDyS and the Minor Planet Center. Star motions: Gaia, European Space Agency. Joshua Bloom asked for [this hunt](https://skydex.org/hunts/misdated-historical-images).

Made with AI agents. No journal has reviewed it.
