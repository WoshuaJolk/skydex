---
id: apophis-2029-tv-satellites
name: "Where asteroid Apophis will pass the TV satellites in 2029"
short_description: "On 13 April 2029 Apophis passes 6,600 km from the ring of TV satellites, above 8 degrees East, at 20:38 UTC"
claim: "On 13 April 2029 asteroid 99942 Apophis passes 6,606 km from the geostationary ring at 20:38 UTC, above longitude 8.1 degrees East, 67 minutes before its closest point to Earth. Of the satellites holding steady positions in December 2026, the nearest are Eutelsat Konnect (6,617 km), Eutelsat 9B (6,619 km), KA-SAT 9A (6,620 km) and Eutelsat 7C (6,624 km). The distance to the ring is 1.6 times the 4,153 km found by comparing heights above the Earth. Seen from there, Apophis peaks near magnitude -0.9. Satellites may be moved or replaced before 2029."
claim_type: measurement
status: candidate
kind: asteroid-satellite-pass
uat:
- Near-Earth objects
- Asteroids
- Close encounters
- Artificial satellites
- Ephemerides
moving: true
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 300
  survey: auto
  figure: findings/assets/apophis-2029-tv-satellites/path.webp
  figure_caption: "The satellite ring from above the North Pole. Apophis passes over it, nearest to satellites at 7 to 9 degrees East."
coords:
  ra_deg: 159.3074
  dec_deg: 6.5838
  epoch_mjd: 62239.86042
identifiers:
- (99942) Apophis
- 2004 MN4
summary_rows:
- label: closest to the ring
  value: "6,606 km"
  dim: "20:38 UTC, above 8.1 degrees East"
- label: nearest satellites
  value: "Eutelsat Konnect, 9B and 7C, and KA-SAT 9A"
  dim: "6,617 to 6,624 km, by their December 2026 positions"
- label: closest to Earth
  value: "21:45 UTC"
  dim: "38,011 km from the Earth's centre"
- label: seen from there
  value: "magnitude -0.9 at best"
  dim: "about 12 arcseconds wide at the closest point"
viewer_data: {}
reproduce:
  command: cd findings/code/apophis-2029-tv-satellites && python3 belt.py && python3 satellites.py
  files:
  - path: findings/code/apophis-2029-tv-satellites/README.md
    label: What each file is, the check and the known gaps
  - path: findings/code/apophis-2029-tv-satellites/satellites.csv
    label: Distance to each of 550 satellites
  - path: findings/code/apophis-2029-tv-satellites/belt.py
    label: Closest point to the ring
  - path: findings/code/apophis-2029-tv-satellites/satellites.py
    label: Distance to each satellite
  - path: findings/code/apophis-2029-tv-satellites/check_horizons.py
    label: Second method, from NASA Horizons
  repo: null
  data_inputs: Apophis from NASA JPL Horizons and satellite orbits from CelesTrak, both public
credit:
  observed_by: The observers and radar teams behind NASA JPL's orbit of Apophis
  measured_by: Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic), which wrote and ran the code
data:
  survey: NASA JPL Horizons and the CelesTrak geostationary list
  release: As served on 27 and 28 December 2026
  usage_rules: Public data. Please credit NASA JPL and CelesTrak.
known_check:
  date: '2026-12-28'
  sources:
  - Schettino and Rossi 2026, Planetary Science Journal 7, 110, on debris and drifting satellites near Apophis
  - apophis-2029.org, How Close Will Apophis Get
  - arXiv and general web search
  - All entries of Skydex on 28 December 2026
  result: "That Apophis passes below satellite height is well known. No published distance to the ring, longitude or list of the nearest steady satellites was found. The full 2026 paper and two magazine pages could not be read."
reported_to: not yet
---

## Plain-language summary

On Friday 13 April 2029 the asteroid Apophis, about 370 metres wide, will pass closer to the Earth than our TV satellites do. We worked out where it passes them, and which are nearest. None is in danger from it.

## Introduction

Reports often compare heights: satellites at 35,800 km, Apophis at 31,600 km. That suggests a gap of about 4,000 km. But the satellites sit in a ring over the equator, and Apophis crosses at a slant, so the real gap is different.

[Schettino and Rossi (2026)](https://iopscience.iop.org/article/10.3847/PSJ/ae5dc3) studied debris and drifting satellites, some of which could come much closer, and say controlled satellites will be unaffected. We found no published distance to the ring itself.

## Methods

We took the path of Apophis from NASA JPL Horizons, turned it onto axes fixed to the Earth, and measured the distance to the ring each second. We then did the same for 550 satellites in the CelesTrak list, each held at its longitude of 27 December 2026.

## Results

| Event on 13 April 2029 | Time (UTC) | Distance |
| :--- | :--- | :--- |
| **Closest to the ring, above 8.1° E** | **20:38** | **6,606 km** |
| Passes over the ring, going in | 20:55 | 8,600 km above it |
| Closest to the Earth | 21:45 | 38,011 km from its centre |
| Passes over the ring, going out | 23:22 | 33,700 km above it |

| Nearest steady satellites | Slot | Distance |
| :--- | :--- | :--- |
| Eutelsat Konnect | 7.2° E | 6,617 km |
| Eutelsat 9B | 9.0° E | 6,619 km |
| KA-SAT 9A (Viasat) | 9.0° E | 6,620 km |
| Eutelsat 7C | 7.0° E | 6,624 km |

Seen from there, Apophis would peak near magnitude −0.9 at about 20:30, brighter than every night star but Sirius. At its closest it would be about 12 arcseconds wide.

**Check.** We asked Horizons for the distance from each of the four slots. The answers agree to 1 km. NASA's 3-sigma range for the closest approach to Earth is 38,008 to 38,015 km, so the path itself adds only a few km of doubt.

## Discussion

The weak point is the satellites, not the asteroid. They are moved and replaced, so the names may change by 2029. The distance to the ring will not.

Satellites that swing north and south each day, such as Meteosat-11 near 9.3° E, could be nearer or farther than the table says. "Steady" here means an orbit tilted by less than 0.2°, which does not prove a satellite is working.

## Corrections

None yet.
