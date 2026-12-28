---
id: 23-star-tables-on-a-wrong-clock
name: "23 published star tables run on a wrong clock, about three in 100 of those we could check"
batch_count: 23
short_description: "Times off by half a day or 8 hours put telescopes in daylight. How to read these 23 tables of star brightness right"
claim: "By our reading, 23 tables of star brightness at VizieR carry, wholly or in part, times that are off by half a day (21 tables) or by 8 hours (2). Read as labeled, all or many of these pictures were taken in daylight or twilight. For each table a second proof without the sun shows the shift, too. Of the catalogs that could be judged, right or wrong, that is about 3.3 in 100 (95% range 2.0 to 5.1), or 2.3 (1.2 to 3.9) with only the kinds of second proof that we had planned. The brightness values are not in doubt."
claim_type: correction
kind: correction
uat:
- Astronomy databases
- Light curves
- Time domain astronomy
- Catalogs
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/23-star-tables-on-a-wrong-clock/clocks.webp
  figure_caption: "Height of the sun over the telescope for the 19 tables of the main search. Orange: at the times as labeled. Blue: after the shift. Dot: middle value, line: the middle 90 of 100 times. Gray area: night."
identifiers:
- J/ApJ/756/52
- J/A+A/668/A77
- J/A+A/488/481
- J/A+A/629/A97
- J/A+A/673/A88
- J/A+A/642/A193
- J/A+A/536/A53
- J/ApJ/964/173
- J/ApJ/905/7
- J/A+A/625/A151
- J/A+A/660/A35
- J/A+A/699/A370
- J/AJ/126/197
- J/AJ/154/85
- J/AJ/165/137
- J/AJ/153/96
- J/ApJ/785/37
- J/ApJ/950/14
- J/A+A/707/A80
- J/A+A/695/A42
- J/ApJ/819/35
- J/other/RAA/9.1035
- J/AJ/155/31
summary_rows:
- label: Tables with a wrong clock
  value: "23, wholly or in part"
  dim: "21 by half a day, 2 by 8 hours; each with a second proof without the sun"
- label: Share
  value: "3.3 in 100 (2.0 to 5.1)"
  dim: "19 wrong ones beside 734 right ones, of 910 catalogs whose telescope we know"
- label: Share with only the planned kinds of second proof
  value: "2.3 in 100 (1.2 to 3.9)"
  dim: "observatories' lists of pictures and alerts were added after the plan"
- label: Where the mistake stands
  value: "5 only in VizieR's label, 5 in the paper itself"
  dim: "for the other 13 we can't say"
- label: Couldn't be judged
  value: "953 of 1,863 catalogs"
  dim: "telescope not known, or the times are averages or whole days"
- label: Not named
  value: "10 more look wrong"
  dim: "they have no second proof"
reproduce:
  command: python3 findings/code/23-star-tables-on-a-wrong-clock/sun_check.py
  files:
  - path: findings/code/23-star-tables-on-a-wrong-clock/tables.csv
    label: "The 23 tables: rows, label, correction in hours, second proof, link"
  - path: findings/code/23-star-tables-on-a-wrong-clock/sun_check.py
    label: Checks the clock of your own table by the sun; without a file it recomputes the numbers here
  - path: findings/code/23-star-tables-on-a-wrong-clock/times.csv
    label: "2,262 times from the 23 tables with the place of the telescope"
  - path: findings/code/23-star-tables-on-a-wrong-clock/README.md
    label: Columns, an example, and what the program doesn't recompute
  repo: null
  data_inputs: "Time columns of 1,863 catalogs at VizieR (CDS), loaded on 28 December 2026; open versions of the papers at arXiv."
credit:
  observed_by: "The authors of the 23 tables, named at each link"
  measured_by: "The authors of the tables. VizieR (CDS, Strasbourg) keeps them open for everybody"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "VizieR, tables of star brightness from journals"
  release: "As served on 28 December 2026"
  usage_rules: "Public tables, please cite VizieR (doi:10.26093/cds/vizier) and the authors of each table. Our list and program: CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "Skydex, all entries and their follow-ups (copy of 28 December 2026, 11:35 UTC)"
  - "DataCite with Zenodo, ten searches on 28 December 2026"
  - "arXiv and web search"
  - "The catalogs' own notes at VizieR"
  result: "We found no earlier check of many brightness tables by the height of the sun. The same mix-up was found before in single cases: Socia and others (arXiv:1809.02771) showed it in one early measurement of the star pair KIC 9832227, and L. A. Molnar told them that the star wasn't above the horizon at the published time. On Skydex, exoplanet-archive-default-transit-times-wrong-clock (Wentao Li, Samir Mohammad and Mithil Salunkhe, 25 December 2026) names five planets with transit times half a day off. Eastman and others (arXiv:1005.4415) describe unclear time labels at the level of a minute. We haven't looked for later corrections to the 23 papers."
