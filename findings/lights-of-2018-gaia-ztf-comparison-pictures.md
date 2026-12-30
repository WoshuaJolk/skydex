---
id: lights-of-2018-gaia-ztf-comparison-pictures
name: "Gaia, too, saw 298 lights, nearly all of 2018, that sit inside ZTF's own comparison pictures, 120 of them in none of the lists we asked"
batch_count: 298
short_description: "Lang and Wasserbaech had such lights before us. Gaia saw 298, 120 in no list we asked. Photos from Chile show 47."
claim: "Brandon Lang searched the same way before us: short lights, most of 2018, that sit inside the comparison pictures of the sky survey ZTF, so that its alerts show a hole where they were. Lang's public list appeared on 25 December 2026 with 95 places. Since 26 December it has 231, which Lang calls probable supernovae, and 179 less certain ones. Haden Wasserbaech published 338 on 28 December. Two papers of 2021 had named the cause (Dhawan and others, Aleo and others), and Pruzhinskaya and others had found 29 (March 2026). We searched after Lang and Wasserbaech, without knowing either list. At 298 places ESA's space telescope Gaia saw a light come and go at the time of the comparison picture. 79 of them stand in Lang's tables, 113 in Wasserbaech's (48 in both), 61 in Mauri de Souza Meneguzzo's list of Gaia lights. 120 stand in none of the lists of reported lights asked up to 29 December 2026. At 4 of these 120 ZTF's own alerts did show a new light in 2018, under a second name, but none of these lists has one of the four. 12 of the 120 were probably exploding stars: each stands so close to a galaxy of known distance that chance hardly explains it, and was bright enough there. 15 more probably belong to a galaxy without a measured distance, 3 to near galaxies but looked faint to Gaia, and for 90 we can't tell. We know of no spectrum of any of these lights, so none is proven. A third telescope, the Dark Energy Camera in Chile, happened to photograph 74 of the 298 places in the right weeks: a light stands on 47 of the photos, among them 16 of the 120, and the other 27 can't tell. Derek Gathright had found two of the 47 on photos of this camera before us. Among all 696 such lights that Gaia saw, 43 in 100 (39 to 46) stood in none of the lists we asked from before December 2026. This holds only for lights that Gaia lists. Gaia saw 83 of the 120 on one day only, 8 of these stand on a photo from Chile. Two earlier tries of ours missed their marks: one with ZTF's own measurements, one at naming single lights."
claim_type: archival candidates
kind: transients hidden in a survey's comparison pictures
uat:
- Transient sources
- Supernovae
- Sky surveys
- Time domain astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/lights-of-2018-gaia-ztf-comparison-pictures/gaia-looks.webp
  figure_caption: "Each line is one of the 298 places. Gray: Gaia looked and listed nothing. Colored: Gaia saw a light."
identifiers:
- ZTF18aagrdtj
- ZTF18aahueei
- ZTF18aahxpil
- ZTF19aaaqbvy
- ZTF17aaajnkw
- ZTF18adjkfgs
- ZTF18abyfank
- ZTF21abzigfs
- ZTF18aauvzth
- ZTF20aaizeox
- ZTF18adofatc
- ZTF18aascmee
- ZTF18acvwnxa
- ZTF18abgrbhm
- ZTF20aaxgioi
- ZTF18aaijamo
- ZTF18aamswwc
- ZTF20aajxdme
- ZTF19acehpjz
- ZTF18acvwayv
- ZTF18accdwoz
- ZTF18aarlbnr
- ZTF18aboeiik
- ZTF18abmoduv
summary_rows:
- label: Before us
  value: "Brandon Lang, 95 places on 25 December 2026, 231 since 26 December"
  dim: "Haden Wasserbaech, 338 lights, 28 December. Pruzhinskaya and others, 29 lights, March 2026. We searched without knowing Lang's or Wasserbaech's list"
- label: Gaia saw a light at the right time
  value: "298 places"
  dim: "of 324 where Gaia lists a source and the lists of 22 December had nothing"
- label: On photos of a third telescope
  value: "47 of the 74 that have a photo"
  dim: "Dark Energy Camera, Chile. The other 27 photos can't tell. 16 of the 47 are in none of the lists asked, 4 are among the 12 below. Derek Gathright had two of the 47 on such photos before us"
