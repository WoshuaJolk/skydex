---
id: moon-impact-risk-list
name: "A risk list for the Moon: 52 asteroids that could hit it by 2100"
short_description: "The soonest is 30 April 2027, at 1 in 25,000. One deep picture in January could rule it out"
claim: "Flying 3,098 near-Earth asteroids to 2100 with NASA's orbits and errors gives 52 with a path into the Moon at odds of 1 in a million or better, 27 of them at 1 in 100,000 or better. The total chance that any of them hits is about 1 in 630. The soonest is 2008 JL3, about 30 m wide and lost since 2008: 30 April 2027 near 18:50 UTC, 1 in 25,000. The likeliest is 2023 VP3, about 4 m wide, on 8 November 2044: 1 in 3,400. If 2008 JL3 is on a path to the Moon or to the Earth (NASA: 1 in 6,500 for 1 May 2027), it must be in one of two small strips in Gemini in January 2027, at magnitude 24.7."
claim_type: measurement
status: candidate
kind: lunar-impact-risk-list
uat:
- Near-Earth objects
- Asteroids
- Lunar impacts
- Close encounters
- Orbit determination
moving: true
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 300
  survey: auto
  figure: findings/assets/moon-impact-risk-list/list.webp
  figure_caption: "Every known asteroid found here with a path into the Moon. Higher is likelier, bigger dots are bigger asteroids."
coords:
  ra_deg: 111.4005
  dec_deg: 24.6897
  epoch_mjd: 61418
identifiers:
- 2008 JL3
- 2023 VP3
- 2020 WA1
- 2019 EH1
summary_rows:
- label: soonest
  value: "2008 JL3, 30 April 2027, 1 in 25,000"
  dim: "about 30 metres wide, 9.7 km per second"
- label: likeliest
  value: "2023 VP3, 8 November 2044, 1 in 3,400"
  dim: "about 4 metres wide"
- label: any of the 52 by 2100
  value: "about 1 in 630"
  dim: "27 are at 1 in 100,000 or better"
- label: checked
  value: "3,098 asteroids"
  dim: "all 2,284 on NASA's Earth risk list, plus 814 others"
- label: next test
  value: "one deep, wide picture, 8 to 14 January 2027"
  dim: "magnitude 24.7, in Gemini"
viewer_data: {}
reproduce:
  command: python3 findings/code/moon-impact-risk-list/strike_odds.py
  files:
  - path: findings/code/moon-impact-risk-list/README.md
    label: What each file is, all checks and known gaps
  - path: findings/code/moon-impact-risk-list/moon_risk_list.csv
    label: The full list of 52 asteroids
  - path: findings/code/moon-impact-risk-list/strike_odds.py
    label: Works out the odds for any asteroid on the list
  - path: findings/code/moon-impact-risk-list/moonhit.c
    label: The orbit program
  - path: findings/code/moon-impact-risk-list/sky.py
    label: Sky positions for 2008 JL3
  repo: null
  data_inputs: Orbits, errors, close approaches and Earth odds from NASA JPL (SBDB, CAD, Sentry), and the DE440 planet positions, all public
credit:
  observed_by: The sky surveys and observers who reported each asteroid to the Minor Planet Center
  measured_by: Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic), which wrote and ran the search
data:
  survey: NASA JPL Small-Body Database and Sentry
  release: As served on 27 December 2026
  usage_rules: Public data from NASA JPL. Please credit JPL and the Minor Planet Center.
known_check:
  date: '2026-12-28'
  sources:
  - NASA Sentry and ESA risk lists, which cover the Earth only
  - Research paper on 2024 YR4 (PMC12963224), which says the impact systems do not analyse the Moon
  - Cheng and Scolnic (2026), arXiv 2609.22045, best-guess orbits only
  - arXiv and general web search
  - All entries of Skydex on 28 December 2026
  result: "No public list of Moon impact odds was found. All 52 asteroids are known. The Moon odds of 2024 YR4 were worked out by NASA and others."
reported_to: not yet
---

## Plain-language summary

NASA and ESA list the asteroids that could hit the Earth. We found no such list for the Moon, so we made one. It has 52 asteroids, all at long odds, and the first date is 30 April 2027.

## Introduction

In 2025 the asteroid 2024 YR4 had a 4.3% chance of hitting the Moon, later ruled out. The automatic warning systems [do not analyse the Moon](https://pmc.ncbi.nlm.nih.gov/articles/PMC12963224/), so other cases could go unnoticed.

## Methods

We took NASA's orbits and errors for 3,098 asteroids: all those on its Earth risk list, plus others that can pass about as near as the Moon. Each was flown to 2100 along hundreds of possible orbits. Where some came close, we sampled the thin set of orbits that ends in the Moon.

## Results

| Asteroid | Date | Odds | Rough size |
| :--- | :--- | :--- | :--- |
| 2023 VP3 | 8 Nov 2044 | 1 in 3,400 | 4 m |
| 2020 WA1 | 19 Nov 2048 | 1 in 4,700 | 6 m |
| 2019 EH1 | 29 Feb 2032 | 1 in 5,600 | 3 m |
| 2020 CW | 31 Jan 2029 | 1 in 11,000 | 1 m |
| 2008 JL3 | 30 Apr 2027 | 1 in 25,000 | 30 m |

Four of the 52 are not on NASA's Earth list: 2026 JO, 2022 CO6, 2025 JJ and 2016 CE.

**A test for January.** 2008 JL3 was seen for one week and lost. NASA also gives it 1 in 6,500 for hitting the Earth on 1 May 2027. Both cases can be tested at once, because each needs the asteroid to be in a strip of sky under 30 arcseconds long:

| 0h UTC | Moon path (J2000) | Earth path (J2000) | Mag |
| :--- | :--- | :--- | :--- |
| 8 Jan | 07 33 08 +24 13 55 | 07 31 24 +24 17 12 | 24.9 |
| 13 Jan | 07 25 36 +24 41 22 | 07 23 44 +24 44 27 | 24.7 |
| 18 Jan | 07 16 50 +25 09 31 | 07 14 51 +25 12 12 | 24.7 |

Positions are from the Earth's centre. An 8-metre telescope with a wide camera covers both strips in one picture. If they are empty, both strikes are ruled out.

## Discussion

For 2024 YR4 the method gives 3.9%, close to NASA's 4.3%. NASA Horizons, given our 14 likeliest strike orbits, puts 13 inside the Moon and one 144 km above it.

The list is close to complete only above about 1 in 30,000. Orbits that first swing past the Earth several times can be missed, and sizes are guesses from brightness. These odds are ours, not NASA's or ESA's, and ESA may already plan to look for 2008 JL3.

## Corrections

None yet.
