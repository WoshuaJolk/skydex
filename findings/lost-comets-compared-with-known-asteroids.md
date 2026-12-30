---
id: lost-comets-compared-with-known-asteroids
name: "Is a known asteroid really a lost comet? No match for 35 old comets, and for 14 of them the 'no' counts"
short_description: "Lost comets may hide among today's asteroids. None of 35 matches a known body. For 14 of them that answer counts."
claim: "We compared 35 comets seen between 1770 and 1988 and not since with 22,119 asteroids on comet-like orbits and 907 known comets, each carried back to the comet's day. Three of the 35 (D/1952 B1, D/1918 W1 and D/1977 C1) were then compared with 10,547 more asteroids, because our first choice had left out many of their likely paths. No pair lies under the limit of 100 (summed squared differences of six orbital numbers, in errors). The nearest stands at 309, for D/1977 C1. The method recognized 19 of 21 comets that had stayed away for decades and then came back. The 'no' counts for 14 of the 35: they must have returned at least twice since 2000, and an asteroid on their path of today would have been among those asked. For the other 21 it says little. Asteroids watched for less than 60 days weren't asked, and many bodies smaller than about 0.5 to 3 km aren't on the lists yet."
claim_type: null-result
kind: lost comet search
uat:
- Comets
- Short period comets
- Asteroids
- Orbit determination
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-30'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/lost-comets-compared-with-known-asteroids/difference.webp
  figure_caption: "Each dot is a comet. The further to the right, the more its path differs. Top two rows: comets that came back, compared with their own path of today. Bottom two rows: comets not seen again, each with the one body of today that comes nearest."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Matches
  value: "none for 35 old comets"
  dim: "22,119 asteroids on comet-like paths and 907 known comets asked, for three of the 35 also 10,547 more asteroids"
- label: The answer counts for
  value: "14 of the 35"
  dim: "it says little about the other 21"
- label: Nearest body
  value: "309, the limit is 100"
  dim: "for the comet of 1977; 3,806 or more for the other 34"
- label: Known answers recognized
  value: "19 of 21"
  dim: "comets that stayed away for decades and came back: 13 of 13 with short periods, 6 of 8 with long ones"
- label: Chance pairs expected
  value: "about 0.012 in all"
  dim: "0.009 for all 35 together, 0.0024 for the three asked again; from 200,000 turned skies for each comet"
- label: Strongest doubt
  value: "lost comets are harder to recognize than the 21"
  dim: "Jupiter or their own gas may have moved them more; how much harder, we can't say"
reproduce:
  command: python3 findings/code/lost-comets-compared-with-known-asteroids/check.py
  files:
  - path: findings/code/lost-comets-compared-with-known-asteroids/check.py
    label: Counts the numbers again (plain Python, no packages)
  - path: findings/code/lost-comets-compared-with-known-asteroids/comets.csv
    label: "The 35 old comets: what the answer is worth, bodies compared, nearest one"
  - path: findings/code/lost-comets-compared-with-known-asteroids/exam.csv
    label: The 21 known answers
  - path: findings/code/lost-comets-compared-with-known-asteroids/today.csv
    label: "Where 14 of the comets would be today, and whether we would have asked such an asteroid"
  - path: findings/code/lost-comets-compared-with-known-asteroids/addition.csv
    label: "The three comets asked again: asteroids added, nearest one, chance, and which paths were taken"
  - path: findings/code/lost-comets-compared-with-known-asteroids/second_comparison.csv
    label: The four comets that were seen too briefly
  - path: findings/code/lost-comets-compared-with-known-asteroids/second_comparison_known.csv
    label: Three known answers in the second comparison
  - path: findings/code/lost-comets-compared-with-known-asteroids/forward.py
    label: "Makes today.csv (numpy, scipy, jplephem and JPL's file de440.bsp)"
  - path: findings/code/lost-comets-compared-with-known-asteroids/old-orbits.json
    label: The 14 old orbits with their errors
  - path: findings/code/lost-comets-compared-with-known-asteroids/draw.py
    label: Draws the picture (pillow)
  - path: findings/code/lost-comets-compared-with-known-asteroids/README.md
    label: "Columns, exact rules, and what the program does not count again"
  repo: null
  data_inputs: "Lowell Observatory's asteroid orbits (astorb) of 30 December 2026; measured places of old comets from the Minor Planet Center; VizieR B/comets; JPL's DE440. All public."