- label: In a list
  value: "178: Lang 79, Wasserbaech 113, Meneguzzo 61, and others"
  dim: "some stand in two or three lists"
- label: In none of the lists asked
  value: "120"
  dim: "lists up to 29 December 2026; Gaia saw 83 of them on one day only. ZTF's own alerts showed 4 as new lights in 2018, under a second name"
- label: In none of the older lists asked
  value: "43 in 100 (39 to 46)"
  dim: "296 of 696 lights, lists from before December 2026; only lights that Gaia lists"
- label: What they were
  value: "12 of the 120 were probably exploding stars, none is proven"
  dim: "15 more probably belong to a galaxy without a measured distance, 3 to near galaxies but looked faint, 90 can't tell. No spectrum of any"
- label: The same word among all 298
  value: "45 probably exploding stars"
  dim: "33 of them stand in others' lists. About 0.6 of the 45 are expected to be wrong because a galaxy stands there by chance"
- label: Tries that missed their marks
  value: "two"
  dim: "a first step with ZTF's own measurements (7 in 100, 20 were needed), and a first try at single lights (two of four marks)"
reproduce:
  command: python3 findings/code/lights-of-2018-gaia-ztf-comparison-pictures/recount.py
  files:
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/recount.py
    label: "Counts the numbers of the entry again, runs the rule again, and looks up a place"
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/lights-298.csv
    label: "The 298 lights: place, Gaia number, days, magnitudes, lists, nearest galaxy, cautions"
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/kinds-298.csv
    label: "What each of the 298 probably was: word, galaxy, distance, true brightness"
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/third-telescope-74.csv
    label: "The 74 photos of the Dark Energy Camera: day, answer, brightness, file name"
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/third-telescope-tests.csv
    label: "The same steps for 40 known exploding stars and 90 empty places"
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/brighter-alerts.csv
    label: "ZTF's alerts that called a light new: 4 of the 298 in 2018, one other later"
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/second-measurement-101.csv
    label: "The second measurement without names, 101 places"
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/other-places.csv
    label: "The 26 places that didn't pass, and the 444 places somebody had reported"
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/gaia-days-298.csv
    label: Every day on which Gaia looked at the 298 places, with and without a light
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/gaia-days-other.csv
    label: The same for the other 470 places
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/controls.csv
    label: Known supernovae and restless stars of the tests
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/nameless-look.csv
    label: The look without names, 40 places
  - path: findings/code/lights-of-2018-gaia-ztf-comparison-pictures/README.md
    label: Columns, both rules, lists, and what the program does not calculate again
  repo: null
  data_inputs: "ZTF's public alerts and dates of its comparison pictures, through ALeRCE's table service. Gaia DR4: table of all sources and light curves, ESA. Pan-STARRS DR2, through MAST. Photos of the Dark Energy Camera, NOIRLab's Astro Data Archive. Distances of galaxies: Sloan Digital Sky Survey, BOSS and DESI through SPARCL, HECATE, NED."
credit:
  observed_by: "Zwicky Transient Facility (ZTF); ESA's satellite Gaia, fourth release; Pan-STARRS; Dark Energy Camera at the Víctor M. Blanco telescope in Chile (NSF NOIRLab)"
  measured_by: "ZTF and ALeRCE (alerts, comparison pictures); ESA/Gaia/DPAC (days and brightness); Sloan Digital Sky Survey, BOSS, DESI, HECATE and NED (distances of the galaxies)"
  found_by: "The same search before ours, 231 probable supernovae beside galaxies, and 79 of the 298: Brandon Lang. A search in ZTF's single pictures before ours, and 113 of the 298: Haden Wasserbaech. The cause: Dhawan and others 2021, Aleo and others 2021. The same sign, with 29 lights: Pruzhinskaya and others 2026. 61 of the 298 as Gaia lights: Mauri de Souza Meneguzzo. Five of these before, in a supporting table: Ashar Ahmed Fazal. Two of the 298, on photos of the Dark Energy Camera: Derek Gathright. WTP 19aalnxx: Myers and others 2024. Gaia's days looked up for all 298, the 120, how likely each galaxy stands there by chance, and the 74 photos: @emrgnt-cmplxty"
