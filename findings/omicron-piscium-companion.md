---
id: omicron-piscium-companion
name: Omicron Piscium's faint companion
short_description: "Naked-eye giant star Omicron Piscium seems to have a dim companion on the brown dwarf border, 256 light-years away"
claim: "Gaia DR4 2572220076368030336 (2MASS J01451986+0907250), 135 arcseconds from the naked-eye giant Omicron Piscium, is a candidate wide companion with the same distance and motion. At 10,600 au and an absolute J magnitude of 11.4 it looks like an M9 to L1 object of about 67 to 77 Jupiter masses if it shares the star's published age. No spectrum exists yet."
claim_type: new discovery
status: candidate
kind: wide-binary-companion
uat:
- Substellar companion stars
- Brown dwarfs
- Wide binary stars
- Giant stars
moving: false
discoverer: "Vedant Badoni (@divenire05)"
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: findings/assets/omicron-piscium-companion/cutout.webp
  cutout_label: "Pan-STARRS1 y, z, i. The glare is Omicron Piscium; the dark patch inside it is masked data"
  fov_arcsec: 350
  survey: auto
  figure: findings/assets/omicron-piscium-companion/motion.webp
  figure_caption: "The companion's measured positions along the star's direction of motion. The blue line is where it should be if it travels with Omicron Piscium."
coords:
  ra_deg: 26.333127
  dec_deg: 9.123857
  epoch_mjd: 57936.375
identifiers:
- Gaia DR4 2572220076368030336
- 2MASS J01451986+0907250
- companion candidate to Omicron Piscium (HR 510, HD 10761, HIP 8198, Gaia DR4 2572221764290136192)
summary_rows:
- label: distance
  value: "256 light-years"
  dim: "the star; the companion alone gives 13.3 ± 0.8 mas against the star's 12.73"
- label: apart on the sky
  value: "135 arcseconds"
  dim: "at least 10,600 times the Earth-Sun distance"
- label: difference in motion
  value: "0.80 ± 0.15 km/s"
  dim: "escape speed there is 0.71 km/s, so a bound orbit is possible but not shown"
- label: likely mass
  value: "67 to 77 Jupiters"
  dim: "from models at 0.4 billion years; 59 to 83 for 0.3 to 0.5"
- label: unrelated stars matching as well
  value: "0 within 6 degrees"
viewer_data: {}
reproduce:
  command: python3 findings/code/omicron-piscium-companion/reproduce.py
  files:
  - path: findings/code/omicron-piscium-companion/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/omicron-piscium-companion/reproduce.py
    label: Every number on this page, from the tables below
  - path: findings/code/omicron-piscium-companion/output.txt
    label: What reproduce.py prints
  - path: findings/code/omicron-piscium-companion/companions.csv
    label: All 60 companions of bright stars that were in none of the lists checked
  - path: findings/code/omicron-piscium-companion/fetch.py
    label: Rebuilds the small tables from public archives
  - path: findings/code/omicron-piscium-companion/search/run.sh
    label: Runs the whole search from the start
  repo: null
  data_inputs: Gaia DR4 and DR3, Hipparcos, 2MASS, UKIDSS LAS DR9, Pan-STARRS1 and the BHAC15 models, all public
credit:
  observed_by: ESA Gaia, ESA Hipparcos, 2MASS, UKIDSS and Pan-STARRS1
  measured_by: Gaia DPAC and the survey teams above
  found_by: Vedant Badoni with Claude (Anthropic), which wrote and ran the search
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: Public archive data. This work uses data from the ESA mission Gaia, processed by the Gaia DPAC. Picture made from the public Pan-STARRS1 image server.
known_check:
  date: '2026-12-27'
  sources:
  - Washington Double Star catalogue and its supplement
  - El-Badry et al. 2021 and Kervella et al. 2022 lists of wide companions (Gaia DR3)
  - Gaia DR4's own tables of multiple stars and resolved pairs
  - All VizieR catalogues at the companion's position
  - Ultracool dwarfs within 200 parsecs from Gaia DR4 (Zenodo 24783628), a second Gaia DR4 ultracool list (Zenodo 24956918) and the Ultracool Dwarf Companion catalogue (Zenodo 13312178)
  - Every text file of Skydex and of RichardAtCT/bm-search on 27 December 2026
  - arXiv, OpenAlex, Zenodo, GitHub code search and general web search
  result: "Seen by several surveys as an ordinary dot, but not listed as a companion or as an ultracool dwarf in any source checked. SIMBAD could not be reached that day."
reported_to: not yet
---

## Plain-language summary

Omicron Piscium, a giant star you can see without a telescope, seems to have a dim companion that nobody had listed: an object right on the border between the smallest stars and brown dwarfs. Gaia's fourth data release gave this faint dot a distance and a motion for the first time, and both match the bright star.

## Introduction

Few objects this light are known around giant stars; the first widely separated one was found beside [Eta Cancri](https://arxiv.org/abs/1001.3609). They are useful because the giant's age is easier to work out than the companion's.

## Methods

We searched Gaia DR4 around 12,215 bright stars for faint neighbours with the same distance and motion, then removed every pair already in five large lists. The same search on sky shifted by half a degree gave 81 chance matches against 2,849 real ones, and none as faint and as close as this one.

## Results

The companion's distance agrees with the star's to 0.8 sigma, and their motions differ by 2.2 thousandths of an arcsecond per year. 2MASS, UKIDSS and Pan-STARRS positions from 2000 to 2012 show the same motion independently of Gaia's.

| | Omicron Piscium | Companion |
| :--- | :--- | :--- |
| Parallax (mas) | 12.73 ± 0.05 | 13.31 ± 0.77 |
| Motion east, north (mas/yr) | 71.66, 53.57 | 73.04 ± 0.39, 51.91 ± 0.42 |
| Brightness (G) | 4.03 | 20.54 |
| J, K (2MASS) | | 15.90 ± 0.08, 14.71 ± 0.10 |

Its brightness and red colour (G − J = 4.6, J − K = 1.2) suit an M9 to L1 object. With the star's [published age](https://doi.org/10.1051/0004-6361/201424474) of 0.39 ± 0.05 billion years, [standard models](https://arxiv.org/abs/1503.04107) give 67 to 77 Jupiter masses.

## Discussion

A bound orbit is not shown: the difference in motion is about the escape speed, and the star itself is thought to wobble because of a [closer partner](https://arxiv.org/abs/0806.2878). Gaia also flags the companion's measurements as less reliable, as it often does for very faint sources. An infrared spectrum and a line-of-sight speed would settle both what it is and whether it belongs.

The attached table lists 59 other companions missing from the same lists, 36 of them unlikely to be chance. Those of 2 Ceti and 58 Andromedae were first flagged by Tim Lantin in the shortlist of [gaia-dr4-hd34239-b](https://skydex.org/gaia-dr4-hd34239-b).

## Corrections

None yet.