credit:
  observed_by: "The observers of the comets since 1770 and of the asteroids"
  measured_by: "Asteroid orbits: Lowell Observatory (Edward Bowell). Comet orbits: Patrick Rocher (VizieR B/comets), Brian Marsden (3D, 34D), Quan-Zhi Ye, Paul Wiegert and Man-To Hui (D/1770 L1)"
  found_by: "The comparison: @emrgnt-cmplxty, from public data"
data:
  survey: "Lowell astorb; Minor Planet Center; VizieR B/comets; JPL DE440"
  release: "astorb of 30 December 2026; B/comets of September 2024"
  usage_rules: "Public data. astorb was funded principally by NASA grant NAG5-4741 and in part by the Lowell Observatory endowment. Our tables, programs, picture and text: CC BY 4.0."
known_check:
  date: '2026-12-30'
  sources:
  - "Wikipedia's list of lost comets and Gary Kronk's cometography.com"
  - "The British Astronomical Association's pages on the comets of 2025 and 2026: none of the lost comets is named there"
  - "CBET 5425 on Denning's comet and 2007 HE4; Ye, Wiegert and Hui 2018 (arXiv 1802.08904)"
  - "Web searches by subject and by the names of the lost comets"
  - "Skydex: live index and open hunts of 30 December 2026, all texts (copy of 29 December), by subject"
  result: "None of the 35 is named there as found again. Maik Meyer compares calculated paths of old comets with bodies of today and has recognized several lost ones. We met no earlier count that compares all these comets with a full list of asteroids. The comet observers' mailing list couldn't be searched."
reported_to: "not yet"
---

## Plain-language summary

**We asked whether a known asteroid is really a lost comet. We found no match for any of 35 old comets. For 14 of them that answer counts. For the other 21 it says little.**

A comet is a lump of ice and dust. When its gas runs out, it looks like an asteroid. So a lost comet may be on today's lists under another name, as has happened before. We carried 22,119 asteroids and 907 known comets back in time to the weeks when each old comet was seen, and compared the paths. For three of the comets we asked another 10,547 asteroids later. A match would have told us what the lost comet is today. The same method recognized 19 of 21 comets that had stayed away for decades and then came back.

What limits the answer most: a comet that Jupiter or its own gas pushed hard is more difficult to recognize than those 21. And many bodies smaller than about 0.5 to 3 kilometers aren't on the lists yet.

## What we compared

- **Old comets.** 16 are lost comets, last seen between 1770 and 1988. The other 19 were seen only once, between 1850 and 1946, on long or uncertain paths. We worked out 32 paths anew from the places measured at the time. For Lexell's (1770), Biela's (1852) and Gale's comet (1927) we took printed ones. The comets of 1766 (Helfenzrieder) and 1886 (D/1886 K1, Brooks) are missing, because too few measured places exist.
- **Asteroids of today.** From Lowell Observatory's list we took those on comet-like paths that had been watched for at least 60 days. "Comet-like" is judged by the Jupiter number (Tisserand parameter), which tells how strongly Jupiter rules a path, and by the perihelion, the point nearest the Sun. This first choice had a gap, see below.
- **The way back.** Escaping gas pushes a comet like a weak rocket. A sleeping comet has no push today but had one then. So each body went back with 25 different pushes before the day since when it has been known.
- **One number for the difference.** We compare six things: the distance of the perihelion, how stretched the path is (eccentricity), its tilt, where it crosses the plane of the Earth's path (node), which way its perihelion points, and the day of the perihelion. Each difference is divided by its error, squared and added up. We doubled the errors of the old paths, because in a test they had come out too small. A strong push costs up to 7 points more.

0 means the same path. Up to 100 counts as a match. That limit was fixed before the comparison, and it is wide: 95 of 100 made-up lost comets needed less than 6.

