---
id: teegarden-lunar-transits
name: Teegarden’s Star and lunar transits without Earth
short_description: From Teegarden’s Star, the Moon crossed the Sun before Earth did
claim: >-
  For a receiver following Teegarden’s Star, DE440s and both Gaia DR3 and DR4 predict that the Moon crossed fully onto the solar disk in November 2011 and 2013 while Earth missed it by over 2,700 km. The corresponding light arrives in May 2024 and May 2026, before the first terrestrial graze in the 50-season model reaches the system in May 2027.
claim_type: prediction
kind: solar-system-transit-geometry
uat: [Transits, The Moon, Proper motions]
moving: false
discoverer: "@uson1x"
discovered_date: "2026-12-26"
viewer: figure
identifiers:
  - "Teegarden's Star"
  - Gaia DR4 35226776302030976
  - Gaia DR3 35227046884571776
  - TIC 257870150
  - 2MASS J02530084+1652532
images:
  figure: findings/assets/teegarden-lunar-transits/teegarden.png
  figure_caption: Five selected seasons at Teegarden’s Star. Each disk is shown at its own closest approach to the centre of the Sun. The horizontal separation is for clarity. The solar limb is flattened. Model based on Gaia DR4 and JPL DE440s.
summary_rows:
  - label: Lunar transits alone
    value: November 2006, 2011 and 2013
    dim: One graze and two full lunar silhouettes
  - label: Earth missed the Sun by
    value: 9,274 km in 2011 and 2,774 km in 2013
    dim: Projected gap between the two limbs
  - label: Lunar transit duration
    value: 143 and 212 minutes
    dim: First to last contact, 2011 and 2013
  - label: First Earth graze in sample
    value: November 2014
    dim: Reaches the system in May 2027
  - label: Wider screen
    value: 668 model events along 77 sight lines
    dim: Each nominal limb clearance exceeds 1,000 km
reproduce:
  command: python3 findings/code/teegarden-lunar-transits/reproduce.py
  files:
    - {path: findings/code/teegarden-lunar-transits/NOTES.txt, label: "Provenance, geometry and limitations"}
    - {path: findings/code/teegarden-lunar-transits/reproduce.py, label: Run all stages}
    - {path: findings/code/teegarden-lunar-transits/transits.py, label: Forward light travel and event search}
    - {path: findings/code/teegarden-lunar-transits/validate.py, label: Independent SPICE angular solver}
    - {path: findings/code/teegarden-lunar-transits/check.py, label: Astrometric uncertainty and numerical controls}
    - {path: findings/code/teegarden-lunar-transits/controls.py, label: Uranus comparison and catalogue}
    - {path: findings/code/teegarden-lunar-transits/figure.py, label: Reproduce the figure}
    - {path: findings/code/teegarden-lunar-transits/catalog.csv, label: All 668 model events with sensitivity flags}
    - {path: findings/code/teegarden-lunar-transits/contacts_DR4.csv, label: Teegarden DR4 contacts}
    - {path: findings/code/teegarden-lunar-transits/contacts_DR3.csv, label: Teegarden DR3 contacts}
    - {path: findings/code/teegarden-lunar-transits/teegarden_mc.csv, label: Contact statistics for 10000 draws}
  data_inputs: ESA Gaia DR4 and DR3 via SETI Commons C-00155 and C-00064, NASA JPL DE440s. Public input URLs and integrity checks are in the scripts.
credit:
  observed_by: ESA/Gaia/DPAC for the stellar astrometry, NASA JPL for the planetary ephemeris
  measured_by: "Model calculation by @uson1x with OpenAI Codex agents"
  found_by: "@uson1x with Codex, using samples from cenobyte and fobatai at SETI Commons"
data:
  survey: Gaia and JPL planetary ephemerides
  release: Gaia DR4 and DR3, DE440s
  usage_rules: Public inputs credited in NOTES.txt. Only derived event tables are included.
known_check:
  date: "2026-12-26"
  sources:
    - Skydex index and finding texts, SETI Commons C-00064, C-00092 and C-00155
    - arXiv, OpenAlex, Zenodo, NASA Exoplanet Archive and ExoFOP by name, identifiers or subject
    - Gaia DR4 TAP check of the primary target, prior Earth transit and exomoon literature
  result: >-
    The target, Earth transit-zone predictions and general moon-only geometry are known.
    No match found for this dated lunar sequence in the searches completed. SIMBAD was unavailable. Priority is provisional.
reported_to: not yet
---

## Plain-language summary

A telescope travelling with Teegarden’s Star would have had a chance to see our Moon pass across the Sun before Earth came into view against it. The Moon’s tilted orbit lets it cross the solar limb even in years when Earth misses the Sun entirely.

## Introduction

[Martin (2017)](https://arxiv.org/abs/1701.04129) modelled moons crossing stars with their planets out of transit. [Zechmeister et al. (2019)](https://arxiv.org/abs/1906.07196) and [Kaltenegger & Faherty (2021)](https://arxiv.org/abs/2107.07936) considered Earth's visibility from nearby stars. Here the question is which individual lunar passages would arrive first.

## Methods

We used 6,760 preselected directions near the ecliptic from [cenobyte’s Gaia DR4 sample](https://seticommons.org/contributions/155) over 50 annual conjunctions from 2000 through 2049. We propagated each star from the epoch its catalogued light left it to the time it receives the transit, then minimized Earth’s and the Moon’s apparent separations from the Sun separately using DE440s. An independent SPICE calculation repeated the Teegarden cases with both DR4 and [fobatai’s DR3 sample](https://seticommons.org/contributions/64).

## Results

The nominal values below use Gaia DR4.

| Passage near the Sun | Light reaches Teegarden | Geometry at closest approach |
|---|---|---|
| Nov 2006 | May 2019 | Moon grazes, Earth misses by 24,461 km |
| Nov 2011 | May 2024 | Moon fully inside by 9,265 km, Earth misses by 9,274 km |
| Nov 2013 | May 2026 | Moon fully inside by 22,400 km, Earth misses by 2,774 km |
| Nov 2014 | May 2027 | Earth grazes by 913 km |
| Nov 2019 | May 2032 | First full Earth silhouette in this interval |

The classifications hold in all 10,000 formal astrometric draws for these five seasons. Across the sample, 668 nominal cases in 77 directions clear both limbs by over 1,000 km. In 19 cases some uncertainty draws change the geometry. All 330 cases in 38 directions with Gaia radial velocities and RUWE below 1.4 retain both physical signs in 256 draws each.

## Discussion

The first partial overlap differs from entry into a fixed latitude band because the Sun’s angular extent changes with Earth’s distance and the planet has a finite radius. The two parallax solutions shift arrival times by about five days, much larger than the formal DR4 scatter of 5.6 hours. These are geometric predictions at stellar positions. Actual detectability depends on observer location, solar variability and limb darkening.

## AI disclosure

OpenAI Codex agents designed and ran the calculations, checked the literature, wrote the code and drafted this report. The checks share the JPL ephemeris.