data:
  survey: "ZTF; Gaia; Pan-STARRS; Dark Energy Camera (DECam); SDSS; DESI"
  release: "ZTF public alerts as served by ALeRCE on 29 December 2026; Gaia DR4 (December 2026); Pan-STARRS DR2; SDSS and BOSS DR17; DESI DR1; DECam photos in NOIRLab's Astro Data Archive, 30 December 2026; all public"
  usage_rules: "Based on observations obtained with the Samuel Oschin 48-inch Telescope at Palomar Observatory as part of the Zwicky Transient Facility project, which is supported by the National Science Foundation and ZTF's partners: alerts through the ALeRCE broker, pictures from the NASA/IPAC Infrared Science Archive. This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium, of the Pan-STARRS1 Surveys and their public archive (Institute for Astronomy, University of Hawaii, and partners; pictures through MAST at STScI), of SPARCL at NSF NOIRLab with spectra of SDSS and DESI, of the galaxy list HECATE, of the NASA/IPAC Extragalactic Database (NED), of the SIMBAD database (CDS, Strasbourg), and of the International Variable Star Index (AAVSO). This research draws upon DECam data as distributed by the Astro Data Archive at NSF NOIRLab. NOIRLab is managed by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the U.S. National Science Foundation. This project used data obtained with the Dark Energy Camera (DECam), which was constructed by the Dark Energy Survey (DES) collaboration. Based on observations at NSF Cerro Tololo Inter-American Observatory, a program of NOIRLab. The README of the tables has the whole text, with all funders and proposal numbers. Our tables, the picture of Gaia's days and the text: CC BY 4.0. The pictures of the sky belong to the surveys named here."
known_check:
  date: '2026-12-29'
  sources:
  - "International name service for new lights (Transient Name Server), complete list of 22 December 2026 (217,109 names)"
  - "Open Supernova Catalog; David Bishop's supernova pages, 2004 to 2026"
  - "Gaia's alerts; Gaia DR4's own class 'supernova'"
  - "ASAS-SN, ZTF's list of bright lights, CRTS, CBAT, OGLE, Koji Mukai's list of novae"
  - "Variable Star Index, whole, 5 arcseconds around the 120; its eruptive stars around all"
  - "Brandon Lang's public collection missed-explosions (github.com/yoitsblang/missed-explosions), 18 tables, 5 arcseconds around the 298, state of 29 December 2026, 19:15 UTC, unchanged at 21:37 UTC. They hold 868 names that Lang reported since 27 December, and 311 lights reported by others, among them 27 by Deepnil Ray and 3 by Simonluca Landi"
  - "Ashar Ahmed Fazal's list of Gaia lights (Skydex, 11 December 2026)"
  - "Mauri de Souza Meneguzzo's 3,597 Gaia lights (doi 10.5281/zenodo.25661024, 26 December 2026)"
  - "Skydex: all texts and tables, by place, Gaia number and ZTF name, state of 29 December 2026, 21:34 UTC"
  - "SIMBAD's copy in South Africa, 10 arcseconds around the 298, 29 December 2026"
  - "NED, 5 arcseconds around the 120, 29 December 2026"
  - "Photos of the Dark Energy Camera, 30 December 2026: Derek Gathright's two tables (Skydex, decam-archival-supernova-candidates and -2, 949 rows) and Brandon Lang's table of 73 Gaia lights looked up on such photos, for all 298. Lang's other tables and everything new on Skydex once more, for the 74 places with a photo"
  - "Web, for the ZTF names of the 15 probable exploding stars and the three faint ones, 29 December 2026: nothing"
  result: "Of the 298, 79 stand in Brandon Lang's tables (56 in the list of 231, 20 among the less certain ones, 3 in a list of supernovae filed as stars), 113 in Haden Wasserbaech's table (hidden-2018-flares-ztf-comparison-images) and 61 in Meneguzzo's. 48 stand in both Lang's and Wasserbaech's, 154 in neither of the two. Five of Meneguzzo's also stand in a supporting table of Fazal's (gaia-dr4-unlisted-transients). Derek Gathright's table of lights in Dark Energy Camera pictures (decam-archival-supernova-candidates-2) has two, one of them in no other list. Lang's 73 Gaia lights looked up on photos of this camera have none. 23 have names given after our copy of the name service: 21 of Lang's, reported on 28 December, and AT 2018mxd and AT 2018mxs, which we saw in Wasserbaech's tables. One is WTP 19aalnxx, published by Myers and others in 2024 (arXiv 2405.14663). One is in the Variable Star Index. The other 120 are in none of these lists, and neither SIMBAD nor NED has a report of one of them (which says little: of 50 reported lights drawn by lot SIMBAD knew only 18). At 4 of the 120, and at no other of the 298, ZTF's public alerts showed a new light in 2018, under a second name (ALeRCE, 29 December 2026). ALeRCE's tables are the source of our search and don't count as a list here. The name service's list of 22 December, ZTF's list of bright lights, the other entries of Skydex and a web search have none of these 4, under either name. Not asked: the name service itself after 22 December, telegrams and private lists."
