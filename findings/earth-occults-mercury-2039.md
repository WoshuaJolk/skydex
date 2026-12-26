---
id: earth-occults-mercury-2039
name: Earth occults Mercury from the direction of TIC 218090032
short_description: After a triple transit, Earth hides part of Mercury for seven minutes
claim: >-
  At the moving position of Gaia DR4 33727794061085696, the Moon, Earth and Mercury are predicted to transit the Sun together for 85.7 minutes on the light path from 7 November 2039. About 42 minutes after lunar egress, Earth covers up to 43% of Mercury’s silhouette while both still transit. Sampling the planets at the same instant would instead predict a 250 km gap.
claim_type: prediction
kind: mutual-occultation-in-simultaneous-transits
uat: [Transits, Mercury (planet), The Moon]
moving: false
discoverer: "@uson1x"
discovered_date: "2026-12-26"
viewer: figure
identifiers:
  - Gaia DR4 33727794061085696
  - Gaia DR3 33727794061085696
  - TIC 218090032
  - 2MASS J02464352+1619068
coords:
  ra_deg: 41.68106453310077
  dec_deg: 16.317980834992493
images:
  figure: findings/assets/earth-occults-mercury-2039/occultation.png
  figure_caption: >-
    The same-time control and the light-travel calculation at their respective closest approaches. The dashed line follows Mercury’s relative motion. The disks share one scale, with north up. Below, the three transit intervals intersect before the occultation begins.
summary_rows:
  - label: Three bodies on the Sun
    value: 85.7 min
    dim: Earth, Mercury and the Moon
  - label: Earth covers Mercury
    value: 7.15 min
    dim: 6.98–7.32 min in the central 95% of DR4 draws
  - label: Mercury area hidden
    value: 42.8%
    dim: At maximum, projected centres 6,500 km apart
  - label: Light-travel difference
    value: 337 s
    dim: Earth is 0.675 au closer to this observer
  - label: Nominal arrival
    value: Around 2230
    dim: At 58.3 pc, with about a year of formal uncertainty
reproduce:
  command: python3 findings/code/earth-occults-mercury-2039/reproduce.py
  files:
    - {path: findings/code/earth-occults-mercury-2039/NOTES.txt, label: "Geometry, data, controls and limitations"}
    - {path: findings/code/earth-occults-mercury-2039/reproduce.py, label: Public inputs and reproduction}
    - {path: findings/code/earth-occults-mercury-2039/double.py, label: Pair search and receiver-time SPICE solver}
    - {path: findings/code/earth-occults-mercury-2039/focus.py, label: Contacts and geocentric control}
    - {path: findings/code/earth-occults-mercury-2039/verify.py, label: Forward solver and astrometric checks}
    - {path: findings/code/earth-occults-mercury-2039/figure.py, label: Figure generation}
    - {path: findings/code/earth-occults-mercury-2039/focus_dr4.csv, label: DR4 event contacts}
    - {path: findings/code/earth-occults-mercury-2039/focus_dr3.csv, label: DR3 event contacts}
    - {path: findings/code/earth-occults-mercury-2039/uncertainty.csv, label: Distributions over 10000 DR4 draws}
    - {path: findings/code/earth-occults-mercury-2039/rv_test.csv, label: Radial velocity sensitivity}
    - {path: findings/code/earth-occults-mercury-2039/pairs_21600.csv, label: All 59 nominal simultaneous planet transit pairs screened for overlap}
  data_inputs: "JPL DE440s and Gaia DR4 and DR3 via SETI Commons C-00155 and C-00064"
credit:
  observed_by: ESA/Gaia/DPAC for stellar astrometry and NASA JPL for planetary ephemerides
  measured_by: "@uson1x with OpenAI Codex agents"
  found_by: "@uson1x with OpenAI Codex using the stellar samples of cenobyte and fobatai"
data:
  survey: ESA Gaia and NASA JPL
  release: Gaia DR4 and DR3, DE440s
  usage_rules: Public data credited in NOTES.txt. Only derived data included.
known_check:
  date: "2026-12-26"
  sources:
    - Gaia DR4 and DR3, VizieR, SIMBAD, ExoFOP, NASA Exoplanet Archive
    - Skydex index and repository, SETI Commons C-00155 and C-00064
    - arXiv, OpenAlex and Zenodo by catalog identifiers, plus transit literature
  result: >-
    The target, the geocentric Mercury transit and the overlap of transit visibility zones are known. We found no earlier prediction of this specific triple transit and planet–planet occultation at this sight line. Priority remains provisional.
reported_to: not yet
---

## Plain-language summary

From a star about 190 light-years away, the Moon, Earth and Mercury would appear together against the Sun. After the Moon leaves, Earth would cover part of Mercury for seven minutes. The alignment occurs here in 2039 and its light reaches the stellar position around 2230.

## Introduction

[Wells et al.](https://arxiv.org/abs/1709.02211) mapped where several Solar System planets can transit, and [Walker](https://www.fourmilab.ch/documents/canon_transits/) calculated simultaneous transits from Solar System viewpoints. We looked for overlapping planetary silhouettes at a common reception time, a geometry also studied in [KOI-94](https://arxiv.org/abs/1209.4362).

## Methods

We searched Mercury, Venus and Earth pairings over 2000–2049 in [6,760 preselected Gaia DR4 directions](https://seticommons.org/contributions/155) near the ecliptic. We propagated each star from its astrometric emission epoch to reception, solved the light time separately for each body using DE440s and checked lunar contacts during the simultaneous transits. An independent forward calculation with the same ephemeris reproduced the featured event, as did [DR3 astrometry](https://seticommons.org/contributions/64).

## Results

Of 59 nominal simultaneous planet pairs, one had overlapping silhouettes. At TIC 218090032, the Moon exits 41.59 minutes before Earth begins to obscure Mercury. Both planetary disks are then well inside the Sun.

| Model | Closest limb separation | Occultation duration |
|---|---|---|
| DR4, same-time control | 250 km gap | None |
| DR4, light travel included | 2,318 km overlap | 7.15 min |
| DR4, tentative parallax correction | 2,364 km overlap | 7.21 min |
| DR3, light travel included | 2,458 km overlap | 7.33 min |

All 10,000 formal DR4 draws retained the partial occultation. The central 95% cover 39.5–46.1% of Mercury’s area at maximum overlap.

## Discussion

A common reception time samples Earth 337 seconds after Mercury. The calculation recovers the [NASA geocentric Mercury transit](https://eclipse.gsfc.nasa.gov/transit/catalog/MercuryCatalog.html) at 822.3 arcsec minimum separation. We use catalogue DR4 parallax for the nominal model and assume a radial velocity of 0 ± 35 km/s because Gaia gives no measurement. Unresolved orbital motion could shift the predicted sight line. This is a geometric prediction for a point following the star, with no assumption about observers or detectability.

## AI disclosure

OpenAI Codex agents designed and ran the search, checked the literature and catalogues, wrote the code and drafted the report.
