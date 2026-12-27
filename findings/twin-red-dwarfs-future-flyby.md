---
id: twin-red-dwarfs-future-flyby
name: Twin red dwarfs 2MASS J19380270-5137167
short_description: "Two matching red dwarfs, 213 light-years away, will pass the Sun at about 2.7 light-years in 1.2 million years"
claim: "The equal-mass red dwarf pair 2MASS J19380270-5137167 is a candidate for a future pass at 0.84 parsecs from the Sun (95% range 0.69 to 1.04) in 1.23 million years. Each star taken alone gives 2.5 or 3.5 parsecs, because their orbit around each other hides the true motion of the pair."
claim_type: new discovery
status: candidate
kind: stellar-flyby
uat:
- Close encounters
- Visual binary stars
- M dwarf stars
- Solar neighborhood
moving: false
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/twin-red-dwarfs-future-flyby/motion.webp
  figure_caption: "Motion of each star (orange) and of the pair (blue). The nearer the middle, the closer the pass."
coords:
  ra_deg: 294.51130
  dec_deg: -51.62134
  epoch_mjd: null
identifiers:
- 2MASS J19380270-5137167
- Gaia DR4 6645929245896087296
- Gaia DR4 6645929250192901760
- TIC 200247396
- UCAC4 192-192123
summary_rows:
- label: closest pass
  value: "0.84 parsecs"
  dim: "95% range 0.69 to 1.04 (2.7 light-years)"
- label: when
  value: "in 1.23 million years"
- label: chance it passes inside 1 parsec
  value: "94%"
  dim: "78% if the mass split is less certain than assumed"
- label: distance today
  value: "65.3 parsecs"
  dim: "213 light-years"
- label: the pair
  value: "19 au apart on the sky"
  dim: "0.286 arcseconds, equal brightness"
viewer_data: {}
reproduce:
  command: python3 findings/code/twin-red-dwarfs-future-flyby/reproduce.py
  files:
  - path: findings/code/twin-red-dwarfs-future-flyby/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/twin-red-dwarfs-future-flyby/reproduce.py
    label: Motions, checks and closest pass, from the tables below
  - path: findings/code/twin-red-dwarfs-future-flyby/galaxy.py
    label: Path of a star and the Sun through the Milky Way
  - path: findings/code/twin-red-dwarfs-future-flyby/output.txt
    label: What reproduce.py prints
  - path: findings/code/twin-red-dwarfs-future-flyby/visits.csv
    label: Gaia's position of each star at each visit
  - path: findings/code/twin-red-dwarfs-future-flyby/fetch.py
    label: Rebuilds visits.csv from the Gaia archive
  repo: null
  data_inputs: Gaia DR4 epoch astrometry, read from the public ESA archive by fetch.py
credit:
  observed_by: ESA Gaia; SPM4 and UCAC4 for older positions; GALAH for a spectrum
  measured_by: Gaia DPAC, and Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic), which wrote and ran the search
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
  result: "Neither star is in any of these lists or entries. The GitHub project guillochon/gaia-dr4-ideas had suggested correcting close passes for binary stars, without naming this pair. SIMBAD could not be reached that day, and a list of 2,074 passes of single stars on Zenodo (record 24885340) could not be opened; it may hold star A at its single-star distance. VSX lists star B as a variable, probably because the two stars blend in Gaia's data."
reported_to: not yet
---

## Plain-language summary

Two nearly identical red dwarfs, circling each other, are heading almost straight toward the Sun and should pass at about 2.7 light-years in 1.2 million years, closer than any star is today. The pass went unnoticed because each star, looked at alone, seems to be drifting sideways.

## Introduction

Lists of stars that pass close to the Sun follow each star on its own ([Bailer-Jones 2022](https://arxiv.org/abs/2207.06258), [Taylor 2026](https://doi.org/10.3847/2515-5172/aeccdb)). That fails for a close pair, whose stars also move around each other. Gaia DR4 lists both motions for thousands of such pairs, and a [public list of Gaia DR4 project ideas](https://github.com/guillochon/gaia-dr4-ideas) suggested using them this way.

## Methods

We worked out the motion of the centre of mass for 29,023 pairs that Gaia DR4 sees as two stars, and followed those with a measured line-of-sight speed through a model of the Milky Way. For this pair we then repeated the measurement from Gaia's raw visits, and compared it with sky surveys from 1969 to 2007 that saw both stars as one dot.

## Results

| Motion used | Closest pass (95% range) |
|---|---|
| Star A alone | 2.53 pc (2.26 to 2.86) |
| Star B alone | 3.53 pc (3.17 to 3.97) |
| **The pair, equal masses** | **0.84 pc (0.69 to 1.04)** |
| The pair, from the raw visits | 0.85 pc (0.70 to 1.05) |
| The pair, second model of the Galaxy | 0.83 pc (0.68 to 1.03) |

The two stars give the same light to within 1%, so we take their masses as equal. The old SPM4 survey agrees with the motion of the pair (chi-square 0.8 for 2 numbers) and rules out that of either star alone (17 and 18). At the pass the pair would shine at about magnitude 5, just visible to the eye. Between 15 and 20 known stars are expected to come closer.

## Discussion

The weakest number is the speed toward us, -51.8 km/s. Gaia's two values differ by 5 km/s because the stars' light overlaps. A GALAH spectrum of both together gives -52.0, but it was fitted with the wrong type of star, and a second GALAH method gives -24, which would put the pass at 1.9 parsecs. An unseen third body in either star would also shift the result; the raw visits show no sign of one. We dropped a second candidate pair, StKM 1-294, because both its stars seem to have hidden companions. One spectrum that separates the two stars would settle the speed.
