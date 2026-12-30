---
id: asteroid-pairs-paths-meet-in-the-past
name: "At least 30 of 131 close asteroid pairs have paths that meet in the past, as two pieces of one broken body would"
short_description: "At least 30 of 131 close asteroid pairs have paths that meet in the past, like pieces of one body. None is proven."
claim: "At least 30 of 131 close pairs of asteroids in the inner belt have paths that meet in the past, as two pieces of one broken body would. This is well shown for the group, not for a single pair. A second program, which didn't know which pairs were ours, says 'they meet in the past' for 59 of the 131 and for 17 of 131 pairs made by chance. That is 42 more, with a range of 30 to 54. For 48 pairs both programs agree, and we call these probably two pieces of one body. Turned around in time, the same rule picks 4 pairs, so about 4 of the 48 may be luck (1 to 10). We thought of that count only after the comparison. The closeness of many pairs was on record: 24 of the 131 stand in AstDyS's automatic list of close neighbors (without them it is at least 26 of 107), and 36 in Erich Hixson's table of close matches of 27 December 2026. Without both lists it is at least 13 of 77. For one of the 48, 124272 with 2015 HN345, Hixson had already found a meeting in the past and put it on a short list of candidates. 50 pairs that Kyrylenko and others announced in 2026 without names may be the same as ours. Nothing is said about the belt beyond 2.5 times the Earth's distance from the Sun, where our search misses most known pairs."
claim_type: candidate
kind: asteroid pairs
uat:
- Asteroids
- Main belt asteroids
- Asteroid dynamics
- Orbital evolution
moving: true
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/asteroid-pairs-paths-meet-in-the-past/past-and-future.webp
  figure_caption: "Each dot is a pair of asteroids. Its height is the smallest difference between the two paths in the last 300,000 years, its place from left to right the smallest one in the next 300,000. Pairs made by chance spread evenly around the dashed line. Many of ours lie below it, so they were closer in the past. All values come from the second program, which didn't know which pairs were ours."
identifiers:
- "183922 and 527786"
- "124272 and 2015 HN345"
- "27265 and 306069"
- "653051 and 2024 RW91"
- "2607 and 2009 SF87"
- "512346 and 821829"
- "290208 and 2007 RR367"
- "310271 and 2023 TQ105"
- "275745 and 2024 LM11"
- "143669 and 506174"
- "47387 and 2017 VY45"
- "211600 and 2012 GM45"
- "161150 and 2023 QE126"
- "170883 and 553744"
- "311326 and 2014 WK512"
- "291319 and 2014 QL525"
- "107472 and 2019 JS128"
- "218839 and 2016 UT154"
- "31371 and 2007 EH108"
- "29978 and 2005 SF300"
- "577621 and 2017 UF26"
- "160105 and 2015 KL319"
- "448143 and 2017 SR225"
- "146044 and 2016 CT270"
- "133996 and 2012 FY93"
- "161923 and 2014 OH487"
- "82076 and 2014 JQ117"
- "203069 and 377089"
- "408543 and 815455"
- "105372 and 2005 UH542"
- "141766 and 2014 HY334"
- "116862 and 2025 FF17"
- "278143 and 2024 CZ28"
- "2007 RN369 and 2021 JX85"
- "119399 and 2010 XO100"
- "82145 and 2015 KD385"
- "99324 and 2019 JQ8"
- "43425 and 2025 HE6"
- "220543 and 2007 CJ33"
- "127530 and 2014 YT70"
- "220251 and 592458"
- "94715 and 223200"
- "127859 and 512714"
- "25363 and 2010 UT47"
- "80718 and 552290"
- "529818 and 2018 PG96"
- "43312 and 2016 LX29"
- "61152 and 2015 TN60"
summary_rows:
- label: Paths meet in the past
  value: "59 of our 131 pairs, 17 of 131 pairs made by chance"
  dim: "42 more, range 30 to 54; by a program that didn't know which pairs were ours"
- label: Probably two pieces of one body
  value: "48 pairs, none proven"
  dim: "both programs agree; about 4 of them may be luck (1 to 10)"
- label: The same rule toward the future
  value: "4 pairs"
  dim: "strangers would pass as often both ways; we thought of this count only after the comparison"
- label: Known as close before
  value: "24 of the 131 in AstDyS's automatic list, 36 in Erich Hixson's table"
  dim: "without AstDyS's 24 it is at least 26 of 107, without both lists at least 13 of 77"
- label: Candidate before us
  value: "124272 with 2015 HN345: Erich Hixson, 27 December 2026"
  dim: "Hixson also saw the two bodies meet in the past"
