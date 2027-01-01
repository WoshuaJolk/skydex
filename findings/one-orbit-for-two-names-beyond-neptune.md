---
id: one-orbit-for-two-names-beyond-neptune
name: "Lost bodies beyond Neptune: 11 candidate pairs of names that fit one orbit, six known before"
batch_count: 11
short_description: "Candidates: lost bodies may be back in the world list under a second name. How many, we can't tell"
claim: "How many bodies beyond Neptune stand twice in the world list: we can't tell. Each of these 11 candidate pairs of names could be one body. We compared the names of 4,227 bodies that were followed for less than 250 days (Lowell Observatory's list of 30 December 2026). For 12 pairs one orbit runs through every published night of both names, where chance would give about 0.015 such pairs (0.004 to 0.04). One of them, 2015 KY178 and 2025 MZ391, left the list on 1 January 2027 by our own rule: an old picture shows no light in the circle where its orbit wants one, only one just beside it. Wentao Li and Gioele Cerati had six of the other 11 before us. Five stood in none of the places we asked on 31 December 2026: 2011 HL103 and 2025 NS548, 2011 KW48 and 2025 NR547, 2016 FY59 and 2026 EK124, 2015 OW213 and 2016 RK112, 2015 FP561 and 2016 GZ390. Old pictures show a light at the foretold place for six of seven pairs; a first round of looking had missed its mark (3 of 6). The search as a whole failed its own tests. Our first count of chance was too low. Counted again after the result, our rule sets a stricter limit, and with that the exam misses both its marks: 15 of 31 known pairs came out (asked: 60 in 100), and 8 of 20 with eight or more years between the names (asked: half). By our plan the study would have ended before the look. The forecast of ten new pairs was missed, too. Whether two names are one body is for the Minor Planet Center to say."
claim_type: link
kind: trans-neptunian-linkage
uat:
- Trans-Neptunian objects
- Orbit determination
- Astrometry
moving: true
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/one-orbit-for-two-names-beyond-neptune/joining-costs.webp
  figure_caption: "How much larger the misses get when both names of a pair must share one orbit. If the two are one body, 99 of 100 pairs lie on the light bar. It is shorter where a name has only two nights. Two pairs lie outside. 2015 KY178 with 2025 MZ391 has since left the list. For 2016 FY59 with 2026 EK124 a third place and a light in an old picture speak for one body"
identifiers: ['2015 FF490', '2026 DX90', '2016 FR203', '2026 GY131', '2016 FH59', '2026 EP148', '2003 GM53', '2026 GT27', '2000 QK252', '2025 NJ194', '2022 GN14', '2026 EY127', '2015 OW213', '2016 RK112', '2011 HL103', '2025 NS548', '2016 FY59', '2026 EK124', '2011 KW48', '2025 NR547', '2015 FP561', '2016 GZ390']
summary_rows:
- label: How many stand twice?
  value: "can't tell"
  dim: "our exam missed both its marks"
- label: Candidate pairs
  value: "11"
  dim: "every published night of both names fits one orbit. Four weaker ones aren't counted"
- label: Known before
  value: "6 of the 11"
  dim: "2 by Wentao Li, 4 by Gioele Cerati. The other 5 stood in none of the places we asked"
- label: By chance
  value: "0.015"
  dim: "such pairs in the whole list (0.004 to 0.04), where we had 12. Counted again after the result"
- label: Exam with known pairs
  value: "missed: 15 of 31"
  dim: "asked: 60 in 100. With eight or more years between the names 8 of 20, asked: half"
- label: Our forecast
  value: "missed: 6"
  dim: "asked: at least 10 pairs in none of the lists"
- label: Backed by a third place
  value: "2 of our 5"
  dim: "2015 FP561 with 2016 GZ390, 2016 FY59 with 2026 EK124"
- label: Old pictures
  value: "a light for 6 of 7 pairs"
  dim: "second and last round, made after a fault of ours. The first missed its mark: 3 of 6. See the follow-up"