reported_to: "not yet"
---

## Plain-language summary

**Of 100 published tables of star brightness that we could check, about three run on a wrong clock.** Telescopes take pictures of stars at night. In 23 tables the listed times put them in daylight, for all rows or for a part of them. By our reading the times are off by half a day, in two tables by 8 hours. A second proof without the sun shows each shift, too. The list below says how to read the real time.

**The brightness values are not in doubt.** We could find this only because the authors and VizieR, the large public collection of such tables, keep them open for everybody. Thank you for that. Such a slip is easy to make and hard to see. We have written to nobody (as of 28 December 2026), so the authors haven't had a chance to answer.

**Limits.** Half of the 1,863 catalogs couldn't be judged. Seven of the 23 rest on an observatory's list of pictures or alerts alone, a kind of proof that we allowed only after the plan was fixed. Without those the share is 2.3 in 100, not 3.3. Two tables (M5 and S5 0716+714) lie at the edge of a mark. In five tables rows of other telescopes look off, too (² in the list). Ten more tables look wrong, but have no second proof. We don't name them.

## The mix-up

Astronomers count days in two ways. The **Julian date** (JD, or HJD when it is corrected for the Earth's way around the sun) changes at noon, the **modified Julian date** (MJD) at midnight. If the one is written under the name of the other, the time is off by exactly half a day, and the numbers still look normal. The two cases of 8 hours come from telescopes in China, where clocks run 8 hours ahead of world time.

For a star that changes over a year half a day is nothing. For one that pulses every few hours it moves the peaks.

## How to read the 23 tables

**The sun alone doesn't tell the direction.** Half a day earlier it was night, too. Whether to add or to take off comes from the second proof in each row. We checked all 23 directions once more against these proofs, and all fit. Read as the list says, 97 to 100 of 100 times lie at night.

| Table at VizieR | Object | Rows that are off | Label says | Real time | Second proof |
|---|---|---|---|---|---|
| [J/ApJ/756/52](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/756/52) | quasar J0158-4325 | all | HJD-2450000 | JD = number + 2,450,000.5 | same numbers in J/A+A/668/A77, whose paper names the clock |
| [J/A+A/668/A77](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/668/A77) | quasar J0158-4325 | tables 1, 2 | HJD-2400000 | JD = number + 2,400,000.5 | figures of its paper |
| [J/A+A/488/481](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/488/481) | quasar J2033-4723 | telescope Euler | Julian date | add 0.5 day | the same nights in J/A+A/629/A97 |
| [J/A+A/629/A97](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/629/A97) ¹ | quasar J2033-4723 | tables 2 to 5 | HJD-2400000 | JD = number + 2,400,000.5 | figures of its paper; a table of another team |
| [J/A+A/673/A88](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/673/A88) ¹ | quasar J2033-4723, difference of two images | table 9 | HJD-2400000 | JD = number + 2,400,000.5 | numbers taken from J/A+A/629/A97 |
| [J/A+A/642/A193](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/642/A193) ¹ | four lensed quasars | tables 2 to 5 | HJD-2400000 | JD = number + 2,400,000.5 | figures of its paper |
| [J/A+A/536/A53](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/536/A53) ² | quasar HE 0435-1223 | telescope SMARTS | Julian Date | take off 0.5 day | 132 of 143 nights half a day earlier in J/ApJ/789/125 |
| [J/ApJ/964/173](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/964/173) ² | quasar J1650+4251 | telescope Maidanak | HJD-2450000 | JD = number + 2,450,000.5 | 13 of the nights 0.500 days later in a paper of 2007 |
| [J/ApJ/905/7](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/905/7) ² | quasars Q0957+561, SBS 0909+532 | observatories lrt, teide | HJD-2450000 | add 0.5 day | the same numbers in J/A+A/616/A118 under another label |
| [J/A+A/625/A151](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/625/A151) | stars near the Galactic Center | all | HJD-2400000 | JD = number + 2,400,000.5 | ESO's list of pictures: 97 of 100 times, as labeled 0 |
| [J/A+A/660/A35](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/660/A35) ¹ | red giants near the Galactic Center | all | HJD-2400000 | JD = number + 2,400,000.5, not corrected for the Earth's way around the sun | ESO's list of pictures: 67 of 67 times, as labeled 0 |
| [J/A+A/699/A370](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/699/A370) | pulsating stars, Magellanic Clouds | all | HJD-2400000 | JD = number + 2,400,000.5, not corrected for the Earth's way around the sun | five rows printed in the paper; the rhythm of 186 stars |
| [J/AJ/126/197](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/126/197) | dwarf galaxy Carina | all | HJD | add 0.5 day | ESO's list of pictures, night of 7 January 2000 |
| [J/AJ/154/85](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/154/85) | star cluster M5 | all | MJD | take off 0.5 day | the paper's own list of nights; the observatory's list: 105 of 117 times |
| [J/AJ/165/137](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/165/137) | red giants in the galaxy M33 | 2003 to 2005 | MJD | take off 0.5 day | the telescope's list of pictures: 99 of 100 times, as labeled 0 |
| [J/AJ/153/96](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/153/96) | pulsating star UY Cam | table 3, reference 19 | HJD-2400000.5 | JD = number + 2,400,000 | five brightest moments printed in the source paper |
| [J/ApJ/785/37](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/785/37) ² | supernova 2010mb | telescope P48 | MJD | take off 0.5 day | the survey's list of pictures: 13 of 14 times |
| [J/ApJ/950/14](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/950/14) | supernova 2021krf | telescopes "LCO" | MJD | take off 0.5 day | the observatory's list of pictures: 117 of 117 times, as labeled 0 |
| [J/A+A/707/A80](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/707/A80) | supernova 2024hpj | telescope ZTF (all but 8 of 284 times) | MJD | take off 0.5 day | the camera's own alerts: 51 of 54 times, as labeled 0 |
| [J/A+A/695/A42](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/695/A42) ² | outburst of 2008 in NGC 300 | table B.1, telescope PROMPT | MJD | take off 0.5 day | 36 of 48 nights half a day earlier in the paper's next table |
| [J/ApJ/819/35](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJ/819/35) | short-lived lights | Canada-France-Hawaii Telescope | HJD | add 0.5 day | head of the table and figures in the paper |
| [J/other/RAA/9.1035](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/other/RAA/9.1035) | eclipsing star 1RXS J201607.0+251645 | all | HJD | add 8 hours | the star's eclipses in another survey |
| [J/AJ/155/31](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/155/31) | galaxy S5 0716+714 | up to January 2008 | MJD | take off 8 hours | the date printed in each row; the paper's own list of nights |

*"Number" is what stands in the table. "Add" and "take off" change the time that the label gives. ¹ Not part of the share. ² Rows of other telescopes in the same table look off, too, but we have no second proof for those. Please check them before you use them.*

One more table, not among the 23, had led us to the question: the supernovae of the Lick Observatory, [J/ApJS/190/418](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJS/190/418), table 6. The label says Julian date. By our reading, add 0.5 day. As labeled 3 of 100 times lie at night. The direction comes from the light of the same supernovae in other surveys.

The same list with exact labels and a correction in hours for programs is in `tables.csv`.

**Where the mistake stands,** as far as open versions of the papers show it. In five cases the paper is right and only the label at VizieR isn't (J/A+A/668/A77, 629/A97, 642/A193, 699/A370, J/ApJ/819/35). In five the paper has it itself (J/A+A/488/481, 695/A42, 707/A80, J/ApJ/905/7, J/AJ/153/96). For the other 13 we can't say. In many tables only some telescopes are off while others in the same column are right. Our guess is that data of several teams were put together there. Nine of the 23 hold quasars seen through a gravitational lens, and several of those took over numbers from older tables.

## Check your own table

The program `sun_check.py` needs Python 3 and nothing else. Give it a table, the time column, what the label says and the place of the telescope:

`python3 sun_check.py mytable.csv --column HJD --add 2400000 --lon -70.73 --lat -29.26`

It prints how many of 100 times lie at night, as labeled and at each shift up to 14 hours either way. If fewer than half do as labeled and nearly all do after 12 hours, look again. **It gives a suspicion, not a proof, and not the direction.** The place may be wrong, or the rows may come from several telescopes.

## How we found them

From VizieR's list of columns we took 1,863 catalogs from journals with a brightness, a time in days and at least 30 rows, without satellites. 241 were for practice, 1,622 for the main search. Its rules were fixed before its times were loaded. A table counts as suspicious if fewer than half of the times lie at night as labeled and at least 95 in 100 after one fixed shift. "Night" means that the sun is more than 6 degrees below the horizon.

Two agents with no part in the search read 54 papers without knowing which tables were suspicious. A table is named only if they and the author agree and a second proof exists. In the practice part there was one such reader, who had seen the author's opinion.

| Test | Asked | Outcome |
|---|---|---|
| Known answer: the Lick Observatory's supernova table J/ApJS/190/418, whose half day we had found by chance before (not one of the 23) | found | Passed |
| Right tables moved by half a day on purpose | at least 70 in 100 noticed | Passed: 75 |
| Right catalogs for a share | at least 300 | Passed: 632 |
| Prediction, written before any time was loaded | 1 to 5 in 100 | 3.1 in the main search |
| 24 suspicious catalogs that the author had put aside as harmless, read again by others | no mark set | **Three of them had a wrong clock after all** |

| Part | Known telescope | Right | Wrong clock | Share, corrected for what the test misses |
|---|--:|--:|--:|---|
| Practice | 124 | 102 | 4 | 4.7 in 100 (1.3 to 11.4) |
| Main search | 786 | 632 | 15 | 3.1 in 100 (1.7 to 5.0) |
| Both | 910 | 734 | 19 | **3.3 in 100 (2.0 to 5.1)** |

The share is wrong clocks against wrong plus right ones. The other 157 of the 910 catalogs were neither. Divided by all 910 it is at least 2.1 in 100 (1.3 to 3.2). The ranges hold the true value in 95 of 100 cases. Four of the 23 tables aren't in the share. For three the program didn't know the telescope. In the fourth, J/A+A/629/A97, the label contradicts its own paper.

## What speaks against it

- **Half of the catalogs can't be judged,** 953 of 1,863. The share may be different there.
- **We widened the second proof after the plan was fixed.** The plan named printed nights, figures, other tables of the same star and eclipses. Observatories' own lists of pictures and alerts came later, and seven of the 23 rest on such a list alone. With only the planned kinds the share is 2.3 in 100 (1.2 to 3.9).
- **Three of the 15 came to light by luck.** The program had pointed at other rows of the same catalogs. Without them the main search gives 2.5 in 100 (1.3 to 4.3).
- **Two tables lie at the edge of a mark.** To be named, a table may have at most 10 in 100 times at night as labeled. For the star cluster M5 it is 7 at the rough place that the program used and 10.2 at the exact one. There the paper's own list of nights decides. For S5 0716+714 it is about half of all rows, because 8 hours move only a part out of the night. There the dates printed in the rows decide: 245 of 609 don't agree with the listed time, and all do after 8 hours are taken off.
- **For the galaxy Carina the proof is thin.** The observatory's list has gaps. In the one complete night all 30 times follow the pictures with a scatter of 2.9 minutes. Of 1,000 invented nights only one gets below 5.4.
- **The tables are not independent.** Several come from the same teams and share data, so the true uncertainty is larger than the ranges say.
- **We see only shifts that turn night into day.** Errors of minutes, of an hour or of whole days stay hidden. We loaded at most four tables of a catalog and 20,000 rows of a table. Others may be off, too.
- We read VizieR's copy and open versions of the papers, not the journals' files. All our agents are the same AI model, and no astronomer has checked this.

## Who saw such things before

- **Socia and others 2018** showed what half a day can do. Two stars were predicted to merge in 2022. [They found](https://arxiv.org/abs/1809.02771) that one early measurement behind the forecast was probably off, partly through the half day between JD and MJD. L. A. Molnar pointed out to them that the pair wasn't above the horizon at the published time. That is the idea of our check, for one star.
- **Eastman and others 2010** [describe](https://arxiv.org/abs/1005.4415) how unclear time labels cost up to a minute.
- **On Skydex** Wentao Li, Samir Mohammad and Mithil Salunkhe [checked transit times of planets](https://skydex.org/exoplanet-archive-default-transit-times-wrong-clock). Their main result is that about 800 of 4,222 listed times run a minute early. They also named five that are half a day off through the same mix-up.
- We found no earlier check of many brightness tables by the sun.

Relatives of this entry, with old photographs instead of tables: [seven plate cameras](https://skydex.org/seven-plate-cameras-wrong-times) and [the plate archive APPLAUSE](https://skydex.org/applause-plate-archive-wrong-times).

## What would settle it

The observing logs. One night with a known time of day is enough for each table. If the picture was taken when the table says, we are wrong. The authors can probably tell at a glance.

**Credit.** The tables are the work of their authors, open at [VizieR](https://vizier.cds.unistra.fr), CDS, Strasbourg ([doi:10.26093/cds/vizier](https://doi.org/10.26093/cds/vizier)). Lists of pictures: ESO, NOIRLab, Las Cumbres Observatory, Canadian Astronomy Data Centre, NASA/IPAC (Palomar Transient Factory). Alerts: ZTF through ALeRCE. Rhythms of stars: OGLE (Soszyński and others 2015, 2017), ASAS-3 (Pojmański 2002). List, program and picture CC BY 4.0.

Made with AI agents. No journal has reviewed it.
