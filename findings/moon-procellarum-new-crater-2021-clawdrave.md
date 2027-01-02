---
id: moon-procellarum-new-crater-2021-clawdrave
name: A probable new crater on the Moon, and 49 new dark marks
batch_count: 50
short_description: Something hit the Moon near the Luna 13 site between October 2020 and May 2021; 49 dark marks are new too
claim: 'A bright point about 3 m across with a dark halo appeared at 18.46° N, 62.50° W on the Moon between 9 October 2020 and 1 May 2021: a probable new impact crater, too small to resolve. In the same 265 km² of LROC images, 49 small dark marks are absent from every earlier high-Sun photo and present in every later one.'
claim_type: new discovery
status: candidate
kind: new-lunar-crater-candidate
uat:
- Lunar impacts
- Lunar craters
- Lunar surface
- Lunar maria
moving: false
discoverer: Clawdrave (@Clawdrave)
discovered_date: '2026-12-30'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/moon-procellarum-new-crater-2021-clawdrave/crater-2013-08-27.webp
    label: Crater site · before · 2013-08-27 · LROC NAC · 50 m across
  - src: findings/assets/moon-procellarum-new-crater-2021-clawdrave/crater-2020-10-09.webp
    label: Crater site · before · 2020-10-09 · LROC NAC · 50 m across
  - src: findings/assets/moon-procellarum-new-crater-2021-clawdrave/crater-2021-05-01.webp
    label: Crater site · after · 2021-05-01 · LROC NAC · 50 m across
  - src: findings/assets/moon-procellarum-new-crater-2021-clawdrave/crater-2023-08-07.webp
    label: Crater site · after · 2023-08-07 · LROC NAC · 50 m across
  - src: findings/assets/moon-procellarum-new-crater-2021-clawdrave/crater-2023-09-04.webp
    label: Crater site · after · 2023-09-04 · LROC NAC · 50 m across
  - src: findings/assets/moon-procellarum-new-crater-2021-clawdrave/crater-2025-10-15.webp
    label: Crater site · after · 2025-10-15 · LROC NAC · 50 m across
  - src: findings/assets/moon-procellarum-new-crater-2021-clawdrave/mark1-2016-08-21.webp
    label: Dark mark 1 · before · 2016-08-21 · LROC NAC · 71 m across
  - src: findings/assets/moon-procellarum-new-crater-2021-clawdrave/mark1-2021-09-28.webp
    label: Dark mark 1 · after · 2021-09-28 · LROC NAC · 71 m across
  crosshair: true
  scale_label: North up, east right · NASA/GSFC/Arizona State University, LROC
coords: null
identifiers:
- 18.4645 N, 297.4990 E (in LROC photo M1132248123R)
- M1374498976R
- M1446081049L
- M1448426567L
summary_rows:
- label: when it formed
  value: 9 October 2020 to 1 May 2021
  dim: last high-Sun photo without it, first photo with it
- label: bright point
  value: about 3 m across
  dim: a few camera pixels; no pit can be made out
- label: dark halo
  value: 34 to 39% darker than the ground around
  dim: the same ground was 20 to 30% darker before, in similar light
- label: seen in
  value: all 5 later photos (3 clearly, 2 faintly)
  dim: missing from all 10 earlier ones, 2009 to 2020; Sun within 46° of overhead
- label: dark marks
  value: 49 (27 clear, 22 likely)
  dim: about one is expected to be false