- label: Off the list
  value: "2015 KY178 with 2025 MZ391"
  dim: "since 1 January 2027, by our own rule: no light in the circle where its orbit wants one, only one just beside it"
reproduce:
  command: python3 findings/code/one-orbit-for-two-names-beyond-neptune/check.py
  files:
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/check.py
    label: "Holds every orbit against every night, and recounts the tables (plain Python, no packages, about a second)"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/join.py
    label: "Finds the orbits from the nights alone, for these pairs or any two of the names (needs numpy, about ten seconds)"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/README.md
    label: "Rules, tests, how chance was counted, and what the program doesn't recount"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/pairs.csv
    label: "The 11 pairs, the one that left the list, and the four weaker ones"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/nights.csv
    label: "Their nights: day, place, error, and where the observer stood"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/orbits.csv
    label: "The orbits, as place and speed on one day"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/third-places.csv
    label: "Third places: 17 from F. M. Giorgi's catalog, 3 loose measurements of one night in 2014"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/chance.csv
    label: "Every chance pair that fit in 521 copies of the search with moved bodies"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/exam.csv
    label: "The exam: pairs the Minor Planet Center had joined itself"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/brightness.csv
    label: "How bright both names of each pair are"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/planets.csv
    label: "Sun and planets every 10 days (JPL DE440)"
  - path: findings/code/one-orbit-for-two-names-beyond-neptune/chart.py
    label: "Draws the picture (needs matplotlib and pillow)"
  repo: null
  data_inputs: "Published measurements of the 32 names and the file of loose measurements (Minor Planet Center); Lowell Observatory's orbits (astorb, 30 December 2026); F. M. Giorgi's catalog (Zenodo 25157200); JPL's DE440"
credit:
  observed_by: "The observers named at the Minor Planet Center, among them the Rubin Observatory, the Subaru Telescope, the Dark Energy Camera and the New Horizons search team"
  measured_by: "The same observers. Orbits in the list: Lowell Observatory. The 17 further places of 2016 GZ390: F. M. Giorgi 2026"
  found_by: "The bodies: their discoverers. Six of the 11 pairs: Wentao Li (@VictorLiwentao) and Gioele Cerati (arXiv 2611.38833). 2016 RK112 has its name thanks to Brandon Schlichter. The other five candidates: @emrgnt-cmplxty"
data:
  survey: "Minor Planet Center's measurements; astorb; Giorgi's catalog"
  release: "31 December 2026; 30 December 2026; 13 December 2026"
  usage_rules: "This research has made use of data and/or services provided by the International Astronomical Union's Minor Planet Center. We pass on nightly mean places of the 32 names, with credit. Orbits: astorb, Lowell Observatory (Edward Bowell; NASA grant NAG5-4741 and the Lowell Observatory endowment). Giorgi's places: CC BY 4.0. Our tables, picture and text: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "The Minor Planet Center's list of names, all 32 names, 31 December 2026, 16:58 UTC: none of the pairs joined"
  - "Skydex: live index at 22:55 UTC, every entry new or changed since the morning, the related pages and the open pull requests, by every written form of the names; copy of 29 December with attached files, by names and by orbit"
  - "Cerati 2026 (arXiv 2611.38833), Cerati's catalog of 593 bodies by orbit, Giorgi 2026 (Preprints 202612.1731), seven other public collections on GitHub, 12,989 collected texts"
  - "Web, by the older name of each pair"
  - "Again on 1 January 2027, 12:41 to 12:48 UTC: the Center's own service, all 32 names: none of the pairs joined; Skydex's live index and GitHub's code search: none of our five pairs put up before this entry"
  result: "Six of the 11 pairs were known: 2003 GM53, 2016 FH59, 2022 GN14 and 2000 QK252 with their second names in Cerati's paper, 2015 FF490 and 2016 FR203 with theirs on Skydex (ff490-dx90-orbit, 2016-ga369-2026-dl67, Wentao Li). The other five stood in none of these places. Derek Gathright's search (github.com/derek/starlord, 1 January 2027) came upon 2015 OW213 with 2016 RK112, too, and names this entry. The New Horizons team may know more about 2011 KW48 and 2011 HL103 than the public list. We didn't ask JPL or NASA ADS."
