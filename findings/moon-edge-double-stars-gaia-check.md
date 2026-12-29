---
id: moon-edge-double-stars-gaia-check
name: "1,023 double stars reported at the Moon's edge: Gaia shows few more signs of a second star than at ordinary stars, and nearly all of them at reports since 2000"
short_description: "Signs of a second star in Gaia: 5 in 100 at older Moon's-edge reports, as at ordinary stars, but 35 in 100 since 2000."
claim: "When the Moon covers a star, the star goes out at once. Observers have reported over 1,200 stars that went out in steps, as if two stood there. We asked Gaia's fourth release about 1,023 of them that were never measured in full, or only once. No single report is shown to be wrong. Reports from before 2000 show a sign of a second star at 43 of 889, just as ordinary stars do (0.0 in 100 more, range -1.5 to 1.6; the two groups of years in it were put together only after the count). Reports since 2000 show it at 39 of 111, which is 32 in 100 more than at ordinary stars (23 to 41). The years are the catalog's; ten of the newer reports are probably older, and moving them gives 0.6 and 30. All reports together show it at 3.6 in 100 more (1.8 to 5.4). That is too few for our planned words 'many are double' and too many for 'no excess', so the number alone is the answer. Gaia can miss close pairs: at 0.03 to 0.06 arcseconds the sign finds only 6 of 11 known ones, and closer pairs, which a light meter can split, were never tested. Dave Herald and Dave Gault, Brian Loader and others, and the speckle observers at the telescope SOAR warned of such reports before."
claim_type: catalog check
kind: catalog check of double stars
uat:
- Lunar occultation
- Binary stars
- Visual binary stars
- Catalogs
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/moon-edge-double-stars-gaia-check/signs.webp
  figure_caption: "How often Gaia's fourth release shows a sign of a second star. Gray above: known close pairs, the test of the sign. Green: stars reported to go out in steps at the Moon's edge, by the year the catalog gives. Gray below: two groups of comparison stars."
summary_rows:
- label: Reports from before 2000
  value: "43 of 889 show a sign of a second star: 0.0 in 100 more than ordinary stars (-1.5 to 1.6)"
  dim: "two groups of years, fixed before the count but without a mark, put together only afterwards"
- label: Reports since 2000
  value: "39 of 111: 32 in 100 more (23 to 41)"
  dim: "fixed before the count, without a mark"
- label: All reports
  value: "82 of 1,000: 3.6 in 100 more (1.8 to 5.4)"
  dim: "fits neither of the two planned words, 'many are double' and 'no excess'"
- label: Single stars
  value: "no single report is shown to be wrong"
  dim: "Gaia can miss a close pair"
- label: Test of the sign
  value: "160 of 174 known pairs at 0.1 to 0.3 arcseconds, 35 of 46 at 0.03 to 0.1"
  dim: "never tested on closer pairs"
- label: Second comparison
  value: "3.4 in 100 more (1.6 to 5.3)"
  dim: "stars timed at the Moon at least three times and never called double"
- label: Second star listed by Gaia
  value: "32 reports: 15 of 900 older, 17 of 111 newer"
  dim: "for the older ones this means little, ordinary stars have one as often"
- label: Warned before us
  value: "Herald and Gault 2022; Loader and others 2019; the SOAR observers 2026"
reproduce:
  command: python3 findings/code/moon-edge-double-stars-gaia-check/recount.py
  files:
  - path: findings/code/moon-edge-double-stars-gaia-check/recount.py
    label: Counts the signs again, with ranges, years, timing methods and known pairs
  - path: findings/code/moon-edge-double-stars-gaia-check/reports.csv
    label: "The 1,023 reports: place, year, timing method, sign, Gaia's values, and their comparison stars as counts"
  - path: findings/code/moon-edge-double-stars-gaia-check/second-stars.csv
    label: The 32 reports for which Gaia lists a second star
  - path: findings/code/moon-edge-double-stars-gaia-check/known-pairs.csv
    label: 868 known doubles that tested the sign
  - path: findings/code/moon-edge-double-stars-gaia-check/README.md
    label: Columns, the sign, the plan, other groups, and what the program does not calculate again
  repo: null
  data_inputs: "Gaia's fourth release (ESA). Through VizieR: Washington Double Star Catalog (B/wds), Tycho-2 (I/259), XZ80Q (I/291), Herald and Gault's archive of timings at the Moon (VI/132C), pairs with known orbits by Malkov and others 2012 (J/A+A/546/A69). Loaded on 29 December 2026."
