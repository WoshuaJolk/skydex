---
id: gaia-lights-that-came-and-went-2014-2017
name: "711 lights that Gaia saw come and go in its first three years, in none of the lists of reported lights we asked"
batch_count: 711
short_description: "Gone within months. As a group about 6 in 10 stand beside galaxies as exploding stars do. Some may be false entries."
claim: "In the public data of ESA's space telescope Gaia, 754 lights without ESA's label 'supernova' came once, faded and were gone within 400 days, all first seen between July 2014 and May 2017, in about six tenths of the sky. 43 of them stand in tables that we compared on 29 December 2026 (35 in Ashar Ahmed Fazal's, 8 in Brandon Lang's, 1 in Derek Gathright's, one of them in two), 711 in none of the lists of reported lights asked. Eight of the 711 stand on known quasars or radio sources and are probably these, flickering. As a group, 63 in 100 (52 to 78) stand beside galaxies the way known exploding stars do, about 475 of the 754 (393 to 589). What any single light was, we didn't measure. One of six tests missed its mark: with time turned around 31 lights fit the rule only backward, counted seven times 217 against 506, where a quarter was allowed. So we can't tell how many are false. The search finds about 7 in 100 of the known exploding stars of this kind, so the true number is probably much larger."
claim_type: archival candidates
kind: short-lived lights in Gaia's archive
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
  figure: findings/assets/gaia-lights-that-came-and-went-2014-2017/six-lights.webp
  figure_caption: "Six of the 711, picked by rank of brightness. Blue: Gaia measured a light. Gray: Gaia passed and listed nothing."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Gaia DR4 4601642911718165632
- Gaia DR4 4926786057878092800
- Gaia DR4 577137540366093056
- Gaia DR4 4748363907990999552
- Gaia DR4 1231512366673296384
- Gaia DR4 4725451185178957824
summary_rows:
- label: Before us
  value: "Fazal, Lang and Meneguzzo searched the same data"
  dim: "Gathright found one of ours in pictures of another telescope"
- label: Came once, faded, vanished
  value: "754 lights"
  dim: "first seen July 2014 to May 2017, without ESA's label 'supernova'"
- label: In a list
  value: "43: Fazal 35, Lang 8, Gathright 1"
  dim: "one stands in two of them"
- label: In none of the lists asked
  value: "711"
  dim: "lists of reported lights up to 29 December 2026. Eight of them stand on known quasars or radio sources"
- label: Beside galaxies as exploding stars are
  value: "63 in 100 (52 to 78)"
  dim: "about 475 of the 754 (393 to 589), only as a group"
- label: Missed test
  value: "we can't tell how many are false"
  dim: "time turned around: 7 × 31 = 217, at most 126 allowed"
- label: What the search finds
  value: "7 in 100 of the known exploding stars of this kind"
  dim: "86 of 1,188. The true number is probably much larger"
- label: What they were
  value: "not measured by us for any single one"
  dim: "Lang names a kind for two. 378 were seen at three visits only"
reproduce:
  command: python3 findings/code/gaia-lights-that-came-and-went-2014-2017/recount.py
  files:
  - path: findings/code/gaia-lights-that-came-and-went-2014-2017/recount.py
    label: "Counts the numbers of the entry again, runs the rule again forward and backward, and looks up a place"
  - path: findings/code/gaia-lights-that-came-and-went-2014-2017/lights-754.csv
    label: "All 754 lights: place, days, brightness, nearest galaxy, list, cautions"
  - path: findings/code/gaia-lights-that-came-and-went-2014-2017/measurements.csv
    label: "Gaia's single measurements of these lights and of 102 others"
  - path: findings/code/gaia-lights-that-came-and-went-2014-2017/empty-looks.csv
    label: Days on which Gaia passed before and after and listed nothing
  - path: findings/code/gaia-lights-that-came-and-went-2014-2017/groups.csv
    label: Lights with a galaxy beside them, group by group
  - path: findings/code/gaia-lights-that-came-and-went-2014-2017/counts.csv
    label: Counts of the tests and of the sorting
  - path: findings/code/gaia-lights-that-came-and-went-2014-2017/reading-90.csv
    label: "The reading without names, card by card"
  - path: findings/code/gaia-lights-that-came-and-went-2014-2017/README.md
    label: "Columns, the rule, the lists, what the program doesn't calculate again"
  repo: null
  data_inputs: "Gaia DR4: tables vari_summary and all_source_astrometry, and light curves, ESA. GLADE+ (Dálya and others 2022) for the galaxies. For the check of known quasars: Million Quasars catalog, RFC, SDSS, DESI."
