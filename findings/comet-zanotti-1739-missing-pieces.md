---
id: comet-zanotti-1739-missing-pieces
name: "Where to look for more pieces of the comet of 1739"
short_description: "Two small comets share the path of a comet seen in 1739. This map shows where any other piece must appear"
claim: "C/2026 W1 and C/2026 X2 follow the path of C/1739 K1 (Zanotti), a link made by Maik Meyer. We trace that path and give the place in the sky of any further piece for each arrival date from 2027 to 2034, typically to 0.6 degrees. A map made from W1 alone passes 0.03 to 0.5 degrees from X2 and gives its arrival date to about a day. The two reach the Sun 38 days apart, so at the usual drift speeds of a few metres per second or less they parted before about 1950. A main body as bright as in 1739 and due before about 2030 would have been magnitude 19.5 or brighter in May 2026. No new piece has been found, and the return period is not measured."
claim_type: measurement
status: candidate
kind: comet-fragment-search-map
uat:
- Long period comets
- Comets
- Comet nuclei
- Orbit determination
- Ephemerides
moving: true
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 300
  survey: auto
  figure: findings/assets/comet-zanotti-1739-missing-pieces/road.webp
  figure_caption: "The path the pieces share. Open circles show where a missing piece would be now, labelled with its arrival date."
coords:
  ra_deg: 238.29012
  dec_deg: 5.46106
  epoch_mjd: 61395.0026
identifiers:
- C/1739 K1 (Zanotti)
- C/2026 W1 (Sun-Gao)
- C/2026 X2 (Liao-Gao)
summary_rows:
- label: first good search date
  value: "16 January 2027"
  dim: "for pieces due at the Sun in mid-February"
- label: best arrivals
  value: "February to May 2027"
  dim: "high in the northern sky a month before"
- label: when it split
  value: "before about 1950, perhaps in 1739"
  dim: "a 5 cm per second drift in 1739 is enough"
- label: main body
  value: "not due before about 2030"
  dim: "if it is still as bright as in 1739"
- label: blind test
  value: "0.03 to 0.5 degrees"
  dim: "second piece, from a map made with the first"
viewer_data: {}
reproduce:
  command: python3 findings/code/comet-zanotti-1739-missing-pieces/search_map.py
  files:
  - path: findings/code/comet-zanotti-1739-missing-pieces/README.md
    label: What each file is, the fits and the known gaps
  - path: findings/code/comet-zanotti-1739-missing-pieces/search_map.csv
    label: The map, every two weeks of 2027
  - path: findings/code/comet-zanotti-1739-missing-pieces/search_map.py
    label: Makes the map
  - path: findings/code/comet-zanotti-1739-missing-pieces/split.py
    label: Drift speed needed, by split date
  - path: findings/code/comet-zanotti-1739-missing-pieces/blind.py
    label: The blind test
  repo: null
  data_inputs: Sightings from the Minor Planet Center, orbits from NASA JPL, and the DE440 planet positions, all public
credit:
  observed_by: Guoyou Sun, Xing Gao and Xi Liao (discoverers), and the observers who reported to the Minor Planet Center
  measured_by: Vedant Badoni with Claude (Anthropic)
  found_by: Maik Meyer made the link to 1739. The map is by Vedant Badoni with Claude (Anthropic), which wrote and ran it
data:
  survey: Minor Planet Center observations of C/2026 W1 and C/2026 X2
  release: As served on 28 December 2026
  usage_rules: Public data. Please credit the Minor Planet Center and the observers.
known_check:
  date: '2026-12-28'
  sources:
  - British Astronomical Association, 9 December 2026, which calls for searches along the path but gives no places
  - BAA Comet Section, Comets of 2026
  - The Watchers, 7 December 2026
  - Wikipedia, C/1739 K1 (Zanotti)
  - arXiv and general web search
  - All entries of Skydex on 28 December 2026
  result: "The link to 1739 is not ours. No published map for further pieces, split date or main-body limit was found. Mailing lists and the CBET texts were not read."
reported_to: not yet
---

## Plain-language summary

A comet seen with the naked eye in 1739 may be coming back in pieces. Two turned up this winter, and both are falling apart. We worked out where any others must appear.

## Introduction

Guoyou Sun and Xing Gao found C/2026 W1 on 19 November 2026, and C/2026 X2 followed in December. Maik Meyer noticed that they match C/1739 K1 (Zanotti). The [British Astronomical Association](https://britastro.org/section_news_item/multiple-comet-fragments-associated-with-c-1739-k1-zanotta) suggested deep searches along the path. We found no published map for one.

## Methods

Pieces of one comet follow one path and differ mainly in arrival date. We fitted both pieces, traced the path back past 40 au, and sent test pieces in on it with other arrival dates, including the pull of all the planets.

## Results

| Reaches the Sun | Look on | Place (J2000) | Half-width | Angle from Sun |
| :--- | :--- | :--- | :--- | :--- |
| mid-Feb 2027 | 16 Jan | 253.3, +5.5 | 0.5° | 51° |
| mid-Mar 2027 | 13 Feb | 274.2, +16.2 | 0.7° | 59° |
| mid-Apr 2027 | 16 Mar | 307.5, +45.8 | 0.8° | 64° |
| mid-May 2027 | 15 Apr | 37.7, +70.6 | 0.4° | 62° |
| Jan 2028 | 15 May 2027 | 209.2, −40.3 | 0.5° | 151° |
| Jan 2029 | 15 May 2027 | 221.0, −54.4 | 0.7° | 143° |

The [full table](https://github.com/macrogrants/skydex/blob/main/findings/code/comet-zanotti-1739-missing-pieces/search_map.csv) covers every two weeks of 2027. Pieces due from August to November stay near the Sun in the sky, so some may already have passed unseen.

**Blind test.** A map made from W1 alone passes 0.03° to 0.5° from X2, depending on the fit, and gives its arrival date to about a day.

**When it split.** The pieces arrive 38 days apart. Drifting at 5 cm per second since 1739 is enough. Parting in 1950 needs 5 to 7 metres per second, and in 2020 about 170. Pieces usually part at a few metres per second or less.

**The main body.** If as bright as in 1739 and due before about 2030, it would have been magnitude 19.5 or brighter in May 2026, within reach of surveys. It is later, much fainter, or gone.

## Discussion

There may be no more pieces: the map says where, not whether. The 1739 comet may also be a sibling from an older break-up. Periods of 288 to 30,000 years all fit, and the map allows for that.

Both fits need an outward push of 0.8 to 3.4% of the Sun's pull, which suggests loose debris. At one station (N88), X2 faded 12-fold from 9 to 21 December while nearing the Sun. Fresh dust from 1739 misses the Earth by at least 0.023 au until 2070, so we expect no meteor storm from it.

## Corrections

None yet.
