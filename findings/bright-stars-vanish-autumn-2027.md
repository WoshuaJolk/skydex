---
id: bright-stars-vanish-autumn-2027
name: "Two bright stars will blink out over the southern US in autumn 2027"
short_description: "Asteroids will hide Gomeisa on 3 October 2027 and Alnilam in Orion's Belt on 24 September 2027"
claim: "On 3 October 2027 asteroid 893 Leopoldina hides Gomeisa (magnitude 2.9) for up to 4.0 seconds on a line over Tucson, El Paso, Ciudad Juarez and Jacksonville, with an error of 6 km against a shadow 86 km wide. On 24 September 2027 asteroid (24513) 2001 BL35, about 13 km wide, hides Alnilam (magnitude 1.7), the middle star of Orion's Belt, for up to 0.7 seconds on a line over or near Fresno, Las Vegas, Houston and Havana, with an error of 12 km. The lines cross near Bronte, Texas. They come from a list of 82 night-time events to 2050 with stars brighter than magnitude 3. Specialist prediction lists for 2027 were not readable and may already hold both."
claim_type: measurement
status: candidate
kind: stellar-occultation-forecast
uat:
- Stellar occultation
- Asteroid occultation
- Main belt asteroids
- Ephemerides
moving: false
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 300
  survey: auto
  figure: findings/assets/bright-stars-vanish-autumn-2027/map.webp
  figure_caption: "The two paths across North America. Dots are towns. The orange band shows the error in the Alnilam line."
coords:
  ra_deg: 111.78767
  dec_deg: 8.28932
identifiers:
- Gomeisa
- Alnilam
- (893) Leopoldina
- (24513) 2001 BL35
summary_rows:
- label: Gomeisa
  value: "3 October 2027, up to 4.0 seconds"
  dim: "Tucson, El Paso, Ciudad Juarez, Jacksonville"
- label: Alnilam
  value: "24 September 2027, up to 0.7 seconds"
  dim: "near Fresno, Las Vegas, Houston and Havana"
- label: Las Vegas Strip
  value: "about 1 chance in 3"
  dim: "for Alnilam; 36% in old Havana, 19% in downtown Houston"
- label: where the lines cross
  value: "near Bronte, Texas"
  dim: "31.9 N, 100.2 W"
- label: full list
  value: "82 events to 2050"
  dim: "stars brighter than magnitude 3"
viewer_data: {}
reproduce:
  command: python3 get_data.py && python3 scan.py && python3 refine.py 3.0 99 0 && python3 table.py
  files:
  - path: findings/code/bright-stars-vanish-autumn-2027/README.md
    label: The steps, the tests and the known gaps
  - path: findings/code/bright-stars-vanish-autumn-2027/bright-star-vanishings.csv
    label: All 82 events, with odds for towns
  - path: findings/code/bright-stars-vanish-autumn-2027/scan.py
    label: The search
  - path: findings/code/bright-stars-vanish-autumn-2027/refine.py
    label: Recheck with NASA positions, and errors
  - path: findings/code/bright-stars-vanish-autumn-2027/past.py
    label: Test on two past events
  repo: null
  data_inputs: Orbits and positions from NASA JPL, star positions from the USNO Bright Star Catalog, Gaia and Hipparcos, and DE440, all public
credit:
  observed_by: The observers behind NASA JPL's asteroid orbits, the US Naval Observatory, and ESA's Gaia and Hipparcos missions
  measured_by: Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic), which wrote and ran the search. The corrected Gaia position of Alnilam is by Haden Wasserbaech
data:
  survey: NASA JPL small-body orbits, USNO Bright Star Catalog, Gaia DR3 and DR4, Hipparcos-2
  release: As served on 28 December 2026
  usage_rules: Public data. Please credit NASA JPL, the US Naval Observatory, ESA's Gaia mission and DPAC, and ESA's Hipparcos mission.
known_check:
  date: '2026-12-28'
  sources:
  - General web search for each asteroid, star and date
  - International Occultation Timing Association 2027 prediction page, which refused our request
  - Entries of Skydex on 28 December 2026
  result: "No public mention of either event was found. IOTA publishes 2027 path files that probably include both, but they could not be opened, so no claim of first prediction is made."
reported_to: not yet
---

## Plain-language summary

In autumn 2027 two asteroids will each pass in front of a star you can see with the naked eye. For a moment the star will vanish. Both paths cross the southern United States.

## Introduction

When Leona passed in front of Betelgeuse in December 2023, people watched from Spain to Florida. We looked for the next chances to see a bright star go out.

## Methods

We flew 17,244 asteroids forward to 2050 and noted each pass in front of 942 naked-eye stars. The 82 night-time events with stars brighter than magnitude 3 were rechecked with NASA JPL Horizons, adding the errors of asteroid and star. Star positions come from the USNO Bright Star Catalog or Gaia. For Alnilam we use the corrected Gaia position by [Haden Wasserbaech](https://skydex.org/gaia-dr4-brightest-stars-bad-fortnight), which our own fit confirms.

## Results

| | Gomeisa | Alnilam |
| :--- | :--- | :--- |
| Date | 3 October 2027 | 24 September 2027 |
| Magnitude | 2.9 | 1.7 |
| Asteroid | 893 Leopoldina, 86 km | (24513) 2001 BL35, about 13 km |
| Gone for | up to 4.0 s | up to 0.7 s |
| Path error | 6 km | 12 km |

**Gomeisa.** Odds of being in the shadow, before cloud:

| City | Local time | Odds |
| :--- | :--- | :--- |
| Tucson | 2:38:38 am | 96% |
| El Paso, Ciudad Juárez | 3:38:47 am | over 99% |
| Waco | 4:39:10 am | over 99% |
| Tallahassee | 5:39:50 am | 80% |
| Jacksonville | 5:39:59 am | over 99% |

**Alnilam.** The shadow is narrow and the line less certain, so no spot has better than a 41% chance:

| Place | Local time | Odds |
| :--- | :--- | :--- |
| Fresno, downtown | 1:19:50 am | 31% |
| Las Vegas Strip | 1:19:55 am | 33% |
| Houston, downtown | 3:20:41 am | 19% |
| Houston, Bush Airport | 3:20:40 am | 33% |
| Havana, old town | 4:21:36 am | 36% |

The two paths cross near Bronte, Texas, a town of about 1,000 people. The [full table](https://github.com/macrogrants/skydex/blob/main/findings/code/bright-stars-vanish-autumn-2027/bright-star-vanishings.csv) runs to 2050.

**Tests.** The same method puts New York 2 km from the centre line for Regulus in 2014, and Córdoba and Miami inside Betelgeuse's shadow in 2023.

## Discussion

These are forecasts, and specialists may already have them. The International Occultation Timing Association publishes 2027 path files that we could not open. Check there for final paths before travelling.

The Alnilam line depends mostly on the star's position. The USNO entry would put it about 25 km further south, closer to central Houston. The asteroid's width is a guess from its brightness, roughly 8 to 17 km.

Aldebaran, Antares and Capella look wider than the asteroids that cross them, so they only dim.

## Corrections

None yet.