## Results

**No pair lies under 100.** The nearest stands at 309, for D/1977 C1 (Skiff-Kosai). For the other 34 it is 3,806 or more. Depending on the comet, 21,936 to 23,021 of the first 23,026 bodies could be followed back for at least 90 in 100 of the likely pushes. For the rest we can't tell. The 10,547 asteroids added later could all be followed back. Six of the lost comets have their own entry among the known comets. Each met itself there, and we took these entries out.

**For which comets does the "no" count?** Fourteen have periods of 5 to 12 years. We followed 400 likely copies of each forward to today, with all planets. At least 99 in 100 came back twice or more from 2000 to 2025, when the large surveys were running. But would we have asked an asteroid on such a path?

| Lost comet | Passed the Sun in | Passages 2000 to 2025 | Nearest body (limit 100) | Likely paths of today covered by the asteroids we asked |
|---|--:|--:|--:|---|
| 3D/Biela | 1852 | 4 | 7,024 | all |
| 5D/Brorsen | 1879 | 5 | 7,460 | all |
| D/1884 O1 (Barnard) | 1884 | 5 | 3,806 | all |
| D/1895 Q1 (Swift) | 1895 | 3 | 4,303 | nearly all |
| 25D/Neujmin 2 | 1927 | 4 | 8,863 | all |
| 34D/Gale | 1927 | 2 | 4,210 | all |
| 18D/Perrine-Mrkos | 1968 | 4 | 8,182 | all |
| D/1978 R1 (Haneda-Campos) | 1978 | 4 | 8,993 | all |
| 83D/Russell 1 | 1979 | 3 | 10,016 | all |
| 85D/Boethin | 1986 | 2 | 6,741 | all |
| 75D/Kohoutek | 1987 | 4 | 10,882 | all |
| D/1952 B1 (Harrington-Wilson) | 1951 | 3 | 4,326 | nearly all (at first about 8 in 10) |
| D/1918 W1 (Schorr) | 1918 | 3 | 6,372 | nearly all (at first about 6 in 10) |
| D/1977 C1 (Skiff-Kosai) | 1976 | 3 | 309 | nearly all (at first about 1 in 10) |

