---
id: average-asteroid-carbon-dioxide-limits
name: "Too little carbon dioxide to see: 90,301 pictures of Jupiter's Trojans, Hildas and comet-like asteroids added up"
short_description: "The average body loses at most 14 grams (comet-like paths), 53 (Hildas) and 47 (Trojans) of carbon dioxide a second"
claim: "We added up 90,301 SPHEREx pictures of asteroids, taken at 4.08 to 4.41 micrometers, and see no carbon dioxide gas. By the recipe fixed before the count, the average asteroid on a comet-like path loses at most 14 grams a second, the average Hilda at most 53, the average Trojan of Jupiter at most 47 (95 in 100 sure, for gas of 50 kelvin). Other ways to count the same pictures give 6 to 19, 31 to 71 and 37 to 74. One by one, no leak was seen at 1,742 Hildas and 7,250 Trojans: fewer than about 1 in 435 Hildas and 1 in 900 Trojans gave off 5 kilograms a second on the days of the pictures. These are limits. Most bodies could lose nothing and a few more. Kondojiro and Don Quixote, which do leak, are left out of the average. Ice under a crust, a leak that sleeps and other gases stay unseen."
claim_type: null-result
kind: population-limit
uat:
- Asteroids
- Jupiter trojans
- Hilda group
- Infrared photometry
moving: true
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2027-01-01'
status: finding
viewer: figure
images:
  cutout: null
  figure: findings/assets/average-asteroid-carbon-dioxide-limits/averages.webp
  figure_caption: "Dot: average loss of carbon dioxide for one body, in grams a second, with its error. A dot below zero means noise. Upright bar: the most the average body can lose, 95 in 100 sure, by the recipe fixed before the count. Pale bar: where this limit lands in seven other ways of counting the same pictures. Dashed: the small body 39P/Oterma, seen by the Webb telescope 5.8 au from the Sun (Harrington Pinto and others 2023)."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: "Asteroids on comet-like paths"
  value: "at most 14 grams a second"
  dim: "4,351 bodies, 30,390 pictures, 2.9 au from the Sun. Other ways to count: 6 to 19"
- label: Hildas
  value: "at most 53 grams a second"
  dim: "1,776 bodies, 11,076 pictures, 4.0 au. Other ways to count: 31 to 71"
- label: "Trojans of Jupiter"
  value: "at most 47 grams a second"
  dim: "7,413 bodies, 48,835 pictures, 5.2 au. Other ways to count: 37 to 74"
- label: One by one
  value: "no leak at 1,742 Hildas and 7,250 Trojans"
  dim: "5 kilograms a second would have shown at about 1,306 and 2,705 of them"
- label: What was counted
  value: "the average body"
  dim: "without single looks that stand far out, and without Kondojiro and Don Quixote, which do leak"
- label: Strongest doubt
  value: "faint stars make the sky around each body look too bright"
  dim: "the fit swallows this, the averages hardly move, but the limits do"
reproduce:
  command: python3 findings/code/average-asteroid-carbon-dioxide-limits/check.py
  files:
  - path: findings/code/average-asteroid-carbon-dioxide-limits/check.py
    label: "Counts the averages, limits and searches again (plain Python, no packages)"
  - path: findings/code/average-asteroid-carbon-dioxide-limits/README.md
    label: "Columns, all tests, every change after the plan, and what the program does not count again"
  - path: findings/code/average-asteroid-carbon-dioxide-limits/bodies-comet-like.csv
    label: "Each asteroid on a comet-like path: its own leak and error"
  - path: findings/code/average-asteroid-carbon-dioxide-limits/bodies-hildas.csv
    label: "The same for the Hildas"
  - path: findings/code/average-asteroid-carbon-dioxide-limits/bodies-trojans.csv
    label: "The same for the Trojans"
  - path: findings/code/average-asteroid-carbon-dioxide-limits/bodies-ordinary.csv
    label: "The same for the ordinary asteroids"
  - path: findings/code/average-asteroid-carbon-dioxide-limits/sums.json
    label: "Sums over all bodies, for the true color and seven false ones, from which the program works out averages and errors"
  - path: findings/code/average-asteroid-carbon-dioxide-limits/looks-hildas.csv
    label: "The search one by one: 3,092 looks at Hildas"
  - path: findings/code/average-asteroid-carbon-dioxide-limits/looks-trojans.csv
    label: "The search one by one: 13,980 looks at Trojans"
  - path: findings/code/average-asteroid-carbon-dioxide-limits/planted.csv
    label: "400 invented glows and how many were found"
  repo: null
  data_inputs: "SPHEREx level 2 images (public at Amazon, nasa-irsa-spherex); Lowell Observatory's list of orbits; AllWISE"