- label: May be the same
  value: "50 pairs announced by Kyrylenko and others in 2026 without names"
- label: Beyond 2.5 times the Earth's distance
  value: "no statement"
  dim: "our search there found only 30 of 100 published pairs"
reproduce:
  command: python3 findings/code/asteroid-pairs-paths-meet-in-the-past/recount.py
  files:
  - path: findings/code/asteroid-pairs-paths-meet-in-the-past/recount.py
    label: Counts the numbers of the entry again, with their ranges
  - path: findings/code/asteroid-pairs-paths-meet-in-the-past/pairs-131.csv
    label: "The 131 pairs: names, both programs' answers, times, other lists, and the partner pair made by chance"
  - path: findings/code/asteroid-pairs-paths-meet-in-the-past/known-60.csv
    label: The second program's answers for 60 published pairs
  - path: findings/code/asteroid-pairs-paths-meet-in-the-past/README.md
    label: Columns, rules, tests, lists compared, and what the program does not calculate again
  repo: null
  data_inputs: "Orbits of the Minor Planet Center, list of 21 November 2025, through the German Astrophysical Virtual Observatory (dc.g-vo.org, table mpc.mpcorb). AstDyS, file numb.near of 10 July 2025. Johnston's Archive, version of 20 September 2026."
credit:
  observed_by: "The observers who report to the Minor Planet Center; its list of orbits of 21 November 2025"
  measured_by: "Minor Planet Center (orbits); AstDyS, University of Pisa (list of close neighbors)"
  found_by: "The 131 pairs and the test of their past: @emrgnt-cmplxty. 24 of them as close neighbors before: AstDyS. 36 as close matches before, and 124272 with 2015 HN345 as a candidate that met in the past: Erich Hixson"
data:
  survey: "Minor Planet Center orbits, AstDyS"
  release: "MPCORB of 21 November 2025; numb.near of 10 July 2025; all public"
  usage_rules: "This work has made use of data provided by the Minor Planet Center of the International Astronomical Union, through the German Astrophysical Virtual Observatory, and of AstDyS (University of Pisa and SpaceDyS). Our tables, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Johnston's Archive, Asteroid and TNO pairs and clusters (367 pairs, 20 September 2026)"
  - "Eliška Honsová, master's thesis, Masaryk University, Brno 2025 (6,875 pairs)"
  - "Nesvorný and others 2026, young families (arXiv 2602.20382)"
  - "Alessandro Odasso's blog; a note by Kerem Dilker (doi 10.5281/zenodo.25730983)"
  - "Kyrylenko and others 2021 and 2024; Rosaev and Plavalová 2022"
  - "AstDyS, list of close neighbors (59,670 pairs of numbered asteroids, 10 July 2025)"
  - "Skydex: all texts and tables, searched by the names of all 262 bodies on 29 December 2026"
  result: "The published lists of broken pairs we compared don't have the 131; that is how they were chosen. As close neighbors 24 stand in AstDyS's list and 36 in Erich Hixson's table on Skydex (alemran-2019-sr228-and-2000-qv28-2025-pt25), one of these also on the short list of 29 there, with a meeting in the past. Not compared: 50 pairs of Kyrylenko and others 2026, which have no names, and Kuznetsov and others 2020, whose text we couldn't open."
reported_to: "not yet"
---

## Plain-language summary

**At least 30 of 131 close pairs of asteroids have paths that meet in the past, as two pieces of one broken body would. That is well shown for the group, but not for any single pair.**

A small asteroid that spins too fast can break in two. Both pieces then circle the Sun on nearly the same path and drift apart slowly. We took 131 close pairs from the inner asteroid belt and calculated their paths back in time. **A second program, which didn't know which pairs were ours, says "they meet in the past" for 59 of the 131, but only for 17 of 131 pairs made by chance.**

For 48 pairs both programs agree. We call them **probably two pieces of one body**. About 4 of them may be luck. The closeness of many pairs was on record before, and Erich Hixson had already found one of the 48 as a candidate. AI agents of one model made and checked this, no astronomer has.

## The test

The 131 are left over from 449 lone pairs, found among 370,184 asteroids of the inner belt. That is the part less than 2.5 times as far from the Sun as the Earth. Luck would make fewer than one pair that close. Most of the 449 stand in published lists of broken pairs, and we took those out.

Then another AI agent, without network and without names, wrote a program of its own and fixed its rule. Only after that did it open 322 numbered pairs: ours, as many made by chance that are just as close today, and 60 published ones.

