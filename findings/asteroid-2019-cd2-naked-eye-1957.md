---
id: asteroid-2019-cd2-naked-eye-1957
name: "The closest big asteroid before Apophis passed in 1957, and nobody noticed"
short_description: "2019 CD2 passed 75,000 km away on 1 February 1957, bright enough for the naked eye. A plate may show it"
claim: "On 1 February 1957 asteroid 2019 CD2, a few hundred metres wide, passed 75,300 km from the Earth's centre and reached about magnitude 5.4 for people on the night side, brighter than magnitude 6 for about two hours. It was found 62 years later. In NASA JPL's list of passes from 1900 to 2200 only Apophis in 2029 comes closer among asteroids of about 90 metres or wider (H of 23 or brighter), and only these two flybys get brighter than magnitude 6. A Sonneberg Sky Patrol plate of 3 February 1957 (SON 6D 205) should show it at V 11.9, at 09 11 34.7 +06 09 11. The plate has not been checked."
claim_type: measurement
status: candidate
kind: past-asteroid-flyby
uat:
- Near-Earth objects
- Close encounters
- Asteroids
- Ephemerides
moving: true
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 300
  survey: auto
  figure: findings/assets/asteroid-2019-cd2-naked-eye-1957/passes.webp
  figure_caption: "Known passes inside the Moon's distance, 1900 to 2200. Only Apophis comes closer than 2019 CD2 did."
coords:
  ra_deg: 137.89450
  dec_deg: 6.15303
  epoch_mjd: 35872.06458
identifiers:
- 2019 CD2
summary_rows:
- label: flyby
  value: "1 February 1957, 12:15 UTC"
  dim: "75,300 km from the Earth's centre"
- label: brightest
  value: "magnitude 5.4"
  dim: "about 13:00 UTC, over East Asia"
- label: rank by distance
  value: "second, after Apophis in 2029"
  dim: "known asteroids of about 90 m or wider, 1900 to 2200"
- label: found
  value: "February 2019"
  dim: "62 years later"
- label: possible photo
  value: "Sonneberg plate SON 6D 205"
  dim: "3 February 1957, not yet checked"
viewer_data: {}
reproduce:
  command: python3 passes.py && python3 night.py && python3 where.py && python3 plate.py
  files:
  - path: findings/code/asteroid-2019-cd2-naked-eye-1957/README.md
    label: The steps, the plates, the checks and the known gaps
  - path: findings/code/asteroid-2019-cd2-naked-eye-1957/close_large.csv
    label: Closest passes by asteroids of about 90 m or wider
  - path: findings/code/asteroid-2019-cd2-naked-eye-1957/brightness.csv
    label: How bright each candidate gets
  - path: findings/code/asteroid-2019-cd2-naked-eye-1957/night.py
    label: The brightness calculation
  - path: findings/code/asteroid-2019-cd2-naked-eye-1957/plate.py
    label: Where to look on the plates
  repo: null
  data_inputs: Close passes and paths from NASA JPL, and plate data from the Wide-Field Plate Database, all public
credit:
  observed_by: The surveys that found and tracked 2019 CD2 from 2019 to 2022, and Sonneberg Observatory for the plates
  measured_by: Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic), which wrote and ran the search. The 1957 date and distance are in NASA JPL's list
data:
  survey: NASA JPL close-approach list and Horizons, and the Wide-Field Plate Database
  release: As served on 28 December 2026
  usage_rules: Public data. Please credit NASA JPL and the Wide-Field Plate Database (Tsvetkov and others).
known_check:
  date: '2026-12-28'
  sources:
  - General web search for 2019 CD2 and for its 1957 pass
  - Live Science on Apophis as the first hazardous asteroid visible to the naked eye
  - Repository of Skydex on 28 December 2026
  result: "The date and distance are in NASA JPL's public list. No mention was found of the brightness, of the rank, or of a plate that could show it."
reported_to: not yet
---

## Plain-language summary

In 2029 Apophis will come closer to the Earth than any other known asteroid of its size in 300 years. The runner-up already came. It passed on 1 February 1957, bright enough to see without a telescope, and nobody noticed.

## Introduction

Apophis is often described as the first hazardous asteroid people will see with the [naked eye](https://www.livescience.com/space/asteroids/apophis-flyby-in-2029-will-be-the-first-time-a-potentially-hazardous-asteroid-has-been-visible-to-the-naked-eye). We checked that against every known pass from 1900 to 2200.

## Methods

We took 60,596 passes from NASA JPL's list and worked out how bright each likely one got for anyone on the Earth's night side. We then searched plate archives for photographs of the best past case.

## Results

| Closest known passes, about 90 m or wider | Date | From the Earth's centre |
| :--- | :--- | :--- |
| Apophis | 13 April 2029 | 38,000 km |
| **2019 CD2** | **1 February 1957** | **75,300 km** |
| 2007 UW1 | 19 October 2129 | 84,000 km |
| 2017 VW13 | 8 November 2001 | 120,000 km |

**Who could have seen it.** 2019 CD2 reached about magnitude 5.4, and stayed above magnitude 6 for two hours. It was high in the evening sky over Beijing, Seoul and Tokyo, and up before dawn from Seattle to Los Angeles. The Moon was a 3% crescent. At its fastest it crossed 54 degrees of sky an hour, eight months before Sputnik.

**Only two.** No other known flyby from 1900 to 2200 gets brighter than magnitude 6, except Apophis at 2.7. Some tiny asteroids with loose orbits could still flare up for minutes if they skim the Earth.

**A photograph may exist.** Sonneberg Observatory in Germany exposed plate SON 6D 205 for 40 minutes on 3 February 1957. The asteroid should be on it at 09h 11m 34.7s, +06° 09′ 11″, as a short trail of magnitude 11.9. The cameras reached about 14.5. Nobody has looked yet.

**Check.** Our own orbit program gives 77,600 km, 15 minutes later than JPL.

## Discussion

The list holds known asteroids only. Others surely passed unseen, and small rocks a few metres wide have come much closer than either of these.

The brightness is an estimate and could be off by half a magnitude, so 2019 CD2 needed a dark sky. An image on the Sonneberg plate would settle both the brightness and the path, and would be the earliest sighting of this asteroid by 62 years.

## Corrections

None yet.
