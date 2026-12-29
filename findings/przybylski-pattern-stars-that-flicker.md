---
id: przybylski-pattern-stars-that-flicker
name: "One in 12 stars with the light pattern of Przybylski's Star flickers every few minutes"
batch_count: 11
short_description: "11 of 138 stars with the light pattern of Przybylski's Star flicker every 7 to 12 minutes, 1 of 262 ordinary ones does"
claim: "Of 138 stars that show the light pattern of Przybylski's Star in Gaia's fine spectra, 11 flicker every 7 to 12 minutes (1.39 to 2.38 thousandths of a hertz, 46 to 330 millionths of the light) in TESS pictures taken every 200 seconds. Of 262 ordinary stars one does. By chance that would happen in fewer than 1 of 10,000 cases. In four of the 11 the beat is split into three at equal steps, and the dark or bright spots of these stars come round in the time that the steps give, 2.6 to 8.6 days. That is how known magnetic stars flicker. But we know of no measured magnetic field in any of the 11, and ordinary pulsating stars (delta Scuti stars) can beat almost as fast. A first check without names missed its mark through our own fault (4 of 10 planted beats found, 7 needed). A second and last one passed (8 of 10). With only the seven stars that both checks name with the same strongest beat, chance gives the count in 4 of 1,000 cases, and 10 were allowed, so the strictest count holds only narrowly. One star that had passed the rule was struck, because neither check saw its beat. Nine of the 11 may beat at the mirror rate instead, every 4.6 to 6.4 minutes. The fast signal of BD+30 4868 (TYC 2750-286-1) had been found by lbillings-pixel before us and set aside, because a faint neighbor fits its place as well. In a later test of our own it comes from the star."
claim_type: candidate-detection
kind: variable-star
uat:
- Stellar oscillations
- Rapidly oscillating Ap star
- Chemically peculiar stars
- Stellar rotation
hunt: atypical-chemical-abundances
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/przybylski-pattern-stars-that-flicker/beats.webp
  figure_caption: "How strongly each star's light beats at every rate from 4 to 9 times an hour. 1 is the noise. Blue: the beat we count. We picked the stars for such a spike, so every chart has to show one. The last star was struck."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- "TYC 8650-994-1 (TIC 271621838)"
- "TYC 9072-1230-1 (TIC 365835720)"
- "TYC 7672-666-1 (TIC 81712530)"
- "TYC 6732-1021-1 (TIC 422528693)"
- "TYC 2750-286-1 = BD+30 4868 (TIC 305927289)"
- "TYC 4339-69-1 (TIC 418247527)"
- "TYC 7720-2051-1 (TIC 101919830)"
- "TYC 2219-1183-1 (TIC 411432088)"
- "TYC 4251-1111-1 (TIC 305680428)"
- "TYC 4266-1166-1 (TIC 410779158)"
- "TYC 4064-956-1 (TIC 84431211)"
summary_rows:
- label: Flicker, stars with the pattern
  value: "11 of 138"
  dim: "8 in 100, range 4 to 14. Beats every 7 to 12 minutes"
- label: Flicker, ordinary stars
  value: "1 of 262"
  dim: "by chance the difference comes up in fewer than 1 of 10,000 cases"
- label: The strictest count
  value: "7 of 138 against 1 of 262"
  dim: "only stars that both checks without names saw alike. By chance 4 in 1,000, allowed were 10: it holds, but narrowly"
- label: Checks without names
  value: "the first missed its mark, the second and last passed"
  dim: "4 and 8 of 10 planted beats found, 7 were needed. The first failed through our own fault"
- label: Flicker as they turn
  value: "4 of the 11"
  dim: "the beats give 2.63 to 8.57 days for one turn, the spots 2.62 to 8.17. By accident about once in 100,000 cases"
- label: Mirror rate
  value: "9 of the 11 may beat every 4.6 to 6.4 minutes instead"
  dim: "pictures every 200 seconds can't tell. A faster recording settles two of the 11"
- label: On none of the lists of odd stars we asked
  value: "8 of the 11"
  dim: "asked on 29 December 2026. The flicker of BD+30 4868 was found first by lbillings-pixel"
- label: Magnetic field
  value: "we know of no measurement in any of the 11"
  dim: "delta Scuti stars, ordinary pulsating ones, stay possible"
