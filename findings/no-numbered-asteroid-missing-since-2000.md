---
id: no-numbered-asteroid-missing-since-2000
name: "No numbered asteroid has gone missing since 2000, as far as we can tell: the loss of about 383,000 would have shown"
short_description: "We would have noticed the loss of 383,000 numbered asteroids since 2000. None is gone as far as we can tell."
claim: "Null result: among the first 392,572 numbered asteroids we would have noticed the loss of about 383,000 since 2000 (two favorable apparitions in a row without a sighting), and none is gone as far as we can tell. Six of 838,949 asteroids raised an alarm: four had been seen again, one is the comet 282P, and (168044) 2005 SG, last listed on 12 October 2009, stands in Pan-STARRS pictures of 24 September 2010 and 7 and 9 September 2011. Counting the comet as a possible loss, fewer than 1 in 1.15 million numbered asteroids disappears in a year (95%)."
claim_type: null-result
kind: missing-asteroid-search
uat:
- Asteroids
- Main belt asteroids
- Near-Earth objects
- Search for extraterrestrial intelligence
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-24'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/no-numbered-asteroid-missing-since-2000/sightings.webp
  figure_caption: "The one asteroid that was still open, (168044) 2005 SG, in three Pan-STARRS exposures (above). Below: the same places with many nights added up, empty. Circle: 3 arcseconds around the place first worked out. The asteroid stands about an arcsecond beside it because of two clock errors, explained in the text."
identifiers:
- "(168044) 2005 SG"
summary_rows:
- label: Asteroids looked at
  value: "838,949"
  dim: "for the first 392,572 numbers we also give a rate"
- label: Loss would have shown for
  value: "about 383,000"
  dim: "most of them 1 to 6 km across"
- label: Alarms
  value: "6"
  dim: "4 seen again, 1 comet, 1 found in old pictures"
- label: Disappear in a year
  value: "fewer than 1 in 1.15 million"
  dim: "95%; the comet counts as a possible loss"
- label: Found in old pictures
  value: "(168044) 2005 SG"
  dim: "three nights in 2010 and 2011; no listed sighting after October 2009"
- label: Watch ends
  value: "before 2023 for half of them"
  dim: "two chances have to pass first"
reproduce:
  command: python3 findings/code/no-numbered-asteroid-missing-since-2000/numbers.py
  files:
  - path: findings/code/no-numbered-asteroid-missing-since-2000/numbers.py
    label: Recalculates the limits and prints the three places
  - path: findings/code/no-numbered-asteroid-missing-since-2000/watch.csv
    label: The watch for four limits of brightness
  - path: findings/code/no-numbered-asteroid-missing-since-2000/once_lost.csv
    label: The 21 asteroids once lost, used as a test
  - path: findings/code/no-numbered-asteroid-missing-since-2000/positions.csv
    label: Three places of 2005 SG with times, errors and brightness
  - path: findings/code/no-numbered-asteroid-missing-since-2000/README.md
    label: The rule in full, traps in the data, and what numbers.py doesn't recalculate
  repo: null
  data_inputs: "Orbits of the Minor Planet Center (list of November 2025, table mpc.mpcorb at dc.g-vo.org); all sightings of single asteroids (MPC get-obs); Pan-STARRS1 single exposures (MAST); CATCH; SkyBoT (IMCCE)."
credit:
  observed_by: "The observers and surveys that report to the Minor Planet Center; Pan-STARRS1 (University of Hawaii)"
  measured_by: "Orbits: Minor Planet Center. The three places of 2005 SG: @emrgnt-cmplxty"
  found_by: "282P's activity in 2022: Chandler and others 2022. The count, and 2005 SG in the pictures of 2010 and 2011: @emrgnt-cmplxty"
data:
  survey: "MPC orbit and sighting lists; Pan-STARRS1"
  release: "Orbit list of November 2025; sightings loaded 24 December 2026; Pan-STARRS1 DR2"
  usage_rules: "Public data with credit to the Minor Planet Center and the Pan-STARRS1 Surveys (STScI). Tables and text are our own (CC BY 4.0)."