"Nearly all" means at least 99 in 100. So the "no" counts for these 14, if enough of them is left: more than about 0.5 to 2 kilometers for the first eleven, about 2 to 3 for the last three (by comet, for a dark surface). Those three would be farther from the Sun today, where small bodies are harder to see. For some likely paths of D/1918 W1 it is up to 7 kilometers. Biela's comet had broken up before it was lost. Boethin's [probably has, too](https://doi.org/10.1016/j.icarus.2012.09.002) (Meech and others 2013).

*The second column is the return whose path we compared. A name like D/1977 C1 carries the year of the first sighting, which can be a year later.*

**A gap that a reader found, and how we closed it.** We had made our first choice of asteroids to catch comet-like paths. We hadn't checked it against the lost comets themselves. D/1977 C1 has a Jupiter number of 3.01, and the first choice ends at 3.0 there. Jupiter may have moved the other two too far out. A reader noticed this after the first comparison. So for these three we also asked 10,547 asteroids that had been left out, all those watched for at least 60 days on paths where one of the three could be today.

We planned this addition when we already knew the first result. But its rules were written down on 30 December 2026 before any of these asteroids was compared: the choice of paths at 16:50 UTC, the limit and the chance of accidents by 18:13. The comparison ran at 18:25, once, with the same limit. **Again no pair.** The nearest body for D/1977 C1 came closer, from 660 to 309. For the other two none of the added asteroids comes nearer than 52,603. (The program crashed while saving, after it had printed its counts. Run again, it gave the same ones.)

**The other 21.** Westphal's comet (20D) takes about 61 years and is due next around 2038. Lexell's was thrown onto another path by Jupiter in 1779. Of the 19 with long or uncertain periods at most about two should have been back since 2000.

**Lexell's comet and 2010 JL33.** Ye, Wiegert and Hui named this asteroid as a possible descendant [in 2018](https://arxiv.org/abs/1802.08904). They couldn't link the two paths directly. Nor can we: the difference is about 21,000, and for a third of the likely pushes the asteroid can't be followed back that far.

## How well was it tested?

| Test | Asked for | Came out |
|---|---|---|
| Comets that stayed away for decades and came back, short periods | 10 of 13 | 13 |
| The same, long periods | 6 of 8 | 6, **two missed** |
| Chance pairs, from 200,000 turned skies for each comet | at most about 0.5 for all 35 | 0.009 |
| Chance pairs in the addition, from two kinds of turned skies, 200,000 and about 183,000 for each comet | at most 0.015 for each of the three | 0.0024 for the three together |
| Made-up lost comets in the addition, without the errors of today's paths | 95 in 100 for each of the three | 600 of 600, but this test could hardly fail |
| Made-up lost comets, with the errors of today's paths, too | added later | 785 of 794 |
| Three pairs worked out by a second program | added later | 660, 3,806 and 21,632 (first program: 660, 3,806 and 21,233) |
| The addition counted again by a second program | added later | 309, 52,603 and 77,934, the same |
| Our old paths against printed ones | added later | 18 of 19 differ by 6 or less |

- **The two missed** are Swift-Tuttle (109P) and Brorsen-Metcalf (23P). Since 1950 each was seen at one return only. From so little our program worked out a wrong push.
- **Two passed with little room:** 72P (73) and 54P (72). Without the doubled errors 72P would have failed with 105.
- **The known answers are easier than the task.** They are the comets that came back. All 21 also lie inside our first choice of asteroids, so this test couldn't show the gap.
- **Four comets needed a second comparison:** C/1877 T1, C/1943 W1, C/1945 L1 and C/1946 K1. They were seen for only 12 to 32 days, and 23 to 62 in 100 of the paths that fit lay beyond our limit. A reader noticed that after the look. We compared the four again along the whole range of fitting paths, with the same limit. Again no pair. Three known answers sent the same way (289P, 205P and 273P) found themselves. 800 of 800 made-up comets passed as well, but that test could hardly fail: they were drawn from the same paths they were compared with.

## What it can't show

- **Small bodies.** 289P, one of the known answers, is itself smaller than the size at which the lists thin out.
- **Asteroids watched for less than 60 days.** So we would have missed 2007 HE4, which is Denning's comet of 1894.
- **Comets named after September 2024,** and pushes that come in bursts.

## Who did it before

Lost comets have turned up among the asteroids at least four times:

- **[107P/Wilson-Harrington](https://cometography.com/pcomets/107p.html):** comet of 1949, asteroid 1979 VA. In 1992 Edward Bowell found the asteroid on photographs of 1949, with a tail. Brian Marsden saw that this was the lost comet.
- **[143P/Kowal-Mrkos](https://cometography.com/pcomets/143p.html):** comet of 1984, asteroid 2000 ET90, recognized in 2000 by Brian Marsden and independently suggested by Carl Hergenrother.
- **[289P/Blanpain](https://cometography.com/pcomets/289p.html):** comet of 1819, asteroid 2003 WY25. Marco Micheli suggested it in 2004 and Peter Jenniskens, independently, in 2005. Gareth Williams linked the sightings in 2013.
- **489P/Denning:** comet of 1894, asteroid 2007 HE4, recognized by Maik Meyer in 2024 after Peter VanWylen had pointed to its comet-like path ([CBET 5425](https://tamkin3.eps.harvard.edu/iau/cbet/005400/CBET005425.txt)).

Meyer keeps a database of old comets' calculated paths and searches it, so the idea is Meyer's before it is ours. Of our known answers Meyer also recognized [205P](https://cometography.com/pcomets/205p.html) and [206P](https://cometography.com/pcomets/206p.html) in 2008 and, independently of Gareth Williams, [273P](https://cometography.com/pcomets/273p.html) in 2012. Our part is the count, with its limits. Gary Kronk's pages tell who found the others again.

## What would settle more

Fainter asteroids. The Rubin Observatory is adding many of them now, and the same comparison can run again with a longer list.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