reproduce:
  command: python3 findings/code/przybylski-pattern-stars-that-flicker/recount.py
  files:
  - path: findings/code/przybylski-pattern-stars-that-flicker/recount.py
    label: "Counts the numbers of the entry again: shares, ranges, chances, turning times"
  - path: findings/code/przybylski-pattern-stars-that-flicker/stars-11.csv
    label: "The 11 stars and the struck one: numbers, places, all beats, TESS sectors, turning times, neighbors, earlier lists"
  - path: findings/code/przybylski-pattern-stars-that-flicker/all-stars.csv
    label: "All 619 stars, with the pattern and ordinary, and what we saw"
  - path: findings/code/przybylski-pattern-stars-that-flicker/nameless-checks.csv
    label: "The two checks without names, file by file"
  - path: findings/code/przybylski-pattern-stars-that-flicker/turning-check.csv
    label: "The check of the turning times without names, 30 stars"
  - path: findings/code/przybylski-pattern-stars-that-flicker/known-flickering-stars.csv
    label: "The test on 21 published flickering stars"
  - path: findings/code/przybylski-pattern-stars-that-flicker/README.md
    label: "Columns, the exact rules, and what the program does not calculate again"
  repo: null
  data_inputs: "TESS full pictures every 200 seconds, sectors 56 and later: ready-made light curves of MIT's Quick-Look Pipeline (column SYS_RM_FLUX); TESScut pictures for the places; two-minute light curves of NASA Ames, sectors 34, 35, 39, 52 and 86. All through MAST."
credit:
  observed_by: "NASA/MIT (TESS); ESA/Gaia/DPAC (the spectra behind the pattern)"
  measured_by: "MIT Quick-Look Pipeline and NASA Ames (light curves)"
  found_by: "@emrgnt-cmplxty. Both beats of BD+30 4868 (TYC 2750-286-1) and its turning time: @lbillings-pixel, 20 December 2026. TYC 7672-666-1 as a magnetic candidate: Raymond Flanagan 2026. Its turning time: Gao and others 2025 and Raymond Flanagan 2026. Turning time of TYC 4339-69-1: Gao and others 2025. TYC 4064-956-1 as a candidate: Lu and others 2025. This kind of flicker: Donald Kurtz 1978"
data:
  survey: TESS
  release: "Quick-Look Pipeline light curves, sectors 56 to 105, TESScut, two-minute light curves of sectors 34 to 86. All public"
  usage_rules: "This work includes data collected by the TESS mission, obtained from the MAST archive at the Space Telescope Science Institute, and data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. Our tables, program, pictures and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Skydex: all texts and tables, by every name and by place"
  - "SIMBAD (names, and titles of the papers on each star), VSX, the spectral types collected by Skiff, Renson and Manfroid 2009"
  - "Flickering magnetic stars: Holdsworth and others 2021 and 2024, Rolo and others 2026, Balona 2021"
  - "Balona's list of 127,607 classified TESS stars (arXiv 2212.10776, version of 14 September 2024)"
  - "Turning times from TESS: Gao and others 2025 (VizieR J/ApJS/276/57, 72,505 variable stars), by number"
  - "Observing logs of ESO, and of Hubble, Gemini and CFHT through the Canadian Astronomy Data Centre"
  - "The 38 lists of odd stars asked on 27 and 28 December 2026 for our entry sixty-stars-pattern-przybylskis-star"
  result: "Eight of the 11 stood on none of the lists of odd stars asked on 29 December 2026. BD+30 4868: a peculiar star since 1987. Both its beats and a turning time of 4.66 days are in roap-tess-200s-gaia-ap by lbillings-pixel, set aside there. TYC 7672-666-1: a magnetic candidate of Raymond Flanagan, 2026, turning in 5.115 days, and in 5.118 days for Gao and others, 2025. TYC 4064-956-1: a magnetic candidate of Lu and others, 2025. TYC 4339-69-1, one of the eight, is a turning star for Gao and others: 2.234 days. For none of the other ten did we find a note of a fast beat."
reported_to: "not yet"
---

## Plain-language summary

**Of 138 stars with the light pattern of Przybylski's Star, 11 flicker every 7 to 12 minutes. Of 262 ordinary stars one does.** By chance that would happen in fewer than 1 of 10,000 cases.

Przybylski's Star is one of the strangest stars known: full of rare metals, and flickering every 12 minutes. In [an earlier entry](https://skydex.org/sixty-stars-pattern-przybylskis-star) we listed 60 stars whose deep red light looks like its light, and 199 that show this weakly. The flicker is a second sign that has nothing to do with that light. It is known from magnetic stars.

