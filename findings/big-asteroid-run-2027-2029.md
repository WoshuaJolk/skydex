---
id: big-asteroid-run-2027-2029
name: "Three big asteroids in 20 months: the busiest run in 300 years"
short_description: "Of 11 known passes as close as the Moon by asteroids of Apophis's width or wider, three fall in 2027 to 2029"
claim: "NASA JPL's list of close passes from 1900 to 2200 holds 11 by asteroids of 340 metres or wider (the width it gives for Apophis) within 1.05 times the Moon's average distance. Three fall in the 20 months from August 2027 to April 2029: 1999 AN10, 2001 WN5 and Apophis. No other 20 months holds more than one. Scattered at random, 11 passes would make such a run about 1.4% of the time, though the limits were chosen after seeing it. The three flybys and the run itself were already known. The comparison over 301 years is new as far as we could find."
claim_type: measurement
status: candidate
kind: asteroid-flyby-statistics
uat:
- Near-Earth objects
- Close encounters
- Asteroids
- Astrostatistics
moving: true
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 300
  survey: auto
  figure: findings/assets/big-asteroid-run-2027-2029/run.webp
  figure_caption: "The 11 passes. Three of them, in orange, fall between August 2027 and April 2029."
coords:
  ra_deg: 32.64450
  dec_deg: -56.74698
  epoch_mjd: 61948.22431
identifiers:
- (153814) 2001 WN5
- (137108) 1999 AN10
summary_rows:
- label: 7 August 2027
  value: "1999 AN10, 390,000 km"
  dim: "about 800 m wide, magnitude 7.5"
- label: 26 June 2028
  value: "2001 WN5, 249,000 km"
  dim: "930 m wide, magnitude 6.8"
- label: 13 April 2029
  value: "Apophis, 38,000 km"
  dim: "about 340 to 370 m wide, magnitude 3"
- label: other eight passes
  value: "spread over 226 years"
  dim: "1914, 1918, 1925, 1957, 2011, 2075, 2135, 2140"
- label: danger
  value: "none on these passes"
  dim: "all three orbits are well known"
viewer_data: {}
reproduce:
  command: python3 findings/code/big-asteroid-run-2027-2029/run.py
  files:
  - path: findings/code/big-asteroid-run-2027-2029/README.md
    label: How the answer depends on the limits, and the known gaps
  - path: findings/code/big-asteroid-run-2027-2029/run.py
    label: The count and the odds of luck
  - path: findings/code/big-asteroid-run-2027-2029/big-close-asteroids.csv
    label: The 11 passes
  repo: null
  data_inputs: NASA JPL's list of close approaches, public
credit:
  observed_by: The observers and radar teams behind NASA JPL's asteroid orbits
  measured_by: Vedant Badoni with Claude (Anthropic)
  found_by: The run was pointed out by Dotson and others (2022) and by ESA's NEO Coordination Centre (2025). The 301-year comparison is by Vedant Badoni with Claude (Anthropic)
data:
  survey: NASA JPL close-approach list
  release: As served on 28 December 2026
  usage_rules: Public data. Please credit NASA JPL.
known_check:
  date: '2026-12-28'
  sources:
  - Dotson and others 2022, Apophis Specific Action Team report, which lists the passes of 2027 to 2029
  - ESA NEO Coordination Centre newsletter, July 2025, which describes the 20-month run
  - Wikipedia, lists of asteroid close approaches
  - General web search
  - Repository of Skydex on 28 December 2026
  result: "All three flybys and the run are well known. No comparison with other decades or centuries was found."
reported_to: not yet
---

## Plain-language summary

Big asteroids rarely come as close as the Moon. Three will do it between August 2027 and April 2029, ending with Apophis. In NASA's list of flybys from 1900 to 2200, no other 20 months has more than one.

## Introduction

The three flybys are well known. The [Apophis Specific Action Team](https://www.lpi.usra.edu/sbag/documents/Apophis_SAT.pdf) listed them in 2022, and [ESA](https://neo.ssa.esa.int/documents/d/guest/newsletter-july-2025) described the run in 2025. We asked how unusual it is.

## Methods

We took every pass in NASA JPL's list from 1900 to 2200 and kept asteroids of 340 metres or wider, the width it gives for Apophis. "As close as the Moon" means within 1.05 times the Moon's average distance. We then scattered the same number of passes at random, 400,000 times.

## Results

| Date | Asteroid | Width | Distance |
| :--- | :--- | :--- | :--- |
| **7 August 2027** | **1999 AN10** | **about 800 m** | **390,000 km** |
| **26 June 2028** | **2001 WN5** | **930 m** | **249,000 km** |
| **13 April 2029** | **Apophis** | **about 340 to 370 m** | **38,000 km** |

The other eight came or will come in 1914, 1918, 1925, 1957, 2011, 2075, 2135 (Bennu) and 2140.

**Luck.** Eleven passes scattered at random give a run like this about 1.4% of the time. Nothing links the three asteroids.

**2001 WN5** is the widest known asteroid to come inside the Moon's average distance between 1919 and 2200.

**What you can see.** Apophis will be visible to the naked eye from much of Europe, Africa and western Asia. The other two should need binoculars.

## Discussion

We chose the limits after seeing the run, which makes it look rarer than it is. Out to 2.5 Moon distances it is still the busiest 20 months, but only by four passes to three. With a limit of 400 metres Apophis drops out, and the run is no longer unusual. The [README](https://github.com/macrogrants/skydex/blob/main/findings/code/big-asteroid-run-2027-2029/README.md) lists every version.

Four of the 11 widths are guesses from brightness. The list also holds only known asteroids, and more will be found.

None of the three can hit the Earth on these passes.

## Corrections

None yet.
