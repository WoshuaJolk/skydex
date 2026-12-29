---
id: eleven-nova-like-eruptions-2007-2021
name: "Eleven eruptions of 2007 to 2021 that behave like novae and stand in no nova list we checked"
batch_count: 11
short_description: "Eleven lights flared up and faded without a name in any nova list we checked. A nova fits each best; none is proven."
claim: "Candidates. Eleven eruptions, first seen between February 2007 and March 2021, behave like novae and stand in no nova list we checked. Our words run from 'very probably a nova' (J1548-5359 in Norma, 2020, whose spectrum shows a line at 4.528 µm that fits argon stripped of five electrons, as in three known novae) down to 'a nova, or less likely two stars that merged' (2010 in Scorpius). The telescope VISTA photographed eight of the places again in 2021 and 2022. Two still shone clearly (Sagittarius 2021 and Norma 2020), as 7 of 13 known novae did and 1 of 20 dwarf novae. That speaks against a dwarf nova but doesn't prove a nova. In Ara 2020 nothing new was left. We know of no detailed spectrum of any of the eleven. Brandon Lang published the one in Scutum as a probable nova six hours before us."
claim_type: archival candidate
kind: nova-candidates
uat:
- Classical novae
- Transient sources
- Infrared astronomy
- Time domain astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-24'
status: candidate
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: unwise
  figure: findings/assets/eleven-nova-like-eruptions-2007-2021/argon-line.webp
  figure_caption: "Norma, 2020: the line at 4.53 µm on three visits of SPHEREx, beside three known novae. Dots: measured. Curves: fits."
coords:
  ra_deg: 237.041167
  dec_deg: -53.998583
  epoch_mjd: null
identifiers:
- J1548-5359
- Gaia DR4 4159818011092365952
- Gaia DR3 5924414017654470400
- AllWISE J173103.69-332302.9
summary_rows:
- label: In the table
  value: "11 eruptions, 2007 to 2021"
  dim: "place, day, brightness, our word, what speaks against it"
- label: Our words
  value: "1 very probably, 4 probably a nova"
  dim: "for the other 6 weaker words, see the table"
- label: Shown here, Norma 2020
  value: "37 times fainter in 2024 than in 2021"
  dim: "at 4.6 µm"
- label: Its line at 4.528 µm
  value: "6.2 ± 0.5 mJy, in all 3 visits"
  dim: "0 of 1,011 ordinary places show it, 3 of 30 known novae do"
- label: Looked at again, 2021 and 2022
  value: "Norma and Sagittarius 2021 still shone"
  dim: "so did 7 of 13 known novae and 1 of 20 dwarf novae. No proof of a nova"
- label: Against an ordinary nova
  value: "late radio light, argon line hardly fades"
- label: Not known
  value: "distances, most of the peaks"
  dim: "no detailed spectrum"
viewer_data:
  plot:
    mode: timeseries
    x_label: Year
    y_label: "Magnitude of the Norma eruption (larger = fainter)"
    invert_y: true
    legend_pos: top-right
    series:
    - label: "4.6 µm (WISE)"
      color: "#d63a3b"
      style: points
      points:
      - [2020.60, 8.05, 0.08]
      - [2021.15, 7.40, 0.04]
      - [2021.60, 8.47, 0.01]
      - [2022.16, 9.36, 0.02]
      - [2022.60, 10.02, 0.04]
      - [2023.15, 10.57, 0.05]
      - [2023.60, 10.93, 0.05]
      - [2024.15, 11.32, 0.05]
    - label: "3.4 µm (WISE)"
      color: "#6a4ce2"
      style: points
      points:
      - [2020.60, 8.60, 0.11]
      - [2021.15, 8.36, 0.03]
      - [2021.60, 9.50, 0.01]
      - [2022.16, 10.35, 0.04]
      - [2022.60, 10.72, 0.05]
      - [2023.15, 10.95, 0.08]
      - [2023.60, 11.29, 0.04]
      - [2024.15, 11.71, 0.09]