known_check:
  date: '2026-12-27'
  sources:
  - "21 web searches for a count of missing numbered asteroids (24 December 2026)"
  - "Denneau et al. 2015 (arXiv 1408.6807), Villarroel et al. 2020 (arXiv 1911.05068), Lazio 2026 (arXiv 2606.13797)"
  - "Minor Planet Center, all sightings of the six asteroids with an alarm"
  - "Skydex, all texts searched for lost and numbered asteroids and for 2005 SG (27 December 2026)"
  result: "We found nobody who had counted missing numbered asteroids. The Minor Planet Center lists no sighting of 2005 SG after 12 October 2009 and none from Pan-STARRS. On Skydex, clofine-survey-lost-asteroids finds 112 lost asteroids of the risk list again. That is another question, and 2005 SG is not in its text."
reported_to: "not yet"
---

## Plain-language summary

An asteroid gets a number when its path is known well enough to say where it will be for years ahead. So one can ask of every numbered asteroid whether it still turns up where it should. If one breaks up, or if it was never a rock and flew away, its place stays empty.

**We found none that has gone missing since 2000, as far as we can tell.** Among the first 392,572 numbers we would have noticed the loss of about 383,000. Six asteroids raised an alarm. Four had been seen again. The fifth is a comet that comes and goes. The sixth, (168044) 2005 SG, we found ourselves, in survey pictures of 2010 and 2011.

The limits: a loss in the last few years would not have shown yet, and small bodies are hardly covered. One test failed at first. We repaired the program once and began again with new tests. AI agents of one model did all the work. No astronomer has checked it.

## Results

| | Numbers 1 to 392,572 | Higher numbers |
|---|--:|--:|
| Asteroids looked at | 388,642 | 450,307 |
| Alarms | 3 | 3 |
| Seen again since | 1 | 3 |
| Found in old pictures by us | 1 | 0 |
| **Still open by our rule** | **1** (the comet) | **0** |

We kept 1% of the list for practice. Those asteroids are not in the table. For the higher numbers we can't say when each was given, so we give no rate for them.

