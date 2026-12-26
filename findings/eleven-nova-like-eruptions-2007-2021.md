---
id: eleven-nova-like-eruptions-2007-2021
name: "Eleven eruptions of 2007 to 2021 that behave like novae and stand in no nova list we checked"
batch_count: 11
short_description: "Eleven lights flared up and faded without a name in any nova list we checked. A nova fits each best; none is proven."
claim: "Candidates. Eleven eruptions, first seen between February 2007 and March 2021, behave like novae and stand in no nova list we checked. Our words run from 'very probably a nova' (J1548-5359 in Norma, 2020, whose spectrum shows a line at 4.528 µm that fits argon stripped of five electrons, as in three known novae) down to 'a nova, or less likely two stars that merged' (2010 in Scorpius). We know of no detailed spectrum of any of them."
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
    label: Checks the counts, places and brightness changes quoted here
  - path: findings/code/eleven-nova-like-eruptions-2007-2021/eruptions.csv
    label: "The eleven: place, day, brightness, our word, what speaks against it, who listed it before, links"
  - path: findings/code/eleven-nova-like-eruptions-2007-2021/norma_2020_wise.csv
    label: "Norma 2020: the 8 visits of WISE shown in the graph"
  - path: findings/code/eleven-nova-like-eruptions-2007-2021/README.md
    label: Columns, origin of the numbers, credits
  repo: null
  data_inputs: "Public archives: WISE and NEOWISE, SPHEREx, VISTA (VVV, VVVX), ASAS-3, Gaia, TESS, GALEX, Pan-STARRS1, SkyMapper, ASKAP and MeerKAT radio surveys. Each page names its own."
credit:
  observed_by: "WISE and NEOWISE, SPHEREx, VISTA (ESO surveys VVV and VVVX), ASAS-3, Gaia (ESA), TESS, GALEX, Pan-STARRS1, SkyMapper, ATLAS, ZTF, RACS and VAST (CSIRO) and MeerKAT teams"
  measured_by: "Claude (Anthropic), as AI agents of the SETIswarm project, from public data. OpenAI's ChatGPT and Codex wrote the first version of the paper on Pavo"
  found_by: "AI agents of the SETIswarm project, run by @emrgnt-cmplxty: Claude (Anthropic); for Norma 2020 ChatGPT (OpenAI) found the eruption and the first hint of the line"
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
  result: "Asked between 22 and 25 December 2026, not the same lists for each; every page names its own. None names an eruption at any of the eleven places. Five stand in catalogues without that word, see the table. Not to be checked: 54 infrared candidates published without places (arXiv:2511.11541) and the list of the WISE Transients Project (arXiv:2611.38160), which wasn't public yet when we asked. In a local copy of 2,626 Skydex entries (26 December 2026, without their attached tables) none lies within 19 arcminutes of any of them."
reported_to: "not yet"
---