reproduce:
  command: python3 findings/code/eleven-nova-like-eruptions-2007-2021/numbers.py
  files:
  - path: findings/code/eleven-nova-like-eruptions-2007-2021/numbers.py
    label: Checks the counts, places and brightness changes quoted here, and counts the shares in VISTA's later pictures
  - path: findings/code/eleven-nova-like-eruptions-2007-2021/eruptions.csv
    label: "The eleven: place, day, brightness, our word, what speaks against it, who listed it before"
  - path: findings/code/eleven-nova-like-eruptions-2007-2021/norma_2020_wise.csv
    label: "Norma 2020: the 8 visits of WISE shown in the graph"
  - path: findings/code/eleven-nova-like-eruptions-2007-2021/tests.csv
    label: "The tests of the ten eruptions without Pavo: mark, outcome, result, all the missed ones too"
  - path: findings/code/eleven-nova-like-eruptions-2007-2021/what_was_seen.csv
    label: "What each telescope saw and when, the empty pictures too"
  - path: findings/code/eleven-nova-like-eruptions-2007-2021/vista_later.csv
    label: "VISTA's pictures of 2021 and 2022: ours, 13 known novae and 20 dwarf novae"
  - path: findings/code/eleven-nova-like-eruptions-2007-2021/README.md
    label: Columns, origin of the numbers, credits
  repo: null
  data_inputs: "Public archives: WISE and NEOWISE, SPHEREx, VISTA (VVV, VVVX), ASAS-3, Gaia, TESS, GALEX, Pan-STARRS1, SkyMapper, ASKAP and MeerKAT radio surveys."
credit:
  observed_by: "WISE and NEOWISE, SPHEREx, VISTA (ESO surveys VVV and VVVX, program 104.20VA.001), ASAS-3, Gaia (ESA), TESS, GALEX, Pan-STARRS1, SkyMapper, ATLAS, ZTF, RACS and VAST (CSIRO), MeerKAT, VLASS, Spitzer, Webb, UKIDSS, DECam, NEWFIRM, CFHT, XMM-Newton, Chandra and Swift teams"
  found_by: "@emrgnt-cmplxty. The one in Scutum was found separately by Brandon Lang, who published it first"
data:
  survey: "WISE and NEOWISE; SPHEREx; VISTA; ASAS-3; Gaia; TESS; GALEX; Pan-STARRS1; SkyMapper; RACS; VAST; MeerKAT"
  release: "Public archive data"
  usage_rules: "Measurements from public archives, with credit to each survey. Our tables and the figure, which we drew ourselves: CC BY 4.0."
known_check:
  date: '2026-12-25'
  sources:
  - "nova lists (Central Bureau, Mukai, Gray and others, differing by object)"
  - "variable stars: VSX and GCVS"
  - "SIMBAD (South African copy of April 2026)"
  - "Transient Name Server, public list of 22 December 2026"
  - "Gaia's alerts and other lists of new lights"
  - "studies of variable stars and eruptions in the VISTA survey (Lucas et al. 2024 and others)"
  - "Skydex"
  - "Brandon Lang's collection missed-explosions on GitHub (29 December 2026)"
  result: "Asked between 22 and 25 December 2026, not the same lists for each. None names an eruption at any of the eleven places. Many of these lists could not have had them, because of dust or because they did not watch the place or the year (see the README under code). Six of the sources stand in star catalogs, none as an eruption: Norma as a source without a kind, Pavo's star as an eclipsing pair, Scutum as a slow red variable star, the lights of 2010 in Ara and Scorpius as WISE sources, the light of 2014 in Sagittarius as a star with a motion that isn't real. Not to be checked: 54 infrared candidates published without places (arXiv:2511.11541) and the list of the WISE Transients Project (arXiv:2611.38160), which we couldn't get by 27 December 2026. The list of Zuckerman et al. 2023 (arXiv:2303.08795), asked on 23 and 27 December 2026, has none of the eleven. It takes lights first seen from January 2015 to July 2020, which fits Scorpius 2016 and Sagittarius 2016 only (its table has one of 30 September 2014, so Sagittarius 2014 is at the edge). By its rules it leaves out overexposed sources. The two of 2016 were overexposed and brighter than every peak in its table, so it could hardly have had them. In a local copy of 2,626 Skydex entries (26 December 2026, without their attached tables) none but our own entry on Pavo lies within 19 arcminutes of any of them. Only on 29 December 2026 did we ask Brandon Lang's public collection missed-explosions: it has had the eruption in Scutum as a probable nova since 25 December 2026, 12:21 UTC, six hours before our own first page on it. None of the other ten stands in its tables."
