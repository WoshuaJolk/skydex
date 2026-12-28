---
id: gaia-dr4-close-stellar-encounter-update
name: "Gaia DR4 re-measures 61 close passes of the Sun and adds 21 further stars, seven of them not in earlier lists"
short_description: "17 of 61 published passes stay inside 1 pc in Gaia DR4. Of 7 stars not in earlier lists, 1 holds in 4 Galaxy models"
subtitle: "17 of 61 still inside 1 pc · 21 further stars: 9 already public, 5 public at other distances, 7 not in the lists checked · HD 7977 not usable from DR4 alone"
claim: "Of the 61 stars that Gaia DR3 placed within 1 pc of the Sun, 17 pass quality checks and stay inside 1 pc in Gaia DR4, and 14 clean stars move outside it. Gliese 710 moves from 0.064 to 0.053 pc (90% range 0.051 to 0.055), in agreement with an earlier DR4 report. The search puts 21 further stars inside 1 pc: 9 were already public there, 5 were public at other distances, and 7 are in none of the lists checked. Only one of those 7 stays inside 1 pc in all four Galaxy models tried."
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
  figure_caption: "Left: distances in Gaia DR3 and DR4 for 31 clean stars and HD 7977. Right: 21 further stars in four Galaxy models"
  crosshair: false
coords: null
identifiers:
  - "Gaia DR4 4270814637616488064"
  - "Gliese 710"
  - "Gaia DR4 2052233093130124928"
  - "Gaia DR4 2073069220740267520"
  - "Gaia DR4 2159210768440761088"
  - "Gaia DR4 4830005940591792640"
  - "Gaia DR4 3099526581537841152"
  - "Gaia DR4 6440275049147227520"
  - "Gaia DR4 5579823740608405888"
  - "Gaia DR4 1111942126421611264"
  - "Gaia DR4 2919178465235898240"
  - "Gaia DR4 6725583748059490304"
  - "Gaia DR4 1386025636213681280"
  - "Gaia DR4 4656481157233975296"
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
  - label: "7 stars not in the lists checked"
    value: "1 stays inside 1 pc in all four Galaxy models"
    dim: "Gaia DR4 1386025636213681280 at 0.88 pc in 1.31 Myr; 5 others move well outside 1 pc in some models, 1 is borderline"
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
    - path: findings/code/gaia-dr4-close-stellar-encounter-update/further_dr4_encounters.csv
      label: "21 further stars: distances in four Galaxy models and the values others published"
    - path: findings/code/gaia-dr4-close-stellar-encounter-update/already_public_dr4_encounters.csv
      label: "The nine stars already public inside 1 pc, as first posted"
    - path: findings/code/gaia-dr4-close-stellar-encounter-update/encounter_rates.csv
      label: "Observed and corrected encounter rates"
  repo: null
  data_inputs: "Gaia DR4 source, radial-velocity and binary-star tables; DESI DR1 stellar velocities; Bailer-Jones (2022) encounter list"
credit:
  observed_by: "ESA Gaia mission; DESI Collaboration"
  prior_work: "Bailer-Jones (2022) for the 61 stars; Taylor (2026), Vats, exploringtheuniverse and guillochon for 14 of the 21 further stars"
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
    - "Three other public DR4 encounter searches (Vats on Zenodo; exploringtheuniverse and guillochon on GitHub)"
    - "Bailer-Jones (2018 and 2022) lists; StePPeD 3.3 database"
  result: "Gliese 710 and HD 7977 were already updated by Taylor (2026), and HD 7977 again on SkyDex. Of the 21 further stars, 14 appear in earlier public lists. The other seven were not found in the sources above, which does not prove that nobody has reported them. SIMBAD, ADS and OpenAlex were not searched for them."
reported_to: "not yet"
---

## Plain-language summary

Some stars pass close enough to the Sun to disturb the distant cloud of comets around it. New Gaia data show that only 17 of 61 stars on the best-known list still pass within one parsec (3.3 light-years) with clean measurements. We also list 21 further stars. Seven are in none of the earlier lists we checked, and most of those are uncertain.

**Read this first.**

