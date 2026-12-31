---
id: gaia-supernovae-missed-or-untyped-2014-2020
name: "How many supernovae the public lists missed, 2014 to 2020"
short_description: "Of 100 supernovae that Gaia recognized, 20 stood in no list by the end of 2020. Most gaps are from 2014 and 2015."
claim: "Of 100 supernovae that Gaia recognized from July 2014 to January 2020 down to magnitude 19, about 20 (95% range 17 to 23) stood in none of the public lists we checked by the end of 2020, not even among Gaia's own alerts: 53 in 2014 and 2015, about 3 from 2017 on. The count rests on 2,466 lights, 553 of them in no list. At least 802 of the reported ones had no type in the big lists by 22 December 2026; two programs that read Gaia's small spectra give 383 of them a candidate type: 263 Ia, 120 core collapse."
claim_type: measurement
kind: supernova-population
uat:
- Supernovae
- Type Ia supernovae
- Core-collapse supernovae
- Sky surveys
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-26'
status: candidate
viewer: data-plot
images:
  cutout: null
  figure: findings/assets/gaia-supernovae-missed-or-untyped-2014-2020/share-by-year.webp
  figure_caption: "Of 100 supernovae that Gaia recognized: in no list, only in Gaia's own alerts, or seen by other telescopes."
summary_rows:
- label: In no list by the end of 2020
  value: "20 of 100 (17 to 23)"
  dim: "down to magnitude 19, July 2014 to January 2020"
- label: By year
  value: "53, 19, 3, 3 of 100"
  dim: "2014 and 2015; 2016; 2017; 2018 to January 2020"
- label: No other telescope than Gaia
  value: "41 of 100 (38 to 44)"
  dim: "the 20 and 21 more that only Gaia's own alerts have"
- label: Rests on
  value: "553 lights in no list, 1,913 reported ones"
  dim: "about 2,170 of them supernovae"
- label: Reported but without a type
  value: "383 of 802 now have a candidate type"
  dim: "263 type Ia, 120 core collapse, 419 without a clear type"
- label: Not known
  value: "how many supernovae Gaia itself missed"
  dim: "dust, bright galaxy centers, lights gone within days; see the follow-up on three ways to lose a supernova"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year (middle of each period)"
    y_label: "Of 100 supernovae that Gaia recognized"
    y_min: 0
    y_max: 100
    legend_pos: top-left
    series:
    - label: "In no list by the end of 2020"
      color: "#d55e00"
      style: line
      points:
      - [2015.25, 53]
      - [2016.50, 19]
      - [2017.50, 3]
      - [2019.00, 3]
    - label: "Only in Gaia's own alerts"
      color: "#e69f00"
      style: line
      points:
      - [2015.25, 3]
      - [2016.50, 29]
      - [2017.50, 44]
      - [2019.00, 19]
    - label: "Other telescopes"
      color: "#0072b2"
      style: line
      points:
      - [2015.25, 44]
      - [2016.50, 52]
      - [2017.50, 53]
      - [2019.00, 78]
reproduce:
  command: python3 findings/code/gaia-supernovae-missed-or-untyped-2014-2020/numbers.py
  files:
  - path: findings/code/gaia-supernovae-missed-or-untyped-2014-2020/numbers.py
    label: Counts the shares and groups quoted here again (without the ranges)
  - path: findings/code/gaia-supernovae-missed-or-untyped-2014-2020/lights.csv
    label: "All 3,027 lights: brightness, year, who reported it, kind"
  - path: findings/code/gaia-supernovae-missed-or-untyped-2014-2020/beside-another.csv
    label: "35 of the lights with another light beside them, and the nine types taken out because they belong to that other light"
  - path: findings/code/gaia-supernovae-missed-or-untyped-2014-2020/known_lights.csv
    label: "357 lights of known kind and the word our method gives them"
  - path: findings/code/gaia-supernovae-missed-or-untyped-2014-2020/known-since.csv
    label: "Names given after 22 December 2026, and Brandon Lang's list and types for the same lights"
  - path: findings/code/gaia-supernovae-missed-or-untyped-2014-2020/README.md
    label: Columns, origin of the numbers, credits
  repo: null
  data_inputs: "Gaia DR4 (ESA): the class 'supernova', light curves and the small spectra of every pass (xp_epoch_spectra), by source number."