**Four of the 11 also turn as fast as their flicker predicts.**

**What speaks against it most:** we know of no measured magnetic field in any of the 11, and ordinary pulsating stars can beat almost as fast. Our strictest count holds only narrowly. The fast signal of one of the 11, BD+30 4868, was found by [lbillings-pixel](https://skydex.org/roap-tess-200s-gaia-ap) before us. AI agents of one model made and checked this, no astronomer has.

## What was seen

Some magnetic stars rich in rare metals swing as a whole. Their light rises and falls every 5 to 24 minutes, by less than a thousandth. Astronomers call them rapidly oscillating Ap stars, or roAp stars. Ordinary stars of this warmth hardly beat that fast.

The satellite TESS takes a picture of large pieces of sky every 200 seconds. We looked for beats between 6.8 and 15.2 minutes in stars with the pattern and in ordinary ones, with one rule fixed before.

| Stars that could be judged | Number | Flicker | In 100 | Range (95 in 100) |
|---|--:|--:|--:|--:|
| **With the pattern** | **138** | **11** | **8** | **4 to 14** |
| of the 60 | 35 | 2 | 6 | 0.7 to 19 |
| of the 199 weaker ones | 103 | 9 | 9 | 4 to 16 |
| on none of the lists of odd stars we asked | 75 | 8 | 11 | 5 to 20 |
| on such a list | 63 | 3 | 5 | 1 to 13 |
| **Ordinary stars** | **262** | **1** | **0.4** | **0 to 2** |

- **Like compared with like:** among the bluer stars 6 of 73 flicker against 0 of 116, among the redder ones 5 of 65 against 1 of 146.
- **Known magnetic stars** flicker in 5 to 12 of 100 cases, depending on who picked them. Our 8 fits that. But Rolo and others 2026 found only three such stars they didn't know before among 1,464 magnetic candidates in the same kind of pictures, far fewer than they expected. Their stars are fainter (magnitude 12.6 on average, ours 11.0), and there weak beats stay hidden.
- **The one ordinary star,** TYC 8335-3531-1, wasn't seen again by either check. We count it all the same.
- **Before anything was struck** it was 14 of 138 against 3 of 262. The chance is the same, so the strikes didn't make the result.

## The 11 stars

| Star | Beats every | Strength, millionths of the light | Pattern (Przybylski's Star = 1) | On a list of odd stars before? | First check | Last check |
|---|--:|--:|--:|---|---|---|
| TYC 8650-994-1 | 10.09 min | 136 | 0.75 | no | seen | seen |
| TYC 9072-1230-1 | 9.29 min | 176 | 0.68 | no | seen | seen |
| TYC 7672-666-1 | 11.62 min | 228 | 0.56 | yes, 2026 | second beat | second beat |
| TYC 6732-1021-1 | 11.98 min | 178 | 0.53 | no | seen | seen |
| TYC 2750-286-1 = BD+30 4868 | 10.89 min | 46 | 0.41 | yes, since 1987 | **not seen** | seen |
| TYC 4339-69-1 | 7.39 min | 259 | 0.32 | no | seen | seen |
| TYC 7720-2051-1 | 7.40 min | 203 | 0.31 | no | seen | seen |
| TYC 2219-1183-1 | 9.73 min | 197 | 0.29 | no | second beat | second beat |
| TYC 4251-1111-1 | 8.14 min | 308 | 0.28 | no | seen | seen |
| TYC 4266-1166-1 | 7.77 min | 258 | 0.18 | no | seen | seen |
| TYC 4064-956-1 | 7.01 min | 330 | 0.16 | yes, 2025 | **not seen** | seen |

*"No" means: on none of the lists of odd stars asked on 29 December 2026. "Second beat": the checker saw our beat, but another one was a little stronger. The strength is that of the sector where the beat stands out most, so it is rather too high.*

**Nine of the 11 may beat faster than this.** Pictures every 200 seconds can't tell a beat from its mirror image on the other side of 2.5 thousandths of a hertz. For these nine it may be every 4.6 to 6.4 minutes instead. For TYC 7672-666-1 and TYC 4339-69-1 a faster recording settles it: the times above are right.

**For astronomers:** the same stars with numbers and places. Rates are in thousandths of a hertz (mHz). All beats, their strengths and the TESS sectors stand in `stars-11.csv`.

| Star | Gaia DR3 | RA, Dec (2000) | G | Rate or mirror rate |
|---|---|---|--:|---|
| TYC 8650-994-1 | 6076114976962850688 | 186.86986 -54.38498 | 10.58 | 1.6516 or 3.3484 |
| TYC 9072-1230-1 | 6631353677381096448 | 275.38374 -61.96900 | 11.13 | 1.7949 or 3.2051 |
| TYC 7672-666-1 | 5520986395205934720 | 123.45209 -43.54720 | 11.03 | 1.4339 |
| TYC 6732-1021-1 | 6273253112555779712 | 215.76989 -23.64623 | 11.03 | 1.3913 or 3.6087 |
| TYC 2750-286-1 | 1886560162817247616 | 346.10534 +30.94076 | 9.54 | 1.5311 or 3.4689 |
| TYC 4339-69-1 | 544513930860259968 | 54.96359 +73.19203 | 11.26 | 2.2542 |
| TYC 7720-2051-1 | 5414284740260541696 | 153.58062 -44.70760 | 10.90 | 2.2528 or 2.7472 |
| TYC 2219-1183-1 | 1875448635745830784 | 338.42609 +23.71359 | 11.46 | 1.7127 or 3.2873 |
| TYC 4251-1111-1 | 2195974485907157120 | 316.03706 +62.70077 | 11.50 | 2.0484 or 2.9516 |
| TYC 4266-1166-1 | 2216500753095540352 | 328.35446 +63.21579 | 10.25 | 2.1458 or 2.8542 |
| TYC 4064-956-1 | 475483910810679296 | 62.17026 +61.70248 | 11.55 | 2.3762 or 2.6238 |

Two of them have more evidence in our earlier entry. The ground survey RAVE sees the pattern in TYC 6732-1021-1, too. And TYC 4339-69-1 shows cerium, a rare metal, in infrared light.

## Four of them flicker as they turn

![Left: three narrow peaks at equal steps for each of four stars, on dashed lines. Right: the slow rise and fall of each star's light over two turns.](findings/assets/przybylski-pattern-stars-that-flicker/turning.webp)

*Left: the beats close up. The dashed lines aren't fitted to them. They stand where the turning time from the right side puts them. Right: the star's slow light, folded with one turn. Gray: half-hour means, blue: their middle.*

In a magnetic star the swinging is lined up with the tilted magnet. As the star turns, we see it now from the end, now from the side. That splits one beat into three at equal steps, and the steps tell how long one turn takes. Somebody who had only numbered light curves found such threes in four of the 11, and in none of the eight planted beats they saw.

Dark or bright spots on such a star should come round in the same time. We wrote that forecast down and then looked:

| Star | One turn, from the beats | From the spots | From the spots, second measurer |
|---|--:|--:|--:|
| TYC 4266-1166-1 | 2.86 days | 2.89 | 2.89 |
| TYC 6732-1021-1 | 8.57 days | 8.17 | 4.05, the half |
| TYC 7720-2051-1 | 5.51 days | 5.39 | 5.38 |
| TYC 2219-1183-1 | 2.63 days | 2.62 | 2.62 |

All four fit within 10 in 100. By accident that would happen about once in 100,000 cases, counted with the 262 ordinary stars. The second measurer had no names and used a program of their own. The half of a turning time comes out if a star has two spots on opposite sides.

A fifth star, BD+30 4868 (TYC 2750-286-1), has only two beats. They give 4.63 days, the spots 4.65. Both beats and a turning time of 4.66 days already stood in lbillings-pixel's files, from the same TESS light. One step shows less than two, so we don't count it.

## Every test

| Test | Limit fixed before | Outcome |
|---|---|---|
| Known flickering stars, magnitude 8.3 to 12.9 | 17 of 21 found | 20 |
| Fresh ordinary stars | at most 1 called | 1 of 59 |
| Beats of 0.2 thousandths of the light laid into ordinary stars | 60 in 100 found | 82 |
| More flicker with the pattern than among ordinary stars | by chance below 10 in 1,000 | 0.05 in 1,000 |
| The same among stars alike in brightness and color | by chance below 10 in 1,000 | 0.09 in 1,000 |
| Finds that a check without names sees again | at least 5 | 11, two of them as second beat |
| Finds that are on no list of odd stars we asked | at least 2 | 8 |
| Does the beat sit on the star? | within 1 picture point | 0.1 to 0.8 |
| Five other stars beside each one, same weeks | none has the beat | none |
| BD+30 4868 or its faint neighbor? Second look at the place | 80 in 100 trial beats placed, at most 1 in 100 wrongly | 398 of 400 placed, none wrongly: on the star. A reader's simpler test can't tell |
| TYC 4251-1111-1 or its neighbor? The same test | 80 in 100 trial beats placed, at most 1 in 100 wrongly | 400 of 400 placed, none wrongly: on the star |
| First check without names: 10 planted beats | 7 found | **4: missed** |
| First check: 15 ordinary stars | at most 1 called | none |
| Last check without names, by somebody else: 10 planted beats | 7 found | 8 |
| Last check: 30 ordinary stars | at most 1 called | none |
| The count with only the stars that both checks name alike | by chance below 10 in 1,000 | 3, among stars alike 4: holds, narrowly |
| Turning times, from beats and from spots | at least 3 of 4 agree | 4 |
| Turning times without names: 8 known ones, 5 planted ones | 5 and 4 found | 8 and 4 |

**The first check missed its mark, and that was our fault.** We had planted three of the ten beats so weakly that our own program doesn't see them either. A reader of our plan, who has no part in the study, then allowed one more check, the last one, under a harder condition: the answer has to hold even with only those stars that both checkers named with the same strongest beat. That leaves 7 of 138 against 1 of 262. **It holds, but narrowly:** without any one of four of these seven the limit would have been missed, at 11 in 1,000.

**One star was struck.** TYC 9050-2533-1 passed our rule as the twelfth. But neither checker saw its beat, and it is missing in a faster recording of 2021 that should show it.

**That faster recording,** a picture every two minutes, does show the beats of TYC 7672-666-1 and TYC 4339-69-1, in months our search hadn't used. We found it after our look, so it changes no count.

**One of the seven has a bright neighbor.** TYC 8650-994-1 has a companion 21 arcseconds away, one picture point, and only one magnitude fainter. It is a known wide pair ([Andrews and others 2017](https://arxiv.org/abs/1704.07829)). Our place test can't tell the two apart. So a reader tested it with a rule of their own, written before they loaded the pictures: the beat comes from our star. All 400 trial beats were given to the right one of the two. The answer comes from one of the three sectors (64). The other two alone can't tell. This star is one of the four on which the strictest count hangs.

**The other neighbors.** Within one picture point no neighbor of the other ten adds more than about 2 in 100 of the light. A little farther out, 22.5 arcseconds from TYC 4251-1111-1, stands a star with 8 in 100 of its light. TYC 4251-1111-1 is another of those four, so we made the same test there: the beat comes from our star, clearly in each of the three sectors. All 400 trial beats were given to the right one of the two. The author of this search made that test. The study's reader, an AI agent of the same model, ran the same program again with freshly loaded pictures and got the same numbers. No astronomer has checked it.

## What speaks against it

- **We know of no measured magnetic field** in any of the 11. Ordinary pulsating stars, the delta Scuti stars, can beat almost as fast, and turning splits their beats in nearly the same way. [Balona 2021](https://arxiv.org/abs/2109.02246) argues that there is no sharp line between the two kinds.
- **BD+30 4868 is the weakest case.** Its beat is the faintest, and the first check didn't see it. lbillings-pixel had set it aside: the signal lay 19 ± 9 arcseconds from the star, nearly one picture point, and a neighbor almost 9 magnitudes fainter fits the place as well or better. Our first look had put it 0.2 picture points from the star, with one beat in one sector. So we tested the place again, with both beats, both sectors and a rule written before: the beat comes from the star, not from that neighbor. That test was our own. A reader who ran it again got the same, but a second, simpler test of theirs couldn't tell: the beat lay 2.6 times the scatter from the neighbor, and 3 were needed. lbillings-pixel also saw almost the same beat in another star, TYC 9274-1775-1 (132.30 a day against 132.28), which could mean a fault of the camera. Two things speak against that: the two beats of BD+30 4868 lie one turn of the star apart, and the 262 ordinary stars together show nothing at this rate. Without this star it is 10 of 138. The strictest count doesn't contain it.
- **Two of the 11 may be two stars in one.** Gaia's fit is poor for TYC 9072-1230-1 and TYC 4266-1166-1 (its measure of misfit, RUWE, is 3.3 and 2.9 where up to 1.4 is normal). TYC 2219-1183-1 lies just at the border, with 1.42. A close companion often does that. Then one star could flicker and the other show the pattern.
- **A stronger pattern doesn't mean more flicker.** Of the 60 only two flicker, of the weaker ones nine. The numbers are too small to compare the two.
- **We can't say anything about 121 of the 259 pattern stars.** Others or we had looked at them before, or TESS has too little good light of them.
- **The groups aren't quite alike.** The weaker pattern stars are a little brighter and bluer than the ordinary ones. That is why we also compared like with like.
- **It doesn't make any of them as strange as Przybylski's Star.** The flicker makes it likelier that these are magnetic stars rich in rare metals. It names no metal.

## Who had it before

- **Donald Kurtz** found the first star of this kind in 1978: Przybylski's Star itself, with a beat of 12 minutes (Information Bulletin on Variable Stars 1436).
- **BD+30 4868 = TYC 2750-286-1** has stood in a list of "peculiar stars" since 1987 (Astronomicheskij Tsirkulyar 1515). On 20 December 2026 [lbillings-pixel](https://skydex.org/roap-tess-200s-gaia-ap) posted the same fast signal, 132.28 beats a day, and set it aside: "a neighbouring star fits the signal's position as well or better". The files there hold the second beat, too, and a turning time of 4.66 days. **So the flicker of this star is lbillings-pixel's find.** The entry there has seven flickering stars of its own.
- **TYC 7672-666-1** is a candidate for a magnetic star in [Raymond Flanagan's list](https://doi.org/10.5281/zenodo.25099199) of December 2026. Flanagan had its turning time before us: 5.115 days, from the light of two other surveys, Gaia and ASAS-SN. We find 5.11 days with TESS. The same holds for the struck star: 2.444 days in [another list of Flanagan's](https://doi.org/10.5281/zenodo.25667902), and 2.44 with us.
- **Three turning times stood in a list of 2025.** [Gao and others](https://doi.org/10.3847/1538-4365/ad9dd6) sorted 72,505 variable stars from TESS's two-minute recordings. They have TYC 7672-666-1 with 5.118 days, the struck star with 2.444 and TYC 4339-69-1 with 2.234 (2.23 with us). None of the four that flicker as they turn is on it. All this backs the turning times, not the flicker.
- **TYC 4064-956-1** is one in the list of [Lu and others 2025](https://doi.org/10.3847/1538-3881/adc738).
- **Searches like ours:** [Holdsworth and others 2021](https://arxiv.org/abs/2105.13274) and [2024](https://doi.org/10.1093/mnras/stad3800) in faster recordings of TESS. [Rolo and others 2026](https://arxiv.org/abs/2604.19255) in the same 200-second pictures, among 1,464 magnetic candidates of the telescope LAMOST. Our other eight aren't in the two lists they started from.
- **16 stars were left out before the look,** because others or we had looked at them. Six of these do flicker in our light: four from the papers above, TYC 3634-177-1, found by [Naelis](https://skydex.org/tyc-3634-177-1-przybylski-cousins), and TYC 6568-1590-1 from our earlier entry.
- **The other eight stood on none of the lists of odd stars we asked** on 29 December 2026, nor on the 38 lists that we had asked for our earlier entry on 27 and 28 December. The front of this entry (`known_check`) names them. That isn't the same as unknown.

## How it was done

- **The stars, the light and the exact rule** stand in the README of the files. In short: a star flickers if the same beat stands far above the noise in two stretches of 27 days, sits on the star, and no other star has it in the same weeks. And on this page a star counts only if the last check sees its beat.
- **When.** The rule was fixed on 29 December 2026 at 09:56 UTC, before we opened the light of these stars. The rules of each later check were written before its look.
- **Who checked.** Three measurers without names, each with a program of their own, and a reader who tested the pair. All are AI agents of the same model, so they can share a mistake.

## What would settle it

**One sharp spectrum of each star that also measures how its light is polarized** would show a magnetic field and the metals. The four stars that flicker as they turn are the best to start with. A TESS recording every two minutes or faster would tell the beat from its mirror image.

**Credit.** Light: TESS (NASA/MIT), MIT Quick-Look Pipeline, NASA Ames, through MAST. Star numbers: TESS Input Catalog (Stassun and others 2019). Spectra, places and brightness: ESA/Gaia/DPAC. Names and lists: SIMBAD and VizieR (CDS). Tables, program and pictures CC BY 4.0.

Made with AI agents. No journal has reviewed it.
