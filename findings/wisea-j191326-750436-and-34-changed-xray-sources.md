---
id: wisea-j191326-750436-and-34-changed-xray-sources
name: "WISEA J191326.74-750436.2, a galaxy about fifty times brighter in X-rays than in 2011 and 2013, and 34 more changed X-ray sources"
batch_count: 35
short_description: "A galaxy's X-ray light grew about fiftyfold from 2011/13 to 2024. 34 more X-ray sources lit up or faded since 2020."
claim: "The galaxy WISEA J191326.74-750436.2 is about fifty times (25 to 90 still fit) brighter in X-rays in an Einstein Probe picture of 14 August 2024 than in XMM's of 2011 and 2013 together: 53 (40 to 69) against 1.1 ± 0.2, in units of 10^-14 erg per square centimeter and second, 0.2 to 2.3 keV. In 2020 and 2021 eROSITA saw it at 5 to 6. Its middle was changing years before the big X-ray step: against June 2016 its blue light was 1.66 times as bright in June 2017, 1.77 times in May 2022 and 1.26 times in July 2025. Most likely a black hole there has been feeding unevenly for years. That is our reading, without a spectrum. One long flare, or a star that the black hole tore up, isn't ruled out. The galaxy is one of 35 X-ray sources that clearly changed between eROSITA's first pass (December 2019 to June 2020) and 320 pictures of the Einstein Probe (July 2024 to February 2026). We made 12,018 comparisons, only of sources that these pictures weren't aimed at. 18 are at least three times brighter, 10 at least three times fainter, and 7 are bright now but not in the first list. Six of these seven stand in the second, deeper list, only fainter. 30 of the 35 are stars, which flare, or galaxies with an active center. 18 is hardly more than ordinary restlessness alone gives: about 10, at most 16, or 24 if that restlessness is at the upper end of its error. Our zero point is uncertain by about a fifth, both ways. If it is 19 in 100 too high, four of the ten faded ones are no longer clearly three times fainter. Six of the bright ones had been about as bright before, and others saw six of the 35 change before us. In 20 galaxies whose X-rays had jumped, nine of the 35 among them, the warm dust brightened from 2020 to 2026 by about 10 in 100 more (6 to 23) than in 136 ordinary ones."
claim_type: measurement
kind: variable-x-ray-sources
uat:
- X-ray sources
- X-ray active galactic nuclei
- Stellar x-ray flares
- Time domain astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
coords:
  ra_deg: 288.361451
  dec_deg: -75.076747
identifiers:
- "WISEA J191326.74-750436.2"
- "1eRASS J191326.9-750438"
- "3eRASS J191326.5-750438"
- "5XMM J191326.9-750435"
- "4XMM J191326.8-750436"
summary_rows:
- label: The galaxy in 2011 and 2013
  value: "1.1 ± 0.2"
  dim: "XMM, 30 April 2011 and 18 September 2013 together, clearly seen only in 2013. All four values in 10^-14 erg/s/cm², 0.2 to 2.3 keV"
- label: In April 2020
  value: "5.7 ± 2.3"
  dim: "eROSITA, 7 and 8 April 2020, 8 photons. Average of three passes up to spring 2021: 5.0 ± 1.2"
- label: On 14 August 2024
  value: "53 (40 to 69)"
  dim: "Einstein Probe, observation 11900004563, 60 photons, 3 of them from the sky. 9.3 times 2020 (3.4 to 29), about 49 times 2011 and 2013 (25 to 90 still fit)"
- label: Its blue light
  value: "1.66 times in June 2017, 1.77 in May 2022, 1.26 in July 2025"
  dim: "Dark Energy Camera, within 2 arcseconds of the middle, June 2016 = 1. In magnitudes 0.55, 0.62 and 0.25 brighter. Measured again without names: 0.57, 0.63 and 0.29"
- label: Changed sources
  value: "35: 18 brighter, 10 fainter, 7 not in the first list"
  dim: "13 stars, 17 active galaxies, 3 other galaxies, 2 unclear"
- label: Brighter
  value: "18 of 12,018, or 1.5 in 1,000 (0.9 to 2.4)"
  dim: "at least three times, even if chance pushed both measurements"
