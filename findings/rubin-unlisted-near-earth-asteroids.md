---
id: rubin-unlisted-near-earth-asteroids
name: "19 unlisted near-Earth asteroids in Rubin's public alerts"
batch_count: 19
short_description: "19 near-Earth asteroids on no list we checked, 5 to 70 metres wide, found in Rubin Observatory alerts"
claim: "19 near-Earth asteroid candidates (perihelion under 1.3 au) in 3.9 million Rubin alerts of February to December 2026 that match no known object. Each has 21 to 285 detections on two to five nights and an orbit that fits to 0.07 to 0.18 arcseconds. None matches the Minor Planet Center's checker or NASA JPL's list. 15 links between nights are strong and four (NE02, NE06, NE09, NE18) are weaker. The Minor Planet Center's file of isolated tracklets was not checked."
claim_type: new discovery
status: candidate
kind: asteroid
uat:
- Near-Earth objects
- Asteroids
- Apollo group
- Amor group
moving: true
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-28'
viewer: solar-orbit
coords:
  ra_deg: 149.7872375
  dec_deg: 2.2781592
  epoch_mjd: 61395.241627
identifiers: [NE01, NE02, NE03, NE04, NE05, NE06, NE07, NE08, NE09, NE10, NE11, NE12, NE13, NE14, NE15, NE16, NE17, NE18, NE19]
images:
  cutouts:
  - src: findings/assets/rubin-unlisted-near-earth-asteroids/ne03-stack.webp
    label: "NE03 · Rubin · ten 30 s frames, 21-22 Dec 2026"
    crosshair: [0.48, 0.49]
  - src: findings/assets/rubin-unlisted-near-earth-asteroids/ne03-before.webp
    label: "Same spots in Rubin's older pictures"
  fov_arcsec: 6
  scale_label: 6″ across, detector orientation
  cutout_label: "NE03, ten Rubin frames stacked on the asteroid"
summary_rows:
- label: found
  value: "19 near-Earth asteroids"
  dim: "15 strong links, 4 weaker"
- label: widths
  value: "about 5 to 70 metres"
  dim: "guessed from brightness, can be off by a factor of two"
- label: nearest pass
  value: "NE15, 2.3 million km"
  dim: "17 February 2026, 6 times the Moon's distance, about 9 m wide"
- label: passing now
  value: "NE03, 27.9 million km"
  dim: "30 December 2026, about 60 m wide, magnitude 22.5"
- label: control
  value: "3 known asteroids refit correctly"
  dim: "under 0.15 false links expected"
viewer_data:
  export_pill: "19 unlisted near-Earth asteroids · lead NE03"
  el:
    a: 1.699556
    e: 0.368384
    i: 2.5439
    node: 237.4910
    peri: 236.1883
    M0: 353.46695
    n: 0.4448354
    epoch: 2461396.482768
  obs_jd: [2461395.74163, 2461395.74689, 2461395.75961, 2461396.75818, 2461396.76277, 2461396.77474, 2461396.78233, 2461396.78612, 2461396.79, 2461396.7953]
  orbits_file: findings/code/rubin-unlisted-near-earth-asteroids/catalog.csv
reproduce:
  command: python3 findings/code/rubin-unlisted-near-earth-asteroids/refit.py
  files:
  - path: findings/code/rubin-unlisted-near-earth-asteroids/README.md
    label: How the search and the checks were done, and the known gaps
  - path: findings/code/rubin-unlisted-near-earth-asteroids/catalog.csv
    label: The 19 asteroids, with orbits and closest distances
  - path: findings/code/rubin-unlisted-near-earth-asteroids/detections.csv
    label: All 1,852 dots
  - path: findings/code/rubin-unlisted-near-earth-asteroids/controls.csv
    label: Dots of three known asteroids
  - path: findings/code/rubin-unlisted-near-earth-asteroids/refit.py
    label: Refits every orbit and compares with NASA
  - path: findings/code/rubin-unlisted-near-earth-asteroids/ne03-path.csv
    label: Where to look for NE03 until 10 January 2027
  - path: findings/code/rubin-unlisted-near-earth-asteroids/lost-asteroids.csv
    label: Lost asteroids that cannot be ruled out
  - path: findings/code/rubin-unlisted-near-earth-asteroids/single-night-leads.csv
    label: 18 single-night leads, not counted
  repo: null
  data_inputs: Rubin alerts through the ALeRCE broker's open database, cutouts from the Fink broker, all public