reported_to: "not yet"
---

## Plain-language summary

**Brandon Lang searched the same way before us.** Lang's [public list](https://github.com/yoitsblang/missed-explosions/tree/main/hidden_2018) of such lights appeared on 25 December 2026 with 95 places. Since 26 December it has 231, called probable supernovae, and 179 less certain ones. Haden Wasserbaech [found 338](https://skydex.org/hidden-2018-flares-ztf-comparison-images) and published them on 28 December. We searched after both, without knowing their lists. These are short-lived lights, most of them from 2018, hidden inside the very pictures that the sky survey ZTF compares every new picture with. Two papers of 2021 had named the cause, and Pruzhinskaya and others had found 29 such lights (March 2026).

**At 298 such places the space telescope Gaia saw a light come and go at the right time. 79 of them stand in Lang's tables, 113 in Wasserbaech's, and 120 in none of the lists we asked.** Four of the 120 weren't hidden from ZTF's alerts, but no list we asked has them. Lang, too, had used Gaia, at 41 of the 231. Of all 696 such lights that Gaia saw at the right time, 43 in 100 (39 to 46) stood in none of the older lists we asked.

**What were they?** None is proven, because we know of no spectrum of any. But **12 of the 120 were probably exploding stars.** Each stands so close to a galaxy that chance hardly explains it, and at that galaxy's distance it shone as brightly as such stars do. 15 more probably belong to a galaxy without a measured distance, 3 probably to near galaxies but looked faint, and for 90 we can't tell.

**Photos of a third telescope show 47 of the 298.** The Dark Energy Camera in Chile happened to take photos of 74 of the places in the right weeks. A light stands on 47 of them, the other 27 can't tell. Derek Gathright had found two of the 47 on photos of this camera before us. AI agents of one model made and checked this, no astronomer has.

## Why a light can hide there

To find something new, a program subtracts an older picture of the same place, the comparison picture. ZTF (Zwicky Transient Facility), a telescope in California, made most of these from photos of 2018, one for each color. A star that was exploding just then is **in** the comparison picture. When it fades, the program sees a hole, for years. So one can look for holes where older pictures show nothing.

## What Gaia saw

ESA's telescope Gaia looked at every place in the sky about once a month from 2014 to January 2020. Its fourth release, of December 2026, also lists lights that it saw only briefly.

At 324 of 1,155 holes that stood in no list of 22 December 2026, Gaia lists a source. **At 298 of these it saw a light at the time of the comparison picture, and nothing before and after.** At the others the light came at another time (5), stayed for more than 400 days (8), or Gaia had too few looks or no measurements (13).

The picture above shows the 298, one line for each. The rule chose them for this pattern. Gaia saw 282 of them brightest in 2018, 12 late in 2017 and 4 in 2019.