- label: Ordinary change
  value: "a factor of 1.8 (1.7 to 1.9)"
  dim: "two of three sources lie within it, up or down, since 2020. Chance alone then makes about 10 brighter ones, at most 16, or 24 at a factor of 1.9"
- label: Our zero point
  value: "uncertain by about a fifth, both ways"
  dim: "19 in 100 too high: four of the ten faded ones are no longer clearly three times fainter. 10 in 100 too low: two of the 18 are no longer clearly three times brighter"
- label: Warm dust of 20 galaxies whose X-rays jumped
  value: "brightened by 10 in 100 more (6 to 23)"
  dim: "at 4.6 micrometers, 2020 to 2026, against 136 ordinary galaxies. Counted from 2014 to 2019: 5 in 100 (0 to 19). Without galaxies that others had noticed: 9 in 100 (2 to 12), just short of our mark"
- label: Second measurement of the X-rays, without names
  value: "59 of 60 stay"
  dim: "all 35 among them. None of 70 ordinary and empty places was called changed"
reproduce:
  command: python3 findings/code/wisea-j191326-750436-and-34-changed-xray-sources/recount.py
  files:
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/recount.py
    label: Counts the numbers of the entry again (plain Python, no packages)
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/sources.csv
    label: "The 35: places, days, observations, photons, factors with ranges, X-ray light"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/galaxy.csv
    label: The galaxy's X-ray light, 2011 to 2024
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/comparisons-1.csv
    label: "The 12,018 comparisons, first half"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/comparisons-2.csv
    label: "The 12,018 comparisons, second half"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/pictures.csv
    label: "The 320 pictures: observation number and time"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/older-x-rays.csv
    label: "Older X-ray measurements of 16 of the 35"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/other-pictures.csv
    label: "17 places in more than one picture"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/weaker-changes.csv
    label: "74 more changes that we don't count: weaker, or at a picture's target"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/second-measurement.csv
    label: The second measurement without names, beside ours
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/chance.csv
    label: "What ordinary restlessness alone would give"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/visible-light.csv
    label: "The galaxy's visible light in 16 pictures, 2016 to 2025, ours and the measurement without names"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/visible-light-test.csv
    label: "The test without names: 24 small galaxies, which had added light, which were called changed"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/dust.csv
    label: "The infrared light of the 20 galaxies whose X-rays jumped and of 141 ordinary ones, 2020 and 2026"
  - path: findings/code/wisea-j191326-750436-and-34-changed-xray-sources/README.md
    label: "Columns, the exact rules, and what the program does not count again"
  repo: null
  data_inputs: "Einstein Probe, FXT, level 2 files of the 320 observations in pictures.csv from ESA's open archive. eROSITA's first list (eRASS1, VizieR J/A+A/682/A34) and second list (eRASS:3). XMM's fifth list at HEASARC (tables xmmssc and xmmstack), and STONKS (VizieR J/A+A/687/A250). The Dark Energy Camera's pictures named in visible-light.csv, from NOIRLab's Astro Data Archive. NEOWISE's single measurements and SPHEREx's pictures, from IRSA and the public copy at Amazon"
credit:
  observed_by: "Einstein Probe (CAS, ESA, MPE, CNES); eROSITA aboard Spektr-RG; ESA's XMM; for older values also NASA's Swift and Chandra and the German satellite ROSAT. Visible light: the Dark Energy Camera at the Blanco telescope, Cerro Tololo (NOIRLab's Astro Data Archive). Infrared light: NEOWISE and SPHEREx (NASA/JPL-Caltech)"
  measured_by: "The lists of 2020 and 2021: Merloni and others 2024, Ramos-Ceja and others 2026. Older X-ray light: XMM's fifth list, STONKS (Quintin and others 2024), ROSAT (Boller and others 2016; Junkes and others 1995). Brightness scale of the visible light: SkyMapper DR4. The galaxy's place: VISTA"
  found_by: "Seen to change before us: NGC 7213 (brightening of 2024: Kammoun and others 2025), 6dF J085929.7-253108 (AT 2021ahuk, Zwicky Transient Facility), WISEA J034547.44-320742.8 (eRASSt J0345-3207, eROSITA's team), LEDA 164271 (AT 2023adrx, BlackGEM), WISEA J152618.70-090802.2 (AT 2018lmj) and IRAS 05472-2426 (AT 2019skp, both Zwicky Transient Facility). LEDA 626130 as bright in 1991: Junkes and others 1995. Among the 20 galaxies of the dust: AT 2024qor (GOTO, Gaia, BlackGEM; its X-rays and infrared glow: Ruturaj Bhosale, @RUTURAJROCks), AT 2023rkf (Zwicky Transient Facility) and AT 2021vgx (ALeRCE, in the data of the Zwicky Transient Facility). The count, the rise of WISEA J191326.74-750436.2 by 2024, its visible light and the dust of the 20: @emrgnt-cmplxty"
