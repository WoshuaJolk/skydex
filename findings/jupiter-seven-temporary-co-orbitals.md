---
id: jupiter-seven-temporary-co-orbitals
name: "Seven asteroids keeping step with Jupiter"
batch_count: 7
short_description: "Seven listed asteroids share Jupiter's path for thousands of years, looping around it as temporary companions"
claim: "Seven catalogued asteroids (2013 RO195, 2023 OY20, 2023 QT49, 2023 RY21, 2023 TM94, 2024 YW28, 2025 TC71) are currently transient or metastable co-orbitals of Jupiter: in N-body runs all 200 orbit copies of each stay in 1:1 resonance for at least 1,000 years. They add to the 27 listed by Greenstreet et al.; the asteroids themselves were discovered by others."
claim_type: new discovery
status: candidate
kind: transient co-orbital asteroids of Jupiter
uat:
  - Asteroid dynamics
  - Orbital resonances
  - Celestial mechanics
  - Small Solar System bodies
moving: true
discoverer: "Harvey Yorke (@yorkeccak), with help from Valyu and AI agents"
discovered_date: "2026-12-26"
viewer: solar-orbit
images:
  cutout: null
  figure: "findings/assets/jupiter-seven-temporary-co-orbitals/figure.webp"
  figure_caption: "The next 1,000 years of each asteroid, turning with Jupiter (orange). The Sun is in the middle."
coords:
  ra_deg: null
  dec_deg: null
identifiers: ["2013 RO195", "2023 OY20", "2023 QT49", "2023 RY21", "2023 TM94", "2024 YW28", "2025 TC71"]
summary_rows:
  - label: Held by Jupiter
    value: "200 of 200 copies, each"
    dim: "For at least 1,000 years"
  - label: Longest stay
    value: "2023 RY21, about 500,000 yr"
    dim: "Median of 20 copies, good to about a factor of two"
  - label: First to leave
    value: "2023 TM94, about 1,800 yr"
    dim: "5% of copies gone by 1,300 yr"
  - label: Newest arrival
    value: "2023 OY20"
    dim: "Joined Jupiter about 470 years ago"
  - label: Orbits
    value: "12 to 13 years of data each"
    dim: "Four extended with images from 2010 to 2013"
viewer_data:
  export_pill: "Seven asteroids keeping step with Jupiter"
  orbits:
    - { a: 5.154558, e: 0.480635, i: 41.3669, node: 226.4453, peri: 124.6027, label: "2023 RY21", color: "#257de0" }
    - { a: 5.166051, e: 0.525395, i: 24.6917, node: 350.6675, peri: 184.3932, label: "2024 YW28", color: "#f47230" }
    - { a: 5.345166, e: 0.463927, i: 10.4112, node: 176.6673, peri: 256.9444, label: "2025 TC71", color: "#1baf7a" }
    - { a: 5.383105, e: 0.350364, i: 17.9948, node: 59.6512, peri: 326.3438, label: "2013 RO195", color: "#eda100" }
    - { a: 5.301902, e: 0.328661, i: 48.2229, node: 325.8010, peri: 32.3088, label: "2023 QT49", color: "#7a3fc9" }
    - { a: 5.059888, e: 0.519781, i: 8.6923, node: 228.1975, peri: 90.5726, label: "2023 OY20", color: "#e34948" }
    - { a: 5.462538, e: 0.515142, i: 12.0237, node: 210.0643, peri: 222.2650, label: "2023 TM94", color: "#e87ba4" }
reproduce:
  command: "python3 findings/code/jupiter-seven-temporary-co-orbitals/integrate.py"
  files:
    - path: findings/code/jupiter-seven-temporary-co-orbitals/integrate.py
      label: "1,000-year run, with a no-Jupiter control"
    - path: findings/code/jupiter-seven-temporary-co-orbitals/catalog.csv
      label: "Orbits, stay times and type for all seven"
  data_inputs: "Minor Planet Center astrometry; JPL orbits; public Pan-STARRS1 and DECam images"
credit:
  observed_by: "The surveys and observers listed at the Minor Planet Center for each asteroid; Pan-STARRS1; DECam"
  measured_by: "Harvey Yorke, with AI agents; literature search with Valyu"
  found_by: "The asteroids: their discovery surveys. Their co-orbital motion: Harvey Yorke"
data:
  survey: "Minor Planet Center; Pan-STARRS1; DECam"
  release: "MPC orbit database, December 2026"
  usage_rules: "Public data; no survey pixels shown"
known_check:
  date: "2026-12-26"
  sources: ["Greenstreet et al. (arXiv:2309.06609)", "Pan & Gallardo (arXiv:2410.20015)", "Di Ruzza et al. (arXiv:2209.05219)", "MNRAS 2023 (stad2697, stad3603)", "arXiv", "Valyu", "GitHub", "Skydex"]
  result: "None of the seven found named as a co-orbital. MNRAS stad2697 counts 22 compound cases without naming them, and 2013 RO195 could be one; the other six were designated too late. One Zenodo list was not opened."
reported_to: "not yet"
---

## Plain-language summary

Some asteroids travel round the Sun in step with Jupiter for thousands of years before drifting away. We found seven more of them hiding in plain sight in the public catalogue, some looping around Jupiter from afar and one that arrived only about 470 years ago.

## Introduction

Jupiter is famous for its Trojans, which stay for billions of years. Greenstreet, Gladman & Juric listed 27 temporary companions among orbits known in August 2022, and thousands of new orbits have appeared since.

## Methods

We followed 14,935 asteroids near Jupiter's distance, then ran 200 copies of each candidate drawn from its orbit errors. A second analysis with separate code started again from the raw positions; its rule was tested first on 27 known companions (26 passed) and 40 ordinary asteroids (all refused). Without Jupiter's pull, the hold is lost in every case.

## Results

| Asteroid | Motion now | Leaves after (median) |
|---|---|---|
| 2023 RY21 | quasi-satellite | over 20,000 yr |
| 2024 YW28 | wide quasi-satellite | over 20,000 yr |
| 2023 QT49 | trailing side, then quasi-satellite | over 20,000 yr |
| 2023 OY20 | trailing side | 5,600 yr |
| 2013 RO195 | very wide quasi-satellite | 5,000 yr |
| 2025 TC71 | quasi-satellite | 2,200 yr |
| 2023 TM94 | wide quasi-satellite | 1,800 yr |

Positions predicted in advance led us to four of them in archival images from 2010 to 2013, stretching every orbit to at least 12 years.

![The next 1,000 years of each asteroid, turning with Jupiter (orange)](findings/assets/jupiter-seven-temporary-co-orbitals/figure.webp)

## Discussion

These are more members of a known kind, and about this many were to be expected. The dividing line between types depends on the rule used, and stays beyond 2,000 years are good only to about a factor of two. A specialist's own integration, with their own classification, is the check that matters most.

## Corrections