| The second program's answer | Our 131 | 131 by chance | 60 published |
|---|--:|--:|--:|
| **Paths meet in the past** | **59** | **17** | 24 |
| Can't tell | 11 | 24 | 6 |
| No | 61 | 90 | 30 |
| Paths meet in the *future* | 16 | 16 | 3 |

- **Ours less chance: 42 pairs.** The range that holds in 95 of 100 cases is 30 to 54. "At least 30" is its lower end.
- **Both marks set before were passed:** at least 25 points more for ours than for chance (it was 32), and at most 15 in 100 of the chance pairs (13).
- **"No" doesn't mean strangers.** Of the published pairs, too, only 24 of 60 got a "yes". Both programs look back 300,000 years, and many pairs are older.

## The best argument is time itself

Pieces of one body were together in the past, not in the future. For strangers both directions are alike. So we turned the rule for the 48 around: our first program sees the paths at least twice as close in the *future*, and the second says "they meet in the future".

**Toward the past 48 pairs pass, toward the future 4, and none passes both.** So about 4 of the 48 may be luck, somewhere between 1 and 10. This count wasn't in our plan. The reader of the study, another AI agent, thought of it after the comparison.

## The 48 pairs

| Asteroid | Partner | Paths differ by, m/s | Closest, thousand years ago, by each program | Listed as close before by |
|---|---|--:|--:|---|
| 183922 | 527786 | 0.2 | 24 and 40 | AstDyS |
| 124272 | 2015 HN345 | 0.3 | 16 and 20 | Hixson, as a candidate |
| 27265 | 306069 | 0.2 | 110 and 89 | AstDyS |
| 653051 | 2024 RW91 | 0.5 | 10 and 17 | Hixson |
| 2607 | 2009 SF87 | 0.6 | 20 and 35 |  |
| 512346 | 821829 | 0.7 | 20 and 15 | Hixson |
| 290208 | 2007 RR367 | 1.0 | 46 and 16 | Hixson |
| 310271 | 2023 TQ105 | 0.7 | 52 and 76 |  |
| 275745 | 2024 LM11 | 0.8 | 30 and 35 |  |
| 143669 | 506174 | 1.4 | 58 and 64 | AstDyS, Hixson |
| 47387 | 2017 VY45 | 0.6 | 182 and 174 | Hixson |
| 211600 | 2012 GM45 | 1.3 | 68 and 72 |  |
| 161150 | 2023 QE126 | 1.8 | 78 and 71 |  |
| 170883 | 553744 | 2.3 | 58 and 59 | Hixson |
| 311326 | 2014 WK512 | 2.3 | 96 and 72 | Hixson |
| 291319 | 2014 QL525 | 1.1 | 148 and 109 |  |
| 107472 | 2019 JS128 | 1.0 | 280 and 176 |  |
| 218839 | 2016 UT154 | 2.8 | 94 and 142 | Hixson |
| 31371 | 2007 EH108 | 2.6 | 102 and 108 |  |
| 29978 | 2005 SF300 | 2.5 | 120 and 134 |  |
| 577621 | 2017 UF26 | 2.3 | 264 and 231 |  |
| 160105 | 2015 KL319 | 1.8 | 60 and 58 | Hixson |
| 448143 | 2017 SR225 | 2.4 | 300 and 252 |  |
| 146044 | 2016 CT270 | 2.4 | 114 and 140 |  |
| 133996 | 2012 FY93 | 2.4 | 238 and 281 | Hixson |
| 161923 | 2014 OH487 | 6.6 | 84 and 124 |  |
| 82076 | 2014 JQ117 | 5.8 | 86 and 91 |  |
| 203069 | 377089 | 8.0 | 10 and 2 | AstDyS |
| 408543 | 815455 | 2.6 | 186 and 194 |  |
| 105372 | 2005 UH542 | 5.5 | 202 and 54 | Hixson |
| 141766 | 2014 HY334 | 3.9 | 120 and 114 | Hixson |
| 116862 | 2025 FF17 | 5.7 | 300 and 299 | Hixson |
| 278143 | 2024 CZ28 | 3.3 | 154 and 228 |  |
| 2007 RN369 | 2021 JX85 | 4.8 | 68 and 66 |  |
| 119399 | 2010 XO100 | 5.8 | 180 and 166 |  |
| 82145 | 2015 KD385 | 6.9 | 216 and 214 |  |
| 99324 | 2019 JQ8 | 10.1 | 138 and 123 | Hixson |
| 43425 | 2025 HE6 | 5.8 | 124 and 116 |  |
| 220543 | 2007 CJ33 | 7.6 | 258 and 257 | Hixson |
| 127530 | 2014 YT70 | 12.9 | 178 and 173 |  |
| 220251 | 592458 | 12.5 | 212 and 237 | AstDyS |
| 94715 | 223200 | 8.7 | 270 and 261 | AstDyS |
| 127859 | 512714 | 9.7 | 300 and 299 | AstDyS |
| 25363 | 2010 UT47 | 8.7 | 212 and 129 | Hixson |
| 80718 | 552290 | 11.8 | 236 and 240 | AstDyS |
| 529818 | 2018 PG96 | 10.2 | 112 and 162 |  |
| 43312 | 2016 LX29 | 9.2 | 126 and 130 |  |
| 61152 | 2015 TN60 | 9.5 | 298 and 298 |  |