credit:
  observed_by: NSF-DOE Vera C. Rubin Observatory (X05)
  measured_by: Rubin Observatory's alert pipeline. Orbits by Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic)
data:
  survey: Rubin Observatory alert stream
  release: Alerts of February to December 2026, as served by ALeRCE on 28 December 2026
  usage_rules: Public alert data; derived measurements and small cutouts only
known_check:
  date: '2026-12-29'
  sources:
  - Minor Planet Center checker, every track, one date per request, with recently found asteroids as a control (29 December)
  - Minor Planet Center confirmation page, for NE03 (29 December)
  - NASA JPL list of 43,750 near-Earth objects, by orbit and place (29 December)
  - Pages and tables of Skydex (29 December)
  result: "None of the 19 matches. Lost asteroids seen for only a few days, with very rough orbits, cannot be ruled out. The Minor Planet Center's file of isolated tracklets was not checked, and Rubin's team may already have some internally."
reported_to: not yet
---

## Plain-language summary

The new Rubin Observatory reports every dot that changes in its pictures. Among the dots that matched nothing known, we found 19 small asteroids whose orbits bring them near Earth's.

## Introduction

Rubin's own software normally needs three nights to link a moving object. Small near-Earth asteroids can fade or move away before that. We found no earlier search of the leftovers for fast movers.

## Methods

We took 3.9 million unmatched alerts from the ALeRCE broker, joined dots that move in a line within a night, and kept pairs of nights that one orbit fits. Three known asteroids in the same data come out with NASA's orbits. To count accidents, we paired tracks that do not belong together: none of 169 long pairs passed, and 4 of 110 passed when one track was short.

## Results

| Asteroid | Width (guess) | Nights | Closest | Distance |
| :--- | :--- | :--- | :--- | :--- |
| **NE03** | **60 m** | **2** | **30 December 2026** | **27.9 million km** |
| NE01 | 70 m | 5 | 28 February 2026 | 59.9 million km |
| NE12 | 12 m | 2 | 8 March 2026 | 3.1 million km |
| NE14 | 11 m | 2 | 9 March 2026 | 2.5 million km |
| NE15 | 9 m | 2 | 17 February 2026 | 2.3 million km |

The other 14 are in the [catalog](https://github.com/macrogrants/skydex/blob/main/findings/code/rubin-unlisted-near-earth-asteroids/catalog.csv). Nine of the 19 came within 11 million km between January and March 2026. None was a danger on these passes.

**NE03 can still be seen.** On 4 January 2027 at 06:00 UTC it should be near RA 164.80, Dec -6.49, within about 13 by 7 arcminutes, at magnitude 22.5. That needs a large telescope.

## Discussion

Four objects (NE02, NE06, NE09, NE18) lean on one short track and are weaker. Across the whole search we expect less than 0.15 false links.

Two nights show what kind of orbit an asteroid has, but not where it will be next year. Without more sightings, most of these are lost again. Some could also be asteroids that were seen for a few days once and then lost. Widths are guesses from brightness.

Rubin may already have some of them, and official credit for a discovery would normally go to the observatory. The [README](https://github.com/macrogrants/skydex/blob/main/findings/code/rubin-unlisted-near-earth-asteroids/README.md) lists the checks and the gaps. A sighting of NE03 in early January would be the best test.

## Corrections

None yet.
