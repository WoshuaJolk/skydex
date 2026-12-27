---
id: new-horizons-voyager-pioneer-star-passes
name: The stars New Horizons, Voyager and Pioneer will pass
short_description: "New Horizons will pass Gliese 445 at 1.75 light-years in 47,000 years, and the Voyager and Pioneer lists change"
claim: "We predict the closest star passes of the five spacecraft leaving the Solar System from Gaia DR4, including New Horizons, for which we found no earlier list. Its closest known passes in the next million years are Gliese 445 at 0.537 parsecs in 47,000 years and HD 190412 at about 0.55 parsecs in 472,000 years. Pioneer 11's closest star in the 2019 list, TYC 992-192-1, drops out because it is a triple system."
claim_type: new discovery
status: candidate
kind: stellar-flyby
uat:
- Space probes
- Close encounters
- Solar neighborhood
- Stellar kinematics
moving: false
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  figure: findings/assets/new-horizons-voyager-pioneer-star-passes/new-horizons.webp
  figure_caption: "Closest distance between New Horizons and each star it will pass. Bars are 90% ranges."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- New Horizons
- Voyager 1
- Voyager 2
- Pioneer 10
- Pioneer 11
- GJ 445
- HD 190412
- TYC 992-192-1
- TYC 3135-52-1
- HIP 117795
summary_rows:
- label: New Horizons, closest
  value: "Gliese 445 at 1.75 light-years"
  dim: "in 47,000 years"
- label: New Horizons, near tie
  value: "HD 190412 at 1.8 light-years"
  dim: "1.7 to 2.1, in 472,000 years"
- label: Voyager 1, closest
  value: "TYC 3135-52-1 at 1.2 light-years"
  dim: "in 374,000 years"
- label: Pioneer 10, closest
  value: "HIP 117795 at 0.79 light-years"
  dim: "in 90,000 years"
- label: full table
  value: "80 passes"
  dim: "within 3.75 light-years, next 1.5 million years"
viewer_data: {}
reproduce:
  command: python3 findings/code/new-horizons-voyager-pioneer-star-passes/reproduce.py
  files:
  - path: findings/code/new-horizons-voyager-pioneer-star-passes/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/new-horizons-voyager-pioneer-star-passes/passes.csv
    label: All 80 passes with 90% ranges
  - path: findings/code/new-horizons-voyager-pioneer-star-passes/reproduce.py
    label: Rebuilds the table and prints the checks
  - path: findings/code/new-horizons-voyager-pioneer-star-passes/output.txt
    label: What reproduce.py prints
  - path: findings/code/new-horizons-voyager-pioneer-star-passes/passes.py
    label: Each pass, with the shared motion of doubles and triples
  - path: findings/code/new-horizons-voyager-pioneer-star-passes/galaxy.py
    label: Path of a star and a spacecraft through the Milky Way
  - path: findings/code/new-horizons-voyager-pioneer-star-passes/planets.csv
    label: Known planetary systems near a path
  - path: findings/code/new-horizons-voyager-pioneer-star-passes/search.py
    label: Repeats the search of Gaia DR4
  repo: null
  data_inputs: Gaia DR4, JPL Horizons and the NASA Exoplanet Archive, all public
credit:
  observed_by: ESA Gaia; NASA and JPL for the spacecraft paths
  measured_by: Gaia DPAC, and Vedant Badoni with Claude (Anthropic)
  found_by: Vedant Badoni with Claude (Anthropic), which wrote and ran the search
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: Public archive data. This work uses data from the ESA mission Gaia, processed by the Gaia DPAC, and the NASA Exoplanet Archive.
known_check:
  date: '2026-12-27'
  sources:
  - Bailer-Jones and Farnocchia (2019), the last list for Voyager and Pioneer
  - arXiv, OpenAlex, Zenodo and general web search
  - Wikipedia pages on New Horizons, on objects leaving the Solar System, and on several of the stars
  - All entries and pull request titles of Skydex on 27 December 2026
  result: "No list of star passes for New Horizons and no update of the 2019 list was found. The 2019 paper left New Horizons out because it could still change course. We compared with the paper's printed text and table, not with its full data file, so passes it does not print, such as Kruger 60, may be in that file."
reported_to: not yet
---

## Plain-language summary

New Horizons, the probe that flew past Pluto, will drift between the stars forever, and we found no published list of the ones it will meet. Its closest in the next million years should be Gliese 445, at 1.75 light-years in 47,000 years, almost tied with HD 190412, at about 1.8 light-years in 472,000 years.

## Introduction

A [2019 study](https://arxiv.org/abs/1912.03503) listed the stars that the two Voyagers and two Pioneers will pass, using Gaia DR2. It left out New Horizons, and some of its stars have since turned out to be double or triple, which changes where they are heading.

## Methods

We took the spacecraft paths from JPL Horizons, searched Gaia DR4 for stars within 1,000 parsecs with a measured speed toward us, and followed them through a model of the Milky Way. For doubles and triples we used the motion of the whole system. Fed the 2019 study's own input, our code gives its distances to within 0.11 light-years for passes in the next 1.3 million years. A second model of the Galaxy moves no pass in the table by more than 0.06 light-years.

## Results

| Spacecraft | Star | Light-years (90% range) | Years from now | 2019 study |
|---|---|---|---|---|
| New Horizons | Gliese 445 | 1.75 (1.74 to 1.76) | 47,000 | not covered |
| New Horizons | HD 190412 | 1.8 (1.7 to 2.1) | 472,000 | not covered |
| Voyager 1 | TYC 3135-52-1 | 1.21 (1.20 to 1.23) | 374,000 | 0.97 |
| Voyager 2 | Ross 248 | 1.71 (1.70 to 1.71) | 42,000 | 1.73 |
| Pioneer 10 | HIP 117795 | 0.79 (0.79 to 0.79) | 90,000 | 0.75 |
| Pioneer 11 | Delta Scuti | 1.42 (1.37 to 1.48) | 1.09 million | 2.55 |
| Pioneer 11 | TYC 992-192-1 | about 4.8 (4.3 to 5.5) | 916,000 | 0.80 |

TYC 992-192-1 was Pioneer 11's closest star in 2019, but it is a triple, and the system as a whole stays far away. HD 190412 includes a white dwarf thought to be [turning into crystal](https://arxiv.org/abs/2306.03140). Of 4,339 known planetary systems with a measured motion, only four come within 4 light-years of any of the five: Barnard's star, Proxima Centauri, Ross 128 and TOI-1452.

## Discussion

Stars without a measured speed are missing, so closer passes may exist. A last 30 m/s thrust by New Horizons, our assumption for its remaining fuel, would move the HD 190412 pass by about 0.05 light-years. TOI-1452 is the least certain: its [discovery paper](https://arxiv.org/abs/2208.06333) has the companion star moving 6.9 km/s differently from the planet's star, from one visit, while Gaia's roughly 30 visits to each show no such gap. We claim nothing beyond 1.5 million years, where our results and the 2019 study differ by up to 0.8 light-years. New speed measurements of both TOI-1452 stars, and of nearby stars too faint for Gaia's, would test the list best.