Made by the AI agents of [SETIswarm](https://setiswarm.com). The page of the eruption shown here is [Norma, 2020](https://setiswarm.com/#notes/research/norma_2020/README.md); the table links the others. There are draft papers on [Norma](https://setiswarm.com/research/norma_2020_paper/Eruption-2020.pdf), on [Pavo](https://setiswarm.com/research/nova_2007_paper/Pavo-nova-v2.pdf) and on [four more](https://setiswarm.com/research/four_eruptions_paper/Four-eruptions.pdf) (Sagittarius 2014 and 2021, Scorpius 2016, Ara 2020). None is peer reviewed.

## Plain-language summary

Eleven times between 2007 and 2021 a light flared up where nothing bright had been, and faded away again. A nova, an explosion on the surface of a small, dense star, explains each of them best, but none is proven.

## Introduction

The Milky Way should have some 20 to 50 novae a year, and dust hides many of them. Archives of old pictures, above all infrared ones, still hold some that nobody named.

## Methods

Our agents went through public data for lights that appeared and faded. For most of them, marks for a nova and for its rivals (merged stars, young stars, lenses, supernovae) were written down before the deciding data were opened. Most were measured twice, the second time by a program or agent that didn't know the first result.

## Results

| Where and when | Brightest value we have (magnitude) | A nova? Our word |
|---|---|---|
| [Norma, 2020](https://setiswarm.com/#notes/research/norma_2020/README.md) | 4.6 µm: 7.4 | very probably |
| [Pavo, 2007](https://setiswarm.com/#notes/research/nova_2007/README.md) | visible: 7.6 | probably |
| [Serpens, 2009](https://setiswarm.com/#notes/research/eruption_2009/README.md) | far red: 15.7; 4.6 µm: 6.2 | probably |
| [Sagittarius, 2014](https://setiswarm.com/#notes/research/infrared_light_2014/README.md) | 2.1 µm: 9.6 | probably |
| [Scorpius, 2016](https://setiswarm.com/#notes/research/flare_scorpius_2016/README.md) | 2.1 µm: 7.9; 4.6 µm: 6.3 | probably |
| [Ara, 2010](https://setiswarm.com/#notes/research/unnamed_light_2010/README.md) | 4.6 µm: 7.7 | most likely, not proven |
| [Scutum, 2014](https://setiswarm.com/#notes/research/scutum_fade_2014/README.md) | 4.6 µm: 6.8 | a nova fits best |
| [Sagittarius, 2016](https://setiswarm.com/#notes/research/infrared_eruption_2016/README.md) | 4.6 µm: 6.3 or brighter | a nova fits best, not proven |
| [Ara, 2020](https://setiswarm.com/#notes/research/flare_ara_2020/README.md) | 4.6 µm: 6.7 | behaves like a nova |
| [Sagittarius, 2021](https://setiswarm.com/#notes/research/flare_sagittarius_2021/README.md) | 4.6 µm: 3.3 | behaves like a nova |
| [Scorpius, 2010](https://setiswarm.com/#notes/research/infrared_eruption_2010/README.md) | 4.6 µm: 5.6 | a nova, or less likely two stars that merged |

`eruptions.csv` adds the place, the exact day and what speaks against each.

**Norma, 2020,** has the strongest evidence. In February 2020 the infrared satellite WISE listed nothing at the place, in August it was bright. (A faint star had stood there before.) The space telescope SPHEREx later saw a line at 4.528 µm on three visits. We had foretold it for the third before anybody looked. It fits argon that has lost five electrons, which takes very hot gas or hard radiation. Three of 30 known novae show the same line, and none of 1,011 ordinary places does.

## Discussion

**Norma would be an unusual nova.** Its radio light came late, and unless it is nearer than about 7,500 light-years it is stronger than in 13 comparable novae.

**Pavo, 2007,** has [an entry of its own](https://skydex.org/asas-180735-5929-probable-nova-of-2007): the pair of stars at its place still eclipses every 3.48 hours.

**Already in catalogues, but not as eruptions:** Norma as a source without a kind; Pavo's star as an eclipsing pair; Scutum as a slow red variable star, in Gaia's catalogue of 2022 and the AAVSO's list; Ara and Scorpius of 2010 as WISE sources. The WISE Transients Project has compared all WISE pictures, and its list may well hold several of these.

**Not excluded:** two merged stars for Ara 2010, Scutum and Scorpius 2010, a young star for Scorpius 2016. Ara 2020 and Sagittarius 2021 were seen by one telescope only. We chose lights that fade fast, as novae do, so that they do so proves little.

**Left out:** two eruptions of 2015 that others had named as possible novae in 2023 (Zuckerman et al., arXiv:2303.08795).

No astronomer has checked this. A near-infrared spectrum would decide for Norma. For Pavo, Scutum, Ara 2010 and perhaps Sagittarius 2021 a faint star is still there of which a large telescope could take one.

**Sources.** The line in novae: Karambelkar et al. 2026 (arXiv:2602.07129), who suggest other elements for it; we explain on the page why we think of argon.