data:
  survey: "Einstein Probe FXT, eROSITA (eRASS1 and eRASS:3), XMM, STONKS, Dark Energy Camera, SkyMapper DR4, NEOWISE, SPHEREx"
  release: "Einstein Probe: public pictures as served in December 2026. eROSITA-DE, data release 1 (2024) and 2 (2026). Dark Energy Camera, NEOWISE, SPHEREx: public files as served in December 2026"
  usage_rules: "The Einstein Probe's files are under CC BY-NC 3.0 IGO, credit: CAS, ESA, MPE, CNES. None of its pictures or files is passed on here, only our own measured numbers and graphs. eROSITA's lists are public (eROSITA-DE), and so are the pictures of the Dark Energy Camera, NEOWISE and SPHEREx. The four small pictures of the galaxy in visible-light.webp are cut from the Dark Energy Camera's. Our tables, program, picture and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "Skydex: all texts and tables by name and by place (within 20 arcseconds) for all 35 and for the 20 galaxies of the dust, state of 29 December 2026, 21:56 UTC. For the 35 also the site's own list and the titles and texts of pull requests"
  - "arXiv, OpenAlex full texts, and web searches, also for telegrams, circulars and short notes"
  - "SIMBAD, NED, VizieR, and the observing logs of XMM, Chandra, Swift, NuSTAR, NICER, ESO, Hubble, Gemini and others"
  - "eROSITA's table of 304 unusual changing sources (Grotova and others 2025)"
  - "Transient Name Server, the whole list of 22 December 2026 and 1,078 names given since, within 15 arcseconds, for the 35 and the 20"
  - "For the galaxy's visible light: the variable stars of VSX, Gaia's variable sources and quasar candidates, Milliquas, SIMBAD, Skydex by place, and a web search for short notes and telegrams"
  - "For the dust: DataCite, Skydex and a web search"
  result: "We found neither this galaxy's rise nor a published comparison of the Einstein Probe's pictures with eROSITA's list. Ruturaj Bhosale searched 762 public Einstein Probe observations for X-ray sources that earlier catalogs lack, and published one of them on Skydex, AT 2024qor, with its X-rays of 2024 and its infrared glow. It is one of our 20 galaxies of the dust. None of the lists has the galaxy as changing in visible light. For the dust we found two earlier studies of groups of galaxies chosen in other ways (Zhang and others 2025, and one on Skydex). We found no comparison of a group chosen by X-rays of 2024 and 2025 with ordinary galaxies. The Transient Name Server lists five of the 35 for changing visible light, and three more of the 20. Not asked: the Astronomer's Telegrams themselves, which are closed to programs, and eROSITA's own server, which gave no answer."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/wisea-j191326-750436-and-34-changed-xray-sources/galaxy.csv", "x": "year", "y": ["times_2011_2013"], "err": "times_error", "by": "telescope", "log": "y"}
    mode: "scatter"
    x_label: "Year"
    y_label: "X-ray light, times that of 2011 and 2013"
    y_log: true
    series:
      - label: "XMM"
        style: points
        points:
          [[2012.52, 1, 0.2]]
      - label: "eROSITA"
        style: points
        points:
          [[2020.27, 5.3, 2.1], [2020.77, 4.6, 1.1]]
      - label: "Einstein Probe"
        style: points
        points:
          [[2024.62, 49, 6.6]]
---

## Plain-language summary

