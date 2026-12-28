---
id: gaia-dr4-close-stellar-encounter-update
name: "Gaia DR4 re-measures 61 stars once thought to pass within a parsec of the Sun"
short_description: "Of 61 published close passes, 17 still come inside one parsec in Gaia DR4. Gliese 710 will pass 17% closer than thought"
subtitle: "17 of 61 still inside 1 pc · Gliese 710 at 0.053 pc in 1.28 Myr · HD 7977 not usable from DR4 alone · no link to crater dates"
claim: "Of the 61 stars that Gaia DR3 placed within 1 pc of the Sun, 17 pass quality checks and stay inside 1 pc in Gaia DR4, and 14 clean stars move outside it. Gliese 710 moves from 0.064 to 0.053 pc (90% range 0.051 to 0.055), in agreement with an earlier DR4 report."
claim_type: independent test of a published result
status: reported
kind: stellar-flyby
uat:
  - Close encounters
  - Oort Cloud
  - Solar neighborhood
  - Stellar kinematics
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-28"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-close-stellar-encounter-update/figure.webp
  figure_caption: "Left: closest distances in Gaia DR3 and DR4 for 31 clean stars and HD 7977. Right: outcome for all 61 stars"
  crosshair: false
coords: null
identifiers:
  - "Gaia DR4 4270814637616488064"
  - "Gliese 710"
summary_rows:
  - label: "published encounters"
    value: "17 of 61 stay inside 1 pc"
    dim: "14 clean stars move outside 1 pc; 30 fail checks, lack data or have no DR4 identifier"
  - label: "Gliese 710"
    value: "0.053 pc (0.051 to 0.055) in 1.28 Myr"
    dim: "0.064 pc in DR3; same value as Taylor (2026)"
  - label: "HD 7977"
    value: "0.61 pc here, not reliable"
    dim: "blended in DR4 and needs a DR3 velocity; 3.0 pc once its companion is modelled"
  - label: "encounter rate"
    value: "11.8 ± 3.4 per Myr inside 1 pc"
    dim: "mostly a correction for missed stars; 4.0 per Myr are seen within 1 Myr of today"
  - label: "crater dates"
    value: "no link found, p = 0.44"
    dim: "16 past encounters compared with 9 dated craters"
reproduce:
  command: "python3 findings/code/gaia-dr4-close-stellar-encounter-update/verify_finding.py"
  files:
    - path: findings/code/gaia-dr4-close-stellar-encounter-update/verify_finding.py
      label: "Recomputes the quoted numbers from the tables (standard library only)"
    - path: findings/code/gaia-dr4-close-stellar-encounter-update/published_encounters_dr4_update.csv
      label: "DR3 and DR4 distances, times and quality results for all 61 stars"
    - path: findings/code/gaia-dr4-close-stellar-encounter-update/already_public_dr4_encounters.csv
      label: "Nine more stars inside 1 pc, with the values from three earlier DR4 searches"
    - path: findings/code/gaia-dr4-close-stellar-encounter-update/encounter_rates.csv
      label: "Observed and corrected encounter rates"
  repo: null
  data_inputs: "Gaia DR4 source, radial-velocity and binary-star tables; DESI DR1 stellar velocities; Bailer-Jones (2022) encounter list"
credit:
  observed_by: "ESA Gaia mission; DESI Collaboration"
  prior_work: "Bailer-Jones (2022) for the 61 stars; Taylor (2026) and others for the nine further stars"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Gaia DR4 and DESI DR1"
  release: "Gaia Data Release 4; DESI Data Release 1"
  usage_rules: "All inputs are public archive products."
known_check:
  date: "2026-12-28"
  sources:
    - "Existing SkyDex pages, including hd-7977-missed-the-solar-system and gaia-dr4-two-new-subparsec-flybys"
    - "Taylor (2026), RNAAS, doi 10.3847/2515-5172/aeccdb, with its Zenodo tables"
    - "Two other public DR4 encounter lists (Vats on Zenodo; exploringtheuniverse on GitHub)"
  result: "Gliese 710 and HD 7977 were already updated by Taylor (2026), and HD 7977 again on SkyDex. All nine further stars listed here were public before this page. No first discovery is claimed. ADS and OpenAlex were not searched."
reported_to: "not yet"
---

## Plain-language summary

Some stars pass close enough to the Sun to disturb the distant cloud of comets around it. New Gaia data show that only 17 of 61 stars on the best-known list still pass within one parsec (3.3 light-years) with clean measurements. Gliese 710 will come even closer than expected, in about 1.3 million years.

**Read this first.**

- **HD 7977 is not settled by this work.** Gaia DR4 flags it as blended and gives no velocity. Our 0.61 pc combines DR4 motion with a DR3 velocity. A [separate SkyDex analysis](https://skydex.org/hd-7977-missed-the-solar-system) that models its companion finds 3.0 pc (2.7 to 3.4), and we defer to it.
- **Others reported DR4 encounters first.** [Taylor (2026)](https://doi.org/10.3847/2515-5172/aeccdb) already gave 0.0527 pc for Gliese 710.
- **The corrected rate rests on a large correction** for stars Gaia cannot measure.

## Introduction

[Bailer-Jones (2022)](https://doi.org/10.3847/2041-8213/ac816a) used Gaia DR3 to list 61 stars passing within 1 pc of the Sun. Small errors in sideways motion can move such a star by a parsec or more. Gaia DR4 covers a longer time span and tests every one of them.

## Methods

We traced 84,969,254 stars with full 3D motion through a model of the Galaxy's gravity, 15 million years into the past and future. Velocities came from Gaia DR4 and DESI DR1. Before any new result was opened, the method recovered all 21 published test encounters, 292 of 300 and 279 of 292 simulated ones, and none of 1,500 false cases. The first version of the rules was revised once before opening. A white dwarf's gravity also shifts its light: correcting for that moved one apparent 0.54 pc encounter to 3.75 pc, so we removed it.

## Results

| Outcome in Gaia DR4 | Stars |
|---|---:|
| Clean, inside 1 pc | 17 |
| Clean, outside 1 pc | 14 |
| Excluded by quality checks | 9 |
| No usable DR4 distance, or beyond 4 pc | 14 |
| Identifier not in DR4 | 7 |

Among the 31 clean stars, 12 moved closer and 19 moved away. The search also found other stars inside 1 pc. Nine were already public in other DR4 searches, and their values are listed in the data files. Published distances for the same star can differ by a factor of two or more. HD 32816 (0.25 pc here, 0.38 to 1.48 elsewhere) shows acceleration in DR4, which points to a companion, so its path is uncertain.

We count 8 encounters within one million years of today, or 4.0 per Myr. Correcting for missed stars gives 11.8 ± 3.4 per Myr. An earlier Gaia DR2 study found 19.7 ± 2.2.

## Discussion

Comparing 16 past encounters with 9 dated craters gives p = 0.44, so we find no link. This small sample could miss a weak one. For passes more than about 8 million years away, the choice of Galaxy model matters as much as the Gaia errors. Further encounters from this search that need more checking are not listed here.
