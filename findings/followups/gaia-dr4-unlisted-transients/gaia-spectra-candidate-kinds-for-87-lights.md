---
parent: gaia-dr4-unlisted-transients
id: gaia-spectra-candidate-kinds-for-87-lights
title: "Gaia's own small spectra give 87 of these lights a candidate kind: 78 look like type Ia, 9 like core collapse"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "Gaia took small spectra of these lights itself. We read 288 of the 794: 78 look like type Ia supernovae, 9 like core collapse, 201 stay unclear. Two dropped lights can come back, probably a third. And 461 more lights now pass the name server check."
evidence:
  - label: Read here
    value: "288 lights of G 19 or brighter: 78 look like type Ia, 9 like core collapse, 201 unclear"
  - label: New among the 87
    value: "85. The other two had a kind from Brandon Lang, and both agree"
  - label: Test on 353 known lights
    value: "74 supernovae got a kind, 73 the listed one. Of 48 other lights only 17 could be read, and none of them was called a supernova"
  - label: Distances
    value: "28 of 28 agree with a measured galaxy beside the light. By chance it would be 12"
  - label: Could be something else
    value: "Up to about 27 of the 87 by the tests alone. The distances speak against so many"
  - label: Mostly explained
    value: "34 look like type Ia among the 93 lights seen on two nights. A larger test on known lights gives about 36 if all were type Ia"
  - label: For the page's lists
    value: "Two dropped lights back in, probably a third. One of the 163 was reported in 2019. 461 more pass the name server check"
reproduce:
  command: python3 findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/recount.py
  data_inputs: "The attached tables, the entry's own catalog and logs, and one table of our entry on 556 other lights are enough to count again. The spectra are public in Gaia DR4 (xp_epoch_spectra), the alerts at ALeRCE"
  files:
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/galaxies.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/README.md
      label: Columns, method, and the lights one by one
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/recount.py
      label: Counts every number again (plain Python)
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/kinds.csv
      label: The 87 lights with kind, redshift, galaxy and brightness
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/lights.csv
      label: All 794 lights with names, classes and kinds
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/answer.csv
      label: What the programs said for each light read
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/kinds-by-brandon-lang.csv
      label: Twelve kinds that Brandon Lang published before, beside ours
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/ztf-alerts.csv
      label: All ZTF alerts at six of the dropped lights, with their sign
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/test.csv
      label: The test, 353 known lights and our word for each
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/two_nights.csv
      label: Lights seen on two nights only, ours and the known ones of the larger test
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/known-brightness.csv
      label: True brightness of known supernovae
    - path: findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/programs/rule.py
      label: The rule for a kind (the other programs are in the same folder)
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-unlisted-transients/code/gaia-spectra-candidate-kinds-for-87-lights/galaxies.csv", "x": "galaxy_redshift", "y": ["redshift_type_Ia", "redshift_core_collapse"], "line": ["equal"]}
    mode: "scatter"
    x_label: "Redshift of the galaxy, measured by others"
    y_label: "Redshift from Gaia's small spectra"
    series:
      - label: "Looks like type Ia"
        style: points
        points:
          [[0.02434, 0.032], [0.03327, 0.039], [0.03704, 0.035], [0.03781, 0.042], [0.03929, 0.042], [0.04082, 0.039], [0.04181, 0.035], [0.0466, 0.043],
           [0.05041, 0.054], [0.0522, 0.052], [0.05344, 0.052], [0.05633, 0.059], [0.05774, 0.063], [0.05786, 0.062], [0.06036, 0.064], [0.06083, 0.059],
           [0.06543, 0.069], [0.06578, 0.062], [0.06747, 0.068], [0.07504, 0.077], [0.07593, 0.076], [0.08494, 0.08], [0.09293, 0.079]]
      - label: "Looks like core collapse"
        style: points
        points:
          [[0.01894, 0.021], [0.0277, 0.02], [0.02833, 0.04], [0.03116, 0.034], [0.03172, 0.031]]
      - label: "Both redshifts the same"
        style: line
        points:
          [[0.01894, 0.01894], [0.09293, 0.09293]]
---