credit:
  observed_by: "ESA Gaia (DPAC)"
  found_by: "Gaia's own program found the lights and called them supernovae. The count and the types: @emrgnt-cmplxty"
data:
  survey: "Gaia DR4; public lists of reported lights as named under known_check"
  release: "Gaia DR4 (December 2026)"
  usage_rules: "Public archive data. This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. It used the NASA/IPAC Extragalactic Database (NED), operated by the California Institute of Technology and funded by NASA. Our tables and the figure: CC BY 4.0."
known_check:
  date: '2026-12-27'
  sources:
  - "eleven public lists, among them: Transient Name Server (complete list of 22 December 2026), Gaia's alerts, David Bishop's supernova pages, ASAS-SN, ZTF, SIMBAD (copy of April 2026)"
  - "Open Supernova Catalog (72,145 entries)"
  - "about 2,000 published lists at VizieR"
  - "papers on how complete single surveys are"
  - "Skydex, all texts and tables (copy of 27 December 2026, 21:34 UTC), by Gaia number and by place"
  - "Zenodo, searched by subject through DataCite on 27 December 2026"
  - "Brandon Lang's collection missed-explosions on GitHub (29 December 2026)"
  result: "We know of no such number for all telescopes and all galaxies together. Brandon Lang's collection (GitHub, 25 December 2026) has one for large galaxies: nobody had announced 108 of 978 explosions down to magnitude 19. Its list of 211 probable supernovae has 98 of the 553, and its types of 28 December cover 173 of the 802. Single surveys measured themselves: ASAS-SN was nearly complete down to magnitude 16.7 in 2018 to 2020 (arXiv:2210.06492), Gaia's alerts caught 46 in 100 of the known supernovae (arXiv:2106.01394). 364 of the 553 already stood in Gaia's own class 'supernova' of June 2022 (arXiv:2211.17238). On Skydex, gaia-dr4-unlisted-transients has 794 unlisted Gaia lights, 88 of the 553 among them, and 59 more stand in the larger table behind it; it gives no share. Derek Gathright's two entries of 23 December 2026 (decam-archival-supernova-candidates and its second part) have 364 candidates from DECam pictures of 2013 to 2019; one of the 553, Gaia DR4 6510450378059469056, is in the table of the second one, which leaves it out of its count because Fazal had it. Mauri de Souza Meneguzzo's catalogue of 26 December 2026 (doi 10.5281/zenodo.25661024, 3,597 lights from Gaia's light curves, a separate search) has 22 of the 553, 16 of them as supernova candidates, and none of the 802; it gives no kinds and no share. Haden Wasserbaech's Skydex entry gaia-alerts-late-hydrogen has 29 of the 802, and the table of a calcium test in Wasserbaech's entry gaia16azv has 197 of them, without types. Paul Barbaste's entry hermes-fashi-j050141 names one of the 802, Gaia17bwp. Erwan Tous put a dated list of 34 supernovae missing from the Transient Name Server on Zenodo on 27 December 2026 (doi 10.5281/zenodo.25680527); its files are closed, so we couldn't compare."
reported_to: "not yet"
---

**Who was first.** Gaia's own program found these lights, and 364 of the 553 that stood in no list by the end of 2020 were already in its class "supernova" of June 2022 ([Rimoldini and others 2023](https://arxiv.org/abs/2211.17238)). Four other people published lists of possible supernovae that the public lists lacked. Only Brandon Lang gives a share, for large galaxies:

