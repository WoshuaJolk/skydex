---
id: candidate-kinds-for-556-untyped-lights
name: "Candidate kinds for 556 lights that were reported without one, from Gaia's small spectra"
short_description: "471 look like exploded white dwarfs, 85 like collapsed stars. Up to about 40 of the 556 could be wrong."
claim: "Of 1,889 lights that were reported from 2014 to early 2020 and stood in the public register without a kind on 22 December 2026, 556 get a candidate kind from the small spectra of Gaia's fourth data release: 471 look like type Ia supernovae (exploded white dwarfs), 85 like collapsed stars. Brandon Lang had given 22 of them a kind before, from the same spectra, Schulze and others one. On known lights 465 of 467 kinds were right. Too few of the known lights were no supernovae, so up to about 40 of the 556 (7 in 100) could be wrong. 36 are suspected stars that no test could clear; they are marked."
claim_type: archival candidate
kind: supernova-population
uat:
- Supernovae
- Type Ia supernovae
- Core-collapse supernovae
- Sky surveys
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-31'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/candidate-kinds-for-556-untyped-lights/distances-and-brightness.webp
  figure_caption: "Top: 90 of the 556 have a galaxy with a measured distance beside them. Bottom: the 556 are fainter than the known lights of the test (a higher magnitude is fainter)."
summary_rows:
- label: Candidate kinds
  value: "556 of 1,889"
  dim: "471 type Ia supernovae, 85 collapsed stars; 12 more show a smooth glow, 1,321 stay unclear"
- label: Could be wrong
  value: "up to about 40"
  dim: "7 in 100, a careful estimate that rests on a guess: a quarter of the 1,889 are no supernovae"
- label: Suspected stars among them
  value: "36"
  dim: "by the star list VSX; no test cleared them, and the table marks them"
- label: Known lights in the test
  value: "465 of 467 right"
  dim: "weighted to the brightness of the 556: 99.8 in 100, at least about 98"
- label: Known lights that are no supernovae
  value: "0 of 57 called one"
  dim: "60 were needed, so this test doesn't count as passed"
- label: Distance fits the galaxy (type Ia)
  value: "77 of 80"
  dim: "37 by chance"
- label: Had a kind before
  value: "23 of 556"
  dim: "22 from Brandon Lang, one from Schulze and others 2021; all agree"
reproduce:
  command: python3 findings/code/candidate-kinds-for-556-untyped-lights/numbers.py
  files:
  - path: findings/code/candidate-kinds-for-556-untyped-lights/kinds.csv
    label: "The 556 lights (and 12 with a smooth glow): kind, lead, distance, galaxy, earlier kinds, suspected stars"
  - path: findings/code/candidate-kinds-for-556-untyped-lights/numbers.py
    label: Counts the numbers of this entry again (plain Python, no packages)
  - path: findings/code/candidate-kinds-for-556-untyped-lights/README.md
    label: "Columns, method, all tests and limits in full"
  - path: findings/code/candidate-kinds-for-556-untyped-lights/known.csv
    label: "The 1,193 known lights of the test and what we called them"
  - path: findings/code/candidate-kinds-for-556-untyped-lights/pictures.csv
    label: "Is there a galaxy? All 230 answers of the two rounds"
  - path: findings/code/candidate-kinds-for-556-untyped-lights/later-flares.csv
    label: "Did one flare again? Alerts of the ZTF survey at 488 places"
  - path: findings/code/candidate-kinds-for-556-untyped-lights/chart.py
    label: Draws the picture (matplotlib, pillow)
  repo: null
  data_inputs: "Gaia DR4 light curves and BP/RP spectra (ESA); Transient Name Server, list of 22 December 2026; GLADE+ galaxies; VSX; ZTF alerts through ALeRCE; pictures of Legacy Surveys, Pan-STARRS, DECaPS and SkyMapper."
credit:
  observed_by: "ESA's Gaia satellite. The lights were reported by Gaia's alert team (382), ATLAS (96), Pan-STARRS (27) and others, named in the table"
  measured_by: "Spectra: Gaia, ESA/DPAC. Distances of galaxies: GLADE+ (Dálya and others 2022) and the surveys in it"
  found_by: "The lights: those who reported them. 22 of the kinds: Brandon Lang, earlier and from the same spectra. One: Schulze and others 2021. Guesses beside 144: Gaia's own alert program. This list: @emrgnt-cmplxty"
data:
  survey: "Gaia; Transient Name Server; GLADE+; VSX; ZTF"
  release: "Gaia DR4 (December 2026); register list of 22 December 2026"
  usage_rules: "Public data. This work uses data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Our tables, text and picture: CC BY 4.0. Our programs: Apache 2.0."
known_check:
  date: '2026-12-31'
  sources:
  - "Transient Name Server (full list of 22 December 2026), Gaia's alert list, ZTF's Bright Transient Survey, Open Supernova Catalog, ASAS-SN's supernova lists, 2,000 published tables"
  - "Brandon Lang's tables on GitHub, version of 30 December 2026"
  - "SIMBAD, VSX, Mukai's list of novae, Gaia DR4's variable stars"
  - "Skydex, all texts and tables; 12,820 collected texts of other groups; GitHub and web search by idea"
  result: "23 of the 556 had a kind: 22 from Brandon Lang (15 of these stand in the register since 28 December 2026, by Lang's table) and AT 2017jg from Schulze and others 2021. All 23 agree. Gaia's alert program wrote a guess beside 144, and 141 agree. Programs that read light curves had guesses for three, and Haden Wasserbaech saw late hydrogen in one; all four fit. For the other 389 we found no kind and no guess. None of the 556 has a kind in our earlier entry or stands in Ashar Ahmed Fazal's list of 794. Lists we didn't ask may hold more."
reported_to: "not yet"
---