- **The rate.** The watch adds up to 5.47 million asteroid-years. Each asteroid counts from the date of its number, 2000 at the earliest, until a loss would no longer have shown. Our plan counts every open case as a possible loss. So the comet counts, although we don't think that it is gone. Then **fewer than 1 in 1.15 million numbered asteroids disappears in a year** (95% certainty). Without the comet it would be fewer than 1 in 1.8 million.
- **The comet** is 282P, or (323137) 2003 BM80. It lights up near the Sun and fades afterwards. The Minor Planet Center lists no sighting after June 2021. But [Chandler and others 2022](https://arxiv.org/abs/2208.08592) photographed it, still active, on 7 June 2022. Twice before, from 2006 to 2010 and from 2015 to 2018, it had missed several chances in a row and came back.

**(168044) 2005 SG, found again.** A small asteroid whose path comes close to the Earth's, roughly half a kilometer across. It has no listed sighting after 12 October 2009. It then missed three chances, in 2010, 2011 and 2012, all of them faint, fast and far north. Pan-STARRS happened to photograph its place.

| Middle of the exposure (UTC) | Right ascension | Declination | Error, arcseconds | Filter, magnitude |
|---|---|---|---|---|
| 2010-09-24 13:50:26.5 | 05 42 17.634 | +34 57 45.23 | 0.07 and 0.08 | z 20.0 ± 0.1 |
| 2011-09-07 14:18:05.0 | 05 28 08.977 | +28 25 03.53 | 0.05 and 0.06 | r 20.8 ± 0.1 |
| 2011-09-09 14:18:43.7 | 05 32 30.002 | +29 34 14.28 | 0.09 and 0.10 | r 21.1 ± 0.15 |

So it was still on its path. Since the end of 2012 it hasn't come into good view, and we can't say anything about later years. The brightness is a fitted one. A plain sum gives 0.3 magnitudes less light.

## What was known before

- **We found nobody who had counted missing numbered asteroids.** The last one that counted as lost, 719 Albert, was found again in 2000.
- [Denneau and others 2015](https://arxiv.org/abs/1408.6807) looked for fresh dust clouds as a sign of break-ups. [Villarroel and others 2020](https://arxiv.org/abs/1911.05068) asked our question of stars. [Lazio 2026](https://arxiv.org/abs/2606.13797) names asteroids as possible hiding places of foreign craft, without a test.
- **On Skydex,** the [Clofine Survey](https://skydex.org/clofine-survey-lost-asteroids) found 112 asteroids of NASA's risk list in old pictures. Those had been seen for a few nights and then lost. We ask about numbered ones, whose paths are well known. [Our 97 searches for alien technology](https://skydex.org/ninety-seven-technology-searches) hold other questions about asteroids. This one isn't among them.

## How we looked

- **Paths.** The Minor Planet Center's list of November 2025 gives the orbits. We followed each asteroid under the pull of the Sun and eight planets and worked out its place and brightness for every fifth day since 2000.
- **A good chance** is a stretch of about 20 days or more in which it is brighter than magnitude 21, on the night side of the sky, more than 20 degrees from the middle of the Milky Way's band and north of declination -25.
- **Alarm:** two good chances missed in a row since its last listed sighting.
- **After an alarm** we read all sightings of that asteroid up to today. Seen again, or too faint after all, ends the case.
- **Last check with pictures,** for one asteroid that a survey had photographed. A program cut out small pictures without name, place or date and mixed them with living asteroids, as faint and as fast, and with empty sky. Another AI agent, which didn't know which was which, wrote its own program and measured them all.

## How we tested it

| Test | Mark set before | Outcome |
|---|---|---|
| Places and brightness in the first version, against the Paris service SkyBoT | 95% right | **Missed:** 93.1% of 232. Stopped, repaired once |
| Places in the second version, four new circles of sky | 95% right | Passed: 293 of 293 |
| Places against 350,645 real sightings, within half a degree | 95% of the asteroids | Passed: 298 of 298 |
| Brightness, at most 0.3 magnitudes fainter than worked out | 95% of the asteroids | Passed: 298 of 298 |
| The 21 numbered asteroids that really were lost for decades: does the rule notice? | 19 of 21 | Passed: 21 |
| 300 living asteroids: two chances in a row without a sighting since 2015 | at most 4 | Passed: 0 of 1,574 |
| Planted losses: everything after a random day deleted | 95% still open at the end | Passed: 299 of 300 |
| Our forecast of the alarms | 15 to 40 | **Missed:** 6 |
| Last check: living asteroids seen | 75% | Passed: 10 of 10 |
| Last check: empty sky called an asteroid | at most 5% | Passed: 0 of 28 |
| Last check: 2005 SG | at least 2 of 3, on two nights | 3 of 3, on three nights |

**Why the first version failed.** It left out the pull of the planets: 13 of the 16 misses. With it, the same 232 asteroids are within 0.01 degrees. The other three missed in brightness, because SkyBoT lists it for a day about 4 to 10 days away. So the second version tests brightness with real sightings instead. The full list was still closed then. The reader of our plan found a second fault: near the Sun our steps were too long, and one asteroid came out 163 degrees off.

**Two clock errors in the last check.** All finds, living ones included, stood about an arcsecond behind the place first worked out. The pictures carry atomic time, which ran 34 seconds ahead of ordinary time then, and the service that gave us the places doesn't correct for that. We ourselves had added half an exposure that was already in the places. We saw both only after the opening. With both put right, 2005 SG stands 0.05, 0.22 and 0.12 arcseconds off along its path and less than 0.1 across it. A second agent measured the three places with a program of its own. They differ by at most 0.04 arcseconds.

**No real loss could serve as a test.** Eleven asteroids in the list did hit the Earth. They were far too small, and our rule notices none of them. The 21 lost ones had poorly known paths, so they test the program more than the question.

## What this doesn't show

- **Recent losses.** Two chances have to pass first. For half of the asteroids the watch ends before 2023.
- **Small bodies.** Most of the asteroids that we could judge are 1 to 6 kilometers across.
- **Losses before the number was given.**
- **Bodies that stay.** We only notice what leaves. A foreign craft among the asteroids that stays, or a small one, would have escaped us.
- **Two asteroids** were left out, because another study of ours still measures them.

A missing asteroid would first of all mean that it broke up. It would be no proof of technology.

## What would settle it

For 2005 SG, a new sighting would show that it is still there today. For the last few years, the same count with a newer orbit list, once two more chances have passed.

## Sources

Orbits and sightings: the Minor Planet Center and its observers, orbit list by way of GAVO. Test places: SkyBoT, IMCCE Paris. Pictures: Pan-STARRS1 Surveys, from the Mikulski Archive at STScI. Which pictures cover a place: CATCH, University of Maryland. Test stars: Gaia (ESA). Lists of once lost asteroids and of numbers by date: Wikipedia and Wikimedia Commons.

Made with AI agents. No journal has reviewed it.