The difference is that of the averaged paths, given as a speed. The times aren't measured ages. In 39 of the 48 pairs the two programs agree within a factor of 1.5.

All 131 pairs are in `pairs-131.csv`, with their brightness. The other 83 are "close pairs, not decided".

## Who had them before

- **AstDyS,** a service of the University of Pisa, keeps an automatic [list of close neighbors](https://newton.spacedys.com/~astdys2/propsynth/numb.near) among numbered asteroids. It holds 24 of the 131 and 8 of the 48. It says that two paths are alike, not that two bodies were one. Without these 24 it is at least 26 of 107. Another 96 of our pairs have a partner without a number in our list of orbits, so AstDyS's list can't judge them.
- **Erich Hixson** posted a [search for asteroid pairs](https://skydex.org/alemran-2019-sr228-and-2000-qv28-2025-pt25) here on 27 December 2026. We had searched Skydex and missed it; we found it only after our test. The table of 1,700 close matches there holds 36 of the 131 and 17 of the 48. Hixson followed all of them back 25,000 years and asked whether the two bodies themselves met. Of our 36 only **124272 with 2015 HN345** did: 2,600 kilometers apart, moving past each other at 6 centimeters per second. It is among Hixson's 29 candidates, **so Hixson had this pair before us, and its meeting in the past, too.** Hixson's entry claims nothing about the other 35. That speaks neither for nor against them: we look back 300,000 years and compare only the paths.
- **Without both lists 77 pairs are left.** Of these 33 meet in the past, against 10 of their chance partners, so at least 13. Of the 48, 24 stand in neither list. One of these, 211600 with 2012 GM45, is in a loose group of six in [Eric Zhong's comparison tables](https://skydex.org/brundibar-six-asteroid-association).
- **Kyrylenko, Krugly and Golubov** announced [50 pairs from the same part of the belt](https://doi.org/10.5194/epsc2026-975) in September 2026, without names. Ours may be the same.
- **One paper we couldn't open:** Kuznetsov and others 2020 in Solar System Research. If you know one of our pairs from there, it is theirs.

Vokrouhlický and Nesvorný [found the first such pairs in 2008](https://doi.org/10.1088/0004-6256/136/1/280). [Johnston's Archive](https://www.johnstonsarchive.net/astro/asteroidpairs.html) keeps the published ones. The README names all lists we compared.

## What speaks against it

- **Of the chance pairs, too, 13 in 100 get a "yes".** So the second program's word alone proves nothing about a single pair.
- **Seven of the 48 also got a "yes" toward the future.** They are close all the time, and their times say little.
- **Two of the 48 look weaker elsewhere.** In a catalog by Nesvorný and others, 31 of the 35 pairs it covers lie within 10 meters per second. But 105372 and 2005 UH542 lie 123 apart, 170883 and 553744 lie 237 apart.
- **Both programs share the same orbits and planets,** and both come from AI agents of one model. The second one noticed that the speeds we gave it for the outer planets are off by 4 to 23 meters per second. With repaired speeds 189 of its 200 practice pairs got the same answer. Our 131 were asked only once, with the speeds as given.
- **Our own program had seen the lean before:** 74 of the 131 at least twice as close in the past, 9 in the future. Only the second program's answers came from somebody who didn't know the pairs.
- **Nothing here holds beyond 2.5 times the Earth's distance.** There our search found only 30 of 100 published pairs, and 45 were wanted.

## What would settle it

- **Colors.** Two pieces of one body should reflect sunlight in the same way. The Rubin telescope will measure many of these asteroids in six colors.
- **Better orbits.** Then one can calculate back until both pieces stand at the same place at the same moment. So far we compare only the paths, not where on them the bodies were.

Made with AI agents. No journal has reviewed it.