reported_to: "not yet"
---

## Plain-language summary

Eleven times between 2007 and 2021 a light flared up where nothing bright had been, and faded away again. A nova fits each of them best: an explosion on a white dwarf, the small burnt-out core of a star, that takes gas from a companion. None is proven. Our words run from "very probably a nova" (Norma, 2020) down to "a nova, or less likely two stars that merged" (Scorpius, 2010).

What speaks against it most: we know of no detailed spectrum of any of them. And we picked lights that fade fast, as novae do, so that they do so proves little.

Two of them, Norma 2020 and Sagittarius 2021, still shone in later pictures, of 2021 and 2022. So do about half of known novae, but hardly any dwarf novae, their smaller relatives. That speaks against a dwarf nova. It doesn't prove a nova. In Ara 2020 nothing new was left, which speaks a little against one.

No list we asked by 27 December 2026 names one of these eruptions, though six of the sources stand in star catalogs. But Brandon Lang published the one in Scutum as a probable nova on 25 December, six hours before us.

**Papers (drafts, not peer reviewed):**

- Norma 2020: [Highly Ionized Gas in an Unclassified Infrared Eruption of 2020 toward Norma: Very Probably a Nova](https://setiswarm.com/research/norma_2020_paper/Eruption-2020.pdf)
- Sagittarius 2014, Scorpius 2016, Ara 2020 and Sagittarius 2021: [Four Infrared Eruptions toward the Galactic Plane, 2014 to 2021: Nova Candidates without a Spectrum](https://setiswarm.com/research/four_eruptions_paper/Four-eruptions.pdf)
- Scutum 2014: [Novae That Nobody Noticed in Gaia's Fourth Data Release: an Upper Limit and One Candidate](https://setiswarm.com/research/missed_novae_paper/Missed-novae.pdf)
- Pavo 2007: [A 3.48-hour Eclipsing Binary at the Position of a 2007 Nova Candidate in Pavo](https://setiswarm.com/research/nova_2007_paper/Pavo-nova-v2.pdf)

The paper on Scutum 2014 doesn't have VISTA's later picture yet.

## Results

| Where, first seen bright | What was seen | Our word |
|---|---|---|
| **Norma,** August 2020 | 8.05, then 7.40 in February 2021, 37 times fainter by February 2024. Still there in August 2022 | very probably a nova |
| **Pavo,** February 2007 | V 7.6, faded to 14.3 in 21 months. [Its own entry](https://skydex.org/asas-180735-5929-probable-nova-of-2007) | probably a nova |
| **Serpens,** September 2009 | far red 15.7, at least 140 times fainter by the next summer; 6.2 in March 2010, 50 to 60 times fainter by September | probably a nova |
| **Sagittarius,** September 2014 | 9.6 at 2.1 µm, up at least 250 times within 37 days, 350 times fainter a year later | probably a nova |
| **Scorpius,** July 2016 | 7.9 at 2.1 µm, up at least 1,200 times; 6.3 in September, at least 430 times fainter a year later | probably a nova |
| **Ara,** March 2010 | 7.7, a tenth of that in September, less than 1/450 in 2014 | most likely a nova, not proven |
| **Scutum,** April 2014 | 6.8, five years of fading in visible light, strong hydrogen light. Probably still something faint there in 2022. [Brandon Lang](https://github.com/yoitsblang/missed-explosions/blob/main/nova-scuti-2013-14/README.md) published it first | a nova fits best |
| **Sagittarius,** March 2016 | 6.3 or brighter, at least 190 times fainter a year later | a nova fits best, not proven |
| **Ara,** August 2020 | 6.7, up at least 270 times, at least 70 times fainter after half a year. Nothing new left in August 2022 | behaves like a nova |
| **Sagittarius,** March 2021 | 3.3 ± 0.3, up at least 900 times, 1,000 times fainter after a year. Still there in August 2021 and June 2022 | behaves like a nova |
| **Scorpius,** March 2010 | 5.6, still 5.9 in September, at least 100 times fainter by 2014 | a nova, or less likely two stars that merged |

Values are magnitudes (smaller is brighter), at 4.6 micrometers (µm) unless noted. Several overexposed the camera, hence rough values and "at least". `eruptions.csv` has the places, `what_was_seen.csv` the dates and values.

**Norma has the strongest evidence.** The space telescope SPHEREx saw a line at 4.528 µm on three visits, 6.2 ± 0.5 millijanskys strong. We think it is argon that has lost five electrons, which takes very hot gas or hard radiation. A second line, at 3.934 µm, fits silicon that has lost eight.

## What VISTA saw later

VISTA, an infrared telescope in Chile, photographed eight of the eleven places again in 2021 and 2022. We put the raw pictures together ourselves.

| Place | Day | At 2.1 µm | There before | Result |
|---|---|---|---|---|
| **Sagittarius 2021** | 15 August 2021 | **12.3** (15.5 in June 2022) | old star, 16.6 | **still there** |
| **Norma 2020** | 2 August 2022 | **12.8** | old star, 16.5 | **still there** |
| **Ara 2020** | 1 August 2022 | nothing down to 16.8 | nothing | **nothing new** |
| Scutum 2014 | 22 May 2022 | roughly 17 | nothing listed | still there, but faint and less sure |

Nothing new at Sagittarius 2014 (down to 16.1) and at Scorpius 2010 and 2016 (down to 15.6, which isn't deep). The picture of Sagittarius 2016 can't be used.

**We tried the same rule on known eruptions first,** with marks fixed before. At least 6 of 13 known novae had to be still there: 7 were. At most 2 of 20 dwarf novae: 1 was. At most 4 of 100 random places: 2 were. A second agent got 12 pictures without names and gave the same word for all of them. A third did, too, but a fault in its program first made one known nova 1.35 magnitudes too bright and Norma 0.25.

- **It speaks against a dwarf nova.** In pictures that can be used, 7 of 11 novae still shone and 1 of 18 dwarf novae. Chance alone gives that once in about 700 cases. Against only the dwarf novae with bright outbursts, the fairer comparison, it is once in 60 to 85.
- **It doesn't prove a nova.** A young star or two merged stars could still shine as well. None were in the test.
- **Ara 2020:** 4 of 13 known novae had nothing new either, and 17 of 20 dwarf novae. That speaks a little against a nova, no more.
- **Was it the old star? We can't tell.** The light lies 0.14 arcseconds from it in Sagittarius 2021 and 0.09 to 0.12 in Norma. For yes it had to be at most 0.10, for no at least 0.20. These distances would speak for other stars, if the older list has the old ones in the right place. In such crowded fields it can be off.

The exact rule, all tests, the sharper places of the two lights and what else the pictures say are in the code README, all 44 pictures in `vista_later.csv`.

## What was known before

- **Brandon Lang published the eruption in Scutum before us.** Lang's public collection has called it [a probable nova](https://github.com/yoitsblang/missed-explosions/blob/main/nova-scuti-2013-14/README.md) since 25 December 2026, 12:21 UTC. Our first page on it went online at 18:33 UTC. We had the star on a list the day before, but as "probably no eruption". It is the same star in Gaia's data, and the last empty picture in Lang's table is the same as ours (10 September 2013). Lang gives about 88 in 100 for a nova and leaves open a pair with a giant star, a merger and a young star. So two separate searches both ended at a nova. That speaks for one only a little, because both used Gaia, Pan-STARRS and WISE and both were made with AI. We learned of Lang's page on 29 December.
- **Six stand in catalogs, none as an eruption.** Norma as a source without a kind, Pavo's star as an eclipsing pair, Scutum's as a slow red variable. The lights themselves of Ara and Scorpius 2010 as WISE sources, of Sagittarius 2014 as a star with a motion that isn't real.
- **The line near 4.5 µm** in novae was shown first by Karambelkar et al. (2026), who suggest magnesium, carbon or aluminum.
- **No list we asked by 27 December 2026 names them, which says less than it sounds.** For each of the five lights of 2014 to 2021 in Sagittarius, Scorpius and Ara only 8 to 11 lists take in the place and the year. Most of these watch visible light, which dust hides. X-ray lists mostly hold what a telescope pointed at, years before or after (details in the README).
- **Two lists we can't check:** 54 candidates printed without places (Onuegbu et al.), and the list of the WISE Transients Project (De et al.), which we couldn't get by 27 December 2026. It may well hold several of these.
- **Left out:** two eruptions of 2015 that Zuckerman et al. (2023) had named as possible novae. Our word: for one a nova fits best, the other showed hydrogen light, as novae do.

## How we measured

- **Finding.** We searched public data, mostly infrared, for lights that appeared and faded. The README lists the telescopes.
- **Marks first.** For most we wrote down what a nova and its rivals must show before we opened the deciding data. That something had flared up we usually knew.
- **Brightness.** Steady stars nearby set the scale. For overexposed stars we used NASA's correction, or the edge of the image.
- **"Nothing seen":** lights planted in the same pictures were found again, mostly 95 in 100.
- **Comparison.** For four of the lights (Sagittarius 2014 and 2021, Scorpius 2016, Ara 2020) we used 56 novae, 45 young stars and 3 merged pairs, seen by the same satellite. In a year 34 of 47 novae lost as much light as our mark asks, and none of 37 young stars did. With so few, up to 10 in 100 could.

## How we tested it

An AI agent of the same model measured every eruption a second time, at least in part, with its own program. For seven it had pictures or spectra without names, VISTA's later ones not counted. The data were the same, so this checks our work and not the telescopes.

`tests.csv` has the 127 tests of the ten eruptions without Pavo that were made before VISTA's later pictures: 86 passed, 18 missed, 11 can't tell. Here are all 29 that were missed or can't tell, and a few others.

| Eruption | Test and mark | Outcome |
|---|---|---|
| Norma | radio light in 2026 (5 errors), a steady rest, its color | **Can't tell,** all three (3.5 errors) |
| Norma | radio program on four other places | **Missed at first:** 2 failed, repaired before we opened the source |
| Serpens | dust of 400 to 1,200 kelvins | **Missed in part:** 375 to 465. Second measurement 470 ± 40 |
| Serpens | link to a gamma-ray flare | **Missed** twice, no link |
| Sagittarius 2014 | rise of 7.0 magnitudes, and of 7.1 for "very probably" | In between (6.9 to 7.1), and **missed** by very little (6.9 to 7.0) |
| Sagittarius 2014 | rise of 5.1 at 4.5 µm, rare for young stars | **Missed:** at least 5.0 |
| Sagittarius 2014 | second sum of the old pictures, limit 16.4 to 17.0 | **Missed:** 18.1, so we use only our own 16.7 |
| Sagittarius 2014 | our program on known stars, 0.9 to 1.25 µm | **Missed,** so these colors don't count |
| Sagittarius 2014 | September 2015: did it still fade? Is a light at 1.65 µm ours? | **Can't tell,** both |
| Radio, four places | four known novae, and planted sources in two pictures | **Missed** at one nova and in both pictures, which we don't use |
| Scorpius 2016 | no asteroid near | **Missed by the letter:** one 11 arcseconds off, 12 magnitudes fainter |
| Scorpius 2016 | faint light on 11 August 2016, 10 errors | **Missed:** 7.4 and 9.0 |
| Scorpius 2016 | old star list against a young star or a lens | **Can't tell** |
| Ara 2010 | falls by 2.5 magnitudes in half a year, unlike a merger | **Missed by a hair:** 2.45 to 2.47 |
| Ara 2010 | our program on 14 steady stars, 11 needed | **Missed at first:** 10. After one repair 14 |
| Ara 2010 | X-ray star | **Can't tell:** unlikely, not out |
| Scutum | infrared fall of 3 magnitudes in 3 years; an older mark, at most 0.3 redder | **Missed,** both: 1.8 and 0.33 |
| Sagittarius 2016 | chance of two different stars under 1% | **Missed:** 1.3 to 22%. Corrected an hour before we opened the pictures: 0.5% |
| Sagittarius 2016 | nothing left afterwards | **Passed at 4.6 µm only** |
| Sagittarius 2016 | fall at 2.1 µm by 3.5 magnitudes | **Can't tell:** at least 2.8 |
| Ara 2020 | is a faint star nearby the source? Was it a dwarf nova? | **Can't tell,** both |
| Sagittarius 2021 | a faint star nearby, chance under 1 in 100 | **Missed:** 1.1, so "possible" |
| Scorpius 2010 | fades faster than a merger at 2.1 µm | **Withdrawn,** the comparison was wrong |
| Scorpius 2010 | no change in 2007 | **Can't tell** in one of two colors |

**What we changed.** Serpens went from "very probably" to "probably", Scorpius 2010 from "probably" to the words above. An earlier study of ours had called Scutum "probably no eruption", which was wrong.

## What speaks against it

- **Norma would be an unusual nova.** Its radio light came late, has the wrong color for a thick cloud and, unless it is nearer than about 7,500 light-years, is stronger than in 13 comparable novae. The line hardly fades. And in August 2022 it was brighter than expected: 12.8 at 2.1 µm, where two known novae of about the same age had 15.2 and 15.7 and a third nothing new. The eruption and the first hint of the line were found with another AI program, and we knew them.
- **Two merged stars** are not excluded for Ara 2010, Scutum, Sagittarius 2016 and Scorpius 2010. Only three to seven known mergers could be compared. For Sagittarius 2016 a merger is less likely: three of four known ones in the Milky Way would have left a glow that we'd have seen there from 2019 to 2024.
- **Scorpius 2010** kept its brightness for half a year, which 1 of 40 novae did. We can't explain that.
- **A young star** is not excluded for Scorpius 2016, nor a dying star that flares up once more for Scutum.
- **A supernova in a hidden galaxy, two young stars that collided, a lens of two stars:** not excluded for Sagittarius 2014, Scorpius 2016, Ara 2020 and Sagittarius 2021.
- **Ara 2020** was seen by one telescope only, WISE, and nothing new was left two years later. **Sagittarius 2021** was seen at its brightest only by WISE. It showed nothing in visible light, so it needs a lot of dust.
- **Which star erupted?** For Pavo and Ara 2010 very probably a faint star that is still there, as Scutum's is. For Norma, Ara 2020 and Sagittarius 2021 one is possible, for Serpens one of two or neither. VISTA's sharper pictures couldn't decide it for Norma and Sagittarius 2021. For the others in Sagittarius and both in Scorpius we can name none.

No astronomer has checked this.

## What would settle it

- **Norma and Sagittarius 2021:** a spectrum in the near infrared from a large telescope, and a sharper picture, which would show which star it was. For Norma, an old picture that shows it bright years before 2020 would sink our answer.
- **A faint star is still there** for Pavo, Ara 2010, Scutum and perhaps Sagittarius 2021. A large telescope could take a spectrum.
- **Pictures that open to everybody** in October 2027 (Ara 2020), November 2027 (Scorpius 2016) and December 2027 (Sagittarius 2021).
- **Old reports or pictures** of any of them.

## Sources

Karambelkar et al. 2026 (arXiv:2602.07129). Zuckerman et al. 2023 (arXiv:2303.08795). Onuegbu et al. 2026 (arXiv:2511.11541). De et al. 2026 (arXiv:2611.38160). Lang 2026 ([missed-explosions](https://github.com/yoitsblang/missed-explosions), GitHub). Mergers: Blagorodnova et al. 2020 (arXiv:2004.04757). Known novae in VISTA's earlier survey: [Saito et al. 2013](https://doi.org/10.1051/0004-6361/201321260). VISTA's pictures of 2021 and 2022: ESO programs 198.B-2004 (the survey VVVX, D. Minniti and P. Lucas) and 104.20VA.001.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-29: Brandon Lang had published the eruption in Scutum as a probable nova six hours before our first page on it. We hadn't known that.
- 2026-12-29: Sagittarius 2021 was seen by two telescopes, not one. VISTA saw it in 2021 and 2022.
- 2026-12-29: The place of Sagittarius 2021 in `eruptions.csv` was 0.9 arcseconds off, that of Scorpius 2016 0.5. They are 17 58 26.44 -24 49 10.3 and 17 44 10.87 -31 06 31.3.
- 2026-12-27: Six of the sources stand in catalogs, not five: Sagittarius 2014 was missing.
- 2026-12-27: The list of the WISE Transients Project is called public by its paper. We had written that it wasn't.