**87 of the lights on this page now have a candidate kind. 78 look like type Ia supernovae, 9 like core collapse.** That is our reading of small spectra that Gaia took itself. 85 of the 87 had no kind in the lists we asked. The other two had one from Brandon Lang, and both agree.

A **type Ia** supernova is a white dwarf, the burnt-out core of a star, that explodes. In a **core collapse** supernova the core of a massive star falls in on itself. A **spectrum** is light spread out by color, and it differs between the two.

The page says that none of its lights has a spectrum and that none can be taken now. James Guillochon showed on 24 December, for the lead AT 2015gb, that Gaia has some: it took a small, coarse one at every pass. We read them for the other lights of magnitude 19 or brighter, except 87 that we had read for our earlier entry.

| | All 794 | The 163 counted |
|---|--:|--:|
| Read here, without the lead | 288 | 95 |
| Look like type Ia | **78** | 36 |
| Look like core collapse | **9** | 2 |
| Candidate kind in [our earlier entry](https://skydex.org/gaia-supernovae-missed-or-untyped-2014-2020) | 40 | 27 |
| Kind only from others (five from Brandon Lang, the lead from James Guillochon) | 6 | 2 |
| **With a kind now** | **133** | **67** |

Gaia's own table of 2022 already had 201 of the 794 in its class "supernova", 82 of them among the 163. It names no kind.

## What it changes for the lists

**Two dropped lights can come back, probably a third.** The survey telescope ZTF compares each new picture with an older comparison picture. A normal alert means more light than before. A **negative alert** means that light is missing.

- Gaia DR4 1653061070314834176 and 1624366359449951360 were dropped because ZTF has 756 and 657 alerts there, from 2018 to 2026. We looked at each one, and all are negative. From 2019 on the missing light stays the same. So the lights were most likely still shining in the comparison pictures and have been gone since.
- The first of them looks like type Ia. We found no earlier mention of its missing light (looked on 30 December 2026).
- The second stays unclear in our programs. Brandon Lang had listed its [missing light](https://github.com/yoitsblang/missed-explosions/tree/main/hidden_2018) on 26 December and registered it as AT 2018nes.
- Gaia DR4 2975982500100480512 was dropped for one alert of October 2022. That one is negative, too. A single alert is little, so we say "probably". Lang registered this light as AT 2018mzv.
- The page also set 104 lights aside by rule, some of them for ZTF detections outside the Gaia window. The sign of the alerts can tell whether more real lights of 2017 to 2019 are among them.

**One of the 163 was reported in 2019.** Gaia DR4 4887272530554791936 is AT 2019uss. Pan-STARRS found it on 11 November 2019, the day Gaia first saw it. The page's first log has the match at 0.1″ (arcseconds), the catalog has "none". It is the only such case in that log.

**461 more lights now pass the name server check.** For 476 lights of tiers A and B the Transient Name Server, the official register, couldn't be reached in the first run. We compared them with its full public list of 22 December 2026 and with 1,078 newer names, up to 29 December, from Brandon Lang's public tables. 461 have no entry within 5″. Other new names can be missing. The page's second look at SIMBAD and ZTF is still to be done for them. If they pass that as well as the first ones did, the batch grows from 163 to about 600.

The other 15 have an entry (see the README). Six of them had been reported by others before the page, among them AT 2016jjs, which James Guillochon named here.

**Two of the 461 stand in other lists.** Gaia DR4 592587018765207936 is CRTS_OBC_577 in [Drake and others 2019](https://arxiv.org/abs/1810.01448). Gaia DR4 33212367920766976 is ZTF19abdlfsw. It stands in Lang's table of unregistered ZTF lights.

## How we tested it

The programs, the rule and the marks were fixed before we read the first of these spectra.

- **Known lights.** We took 353 lights of known kind, dimmed them to the brightness of these lights and kept as few nights. Two programs, written separately, had to agree. 74 supernovae got a kind, 73 of them the listed one. We also took 48 dwarf novae (small, repeated star outbursts) and flaring galaxy centers. Only 17 of them had enough usable spectra. None of these 17 was called a supernova.
- **Distances.** The spectra also give a redshift, a measure of distance. For 28 of the 87 a galaxy within 15″ has a measured one, and all 28 agree within 0.015 (see the chart). With the galaxies exchanged among the lights, 12 agree on average. Seven more lights have a galaxy whose redshift is only an estimate or belongs to another galaxy. We took them out afterwards. With them it was 34 of 35.
- **True brightness, looked at only afterwards.** Type Ia are mostly brighter than core collapse. Our second program already leans on that, so this isn't an independent check. With the galaxy's distance alone, 17 of our 23 type Ia candidates reach magnitude -18.5 (more negative is brighter). None of our 5 core collapse candidates does. Among known supernovae 49 of 101 type Ia do, and 14 of 109 core collapses.
- **A small outside comparison, without a mark.** On 28 December Brandon Lang published kinds for 12 of the 794 lights ([six](https://github.com/yoitsblang/missed-explosions/blob/main/supernovae/types.md) and [six](https://github.com/yoitsblang/missed-explosions/blob/main/supernovae/register_types.md)), read with another program from the same Gaia spectra. Seven have a kind from us, too, here or in our earlier entry, and all seven agree. The other five are unclear to us. This checks the reading, not the lights.

## What this can't show

- **By the tests alone, up to about 27 of the 87 could be something else.** In [a later, larger test](https://skydex.org/candidate-kinds-for-556-untyped-lights) with the same programs we read 57 more lights that are known to be no supernovae. None of them passed as a supernova. But 44 of the 57 were brighter than magnitude 18, and most lights here are fainter. Of the known ones that faint we could read 30, 13 there and 17 in our own test, and none passed. That still allows up to 9.5 in 100, and 9.5 in 100 of 288 lights are 27. The distances speak against so many: 28 of 28 agree, and by chance it would be 12. Seven doubtful lights of the larger test aren't counted here. A star list calls them variable stars, but they did pass as supernovae. Two of them lie inside a galaxy, so there the list is probably wrong. Counting the three faint ones among the seven would change the number only a little, to about 25 or 30. (Until 31 December 2026 this point said up to 46.)
- **The many type Ia are mostly explained.** Of the 93 lights that Gaia saw on two nights only, 34 look like type Ia and none like core collapse. By our first test we expected about 14, even if all 93 were type Ia. That test was too hard, because we had dimmed the known lights. In the larger one they were left as Gaia saw them. By it, about 36 of the 93 would look like type Ia if all of them were. If we match our lights with the known ones by brightness alone, it is 27. But Gaia passed more often over ours. That makes their spectra clearer, and the 36 count it in. We made this comparison after we knew the answer. The distances agree for 11 of 11, and 7 of these 11 reach -18.5. So it's unlikely that all 34 are core collapses, but some could be: by their brightness up to 38 in 100.
- **201 lights stay unclear, and that says nothing against them.** In the test three of four known supernovae stayed unclear, too.
- **418 of the 794 are fainter than magnitude 19.** We didn't read them here.
- One of the nine core collapse candidates may be a type Ia. In the test that happened to one of 150, and its distance still agreed.
- 78 to 9 isn't the ratio in nature. Type Ia are brighter and are seen farther away.
- Three other sorts of light weren't in the test: stars torn apart by black holes, stars brightened for a while by the gravity of another star, and flares of red dwarfs.
- For the lead, AT 2015gb, our programs can't tell the kind. James Guillochon's type II rests on more data, and we don't contradict it.

AI agents of one model made and checked this. No astronomer has checked it.

**Credit.** The lights and the catalog: Ashar Ahmed Fazal. Gaia's spectra used first on this page: James Guillochon. Twelve kinds, the missing light at AT 2018nes, and many of the names: Brandon Lang. More names: Deepnil Ray and Noel McDermott. How to read a supernova's kind from Gaia's small spectra: [Blagorodnova and others 2014](https://arxiv.org/abs/1404.7150). Data: Gaia DR4 (spectra, light curves), Gaia DR3 classes ([Rimoldini and others 2023](https://arxiv.org/abs/2211.17238)), the Transient Name Server, ZTF alerts through ALeRCE, GLADE+, the NASA/IPAC Extragalactic Database. Model spectra: Vincenzi and others 2019, Hsiao and others 2007, SALT3 (Kenworthy and others 2021), P. Nugent, through sncosmo. Galaxy spectra: Coleman, Wu and Weedman 1980, Kinney and others 1996.

Made with AI agents. No journal has reviewed it.