credit:
  observed_by: "SPHEREx (April 2025 to November 2026)"
  measured_by: "@emrgnt-cmplxty, from public pictures"
  found_by: "@emrgnt-cmplxty"
data:
  survey: "SPHEREx"
  release: "Level 2 images, detector 5, April 2025 to November 2026; Lowell Observatory's orbits of 26 December (comet-like paths) and 30 December 2026 (Hildas, Trojans); AllWISE"
  usage_rules: "Public archive data. SPHEREx is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, funded by NASA; its data come from IRSA. Our tables, picture and text: CC BY 4.0. The program: Apache-2.0."
known_check:
  date: '2027-01-01'
  sources:
  - "Skydex: live list, 28 hunts, open and merged pull requests"
  - "arXiv by subject (Trojans, Hildas, SPHEREx asteroids, added-up asteroids, carbon dioxide at asteroids), three web searches on the day, more on the day before"
  - "Read: Harrington Pinto and others 2023 (arXiv 2309.11486), Hsieh and others 2025 (arXiv 2411.07435), Wong and others 2024 (arXiv 2311.11531), Gillan and others 2025 (arXiv 2512.11204); summaries only: Sonnett and others 2011 (arXiv 1108.3095), Perna and others 2018 (arXiv 1712.08502)"
  result: "In none of the places asked on 1 January 2027 did we find an average for the gas of asteroids, or a search for carbon dioxide gas at Hildas or Trojans. The register of papers ADS wasn't asked."
reported_to: "not yet"
---

## Plain-language summary

**We saw no carbon dioxide, even with the pictures of about 13,500 asteroids added up.** Many asteroids far from the Sun may be icy inside. If bare frozen carbon dioxide met sunlight there, it would turn into gas. The space telescope SPHEREx sees this gas at 4.26 micrometers, a color our air blocks. One picture of one asteroid can't show a few grams a second. Thousands together can. The average body loses at most some tens of grams a second.

## Introduction

- **Asteroids on comet-like paths** move as comets do, and many are thought to be burnt-out comets. (Their Tisserand number, a measure of how strongly Jupiter shapes the path, is below 3.) Some ordinary asteroids of the outer belt are among them.
- **Hildas** go around the Sun three times while Jupiter does so twice.
- **Trojans** share Jupiter's path, ahead of it or behind it. Both groups are mostly dark and reddish, as comet cores are.