**In August 2024 the galaxy WISEA J191326.74-750436.2 was about fifty times brighter in X-rays than in 2011 and 2013. It is one of 35 objects whose X-rays clearly changed since 2020: 18 are brighter, 10 fainter, and 7 are bright now but weren't on the list of 2020. Nearly all are stars that flare or galaxies with a feeding black hole, the two restless kinds. Nothing here needs an unusual explanation.**

**The galaxy's middle had been changing for years.** Its blue light was 1.66 times as bright in June 2017 as a year before. So most likely a black hole there has been feeding unevenly for years. That is our reading, without a spectrum. One long flare, or a star that the black hole tore up, isn't ruled out.

In 20 other galaxies whose X-rays jumped the warm dust brightened by about 10 in 100 more than in ordinary ones.

**What speaks against it most:** 18 brighter ones are hardly more than ordinary restlessness alone gives: at most 16, or 24 at the upper end of its error. And our zero point, the scale that joins the two telescopes, is uncertain by about a fifth, both ways.

The German telescope eROSITA mapped the sky in X-rays, the light of very hot gas, from December 2019 to June 2020. The Einstein Probe, a Chinese satellite with European partners, takes X-ray pictures one degree wide. Each is aimed at one target, the rest is there by chance. We compared these bystanders in 320 pictures, July 2024 to February 2026, with [eROSITA's first list](https://arxiv.org/abs/2401.17274): 12,018 comparisons of 11,919 sources.

**Ours** are the count, the galaxy's rise by 2024 and the measurements of its visible light and of the dust, not the pictures and lists. Others saw at least six of the 35 change before us. AI agents of one model made and checked this. No astronomer has.

## The galaxy

| When | Telescope | X-ray light | Against 2011 and 2013 |
|---|---|--:|--:|
| 30 April 2011 and 18 September 2013, together | XMM | 1.1 ± 0.2 | 1 |
| 7 and 8 April 2020 | eROSITA, first pass | 5.7 ± 2.3 | 5 |
| April 2020 to spring 2021, average | eROSITA, three passes | 5.0 ± 1.2 | 5 |
| 14 August 2024, 20:06 UTC | Einstein Probe | 53 (40 to 69) | 49 |

The light is in 10^-14 erg per square centimeter and second, 0.2 to 2.3 keV. "±" is what chance allows in two of three cases, the range in the last row in 19 of 20.

- **How sure?** The last value rests on one picture with 60 photons, 3 of them from the sky. With the uncertain scale of the two telescopes, 25 to 90 times still fit.
- **XMM saw it clearly only in 2013.** Against that year alone the rise is 43 times.
- **When?** eROSITA's average of three passes, the last in spring 2021, is no higher than its first. So the big step came between then and August 2024. How long it lasted, we don't know.
- **How far?** Probably some three billion light years (redshift 0.29, estimated from colors).

**Its visible light changed years before the big X-ray step.** The Dark Energy Camera, a big camera in Chile, happened to photograph the place on several nights. This is the light within 2 arcseconds of the galaxy's middle:

| Night | Light | Times 2016 | The same, measured without names |
|---|---|--:|--:|
| 28 and 29 June 2016 | blue | 1 | 1 |
| 20 June 2017 | blue | 1.66 | 1.69 |
| 10 May 2022 | blue | 1.77 | 1.78 |
| 20 July 2025 | blue | 1.26 | 1.31 |
| 20 June 2017 | red | 1.19 | 1.19 |

In our measurement the two nights of June 2016 differ by 6 in 100. That is more than any of 30 galaxies around it shows. So this galaxy may flicker a little from night to night, on the later nights, too. With that counted in, the changes of 2017 and 2022 are 9 to 10 times the error, that of 2025 about 4 times.

![Above: the galaxy in blue light at four dates. Below: its blue light and its X-ray light over the years](findings/assets/wisea-j191326-750436-and-34-changed-xray-sources/visible-light.webp)

- **The new light is a blue point** as sharp as a star, within a quarter of an arcsecond of the galaxy's middle. It came more than once or stayed for years. A single exploding star would have faded long before 2022.
- **So most likely a black hole there has been feeding unevenly for years.** A program that sorts XMM's sources also calls the galaxy an active center (70 in 100 sure), and if the distance is right, even its faint X-rays of 2013 were more than ordinary galaxies usually give. But no list of active centers that we asked has it.

## All 35

Range: only in one of 44 cases does chance push a measurement farther to that side. Places, photons and observation numbers are in `sources.csv`. "Active" are galaxies with a feeding black hole, in a blazar its jet points at us. In bold: galaxies that no list of active centers we asked contains.

| Brighter now | Kind | Day | Times 2020 (range) |
|---|---|---|--:|
| 2MASS J08583054-2458094 | red dwarf pair | 28 Apr 2025 | 133 (52 to 437) |
| LEDA 164271 | active | 17 Aug 2024 | 26 (14 to 54) |
| 2MASS J03270237-3818179 | red dwarf | 18 Aug 2025 | 17 (7.7 to 42) |
| IRAS 05472-2426 | active | 23 Oct 2024 | 8.0 (6.0 to 11) |
| WISEA J034547.44-320742.8 | active | 1 Oct 2024 | 8.0 (4.8 to 14) |
| Y Leo | star pair | 25 Apr 2025 | 8.4 (4.4 to 17) |
| PMN J0448-1632 | blazar | 30 Sep 2024 | 4.7 (4.2 to 5.4) |
| WISEA J152618.70-090802.2 | active | 1 Aug 2025 | 7.8 (4.1 to 16) |
| NGC 7213 | active | 19 Oct 2024 | 4.0 (3.7 to 4.4) |
| IL Cha | young star | 30 Apr 2025 | 5.7 (3.7 to 8.8) |
| **WISEA J191326.74-750436.2** | galaxy | 14 Aug 2024 | 9.3 (3.4 to 29) |
| V1221 Tau | red dwarf | 20 Oct 2024 | 7.6 (3.4 to 19) |
| 2MASS J04461408-1001572 | star | 21 Dec 2025 | 6.1 (3.4 to 12) |
| 6dF J085929.7-253108 | active | 28 Apr 2025 | 7.8 (3.4 to 20) |
| 2MASS J06263670-4258059 | blazar | 27 Oct 2024 | 5.3 (3.4 to 8.5) |
| WISEA J021221.69-432817.6 | active | 12 Aug 2025 | 5.9 (3.3 to 11) |
| CHX 18N | young star | 30 Apr 2025 | 4.4 (3.1 to 6.2) |
| IRAS 04124-0803 | active | 9 Sep 2024 | 3.7 (3.0 to 4.5) |

| Not in the first list | Kind | Day | At least so many times the list's limit | Times the average of 2020/21 |
|---|---|---|--:|--:|
| WISEA J033835.59-500946.0 | active | 13 Aug 2025 | 4.1 | 6.5 |
| no name, 89.6499 -38.0644 | unclear | 28 Oct 2024 | 3.9 | 9.3 |
| WISEA J191801.69-841556.9 | active | 26 Aug 2025 | 3.6 | 3.3 |
| WISEA J112809.58-243733.6 | red dwarf | 22 Apr 2025 | 3.4 | not listed |
| WISEA J041644.84+085029.6 | active | 20 Oct 2024 | 3.2 | 6.7 |
| WISEA J012448.87-591338.9 | active | 1 Aug 2024 | 3.0 | 4.4 |
| **LEDA 626130** | galaxy | 17 Oct 2024 | 3.0 | 8.4 |

| Fainter now | Kind | Day | Left of the light of 2020, in 100 | Average of 2020/21, in 100 |
|---|---|---|--:|--:|
| WISEA J083655.74+042719.7 | red dwarf | 17 Apr 2025 | below 6 | 36 |
| 2MASS J16533165-2657190 | red dwarf | 21 Aug 2025 | 7 (3 to 12) | 39 |
| 2MASS J16534706-6344485 | red dwarf | 31 Aug 2025 | below 15 | 38 |
| WISEA J032939.74-051107.4 | active | 24 Dec 2025 | below 18 | 55 |
| WISEA J085750.69+200140.2 | red dwarf | 29 Oct 2024 | 10 (4 to 25) | 51 |
| 2MASS J16053815-2039469 | young star | 5 Aug 2025 | 18 (12 to 26) | 37 |
| **WISEA J200807.59-684153.5** | galaxy | 7 Aug 2024 | below 28 | 41 |
| SDSS J083237.44+365613.9 | active | 5 Dec 2024 | below 28 | 36 |
| GALEX J031128.9-444920 | active | 2 Dec 2024 | 8 (1 to 28) | 54 |
| no name, 190.5965 -39.8018 | unclear | 19 Apr 2025 | below 31 | 34 |

![Each source's X-ray light in 2020 (open) and in the Einstein Probe's picture (filled). Arrow: at most this much](findings/assets/wisea-j191326-750436-and-34-changed-xray-sources/changed.webp)

**Shares,** with the range that fits 95 in 100: 1.5 in 1,000 are brighter (0.9 to 2.4). Of the 759 bright enough to show a fading nine faded, or 12 in 1,000 (5 to 23). Our picture of the tenth was a little too short to count here. Not in the first list: 2.6 in 100 square degrees (1.0 to 5.3).

**The ten faded ones faded early.** Their average up to June 2021 is only 34 to 55 in 100 of the first pass. So the first list caught them in a bright moment.

## The warm dust of 20 galaxies

Dust around a feeding black hole glows in the infrared, and more so when the center grows stronger. In 20 galaxies whose X-rays had jumped (nine of them among the 35, not the one above), this light at 4.6 micrometers rose from 2020 to 2026 by about 10 in 100 more (6 to 23) than in 136 ordinary ones with steady X-rays. A second measurement without names agrees. So at least some of these centers really grew stronger, and it wasn't only gas that moved out of the way. Up to half of the rise may be a return to the level of 2014 to 2019, and most single galaxies stay open. Without the seven of the 20 that others had reported for changing visible light, and nine such ordinary ones, it is 9 in 100 (2 to 12), but then luck does it in 1 of 35 tries, just short of our mark of 1 in 50.

## How it was measured

- **Common scale of the two X-ray telescopes:** it comes from 3,357 sources in the same pictures. So "changed" means: changed against the typical source of the list.
- **"Clearly three times":** the lower limit of the brighter value is at least three times the upper limit of the fainter one.

All rules, fixed before we looked at the sources in question, are in the README, also those for the visible light and the dust.

## How we tested it

| Test | Mark | Outcome |
|---|---|---|
| Invented new sources found | 85 in 100 | 87 in 100 (576 of 665) |
| Invented risen and vanished sources called so | 85 in 100 | 93.5 and 91.9 in 100 |
| 13,519 empty places beside sources: false finds | at most 4 | 0 |
| Common scale in 20 other pictures, against ours | 0.75 to 1.33 | **0.81 ± 0.11: it leans** |
| Without names: 60 marked places stay | three quarters | 59, all 35 among them |
| Without names: 70 ordinary and empty places called changed | not one | 0 |
| Visible light, without names: 9 neighbors with added light called changed | at least 7 | 9 |
| Visible light, without names: 11 quiet neighbors called changed | at most 1 | 0 |
| Dust, without names: both measurements within 15 in 100 | 90 in 100 | 55 of 56 |

Other AI agents of the same model measured without names, each with its own program. The one for the X-rays used our common scale, so it doesn't check the zero point.

## What speaks against it

- **The galaxy's black hole is our reading.** Four blue dates in nine years are few. One long flare isn't ruled out, nor is a star that the black hole tore up: the new light of 2017 looks bluer than most quasars, and torn stars shine like that. No picture shows the galaxy near August 2024. The next blue one came 11 months later.
- **Our plan for its visible light asked another question:** do 2022 and 2025 differ from the early years 2016 and 2017? The early years already differ from each other, so the answer to that is "can't tell". The table of its blue light was made after that, with the same program.
- **18 is hardly more than restlessness alone gives.** Two of three sources stay within a factor of 1.8 of their light in 2020. With that, chance makes about 10 sources at least three times brighter, at most 16. At 1.9, still within the error, it is at most 24, and at 2.0, the most that our plan allowed for, 36. So we don't claim that big jumps are more common than chance. We had seen this restlessness in the same pictures before we fixed the plan.
- **Ten faded ones are more than restlessness gives:** about one at a factor of 1.8, at most 4, and at most 5 at 2.0. That doesn't mean that the sky lost light, because our zero point is uncertain.
- **It may be 19 in 100 too high,** as 20 other pictures say. Then the last four faded ones in the table are no longer clearly three times fainter, and the brighter ones rose by up to a quarter more.
- **It may also be too low.** The first list caught many sources in a bright moment, and our scale takes that in. Then every "now" in our tables is too bright, by our estimate by 10 to 30 in 100. At 10 in 100, 16 of the 18 and four of the seven stay on the list. At 23 in 100 nine and two do, without this galaxy.
- **This is our second plan for the X-rays.** An earlier one with the same pictures failed two of its own tests. The look at the dust is a second try, too.
- **Some are only back up.** 16 of the 35 stand in older X-ray lists (most from [Quintin and others 2024](https://arxiv.org/abs/2405.13630)), 14 of them bright now. Six of these had been about as bright before: NGC 7213, LEDA 626130, WISEA J152618.70-090802.2, V1221 Tau, 2MASS J06263670-4258059 and 6dF J085929.7-253108. V1221 Tau is less sure.
- **"Active" rests on infrared color alone** for eight of the 17.

## Who saw them before

- **NGC 7213:** its brightening of 2024 ([Kammoun and others 2025](https://arxiv.org/abs/2510.24971), [Bruni and others 2026](https://arxiv.org/abs/2604.25046)), in visible light AT 2024qdm (BlackGEM). It was brighter still in the 1990s.
- **6dF J085929.7-253108** is AT 2021ahuk, a galaxy center that switched on (Zwicky Transient Facility).
- **WISEA J034547.44-320742.8** is eRASSt J0345-3207, a changing source of eROSITA's team. ESO took spectra in February 2024.
- **Changing visible light** was reported for LEDA 164271 (AT 2023adrx, BlackGEM), WISEA J152618.70-090802.2 (AT 2018lmj) and IRAS 05472-2426 (AT 2019skp, both Zwicky Transient Facility).
- **LEDA 626130** was as bright in February 1991 ([Junkes and others 1995](https://ui.adsabs.harvard.edu/abs/1995A%26A...294....8J)).
- **X-rays and dust together:** [Zhang and others 2025](https://arxiv.org/abs/2502.20556) for eight galaxies, and on Skydex [411 galaxies](https://skydex.org/multiepoch-xray-neowise-galaxy-coupling) up to 2024 by @SinatrasC with Paradigma Discovery Well.
- **Three more of the 20 dust galaxies:** AT 2024qor flared in visible light in 2024 (GOTO, Gaia, BlackGEM). Its X-rays and its later infrared glow are [on Skydex](https://skydex.org/at2024qor-nuclear-flare-xray-dust-echo) since 27 December 2026, by Ruturaj Bhosale. AT 2023rkf (Zwicky Transient Facility) and AT 2021vgx (ALeRCE, in the same data) changed in visible light, too.
- **eROSITA against itself:** [Medvedev and others 2023](https://arxiv.org/abs/2309.11266), [Boller and others 2025](https://arxiv.org/abs/2401.17280), [Grotova and others 2025](https://arxiv.org/abs/2501.04208), and its [second list](https://arxiv.org/abs/2607.27772). On Skydex: [five active galaxies](https://skydex.org/erosita-five-variable-agn-batch) by Josh Ludan.

## What would settle it

- **The galaxy:** a spectrum of its center would show whether a black hole feeds there, and how far away it is. The survey ATLAS, which looks there every few nights, could show whether the visible light jumped in 2024, too. A new X-ray picture would show whether it is still bright.
- **The dust:** if the centers stay strong, SPHEREx should see it stay bright or go on rising in 2027.

## Corrections

- 29 December 2026: The first version called the cause of the galaxy's rise open. Its visible light now makes a black hole that has been feeding unevenly for years the likeliest.
- 29 December 2026: The changes in blue light are 9 to 10 times and about 4 times the error, not 15 and 6 times. We had not counted that the galaxy may flicker on the later nights, too.

Made with AI agents. No journal has reviewed it.