reported_to: "not yet"
---

## Plain-language summary

**How many bodies beyond Neptune stand twice in the world list, we can't tell. Each of these 11 pairs of names could be one body.** For each pair one orbit runs through every night of both names. Others had six of them before us, five are our own candidates. The search as a whole missed its marks: our exam brought back only 15 of 31 pairs known to be one body, and only 8 of 20 with eight or more years between the names. We had foretold ten new pairs, and there were six. By our own plan the study would have ended before we looked.

**Changed on 1 January 2027: 2015 KY178 with 2025 MZ391 is off the list, by our own rule.** A picture of 1 May 2017 shows no light in the circle where its common orbit wants one, only one just beside it. Old pictures show a light at the foretold place for six other pairs, three of them ours. That was a second round: the first had missed its mark, and we had seen the lights before we wrote its rule. The [follow-up](https://skydex.org/one-orbit-for-two-names-beyond-neptune#followup-old-pictures-light-for-six-of-seven-pairs) tells it pair by pair.

A few nights give only a rough orbit of a body out there, and ten years later nobody knows where to look. Since 2025 the Rubin Observatory in Chile has seen thousands of such bodies, and each one that nobody recognizes gets a new name. So we compared 4,227 briefly seen bodies.

**Why show them all the same?** The exam says how many true pairs we miss, not whether a pair we show is right. Chance would give about 0.015 pairs like these. And if two names are one body, a lost body gets its path back: the old orbits are off by 0.4 to 6 degrees today.

Whether two names are one body is for the Minor Planet Center to say. We sent nothing.

## The 11 pairs

| First name | Seen | Second name | Seen | Half axis (au) | Misses / free numbers | Joining costs | Before us |
|---|---|---|---|--:|--:|--:|---|
| 2015 OW213 | July 2015 | 2016 RK112 | July to Sept. 2016 | 44.23 ± 0.08 | 5.8 / 12 | 1.1 | |
| 2011 HL103 | April to July 2011 | 2025 NS548 | July 2025 | 42.328 ± 0.005 | 30.5 / 26 | 1.9 | |
| 2015 FP561 | March 2015 | 2016 GZ390 | April 2016 | 76.9 ± 0.3 | 12.5 / 8 | 6.6 | |
| 2011 KW48 | May to July 2011 | 2025 NR547 | July 2025 | 39.448 ± 0.005 | 14.1 / 16 | 11.8 | |
| 2016 FY59 | March and April 2016 | 2026 EK124 | March to July 2026 | 40.144 ± 0.004 | 22.3 / 20 | **17.7** | |
| 2015 FF490 | March to May 2015 | 2026 DX90 | Feb. to July 2026 | 36.428 ± 0.001 | 25.4 / 26 | 5.6 | Wentao Li |
| 2016 FR203 | March and April 2016 | 2026 GY131 | April to June 2026 | 42.823 ± 0.003 | 16.4 / 14 | 2.8 | Wentao Li |
| 2016 FH59 | March 2016 | 2026 EP148 | March to June 2026 | 39.51 ± 0.01 | 19.5 / 20 | 6.5 | Gioele Cerati |
| 2003 GM53 | April and May 2003 | 2026 GT27 | April to June 2026 | 44.71 ± 0.02 | 9.4 / 14 | 1.1 | Gioele Cerati |
| 2000 QK252 | July and Aug. 2000 | 2025 NJ194 | July and Aug. 2025 | 46.90 ± 0.01 | 13.3 / 12 | 5.3 | Gioele Cerati |
| 2022 GN14 | April 2022 | 2026 EY127 | March 2026 | 47.36 ± 0.02 | 11.1 / 12 | 4.6 | Gioele Cerati |

*Half axis: the average distance from the Sun. 1 au is the Earth's. Misses: how far all nights lie from the common orbit, in errors, squared and added up. Free numbers: how many measured numbers could have failed. The two should be about equal. Joining costs: how much the misses grow when both names must share one orbit. One body costs about 6, 2000 QK252 about 4.*

- **Backed: 2015 FP561 with 2016 GZ390.** A [catalog by F. M. Giorgi](https://www.preprints.org/manuscript/202612.1731) has 17 more places of 2016 GZ390, up to 2019. An orbit from these, made without 2015 FP561, passes within 0.2″ of all four of its nights (1″ is 1/3600 of a degree).
- **Backed, but not cleanly: 2016 FY59 with 2026 EK124.** A nameless light of 26 March 2014 in the Center's files lies 0.4″ beside the common orbit and has the right speed. The poor fit (7 of 1,000 true pairs cost as much) goes away if the nights of 2016 have errors of 0.2″, not 0.06″ as we had assumed. An old picture of 2012 has a light 1.0″ from the foretold place.
- **A light in an old picture that moves as foretold: 2011 KW48 with 2025 NR547 and 2011 HL103 with 2025 NS548.** The first has one three nights later, too. The field of the second is crowded: a stray light falls into the circle in 1 of 7 cases.
- **Only the orbit speaks: 2015 OW213 with 2016 RK112.** No third place, no usable old picture.
- **Off the list: 2015 KY178 with 2025 MZ391.** It was our most doubtful pair: joining cost 19.6, as in only 3 of 1,000 true pairs. An old picture shows no light in the circle, and by our rule that ends it. But a light as bright as foretold stands 2.4″ beside the place, four times the error. It may be one of the two bodies, or both are one and our errors are too small. We can't tell.
- **One known pair puzzles us: 2022 GN14 with 2026 EY127.** Cerati calls it sure. But third places put its old nights 0.5 to 0.8″ off, and we don't know why.

We looked for third places only after the result. Our other three candidates have none.

**Wentao Li** searched the whole list a week before us and published five pairs ([1](https://skydex.org/ff490-dx90-orbit), [2](https://skydex.org/2016-ga369-2026-dl67), [3](https://skydex.org/hv209-gp207)). Li was also the first to show the light of 2016 FR203 with 2026 GY131 in pictures of 2017, and [tied 2026 EP148](https://skydex.org/2026-ep148) to loose measurements of 2002 and 2014. **Gioele Cerati** joined five of Rubin's bodies with old names ([paper](https://arxiv.org/abs/2611.38833)).

## Four weaker candidates, not counted

| First name | Second name | Misses / free numbers | Why weaker |
|---|---|--:|---|
| 2019 GR140 | 2026 EV125 | 14.2 / 18 | passes only our first, looser limit, and is easy to match |
| 2013 NF83 | 2025 OT736 | 20.9 / 16 | passes only our first, looser limit, and its first name has only two nights |
| 2025 HM110 | 2026 DN91 | 23.4 / 10 | fits only without one night |
| 2025 HL110 | 2026 DS88 | 29.2 / 12 | fits only without one night |

## What went wrong

A pair counts only if there is little room to bend its orbit. Our rule for the limit: with the bodies moved to wrong places, the search must give fewer than 0.1 false pairs.

| | First count, before the look | Second count, after the result |
|---|---|---|
| Bodies moved by | 4 to 20 degrees, or 20 to 90 days | 0.5 to 3 degrees |
| False pairs with our first limit | 0 and 0.02 | **0.22** |
| Exam: 60 in 100 asked | 22 of 31 | **15 of 31, with the stricter limit** |
| Exam: 8 or more years apart, half asked | 11 of 20 | **8 of 20, with the stricter limit** |
| Pairs that count | 14, eight of them our own | **12, six of them our own** (11 and five since the old pictures) |

Bodies moved far away leave the crowded field where a survey looked, so they meet too few strangers. The stricter limit follows from the same rule, and it only took pairs away.

The exam was the easier half, too: the Center joined those pairs because they could be joined. Four more pairs in Cerati's paper (two "possible", two untested there) don't fit in our program.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
