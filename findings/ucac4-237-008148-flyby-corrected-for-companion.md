---
id: ucac4-237-008148-flyby-corrected-for-companion
name: UCAC4 237-008148 passed farther away than listed
short_description: "A famous close visitor passed the Sun about three times farther out than listed, once its companion is counted"
claim: "UCAC4 237-008148 passed the Sun at 0.60 parsecs (95% range 0.39 to 0.86) 1.17 million years ago, not at the 0.21 parsecs listed from Gaia DR3 and DR4. The listed value follows the bright star alone; its companion, 1.42 arcseconds away, holds about 42% of the mass and is itself moved by an unseen body."
claim_type: independent test of a published result
kind: stellar-flyby
uat:
- Close encounters
- Visual binary stars
- Astrometric binary stars
- Oort Cloud
moving: false
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/ucac4-237-008148-flyby-corrected-for-companion/motion.webp
  figure_caption: "Motion of the bright star (orange) and of the pair (blue dots: possible values). Nearer the middle means a closer pass."
coords:
  ra_deg: 92.731031
  dec_deg: -42.767608
  epoch_mjd: null
identifiers:
- UCAC4 237-008148
- Gaia DR4 5571232118090082816
- Gaia DR4 5571232122388492800
summary_rows:
- label: closest pass
  value: "0.60 parsecs"
  dim: "95% range 0.39 to 0.86 (2.0 light-years)"
- label: listed until now
  value: "0.21 parsecs"
  dim: "bright star alone"
- label: when
  value: "1.17 million years ago"
- label: companion
  value: "140 au away on the sky"
  dim: "1.42 arcseconds, about 0.4 Suns"
- label: unseen body around the companion
  value: "about 0.11 Suns"
  dim: "if dark; period 5.5 to 23 years"
viewer_data: {}
reproduce:
  command: python3 findings/code/ucac4-237-008148-flyby-corrected-for-companion/reproduce.py
  files:
  - path: findings/code/ucac4-237-008148-flyby-corrected-for-companion/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/ucac4-237-008148-flyby-corrected-for-companion/reproduce.py
    label: Motions, checks and closest pass, from the tables below
  - path: findings/code/ucac4-237-008148-flyby-corrected-for-companion/galaxy.py
    label: Path of a star and the Sun through the Milky Way
  - path: findings/code/ucac4-237-008148-flyby-corrected-for-companion/output.txt
    label: What reproduce.py prints
  - path: findings/code/ucac4-237-008148-flyby-corrected-for-companion/visits.csv
    label: Gaia's position of each star at each visit
  - path: findings/code/ucac4-237-008148-flyby-corrected-for-companion/draws.csv
    label: 2,000 draws from the fit
  - path: findings/code/ucac4-237-008148-flyby-corrected-for-companion/fetch.py
    label: Rebuilds visits.csv from the Gaia archive
  repo: null
  data_inputs: Gaia DR4 epoch astrometry, read from the public ESA archive by fetch.py
credit:
  observed_by: ESA Gaia
  measured_by: Gaia DPAC, and Vedant Badoni with Claude (Anthropic)
  found_by: "The close pass was known since Gaia DR2 (Bailer-Jones 2018), and Bailer-Jones (2022) flagged the star as a probable wide binary. Correction for the companion by Vedant Badoni with Claude (Anthropic), which wrote and ran the analysis"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: Public archive data. This work uses data from the ESA mission Gaia, processed by the Gaia DPAC.
known_check:
  date: '2026-12-27'
  sources:
  - Bailer-Jones 2018 and 2022 lists of close passes (Gaia DR2 and DR3)
  - Taylor (2026), close passes in Gaia DR4
  - StePPeD database of stellar passes, release 3.3, all 59 objects
  - Two public Gaia DR4 searches on GitHub (guillochon/gaia-dr4-ideas and Zer0codestuff/exploringtheuniverse)
  - All files of Skydex on 27 December 2026, searched by Gaia number and name
  - arXiv, OpenAlex full text, GitHub code search and general web search
  result: "The pass is well known, always from the bright star alone: 0.21 parsecs in Taylor (2026), 0.20 in StePPeD, which notes that data on the rest of the system were lacking. Zer0codestuff allowed for unseen companions in general and gave 0.21 (0.19 to 0.66), without using the companion Gaia sees. No source found that corrects for it. SIMBAD could not be reached that day, and a Zenodo list of 2,074 single-star passes (record 24885340) could not be opened."
reported_to: not yet
---

## Plain-language summary

UCAC4 237-008148 is listed as one of the closest stars ever to pass the Sun, at 0.7 light-years about 1.2 million years ago. It has a companion that the lists left out, and once it is counted, the pass was about three times farther out, near 2 light-years.

## Introduction

This pass has been traced back with Gaia many times ([Bailer-Jones 2022](https://arxiv.org/abs/2207.06258), [Potemine 2024](https://arxiv.org/abs/2402.13015), [Taylor 2026](https://doi.org/10.3847/2515-5172/aeccdb)), always from the bright star alone. Bailer-Jones flagged it as a probable wide binary, so its own motion may differ from that of the pair.

## Methods

We refitted both stars from Gaia DR4's raw visits. The companion does not move in a straight line: a straight path misses its positions by 2.3 mas, so we fitted its motion together with the orbit of an unseen body around it. We then followed the centre of mass of the whole system back through a model of the Milky Way. As a test we planted 200 made-up systems at the same visits; in the 114 the method could sample well, the true motion fell inside the 95% range 95% of the time, and inside the 68% range 63% of the time.

## Results

| Motion used | Closest pass (95% range) |
|---|---|
| Bright star alone | 0.22 pc (0.21 to 0.23) |
| **Pair, with the companion's hidden orbit** | **0.60 pc (0.39 to 0.86)** |
| Pair, second model of the Galaxy | 0.61 pc (0.39 to 0.88) |
| Pair, heavier bright star (0.80 Suns) | 0.57 pc (0.37 to 0.81) |
| Pair, with Gaia DR4's own weak orbit | 0.66 pc (0.41 to 1.44) |

No draw from the main fit comes closer than 0.25 parsecs. The time of the pass, 1.17 million years ago, hardly changes.

## Discussion

Gaia watched the companion for five years, less than one turn of its hidden orbit, so the range is wide. Treating the companion as moving straight would give 1.2 parsecs, which is wrong for the same reason the listed value is. We left out three visits where the bright star sat almost on top of the companion along the scan, a cut made after seeing them fit badly. We assume one unseen body, and that the companion is bound to the bright star. More years of Gaia data, or speeds of the companion over several years, would pin down its orbit and the distance.