- Ashar Ahmed Fazal on 11 December 2026: [unlisted Gaia lights](https://skydex.org/gaia-dr4-unlisted-transients). 88 of the 553 are among them, 59 more in the larger table behind that entry.
- Derek Gathright on 23 December 2026: [100](https://skydex.org/decam-archival-supernova-candidates) and [264](https://skydex.org/decam-archival-supernova-candidates-2) lights in public pictures of the camera DECam, some with a likely kind. That is a search with another telescope. One of the 553 shows there, too; it was already in Fazal's list.
- Brandon Lang on 25 December 2026, a day before this entry: [211 probable supernovae](https://github.com/yoitsblang/missed-explosions/tree/main/supernovae) from the same Gaia data, found separately. 98 of the 553 are among them. Lang also counted explosions in large galaxies: nobody had announced 108 of 978 down to magnitude 19, and near a galaxy's center the odds of being missed were about five times as high. That is another choice of galaxies and lights than ours, so the two shares can't be compared directly. We learned of this only on 29 December.
- Mauri de Souza Meneguzzo on 26 December 2026: [3,597 short-lived lights](https://doi.org/10.5281/zenodo.25661024), found in a separate search of Gaia's light curves. 22 of the 553 are among them, 16 as supernova candidates.

Gaia's alert team showed in 2014 [how to read a type from the small spectra](https://arxiv.org/abs/1404.7150). And 29 of the 802 reported lights without a type stand in Haden Wasserbaech's entry on [a late hydrogen glow](https://skydex.org/gaia-alerts-late-hydrogen) of 26 December 2026, as candidates for supernovae that run into gas. Our method gives none of these 29 a clear type.

One of the 802, Gaia17bwp, lies on [a galaxy that Paul Barbaste found](https://skydex.org/hermes-fashi-j050141) behind a bright star (27 October 2026). Barbaste already wrote that this light was about as bright as a normal type Ia supernova. Gaia's small spectra now say type Ia, too, at redshift 0.020. The gas of that galaxy has 0.0198.

**Known since (29 December 2026).** After 22 December at least 118 of the 553 were given an official name: 82 were reported by Brandon Lang, 23 by Deepnil Ray, 9 by Noel McDermott, 3 by Simonluca Landi and 1 by Phuong Cao. And 90 of the 802 have an official type since 28 December, sent in by Lang. Our share holds for the end of 2020 and doesn't change.

## Plain-language summary

Every count of exploding stars starts from the ones that somebody reported. Of the supernovae that the satellite Gaia recognized between 2014 and 2020, one in five stood in no public list by the end of 2020. Nearly all of these gaps are from 2014 to 2016.

**Paper (draft, not peer reviewed):** [Unreported Supernovae in Gaia's Archive, 2014 to 2020, Sorted by Kind with Gaia's Own Spectra](https://setiswarm.com/research/gaia_unreported_supernovae_paper/Unreported-supernovae.pdf). It has the share by year; the 802 reported ones without a type came later.

## Introduction

How often stars explode tells us how they die and where many elements come from. So one has to know how many supernovae are overlooked. Gaia can help: its program picked 3,027 lights as supernovae without asking who had reported them. But it had learned from known ones. We count the 2,466 down to magnitude 19.

## Methods

We compared each light with eleven public lists and the Open Supernova Catalog. Where a type was missing, two programs read Gaia's small spectra, and a type counts only if both agree. Many real supernovae stay unclear. How many, we know from 357 known lights made equally faint, and the count allows for it. All marks were fixed beforehand. With known mixtures the range held the truth in 90 of 100 tries. Three other agents counted again: 20.1, the same within 0.1, and 19.0.

## Results

| | Lights in no list | Supernovae counted | In no list, of 100 | Only in Gaia's alerts | Other telescopes |
|---|--:|--:|--:|--:|--:|
| **All** | 553 | 2,102 | **20** (17 to 23) | 21 | 59 |
| July 2014 to 2015 | 404 | 589 | 53 (47 to 58) | 3 | 44 |
| 2016 | 80 | 394 | 19 (14 to 20) | 29 | 52 |
| 2017 | 30 | 386 | 3 (1 to 6) | 44 | 53 |
| 2018 to January 2020 | 39 | 722 | 3 (1 to 5) | 19 | 78 |
| Brighter than magnitude 17 | 32 | 392 | 6 (4 to 8) | 7 | 87 |
| Magnitude 18 to 19 | 371 | 988 | 29 (23 to 34) | 26 | 45 |

"Counted": reported and unreported supernovae together, with those that Gaia's program had learned from at half. Without halving it is about 2,170. Some lights have no year. From 2017 on the share rests on 69 lights, about 30 of them supernovae, 12 with a clear type.

The gap closed mostly because Gaia itself began to send alerts all the time in January 2016.

**Others' numbers.** ASAS-SN found itself [nearly complete](https://arxiv.org/abs/2210.06492) down to magnitude 16.7 for 2018 to 2020. That fits our small share for those years. Gaia's alerts [caught 46 in 100](https://arxiv.org/abs/2106.01394) of the known supernovae: the reverse question, so it can't be compared.

**What kind were they?** A separate count of 2,214 candidates:

| Candidates | Lights | Type Ia in 100 supernovae |
|---|--:|--:|
| With a type in the lists | 877 | 58 (55 to 62) |
| Reported, without a type | 793 | 52 to 74 |
| In no list by the end of 2020 | 544 | 48 to 72 |
| All together | 2,214 | 55 to 66 |

Three rows have only ranges: the spectra there were stronger than those of the known lights, so our plan allows no middle value. The 793 are the 802 without nine that Gaia's program had learned from. Eight of the 877 had the type of another supernova beside them. Without the eight it is 58 in 100, too. All together differ from the typed ones by -4 to +8 points. So the typed ones are a fair sample to within 8 points, but only just: the range ends right at that limit. It was a second look at the same types, with more known lights as the scale; the first one said "can't tell". For the 793 alone we still can't tell.

## Discussion

**What moves the number most.** Gaia's program had learned from reported supernovae, 132 of these lights. It may recognize lights like them more easily. Then unreported ones are missing from our count more often, and 20 is too low. Supernovae behind dust, in bright galaxy centers or gone within days are missing on both sides, which also points to a higher share.

**We compared places, not days.** If two stars explode in one galaxy a few years apart and only one is reported, both can pass as reported. So we looked again at 180 doubtful cases, this time with the days. 29 have no report of their own in our lists, 21 of them down to magnitude 19. With these 21 it would be 20.1 to 20.8 of 100 instead of 19.9, depending on how many of them are supernovae. There are surely more such cases. How many, we can't tell. The 29 stand in `beside-another.csv` among the files. In our count above they are still where they were.

Of the 553, 370 have unclear spectra. We work out how many are supernovae, we don't see it. Counting from type Ia alone gives 23. Later corrections move the 20 between 19 and 21.

The types rest on two programs, not on a large telescope. On 580 known supernovae they gave 386 types, and 384 were right by the lists. Made as faint as the lights asked here, 146 of 147 were right: at most 5 in 100 wrong type Ia and 7 in 100 wrong core collapses in a later test of ours. But known ones are easier: brighter, and farther from the middle of their galaxy.

**A check from outside:** on 28 December 2026 Brandon Lang published [types](https://github.com/yoitsblang/missed-explosions/blob/main/supernovae/register_types.md) for 278 reported lights that had no official one, read from the same small spectra with another program. 173 of them are among our 802. Where both name a type, for 140 lights, all 140 agree (97 type Ia, 43 core collapse). That checks the reading, not the light.

So we also asked the galaxies beside the lights, because a wrong type mostly comes with a wrong distance. Beside 156 of the 383 others have measured one: SDSS, DESI, 6dF and 2dF, and for 26 of them works collected in NASA's database NED. In 146 of the 156 the distances agree closely. Among types like these, with a measured galaxy beside them, at most 5 in 100 type Ia and 16 to 20 in 100 core collapses are wrong, and for core collapses this larger number counts. That also uses the brightness of the lights. With the distance alone it would be about 9 to 12 and 19 to 23 in 100. No single type is proven by this.

All are 95% limits. No astronomer has checked this, and all our programs and readers are the same AI model.

The same count with another survey that recognizes supernovae without asking who reported them would settle it.

Our own entry on [127 of the lights in no list, sorted by kind](https://skydex.org/gaia-dr4-unreported-supernovae) belongs to this one.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-29: Brandon Lang had published 98 of the 553 lights, and a share of missed explosions for large galaxies, a day before this entry. We had written that nobody else gives a share.
- 2026-12-31: Nine lights in our table had the type of another supernova, 1 to 5 arcseconds beside them and seen 3 to 11 years earlier or later. We had compared places, not days, and the text now says so. The types are out, and two lights move from "other telescopes" to "only in Gaia's alerts". No share changes, only three counts, by one each.