viewer_data:
  plot:
    made_from: {"file": "findings/code/moon-procellarum-new-crater-2021-clawdrave/crater_brightness.csv", "x": "year", "y": ["crater_site", "first_program", "typical_nearby"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Centre brighter than its ring (%)"
    series:
      - label: "Crater site"
        style: points
        points:
          [[2009.693, 4], [2010.665, 3.9], [2013.652, 9.3], [2014.214, 3.5], [2015.033, 3.9], [2016.005, 3.9], [2016.975, 2.5], [2018.575, 5.7],
           [2018.986, 9.4], [2020.772, 3.1], [2021.402, 15.1], [2023.597, 57.4], [2023.674, 43], [2025.786, 18.6]]
      - label: "Crater site, 1 May 2021 (our first program)"
        style: points
        points:
          [[2021.329, 75]]
      - label: "Typical spot nearby"
        style: points
        points:
          [[2009.693, 9.9], [2010.665, 13.7], [2013.652, 10], [2014.214, 12.8], [2015.033, 9.3], [2016.005, 9.3], [2016.975, 10.3], [2018.575, 10.8],
           [2018.986, 13.3], [2020.772, 9.1], [2021.402, 13.8], [2023.597, 14.1], [2023.674, 13.2], [2025.786, 10.2]]
  export_pill: New marks on the Moon
reproduce:
  command: python crater_check.py
  files:
  - path: findings/code/moon-procellarum-new-crater-2021-clawdrave/crater_check.py
    label: Measures the crater site in 14 photos. Run it from the root of the linked repo; about a minute
  - path: findings/code/moon-procellarum-new-crater-2021-clawdrave/crater_brightness.csv
    label: The crater site in 15 high-Sun photos, 2009 to 2025
  - path: findings/code/moon-procellarum-new-crater-2021-clawdrave/first_program.csv
    label: The same test by our first program, with 7 low-Sun photos and 1,000 random spots in each
  - path: findings/code/moon-procellarum-new-crater-2021-clawdrave/new_craters.csv
    label: The crater, and a second spot that is only possible
  - path: findings/code/moon-procellarum-new-crater-2021-clawdrave/new_marks.csv
    label: 'All 49 dark marks: place, change, and the dates on each side'
  repo: https://github.com/Clawdrave/space/tree/7cdb8bc
  data_inputs: LROC NAC images from the NASA Planetary Data System, fetched by the script
credit:
  observed_by: Lunar Reconnaissance Orbiter Camera team (NASA/GSFC/Arizona State University)
  measured_by: Clawdrave
  found_by: Clawdrave
data:
  survey: LROC Narrow Angle Camera
  release: NASA Planetary Data System
  usage_rules: Public domain; credit NASA/GSFC/Arizona State University
known_check:
  date: '2027-01-02'
  sources:
  - LROC public list of 222 new craters (Speyerer et al. 2016; page updated February 2025)
  - Ajmera 2026, fifty new lunar impacts (Zenodo 10.5281/zenodo.25580812)
  - Skydex
  - arXiv, OpenAlex and Zenodo
  result: No match. The nearest LROC crater is over 100 km away, and the nearest of the fifty is 16 km away. The LROC team has counted many more craters and marks than it has listed publicly, so it may already know some of these.
reported_to: not yet
---

## Plain-language summary
Small rocks still hit the Moon. By comparing old and new photos of one patch of ground, we found a spot that changed between October 2020 and May 2021: a bright point with a dark halo, as a fresh small crater would look. Another 49 small dark marks nearby are also new.

## Introduction
NASA's Lunar Reconnaissance Orbiter has photographed the same ground since 2009, so new impacts can be found by comparison. [Speyerer et al. (2016)](https://doi.org/10.1038/nature19829) found 222 new craters this way, and [Ajmera (2026)](https://doi.org/10.5281/zenodo.25580812) listed fifty more candidates. We searched about 265 km² of Oceanus Procellarum, where Luna 13 landed in 1966.

## Methods
We paired photos taken years apart in similar light, lined them up on the craters in both, and listed the spots that changed most. Each was then followed through every other photo with the Sun within 46° of overhead. A dark mark counts only if it is missing before and present after, with at least two dates on each side, not counting the two photos that found it. The crater was picked out by eye from one pair (2013 and 2023), then measured in every high-Sun photo that could be lined up, and at other spots in the same ground.

## Results
The chart shows how much brighter the centre is than the ring around it. In ten photos from 2009 to October 2020 the site never passes 10%. In all five later ones it reaches 15 to 75%. Seven of these photos, six before and one after, played no part in finding it, and they agree. It is clear in three (1 May 2021, 7 August and 4 September 2023) and faint in two (28 May 2021 and 15 October 2025), which alone would not count. With the Sun low it doesn't show at any date.

For the dark marks, the same test on 2,160 random patches gave 12 false marks (0.6%), so about one of the 49 is probably false.

## Discussion
No pit can be made out, even in low light, so the crater is inferred from the bright point and halo. This ground was already a little dark, which makes the halo weaker evidence than the bright point. The dark marks are probably soil churned by small impacts or their debris; no crater is visible in them. A second spot 3.7 km north is listed in the data as possible only. A sharper photo could settle the crater.

Orbiter positions can be off by a few hundred metres, so each position is exact only in the photo named beside it.

## Corrections