## Plain-language summary

**556 lights that were reported without a kind have a likely one now. 471 look like exploded white dwarfs (type Ia supernovae), 85 like heavy stars that collapsed. Up to about 40 of the 556 could be wrong.** All are candidates.

To learn what a new light is, a telescope splits it into its colors, a spectrum. There was never time for all. So thousands stand in the public register, the Transient Name Server, without a kind. ESA's satellite Gaia passed over many of them and took small, coarse spectra, public since December 2026. We read those of 1,889 such lights.

**Others came first.** The lights belong to those who reported them: Gaia's alert team (382), ATLAS (96), Pan-STARRS (27) and others. [Brandon Lang](https://github.com/yoitsblang/missed-explosions/blob/main/supernovae/register_types.md) gave 22 of the 556 a kind before us, from the same spectra. By their table, 15 of these stand in the register since 28 December 2026. Schulze and others 2021 had one, AT 2017jg. All 23 agree with ours. Gaia's own alert program ([Blagorodnova and others 2014](https://arxiv.org/abs/1404.7150)) left a guess beside 144, and 141 agree. For 389 we found no kind and no guess.

## What we found

| | Lights |
|---|--:|
| Reported from July 2014 to early 2020, compared with Gaia | 30,094 |
| Seen by Gaia as a short-lived light | 6,401 |
| Without a kind in the lists we asked, and new to us | 3,268 |
| Bright enough and seen on two nights or more: read | 1,889 |
| **Looks like a type Ia supernova** | **471** |
| **Looks like a collapsed star** | **85** |
| Smooth glow, no supernova seen | 12 |
| Unclear | 1,321 |

## How it was done

Two separately written programs compare all spectra of a light with models of supernovae and of a plain glow, at many distances and ages. A light gets a kind only if both agree and that kind leads clearly. Neither is told a galaxy's distance. The plan was fixed before any of these spectra was opened. Known and unknown lights went through mixed, once.

## How well was it tested?

| Test | Needed | Result |
|---|---|---|
| Known lights we call type Ia | 95 in 100 right | 343 of 343 |
| Known lights we call collapsed | 90 in 100 right | 122 of 124 |
| Known lights seen on two nights only | 90 in 100 right | 212 of 213 |
| Known lights that are no supernovae | at least 60, at most 1 in 20 called one | **Too few:** 57, none called one |
| Type Ia: distance fits the galaxy beside it | 80 in 100 | 77 of 80 (37 by chance) |
| Second measurement without names | 85 in 100 the same | 109 of 109, and 11 "can't say" |
| Do lights without a kind hold more type Ia than known ones? | at least 60, as above | **No answer:** only 57 |
| *Added later:* a galaxy at 35 lights near the Milky Way? | at most 7 of 35 empty places | Passed: 33 of 35, empty places 3 |
| *Added later:* a galaxy at 33 suspected stars? | at most 8 of 40 empty places | **Missed:** empty places 14 |
| *Added later:* did one flare again, as some stars do? | no mark | 0 of 373. Known erupting stars: 8 of 34 |

- **The faint ones.** 405 of the 556 are fainter than magnitude 18, but only 199 of the 467 known lights with a kind. All 199 were right. Weighted to the brightness of the 556, that makes 99.8 in 100, and at least about 98. It counts only mix-ups of the two kinds.
- **Collapsed stars.** Their distances fit in 10 of 10 cases. Chance alone gives 7, so this says little.
- **The second measurement** came from another AI agent with its own method. It read the same spectra, so it can't show a fault in those.

## How many could be wrong?

- **By the test alone, up to 24.** "0 of 57" still allows that 5 in 100 such lights slip through. We guess that a quarter of the 1,889 are no supernovae.
- **36 suspected stars.** The star list VSX suspects 36 of the 556. No test cleared them, and none has a measured galaxy beside it. If all were stars, 6.5 in 100 of our list would be wrong. That is unlikely: the known stars of the test never fooled us. But some may be stars. Pictures showed a galaxy at 20 of 33, and at 18 of 20 known supernovae.
- **Seven more, not in our list.** VSX calls 127 other lights stars, and seven of these look like type Ia to us. Two lie inside a galaxy, so there VSX is probably wrong. If all seven were our mistakes, then with the same guess **up to about 40 of the 556 could be wrong, 7 in 100.** That is our careful number. It is a little more than all 36.

**The surest.** Without the 36, 520 remain. The best are 183: 87 fit the distance of a measured galaxy, 117 lead by 80 or more and aren't suspected, 21 do both. Known lights with these marks were right in 106 of 107 and 210 of 210 cases. We chose the marks after the count, and a high lead alone doesn't rule out a star.

## What else speaks against it

- **Known lights aren't like unknown ones.** They are brighter, and Gaia saw them more often.
- **471 to 85 isn't nature's ratio.** Type Ia are brighter, so we see them farther away. They also get a kind more easily: half of the known ones did, but only 3 in 10 collapsed stars. Corrected for that alone, it is 3.4 to 1.
- **Rare kinds** could pass as common ones. None of 17 did, but that is few. And "unclear" says nothing about a light.

## What would settle it

The lights are gone. But surveys such as ATLAS may have photographed them in the same weeks. How a light rose and faded tells its kind without a spectrum.

## Sources

- [Hodgkin and others 2021](https://arxiv.org/abs/2106.01394), Gaia's alerts. [De Soto and others 2024](https://arxiv.org/abs/2403.07975), kinds from light curves. [Haden Wasserbaech](https://skydex.org/gaia-alerts-late-hydrogen), late hydrogen.
- [Our earlier entry](https://skydex.org/gaia-supernovae-missed-or-untyped-2014-2020), with kinds for 383 other lights.
- Models, galaxies and pictures: named in the README beside the tables.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