- **HD 7977 is not settled by this work.** Gaia DR4 flags it as blended and gives no velocity. Our 0.61 pc combines DR4 motion with a DR3 velocity. A [separate SkyDex analysis](https://skydex.org/hd-7977-missed-the-solar-system) that models its companion finds 3.0 pc (2.7 to 3.4), and we defer to it.
- **Only one of the seven unlisted stars is secure against the choice of Galaxy model.** Five move well outside 1 pc in at least one other model, and one sits near the line.
- **Others reported DR4 encounters first.** [Taylor (2026)](https://doi.org/10.3847/2515-5172/aeccdb) already gave 0.0527 pc for Gliese 710.
- **The corrected rate rests on a large correction** for stars Gaia cannot measure.

## Introduction

[Bailer-Jones (2022)](https://doi.org/10.3847/2041-8213/ac816a) used Gaia DR3 to list 61 stars passing within 1 pc of the Sun. Gaia DR4 covers a longer time span, so it tests their paths.

## Methods

We traced 84,969,254 stars through a model of the Galaxy's gravity, 15 million years into the past and future. Velocities came from Gaia DR4 and DESI DR1. Before any new result was opened, the method recovered all 21 published test encounters, 292 of 300 and 279 of 292 simulated ones, and none of 1,500 false cases. The rules were revised once before opening. We removed one white dwarf, because correcting for the shift its gravity gives its light moved it from 0.54 to 3.75 pc.

After opening the results, we repeated the 21 further paths in three other published Galaxy models: MWPotential2014, Irrgang et al. (2013) model I and McMillan (2017).

## Results

| Outcome in Gaia DR4 | Stars |
|---|---:|
| Clean, inside 1 pc | 17 |
| Clean, outside 1 pc | 14 |
| Excluded by quality checks | 9 |
| No usable DR4 distance, or beyond 4 pc | 14 |
| Identifier not in DR4 | 7 |

Among the 31 clean stars, 12 moved closer and 19 moved away.

**Further stars.** Nine of the 21 were already public inside 1 pc and are in the data table. HD 32816, the closest (0.25 pc here, 0.38 to 1.48 elsewhere), may have a companion, so its path is uncertain. The other 12 are below. Distances are in parsecs, with 90% ranges in brackets. Negative times are in the past.

Public at other distances:

| Gaia DR4 identifier | Time (Myr) | Distance | Range in four Galaxy models | Published by others |
|---|---:|---:|---:|---:|
| 2052233093130124928 | 7.7 | 0.35 (0.05 to 0.59) | 0.33 to 0.64 | 1.26, 3.19, 1.00 |
| 2073069220740267520 | 11.0 | 0.42 (0.02 to 0.96) | 0.39 to 0.44 | 1.21 |
| 2159210768440761088 | 4.2 | 0.46 (0.05 to 0.79) | 0.44 to 0.62 | 1.68, 2.80 |
| 4830005940591792640 | −7.3 | 0.64 (0.28 to 0.94) | 0.18 to 0.67 | 1.43 |
| 3099526581537841152 | −10.9 | 0.92 (0.04 to 2.52) | 0.92 to 1.47 | 1.10 |

In none of the lists checked:

| Gaia DR4 identifier | Time (Myr) | Distance | Range in four Galaxy models |
|---|---:|---:|---:|
| 6440275049147227520 | −12.0 | 0.56 (0.03 to 1.32) | 0.56 to 2.97 |
| 5579823740608405888 | −10.2 | 0.66 (0.04 to 1.38) | 0.66 to 1.50 |
| 1111942126421611264 | 8.7 | 0.73 (0.04 to 1.68) | 0.73 to 1.07 |
| 2919178465235898240 | −11.8 | 0.81 (0.06 to 1.98) | 0.81 to 2.16 |
| 6725583748059490304 | 11.7 | 0.82 (0.05 to 1.64) | 0.82 to 2.31 |
| 1386025636213681280 | 1.3 | 0.88 (0.83 to 0.92) | 0.88 to 0.88 |
| 4656481157233975296 | −7.7 | 0.90 (0.50 to 1.44) | 0.90 to 1.79 |

Gaia DR4 1386025636213681280 is a faint red dwarf that keeps the same distance in every model. Its velocity comes from one DESI spectrum, so a close binary is not ruled out. A second velocity would test it.

**Rate.** We count 8 encounters within one million years of today, or 4.0 per Myr. Correcting for missed stars gives 11.8 ± 3.4 per Myr. An earlier Gaia DR2 study found 19.7 ± 2.2.

## Discussion

Stars entered the list only if the adopted model put them inside 1 pc, so it favors borderline cases that scatter inward. Passes 7 to 12 million years away depend on the Galaxy model as much as on Gaia's errors. Treat those stars as candidates.

Comparing 16 past encounters with 9 dated craters gives p = 0.44, so we find no link. This small sample could miss a weak one.

## Corrections

- 2026-12-28: added the 12 further stars that the first version left out, a test in three other Galaxy models and a new figure. The first version said that these stars needed more checking. The results for the 61 published stars and the encounter rate did not change.