credit:
  observed_by: "ESA's satellite Gaia, fourth release"
  measured_by: "ESA/Gaia/DPAC (days and brightness); GLADE+ (galaxies)"
  found_by: "35 of the 754 before us, in a supporting table: Ashar Ahmed Fazal. Eight before us, now with official names: Brandon Lang. One before us, in pictures of the Dark Energy Camera: Derek Gathright. The other 711: @emrgnt-cmplxty"
data:
  survey: "Gaia"
  release: "Gaia DR4 (December 2026), public"
  usage_rules: "This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. Our tables, pictures and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "International name service for new lights (Transient Name Server), complete list of 22 December 2026 (217,109 names), and the 868 newer names in Brandon Lang's collection"
  - "Open Supernova Catalog; David Bishop's supernova pages; Gaia's alerts; ASAS-SN; ZTF's list of bright lights; CRTS; CBAT; OGLE; Variable Star Index"
  - "Brandon Lang's public collection missed-explosions (github.com/yoitsblang/missed-explosions), all tables with places, 29 December 2026"
  - "Ashar Ahmed Fazal's candidates and supporting table (Skydex, gaia-dr4-unlisted-transients)"
  - "Mauri de Souza Meneguzzo's 3,597 Gaia lights (doi 10.5281/zenodo.25661024)"
  - "Kostrzewa-Rutkowska and others 2018, 482 lights in centers of galaxies; Majumdar and others 2026 (arXiv 2612.10806)"
  - "Known quasars and radio sources, by place: Million Quasars catalog (VizieR VII/294), radio reference catalog (RFC 2026d), GLADE+, spectra of SDSS (release 20) and DESI (release 1)"
  - "Variable Star Index with all kinds, by place; ESA's table of kinds (vari_classifier_result), by number"
  - "Skydex: all texts and tables, by place and Gaia number, state of 29 December 2026, 21:35 UTC"
  result: "Within 5 arcseconds or by Gaia number: 35 of the 754 in Fazal's supporting table (7 marked there as passed, 14 as measured and not passed, 14 as not measured), 1 in Derek Gathright's table (decam-archival-supernova-candidates), 8 in Lang's, one of these also in Fazal's. None in Haden Wasserbaech's (hidden-2018-flares-ztf-comparison-images), Meneguzzo's, Kostrzewa-Rutkowska's or Majumdar's. 711 in none of these. Eight of the 711 stand within 0.15 arcseconds of known quasars or radio sources, a ninth is unclear. The same places moved by 3 arcminutes hit none (not asked at SDSS). None of the 754 stands within 5 arcseconds of a listed variable star. Four of the 711 stood in an earlier list of our own (1,582 sources that once got at least six times brighter), where nobody had opened their light curves. Not asked: the name service itself after 22 December, because it refuses programs. Noel McDermott reported 53 lights from the same data in one note there. Our copy holds six of them, so some of the others may be among the 711."
reported_to: "not yet"
---

## Plain-language summary

Ashar Ahmed Fazal, Brandon Lang and Mauri de Souza Meneguzzo searched the same data of ESA's space telescope Gaia before us. **In its first three years 754 lights came once, faded and were gone within 400 days. 711 of them stand in none of the lists of reported lights we asked.** Eight of these 711 stand on known quasars or radio sources and are probably these, flickering. The other 43 stand in tables of Fazal, Lang and Derek Gathright.

**As a group, most of them behave like exploding stars (supernovae).** About 475 of the 754 (393 to 589) stand beside galaxies the way known exploding stars do. What any single light was, we didn't measure.

**Some are something else or false entries, and we can't tell how many,** because one of our six tests missed its mark.

The true number is probably much larger: our search finds only about 7 in 100 of the known exploding stars of this kind. AI agents of one model made and checked this, no astronomer has.

## Who searched before us