| List | Lights |
|---|--:|
| Brandon Lang's tables (since 25 December 2026) | 79, of which 23 in no other list of this kind |
| Haden Wasserbaech's table (28 December 2026) | 113, of which 48 also in Lang's and 52 in no other list |
| Mauri de Souza Meneguzzo's [list of Gaia lights](https://doi.org/10.5281/zenodo.25661024) (26 December 2026) | 61, of which 19 also in Lang's and 22 in Wasserbaech's |
| The international name service, entered lately | 23: 21 of Lang's, reported on 28 December, and AT 2018mxd and AT 2018mxs |
| Derek Gathright's [table](https://skydex.org/decam-archival-supernova-candidates-2) of lights on photos from Chile (23 December 2026) | 2, of which 1 in no other list |
| [Myers and others 2024](https://arxiv.org/abs/2405.14663): WTP 19aalnxx | 1, also in Wasserbaech's |
| Variable Star Index | 1 |
| **None of the lists asked** | **120**, 4 of them in ZTF's own alerts |

Somebody may have written about one of the 120 elsewhere.

## A third telescope saw 47 of them

The Dark Energy Camera, on a 4-meter telescope in Chile, photographs the sky for other purposes, and its archive is public. **At 74 of the 298 places it has a photo from the right weeks. A point of light stands on 47 of them, the other 27 can't tell.** On photos of other years the light is gone or much weaker at all 47.

| Lights | With a photo | Seen | Can't tell |
|---|--:|--:|--:|
| In none of the lists asked | 21 | **16** | 5 |
| In another list | 53 | 31 | 22 |
| **All** | **74** | **47** | **27** |
| Of all: one day with Gaia | 29 | 17 | 12 |
| Of all: "probably an exploding star" (see below) | 17 | 10 | 7 |

A photo shows that a light was there, not what it was, so the words below stay as they are. [All 74 photos](findings/code/lights-of-2018-gaia-ztf-comparison-pictures/third-telescope-74.csv), with day, brightness and file name.

![Sixteen lights: left the photo from the right weeks with a point in the ring, right the same place in another year without it](findings/assets/lights-of-2018-gaia-ztf-comparison-pictures/third-telescope.webp)

*The sixteen that stand in none of the lists asked, first the four from the table of twelve below. Left: the photo from the right weeks. Right: the same place in another year. The ring marks Gaia's place. Each picture is 24 arcseconds wide, north is up, east is left. At ZTF18acesjqx the point is hard to make out beside its galaxy, but it stands about ten times above the noise. Photos: Dark Energy Camera, NSF NOIRLab.*

Gaia gave the place and the days, and a fixed rule chose one photo for each light, before we opened any. "Seen" means at least 5 times the noise against each of two photos of other years, at most half an arcsecond from Gaia's place, and as sharp as a star.

- **Are the lights real?** Most are, by all we can see. Of the 51 photos that reach at least one magnitude fainter than Gaia's brightest look (to 40 in 100 of its light), 43 show the light, 7 show it against only one of the two photos of other years, and one shows nothing: ZTF18abmxbuz, 59 days after Gaia last saw it. At two magnitudes it is 32 of 33, but ZTF18abmxbuz just misses that line. We made these counts afterward. The shallower photos show fewer lights than expected (README), so some of the 27 may have faded or may not be real.
- **Known exploding stars:** the same steps saw 26 of 40 and couldn't tell at 14, though for Gaia these stars were nearly a magnitude brighter than ours. They almost never say "not there" (only 2 of our 74 photos were deep enough for that), so our mark, 80 in 100 of those with a decision, could hardly fail. The plan allowed a stricter one instead, 28 of 40. That was missed by two.
- **Empty places:** 0 of 79 show a light. That allows up to 4 in 100. These places were easier than ours: calmer, and 57 of them had to pass one comparison, not two.
- **A second measurement without names:** another AI session got 94 pairs of pictures, half of them with one of our lights. It saw 46 of the 47 and nothing in the others. The brightness agrees within 0.3 magnitudes at 38 of 46 (37 were needed). At the other 8 the session's value is brighter, by up to 0.8.

**What the photos leave open.** At 16 of the 27 "can't tell" a light stands out against one photo of another year, but not against both. At 7 there is no clear sign of one, and the photos can't exclude it. Something that flares every few years isn't excluded either: we opened two photos of other years for each light, and at 24 of the 47 they were taken less than 60 days apart. On 31 days per place (in the middle) Gaia looked more than 100 days before or after the light and listed nothing. But it listed nothing more at ZTF18adnjmbk either, which flared again later. And one of the sixteen, ZTF21abzigfs, shone for more than a year. Most exploding stars fade faster.

## How many stood in no older list

We put the same question to Gaia for the holes that somebody had reported. It saw 398 of these lights at the right time, so with our 298 there are 696. **296 of them, 43 in 100, stood in none of the lists we asked from before December 2026.** The fainter the light, the more often (table in the README).

**This holds only for lights that Gaia lists.** We chose this count after we had seen the numbers. The one fixed in our plan gives 37 in 100 (33 to 41).

## What were they?

**None is proven.** We know of no spectrum of any of these lights, so the word is "probably", never "is". This was our second and last try. The first, with a slightly different rule, missed two of its four marks and ended without a look at the 298.

We asked two things. **Does the light belong to the galaxy beside it?** We demand a place so close to a galaxy, for its brightness, that only about 1 in 100 empty places comes as close. **How bright was it at that galaxy's measured distance?** We accept 100 million to 20 billion Suns, as for exploding stars.

| Word for a light | In none of the lists asked | In another list | Expected wrong by chance, of all 298 |
|---|--:|--:|--:|
| **Probably an exploding star** | **12** | 33 | 0.6 |
| Probably in that galaxy, distance unknown | 15 | 28 | 2.7 |
| Probably in that galaxy, but faint | 3 | 0 | 0.1 |
| Can't tell | 90 | 117 | |

**The twelve, and below them three that stand only in Brandon Lang's tables.** Of all 45, Lang's tables have 12.

| Light | Its galaxy's light travels (million years) | As bright as ... million Suns, at least | Light-years from the galaxy's middle, at least | Days with Gaia | Photo from Chile | Take care |
|---|--:|--:|--:|--:|---|---|
| ZTF18aahueei | 910 | 1,300 | 6,000 | 1 | can't tell | one look only |
| ZTF18aauvzth | 570 | 200 | 21,000 | 2 | **seen** | |
| ZTF20aaizeox | 400 | 260 | 33,000 | 1 | **seen** | |
| ZTF18aagrdtj | 720 | 1,300 | 14,000 | 1 | can't tell | one look only |
| ZTF18adofatc | 910 | 3,200 | 21,000 | 1 | none | one look only, in ZTF's alerts |
| ZTF18aascmee | 1,290 | 720 | 30,000 | 1 | none | one look only |
| ZTF18acvwnxa | 780 | 500 | 16,000 | 1 | none | one look only, time says less |
| ZTF18abgrbhm | 1,230 | 660 | 29,000 | 1 | none | one look only |
| ZTF20aaxgioi | 1,120 | 870 | 15,000 | 1 | can't tell | time says less |
| ZTF18aaijamo | 920 | 790 | 20,000 | 1 | **seen** | one look only |
| ZTF18aahxpil | 960 | 1,300 | 29,000 | 1 | **seen** | one look only |
| ZTF18aamswwc | 850 | 380 | 22,000 | 1 | none | one look only |
| ZTF18abunncg (Lang's H104) | 560 | 600 | 4,000 | 2 | can't tell | |
| ZTF18aaujjmd (Lang's H168) | 1,940 | 3,500 | 16,000 | 2 | none | |
| ZTF18aasnyal (Lang's H36) | 1,360 | 2,000 | 33,000 | 1 | none | one look only |

"At least" for the brightness, because no telescope looked every night. "Time says less": more than 30 in 100 of all the days on which Gaia looked would fit the comparison picture anyway.

![Eighteen lights: Pan-STARRS before, ZTF's comparison picture beside it, a ring where Gaia saw the light](findings/assets/lights-of-2018-gaia-ztf-comparison-pictures/before-during.webp)

*North is up, east is left. At ZTF18aahxpil and ZTF18aaijamo you can see the light in the ring. On bright galaxies the eye can't make it out. ZTF's public picture of ZTF18aaujjmd also holds photos up to May 2019, so the light is weaker there. Pictures: Pan-STARRS1 Surveys (University of Hawaii and partners, MAST) and ZTF (Palomar Observatory, Caltech/IPAC).*

- **ZTF18adofatc was in ZTF's alerts,** as ZTF18accdwoz: red magnitude 18.4 on 2 November 2018, 19.1 on 16 November and 20.5 on 19 December. So it shone like 3,200 million Suns or more (660 by our rule) and faded within weeks, as exploding stars do.
- **Three in near galaxies looked faint:** ZTF20aajxdme in NGC 4939 (about 10 million Suns), ZTF19acehpjz in NGC 1961 (40 million) and ZTF18acvwayv (100 million, just below our limit). **The last one wasn't faint:** the photo from Chile of 15 May 2018 shows it at about 310 million Suns, as bright as some exploding stars. That would pass our limit, but our rule takes the brightness from Gaia and ZTF only, so its word stays. The other two could be exploding stars caught late or behind dust, or outbursts of very large stars. ZTF20aajxdme lies on a glowing gas cloud and may belong to it.
- **"Can't tell" doesn't mean "no".** Far and faint galaxies are missed. As a group, about two thirds of the 120 (51 to 84 in 100) stand beside galaxies the way known supernovae do.

## How we did it

We searched the public tables of [ALeRCE](https://alerce.science/) once, on more than half of the sky, for steady holes where Pan-STARRS (2010 to 2014) shows nothing. Of 5,132 places Gaia's older star list explains 3,391, and 586 more had been reported.

For single lights we took the galaxy least likely to stand there by chance, a number that [Bloom and others 2002](https://arxiv.org/abs/astro-ph/0010176) introduced, and only measured distances. The README has the exact rules.

## How sure is it?

Every mark was set before we looked. The README lists them, without the four of the first try at single lights. Those for the photos from Chile stand above.

- **One was missed, the first step.** With ZTF's own measurements only 14 of the 208 brighter holes could be shown to be lights that came and went: 7 in 100, and 20 were needed. Gaia was a second study.
- **Gaia passed.** It sees 48 of 54 known supernovae at the right time, and none of 26 restless stars, whose light always goes up and down. At most 2 of 282 lights fit by accident.
- **The words for single lights passed five tests on fresh cases.** Only 0.7 in 100 of 3,554 empty places seem to belong to a galaxy (mark: at most 2), but 84 in 100 of 287 known exploding stars (at least 40). These stand in bright galaxies, which flatters the test a little. The place carries the word, not the brightness: with the distance of another star 85 in 100 come out bright enough, too.

**A second look for the galaxies, without names.** Another AI session got only places and brightness: 41 lights with a word, 20 "can't tell" and 40 empty places. It used other lists of galaxies, which cover 89 of them, and its own limit. All four marks were met:

- a galaxy for 33 of 35 lights with a word (mark: 80 in 100) and for 0 of 37 empty places (at most 2)
- the same distance for 18 of 18 (90 in 100)
- "probably an exploding star" for all 15 in the table above (at least 12)

It isn't fully separate: the session had read our plan, the brightness came from us, and many distances come from the same public spectra. Of the 15 without a distance it tied two to no galaxy (ZTF18abtjbde, ZTF19adalqng), and three weren't covered.

## What speaks against it

- **Four of the 120 were new lights in ZTF's own alerts of 2018.** Hidden in one color, they were new in the other, under a second name: ZTF18adofatc (ZTF18accdwoz), ZTF18adjkfgs (ZTF18aarlbnr), ZTF18admssnb (ZTF18aboeiik) and ZTF18admfats (ZTF18abmoduv). No list of reported lights that we asked has them. In all, 26 of the 298 have a second name, 9 of them with alerts from 2018.
- **ZTF18adnjmbk was no exploding star.** It is the one in the Variable Star Index, and flared again in 2020, 2022 and 2023.
- **83 of the 120 rest on one day with Gaia,** 57 of these on a single look. Of the twelve it is eleven and nine. The second sighting is ZTF's comparison picture. Only 8 of the 83 also stand on a photo from Chile, three of them among the twelve. Most surely real are the 39 that such a photo shows, or that have two or more days and nothing in the column `caution`.
- **Other things look the same from here:** a star torn apart by a black hole, a very bright outburst of a big star, a small double star of our own galaxy in front, or a flaring active galaxy far behind that Pan-STARRS doesn't show. A passing asteroid doesn't: ZTF has the light at the same spot, and only 2 of 1,870 places moved by 10 arcseconds have a Gaia source.
- **Look at three of the twelve with care.** ZTF18aamswwc stands almost on our limit (chance number 0.00102, limit 0.00109). ZTF18aahueei stands only 1.4 to 1.5 arcseconds from the middle of its galaxy. That is at least 6,000 light-years, too far for the black hole there. The galaxy of ZTF18aascmee has an active center, 5 arcseconds from the light.
- **Don't use ZTF19aapvbxd.** Gaia gives an impossible brightness of 25.3.
- **Three of the 120 stand toward the star-forming clouds of Orion,** where young stars flare: ZTF19abucvof, ZTF19aalwhwl (one of the 15) and ZTF18acszilk, 1.7 arcseconds from S Ori 54, a very faint young star or brown dwarf. Probably it isn't that star.
- **The time isn't always sharp.** At 12 of the 120 it says less. At 34 Gaia saw the light only before the first or after the last photo of the comparison picture, up to 44 days away. For a light that lasts for weeks that fits. Five of the twelve are among them (19 to 29 days). Two of these, ZTF18aaijamo and ZTF18aahxpil, still shone on the photos from Chile, on days when ZTF was collecting its comparison picture.
- **We don't know how many there are in all.** The rule finds a third of the known supernovae and misses most lights in the centers of galaxies. About the 831 places without a Gaia source we can't say anything.

## Who had it before

- **[Brandon Lang](https://github.com/yoitsblang/missed-explosions/tree/main/hidden_2018)** searched the same way before us, in ALeRCE's tables. Lang calls the 231, each beside a galaxy, probable supernovae, and gives a true brightness for 189, mostly with distances estimated from colors.
- **The two searches,** made apart, speak for each other. Where our search has the hole and Gaia lists a source, Gaia saw **56 of 58** places of Lang's list at the right time, and **20 of 24** of the less certain ones.
- **[Haden Wasserbaech](https://skydex.org/hidden-2018-flares-ztf-comparison-images)** has 338 clear cases and 101 weaker ones, shown in ZTF's own single pictures. At all 21 lights with a distance in both tables ours agrees. Counted the same way, Gaia saw **90 of 95** clear cases at the right time, and **21 of 22** weaker ones.
- **[Derek Gathright](https://skydex.org/decam-archival-supernova-candidates-2)** searches the archive of the Dark Energy Camera for short lights and had two of the 47 a week before us: ZTF18acebmdd (there DECam J031442.20-152054.5) and ZTF18abwsffm (DECam J031238.37-152350.2), both graded "possible" and, because two nights were too few, not among the 264 candidates counted there. On the same photo Gathright measured 20.19 and 21.10 (we 20.27 and 21.08), saw both again on 7 November 2018, but not on 13 and 20 earlier nights since 2014, and noted that Gaia has both.
- **Lang looked up photos of this camera, too,** for [another list of Gaia lights](https://github.com/yoitsblang/missed-explosions/blob/main/supernovae/README.md), and saw 56 of them. Four of those also hide in ZTF's comparison pictures. None is among our 298.
- **[Pruzhinskaya and others 2026](https://arxiv.org/abs/2603.29511)** found 29 such lights with a program that looks for oddities and reported the new ones. 20 of them are among our holes.
- **[Mauri de Souza Meneguzzo](https://doi.org/10.5281/zenodo.25661024)** lists 3,597 short-lived lights from Gaia's light curves, and had already seen that ZTF's alerts show only a hole at 70 of them, 11 of these among our 298. Five of our 61 also stand in a supporting table by [Ashar Ahmed Fazal](https://skydex.org/gaia-dr4-unlisted-transients).
- **The cause was named in 2021.** [Dhawan and others](https://arxiv.org/abs/2110.07256) made new comparison pictures, because some of 2018 held light of known supernovae. [Aleo and others](https://arxiv.org/abs/2111.11555) found three such lights that nobody had reported. The README names more papers.
- **New here** is how likely a galaxy stands there by chance.

## What would settle it

- **For the 15 without a distance:** a spectrum of the galaxy, still possible today. Ten of the galaxies are brighter than magnitude 18.6.
- **For the twelve:** more pictures of 2018, above all from ATLAS in Hawaii. They could show how a light faded.
- **For the 74 with a photo:** at 49 of them the camera in Chile took photos on more nights of the right weeks, 120 in all. We haven't opened them.
- **For the faint ones in NGC 4939 and NGC 1961:** Hubble has photographed both places since. We haven't looked at these pictures.

## Corrections

- 2026-12-29: The count by brightness was wrong, because the magnitudes also held light of the galaxies. The three groups had 147, 279 and 270 lights, now 74, 236 and 386.
- 2026-12-29: Brandon Lang had searched the same way before us, and we didn't know the list. 23 of the 143 lights that we had called "in none of the lists asked" stand there, so that number is 120.
- 2026-12-29: New: words for single lights. Before, we could say of none what it was.
- 2026-12-29: At 12 of the 120 the comparison picture wasn't put together "over most of a year", as we had written, but over 8 to 433 days. The label now reads "time says less".
- 2026-12-29: ZTF's alerts did call 4 of the 120 new, under a second name. We had written "never".
- 2026-12-29: The cause was named in 2021, not in March 2026 as we had written.
- 2026-12-30: New: photos of a third telescope show 47 of the 298 lights. One of them, ZTF18acvwayv, wasn't as faint as we had written. The twelve keep their word.

Made with AI agents. No journal has reviewed it.