One asteroid on a comet-like path, [Kondojiro](https://skydex.org/kondojiro-carbon-dioxide-june-2025), gave off 5 kilograms a second in 2025. Do the others leak a little?

## Methods

One fit to all pictures of a group: each look has its own rock light (warmth and reflected sunlight), all share its slope and bend in color, and all share one leak. That leak is the average.

- **It is an average per body,** not per light or per surface: grams a second for one asteroid. Sharp looks count more, but no body more than four times the middle one. The ten strongest make up at most 2 in 100.
- **The error** has two parts: bodies drawn by lot, and the same fit at seven false colors where no gas glows.
- **Left out:** Kondojiro and Don Quixote, which leak, two bodies known for dust, two looks that an earlier search had flagged, and every look more than 5 errors from zero, up or down (51 looks). Kondojiro and Don Quixote alone would add about 3 grams to the average of their group.

Plan and marks were fixed and read by a second agent first. Each group was opened once.

## Results

| Group | Bodies | Distance from the Sun, au | Carbon dioxide, grams a second | At most | Other ways to count |
|---|--:|--:|--:|--:|--:|
| Comet-like paths | 4,351 | 2.9 | -5 ± 9 | **14** | 6 to 19 |
| Hildas | 1,776 | 4.0 | 9 ± 26 | **53** | 31 to 71 |
| Trojans | 7,413 | 5.2 | 15 ± 20 | **47** | 37 to 74 |
| Ordinary asteroids | 468 | 2.9 | 9 ± 12 | 28 | |

*1 au is the distance from the Earth to the Sun. "At most": 95 in 100 sure, for gas of 50 kelvin. For 100 kelvin: 18, 64 and 62.*

**How little is that?** A patch of bare frozen carbon dioxide 7 or 8 meters wide gives off 14 grams a second in sunlight at 2.9 au. For Hildas and Trojans the patch is 20 to 30 meters wide. The middle bodies are about 2.5, 7 and 10 kilometers wide, if they reflect 5% of the light. The Webb telescope saw 44 grams a second at [39P/Oterma](https://arxiv.org/abs/2309.11486), a small comet-like body 5.8 au from the Sun.

**One by one.** Our rule called five lights. All five stand still in the sky, so none belongs to an asteroid. A leak of 5 kilograms a second would have shown at about 1,306 Hildas and 2,705 Trojans, one of 10 kilograms at 1,526 and 6,073. At the five Trojans that NASA's Lucy will visit we see nothing: at most 1.0 to 3.6 kilograms a second in each look.

**What it doesn't mean:**
- Not "no asteroid leaks". If one Trojan in 20 lost 900 grams a second and the others nothing, we wouldn't know.
- Not "no ice". It may lie under a crust.
- Only carbon dioxide, only on the days of the pictures. Most bodies were seen on one to three days.

## Discussion

**Tests before the count**

| Test | Outcome |
|---|---|
| 7 grams a second laid into the pictures beside the comet-like bodies, before stars and sky were taken off | 0.99 of it came back |
| Ten sets of invented rocks with wrong warmth or color | none shows gas |
| Empty sky beside the bodies, in ten parts | worst part 2.9 errors off, 4 allowed |
| 400 invented leaks at Hildas and Trojans | 281 of the 289 strong ones found |
| Cloud or point? | **failed**, passed after one repair at six new places |
| Our forecast: a limit below 10 for comet-like paths | **missed**, it is 14 |

**Strongest doubt: the sky.** We take listed stars off the circle around a body, but not off the ring of sky around it. So the pictures come out too dark, on average by 0.03 millijansky. At a Trojan that is four times the light of 47 grams a second. The fit swallows nearly all of it, because the rock's light may float freely in each look. This was noticed only after the count. With a term of its own for the dark sky the averages stay (-4, 10 and 16), and the limits become 6, 31 and 69. If the sky's fault has a color of its own, they are 7, 71 and 74. We keep the limits of the plan and show the others beside them.

**Other doubts**
- Empty sky beside the Trojans gave -11 ± 5 grams (random error alone). If that is no accident, their limit is nearer 60.
- The rock's own light is 1.6 to 2 times as strong as a glow at our limits. The false colors test its curve, but a fault only at 4.26 micrometers would escape. The ordinary asteroids can't rule it out: their own limit is 28, and they shine less at this color.
- Frozen carbon dioxide takes light away at the same color. Webb saw such a dip, 3.6%, [at the Trojan Eurybates](https://arxiv.org/abs/2311.11531). On all bodies it would hide about 1 gram, a dip of 20% up to 7.
- If the gas flows twice as fast as we assume, all limits double.

**Changes after the plan**
- Before the count: the test "cloud or point" repaired, the pattern of the gas's fine lines corrected, looks beyond 5 errors left out. What "as for the first group" means for Hildas and Trojans was written down before their light was read, but reached our record only with the result.
- After the count: two bodies with wrongly read paths taken out (the limit went from 14.1 to 14.3).

**Small print.** Three bodies stand in two groups, and 535 of the 13,540 have too few pictures to have a say. We also looked again at 61 comet-like asteroids near the Earth. One light there can't be judged, because a particle hit a comparison picture. Its name waits for a new measurement.

**Earlier work.** In none of the places asked on 1 January 2027 did we find an average for the gas of asteroids, or a search for carbon dioxide gas at Hildas or Trojans. For dust, [Sonnett and others (2011)](https://arxiv.org/abs/1108.3095) saw faint activity in the sum of 924 belt asteroids. [Gillan and others (2025)](https://arxiv.org/abs/2512.11204) call the Trojan 2020 RX133 likely active after one night; it is too faint for our list. At one body Webb does far better: less than 6 grams a second at the belt comet [358P](https://arxiv.org/abs/2411.07435). [Varun Mathur](https://skydex.org/spherex-spectra-761-solar-system-bodies) has SPHEREx spectra of 761 bodies, 16 Trojans among them.

**What would settle it:** Webb on a few Trojans. Lucy passes Eurybates in August 2027.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