- **[Ashar Ahmed Fazal](https://skydex.org/gaia-dr4-unlisted-transients)** (11 December 2026) counts 163 candidates of 2014 to 2019 and lists 631 more. 35 of our 754 stand in a supporting table there, 7 marked as passed.
- **[Brandon Lang](https://github.com/yoitsblang/missed-explosions/blob/main/supernovae/README.md)** (since 25 December 2026) lists 211 probable exploding stars from the same data. Eight are among ours and now have official names. From Gaia's coarse spectra Lang gives two a kind: SN 2016jqa (type II) and AT 2016jpq (type Ib or Ic). Lang also found four of the eight in pictures of the Dark Energy Camera in Chile.
- **[Derek Gathright](https://skydex.org/decam-archival-supernova-candidates)** (23 December 2026) found one of ours, of autumn 2016, in pictures of that camera. So a second telescope saw five of the 754.
- **[Mauri de Souza Meneguzzo](https://doi.org/10.5281/zenodo.25661024)** (26 December 2026) lists 3,597 lights, nearly all first seen after 28 May 2017. So we stopped there.
- **[Haden Wasserbaech](https://skydex.org/hidden-2018-flares-ztf-comparison-images)** shows 338 lights of 2018. None is ours.
- **ESA's Gaia team** made every measurement used here. **Noel McDermott, Rory Bourdon, Deepnil Ray and others** reported single lights from archives in December 2026.

Four of the 711 stood in an earlier list of ours, where nobody had looked at them closely. Our entries on [127 overlooked supernovae](https://skydex.org/gaia-dr4-unreported-supernovae) and on [how many the lists missed](https://skydex.org/gaia-supernovae-missed-or-untyped-2014-2020) are about lights **with** ESA's label "supernova". None of those is among these.

## What Gaia saw

Gaia passed every place in the sky about once a month. Since December 2026 its single measurements up to January 2020 are public. ESA's computers labeled about 3,000 sources "supernova", but the label is often missing: only 307 of 1,495 known exploding stars with a short-lived entry carry it.

We searched once for lights without it, in about six tenths of the sky, away from the Milky Way. The rule was fixed before: at least three visits, found at 55 in 100 or more of the passes in between, never much brighter again.

Of 1,692 short-lived entries in none of the lists of 22 December 2026, **754 came once, faded and vanished.** 102 came and went in another way, 671 told too little, 129 were false and 36 appeared later.

Half of the 754 never got brighter than magnitude 19.7, about 300,000 times fainter than the faintest star you can see without a telescope. ESA's computers name no kind for 753 of the 754. One they call an erupting double star, with odds of 52 in 100.

## Are they exploding stars?

Exploding stars belong to galaxies. So we counted the lights with a galaxy 2 to 15 arcseconds away (an arcsecond is 1/3,600 of a degree), in a list of 22 million.

![Bars: a galaxy stands beside 46 in 100 known exploding stars, 34 in 100 of our 754 lights, 3 in 100 places moved aside, 2 in 100 false entries](findings/assets/gaia-lights-that-came-and-went-2014-2017/beside-galaxies.webp)

Compared at the same brightness, and without what chance gives, **63 in 100 of our lights behave like known exploding stars (52 to 78).** The rest may be exploding stars in galaxies too faint for the list, outbursts of small double stars in our own galaxy (dwarf novae), flickering quasars or false entries.

## How sure is it?

**The missed test: time turned around.** An exploding star brightens fast and fades slowly. A false entry should hardly care. So we turned every light curve around and applied the rule again. Of the 754 lights 506 fit only forward and 248 both ways. Another 31, not among the 754, fit only backward. Each counts seven times, because false entries beside bright stars fade up to seven times as often as they brighten. That makes 217. Allowed was a quarter of 506, 126. The answer for this case was fixed before: **we can't tell how many are false.** Our program rounds before it compares. Taken strictly, 11 of the 754 would drop out, and the test would still be missed.

| The other five tests | Mark | Outcome |
|---|---|---|
| Known exploding stars without the label get through the first selection | at least 45 in 100 | 53 in 100 (117 of 219) |
| These then pass the rule | at least 50 in 100 | 74 in 100 (86 of 117) |
| Known lookalikes pass the rule | at most 12 | 7 of 3,404 |
| An agent reads 90 light curves without names and decides | at least 80 in 100 | 79 of 90 |
| The answer agrees with the rule (tests only the program) | at least 90 in 100 | 77 of 79 |

## What speaks against it

- **The rule can't tell an exploding star from a dwarf nova.** Of 15 known lookalikes with a light curve 7 passed. Only the galaxies tell the two apart, and only as a group.
- **378 were seen at three visits only.** That shows no shape.
- **Eight stand exactly on known quasars or radio sources.** Quasars, the bright centers of far galaxies, flicker. The table marks them, one unclear case and twelve that ESA's computers rate as probable quasars. There may be others.
- **Mostly ruled out:** no listed variable or fast-moving star stands within 5 arcseconds of any, a much brighter star at two only. An asteroid doesn't stay at one place for weeks.
- **129 stand within 2 arcseconds of a galaxy's middle.** A flaring black hole looks the same there, and Gaia sometimes takes bits of a galaxy for a star.
- **"In none of the lists asked" is meant literally.** The international name service refuses programs, so we used a copy of 22 December 2026 and 868 newer names from Lang's collection. Some of McDermott's later reports may be among the 711.
- **The list is far from complete.** Of 1,188 known exploding stars with a short-lived entry but no label, 86 came through. We give no total, because our lights are much fainter than those.

## What would settle it

For one light: pictures of the same months from another telescope, or the distance of its galaxy.

Made with AI agents. No journal has reviewed it.
