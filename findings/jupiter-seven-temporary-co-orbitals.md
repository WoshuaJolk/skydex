---
id: jupiter-seven-temporary-co-orbitals
name: "Seven asteroids keeping step with Jupiter"
short_description: "Seven known asteroids orbit the Sun in step with Jupiter for at least 1,000 years in simulations."
claim: "Seven known asteroids (2013 RO195, 2023 OY20, 2023 QT49, 2023 RY21, 2023 TM94, 2024 YW28 and 2025 TC71) appear to share Jupiter’s 1:1 resonance for a time. All 200 trial orbits for each stay in step for at least 1,000 years in our simulations."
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
viewer: figure
images:
  cutout: null
  figure: "findings/assets/jupiter-seven-temporary-co-orbitals/figure.webp"
  figure_caption: "Simulated paths over about 1,000 years, looking down on the Sun and turning with Jupiter (orange)."
coords:
  ra_deg: null
  dec_deg: null
identifiers: ["2013 RO195", "2023 OY20", "2023 QT49", "2023 RY21", "2023 TM94", "2024 YW28", "2025 TC71"]
summary_rows:
  - label: "Simulated 1:1 resonance"
    value: "200 of 200 copies, each"
    dim: "For at least 1,000 years"
  - label: "Longest estimated median stay"
    value: "2023 RY21, about 500,000 yr"
    dim: "A longer run with 20 copies. Of these, 18 left within a million years."
  - label: "Shortest median time left"
    value: "2023 TM94, about 1,800 yr"
    dim: "5% of copies gone by 1,300 yr"
  - label: "Latest arrival in the model"
    value: "2023 OY20"
    dim: "Entered the resonance about 470 years ago in simulations."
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
      label: "Runs one orbit per asteroid for about 1,000 years. Run again with --nojupiter for the control. The catalogue gives the 200-copy results."
    - path: findings/code/jupiter-seven-temporary-co-orbitals/catalog.csv
      label: "Orbits, stay times and type for all seven"
  data_inputs: "Minor Planet Center astrometry; JPL orbits; public Pan-STARRS1 and DECam images"
credit:
  observed_by: "The surveys and observers listed at the Minor Planet Center for each asteroid; Pan-STARRS1; DECam"
  measured_by: "Harvey Yorke, with AI agents; literature search with Valyu"
  found_by: "The discovery surveys found the asteroids. Harvey Yorke reports these seven candidate co-orbitals."
data:
  survey: "Minor Planet Center; Pan-STARRS1; DECam"
  release: "MPC orbit database, December 2026"
  usage_rules: "Public data; no survey pixels shown"
known_check:
  date: "2026-12-26"
  sources: ["Greenstreet et al. (arXiv:2309.06609)", "Pan & Gallardo (arXiv:2410.20015)", "Di Ruzza et al. (arXiv:2209.05219)", "MNRAS 2023 (stad2697, stad3603)", "arXiv", "Valyu", "GitHub", "Skydex"]
  result: "We found no earlier named identification of these seven as Jupiter co-orbitals. Ding, Qi & Qiao (2023, stad2697) counted 22 mixed cases without naming them. These could include 2013 RO195. The other six were designated later. Our search of supplementary lists was incomplete."
reported_to: "not yet"
---

## Plain-language summary

Seven known asteroids keep pace with Jupiter in our simulations. Look down on the Sun and turn with Jupiter, and some seem to loop around it. They still orbit the Sun.

## Introduction

Many of Jupiter’s Trojans can stay in step for billions of years. Greenstreet, Gladman & Jurić listed 27 temporary companions from orbits known in August 2022. None of our seven appears by name on that list.

## Methods

We followed 14,935 asteroids and tried 200 orbits per candidate within the measurement errors. A separate analysis refitted the original positions. Its rule picked out all 27 known companions and rejected 36 of 40 ordinary asteroids. Adding an angle check before testing our candidates gave 26 of 27 and 40 of 40 on the same controls. Without Jupiter’s pull all seven best-fit orbits gained or lost a full lap within 1,000 years.

## Results

| Asteroid | Simulated motion | Median time left in resonance |
|---|---|---|
| 2023 RY21 | quasi-satellite | over 20,000 yr |
| 2024 YW28 | wide quasi-satellite | over 20,000 yr |
| 2023 QT49 | trailing side, then quasi-satellite | over 20,000 yr |
| 2023 OY20 | trailing side | 5,600 yr |
| 2013 RO195 | wide compound quasi-satellite | 5,000 yr |
| 2025 TC71 | quasi-satellite | 2,200 yr |
| 2023 TM94 | wide quasi-satellite | 1,800 yr |

Images from 2010 to 2013 extended the records for 2023 QT49, 2023 TM94, 2024 YW28 and 2025 TC71. Our fits now cover at least 12 years for each of the seven.

![Simulated paths over about 1,000 years, looking down on the Sun and turning with Jupiter (orange)](findings/assets/jupiter-seven-temporary-co-orbitals/figure.webp)

## Discussion

How we classify each orbit and when we think it will leave depend on the rule and the starting orbit. For 2013 RO195 the middle 90% of our trials give about 3,700 to 17,300 years. An independent calculation would help.

## Corrections

27 December 2026. Clarified the rotating view, the script and its checks, and the limits on departure times and credit for earlier work.