credit:
  observed_by: "Gaia (ESA); Washington Double Star Catalog (US Naval Observatory) and the observers named there; Tycho-2 (ESA); timings of stars at the Moon, VizieR VI/132C (International Occultation Timing Association and earlier observers)"
  found_by: "The warning that many such reports show no second star: Dave Herald and Dave Gault, Brian Loader and 22 others, and the speckle observers at SOAR. The count with Gaia: @emrgnt-cmplxty"
data:
  survey: "Gaia, Washington Double Star Catalog, Tycho-2, VI/132C"
  release: "Gaia DR4; the other catalogs as VizieR gave them on 29 December 2026, all public"
  usage_rules: "This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). It has made use of the Washington Double Star Catalog maintained at the U.S. Naval Observatory, and of the VizieR catalogue access tool, CDS, Strasbourg, France. Our tables, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Herald and Gault 2022, Archive of lunar occultation observations (VizieR VI/132C)"
  - "Loader and others 2019, Journal of Double Star Observations 15(4)"
  - "SOAR speckle report for 2024 and 2025 (arXiv 2605.01487)"
  - "Skydex, all entries by subject"
  - "A short search of the web and of papers"
  result: "Others warned before that many of these reports show no second star. In our short search we found no earlier count with Gaia, and no Skydex entry on the question."
reported_to: "not yet"
---

## Plain-language summary

**Stars reported as double at the Moon's edge before 2000 show no more signs of a second star in Gaia than ordinary stars do. Reports since 2000 show many more. No single report is shown to be wrong.**

The Moon has no air, so a single star vanishes behind its edge within a few hundredths of a second. Two close stars go out one after the other. Since the 1920s observers have reported over 1,200 stars that went out in steps. For most of them nobody has measured the pair in full since. We asked Gaia, the star-mapping satellite of ESA, about 1,023.

**All together show signs of a second star at 3.6 in 100 more than ordinary stars.** Before the count we had planned to say "many are double" from 10 in 100, or "no excess" below 5. The range goes from 1.8 to 5.4, so neither fits and the number alone is the answer. The groups by year were planned, too, but without a mark to pass. AI agents of one model made and checked this, no astronomer has.

## The count

The reports stand in the Washington Double Star Catalog under the letters OCC. Of its 1,243 such entries, 1,129 have no full measurement. We used those with at most one, and only where no other close pair is listed.

"Sign of a second star" means at least one of four things in Gaia's fourth release: another star within 1.2 arcseconds, pictures with two peaks, a path that doesn't fit a single star, or no path at all because Gaia gave up on it. For each report we took up to five ordinary stars, equal in brightness and color and from the same part of the sky.

| Reports | Sign of a second star | Ordinary stars | More, in 100 (range) |
|---|--:|--:|--:|
| **All** | 82 of 1,000 | 235 of 4,889 | **3.6** (1.8 to 5.4) |
| Before 1950 | 7 of 196 | 43 of 958 | -1.0 (-3.8 to 2.2) |
| 1950 to 1999 | 36 of 693 | 167 of 3,388 | 0.3 (-1.4 to 2.1) |
| **Both older groups** | 43 of 889 | 210 of 4,346 | **0.0** (-1.5 to 1.6) |
| **Since 2000** | 39 of 111 | 25 of 543 | **32** (23 to 41) |

The range holds in 95 of 100 cases. We put the two older groups together only after the count. Of the 1,023 reports, 12 have no source in Gaia's list and 11 no comparison star.

**A second comparison gives the same answer.** Its stars were timed at the Moon at least three times and never called double. The sign appears at 226 of 4,725, and the reports show 3.4 in 100 more (1.6 to 5.3). About half of these stars are in the first group, too.

## How sure is it?

| Test | Outcome |
|---|---|
| Known pairs 0.1 to 0.3 arcseconds apart (needed: 40 in 100) | 160 of 174 show the sign |
| Known pairs 0.03 to 0.1 arcseconds apart (no mark) | 35 of 46 |
| Invented lists with 0, 5, 10 and 30 in 100 real pairs (needed: right within 5) | 0.1, 4.8, 10.0 and 29.9 |
| Reports and ordinary stars alike in distance, motion and Gaia's visits (allowed: 45 to 55, equal is 50) | 48.6 to 50.3 |
| Another agent counts from a table without names, a reviewer from the full table, each with a program of its own | all shares agree exactly |

## The year and the way of timing

The catalog doesn't say how a step was seen. An archive of timings at the Moon names the method for most stars in the year of the report. We looked at this only after the count.

| Timing in that year | Before 2000 | Since 2000 |
|---|--:|--:|
| Only by eye | 20 of 489 show the sign | 0 of 4 |
| One by light meter | 10 of 255 | 0 of 1 |
| One by video, none by light meter | 5 of 96 | **21 of 55** |
| None in the archive | 8 of 56 | 18 of 51 |
| Method not said | 0 of 4 | none |

So video alone doesn't explain the difference: with video, too, the older reports show few signs.

**The catalog's year isn't always the year of the report.** Its numbers up to 1027 belong to years before 2000, but ten of them carry a later year. All ten have one full measurement, so the catalog seems to give the year of that one. If we count them as old, the older reports show 0.6 in 100 more (-1.0 to 2.2) and the newer 30 (21 to 39). The 75 newer reports without any full measurement can't have changed their year in this way. Of these 22 show the sign, 27 in 100 more (17 to 37). So the difference stays.

## What speaks against it

- **Gaia can miss very close pairs.** A light meter can split stars closer than 0.03 arcseconds, and there we never tested the sign. So for the 255 older reports with a light meter Gaia can't tell much. An eye needs a step of about a tenth of a second, which usually means some 0.05 arcseconds. At 0.03 to 0.06 arcseconds the sign finds only 6 of 11 known pairs.
- **Most known pairs in the test are nearer to us than the reported stars.** The sign may work better on them.
- **Gaia may see another companion** than the observer did. So 35 in 100 doesn't mean that exactly these reports were right.
- **The newer reports may be chosen stars.** Since 2018 observers could look at Gaia's lists first. That can't explain much: of the 97 reports from 2000 to 2017, 32 show the sign.
- **Doubles that others had measured again at least twice aren't in the count,** nor places where others list a close pair. These are 64 of 1,219 places.
- **We don't know why the older reports show so little.** The archive doesn't say whether a timing was the one that showed the step.

## Fewer than the observers' own archive suggests

Dave Herald and Dave Gault, who keep the [archive of timings](https://vizier.cfa.harvard.edu/ftp/cats/6/132C/doc.txt), write that "about 80% of double star discoveries reported from visual observations show no evidence of being double" on video. They print no list, and they don't say that the other 20 are proved. If we read it that way, Gaia should show 15 to 18 in 100 more signs, for pairs at least 0.03 arcseconds apart. All reports together show 3.6. The older ones are the fairer partner, because the newer include many from video. They show 0.0, at most 1.6. We compared these only after the count.

## For observers: which stars to look at

The attached `reports.csv` lists all 1,023 stars with place, year, timing method and sign. `second-stars.csv` holds the 32 for which Gaia lists a second star.

- **Since 2000:** 17 of 111, against 10 of 543 ordinary stars. Most of these 17 are probably real companions.
- **Before 2000:** 15 of 900, against 82 of 4,346. Ordinary stars have such a neighbor as often, so for these the list means little.

**No sign doesn't mean "single".** For one star, a video of its next passage behind the Moon or a picture from a speckle camera would settle it. For the catalog, a note at each entry would help: was the step seen by eye, light meter or video?

## Who warned before

- **Herald and Gault** in the archive's description of 2022, quoted above.
- **Brian Loader and 22 others** time such stars again with video. Their [seventh report](http://www.jdso.org/volume15/number4/October2019_issue.pdf) (2019) lists stars that showed no step, and calls a single star the most likely reason. The same report brings 26 new doubles, and light curves of such steps. Two of the 26 are in our list, OCC 9210 and OCC 9211, and Gaia lists a second star at both.
- **The speckle observers at the telescope SOAR** call most of these pairs "suspicious", because they were detected only once and never confirmed ([report for 2024 and 2025](https://arxiv.org/abs/2605.01487)).

Made with AI agents. No journal has reviewed it.
