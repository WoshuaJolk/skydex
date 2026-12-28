---
id: two-short-period-white-dwarfs-not-shown-to-be-binaries
name: "Correction: two rapidly varying white dwarfs are not shown to be binaries"
short_description: "Two white dwarfs listed as 23 and 26 minute binaries vary far too much for that. Fast-spinning magnetic stars fit better"
subtitle: "WDJ162124.38+364621.51 and WDJ032543.48+601549.18 · 0.14 and 0.16 mag swings · at least 16 times the tidal limit · spectra needed"
claim: "Two white dwarfs reported by Brian Jordan as candidate 26.35 and 23.00 minute binaries vary by 0.14 and 0.16 mag, at least 16 times the largest tidal distortion expected in any detached pair of cold white dwarfs at those periods. Rotation of a single magnetic white dwarf is now the leading explanation, pending spectra."
claim_type: correction
status: reported
kind: white-dwarf-variability
uat:
  - White dwarf stars
  - Short period variable stars
  - Stellar rotation
  - Compact binary stars
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-28"
viewer: figure
images:
  figure: findings/assets/two-short-period-white-dwarfs-not-shown-to-be-binaries/figure.webp
  figure_caption: "Observed swings (black) against the largest tidal signal expected in a pair of white dwarfs, by mass"
  crosshair: false
coords: null
identifiers:
  - "WDJ162124.38+364621.51"
  - "Gaia DR4 1330411852748315392"
  - "WDJ032543.48+601549.18"
  - "Gaia DR4 462507367200736512"
summary_rows:
  - label: "WDJ162124.38+364621.51"
    value: "0.138 mag every 26.35 min"
    dim: "G = 20.13, about 528 pc; r and g swings nearly equal (0.98)"
  - label: "WDJ032543.48+601549.18"
    value: "0.163 mag every 23.00 min"
    dim: "G = 19.49, about 276 pc; r to g ratio 0.89"
  - label: "largest tidal signal"
    value: "0.008 and 0.010 mag"
    dim: "cold 0.17 solar-mass star, edge-on, companion up to 1.2 solar masses"
  - label: "withdrawn"
    value: "binary space density and LISA signal strengths"
    dim: "upper limit 9.7 per cubic kpc (95%) if neither is a binary"
  - label: "still needed"
    value: "time-resolved spectra"
    dim: "to look for moving lines or a magnetic field"
reproduce:
  command: "python3 findings/code/two-short-period-white-dwarfs-not-shown-to-be-binaries/verify_finding.py"
  files:
    - path: findings/code/two-short-period-white-dwarfs-not-shown-to-be-binaries/verify_finding.py
      label: "Recomputes the quoted numbers from the tables (standard library only)"
    - path: findings/code/two-short-period-white-dwarfs-not-shown-to-be-binaries/observed_amplitudes.csv
      label: "Positions, periods and amplitudes of the two stars"
    - path: findings/code/two-short-period-white-dwarfs-not-shown-to-be-binaries/tidal_amplitude_grid.csv
      label: "Calculated tidal amplitudes for 270 combinations of masses, periods and radii"
  repo: null
  data_inputs: "ZTF photometry and Gaia DR4, from the corrected record: https://doi.org/10.5281/zenodo.25669278"
credit:
  observed_by: "Zwicky Transient Facility; ESA Gaia mission"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "ZTF and Gaia DR4"
  release: "ZTF Data Release 24; Gaia Data Release 4"
  usage_rules: "All inputs are public archive products."
known_check:
  date: "2026-12-28"
  sources:
    - "The original Zenodo record, doi 10.5281/zenodo.25669278"
    - "All existing SkyDex pages, searched for both stars by name and identifier"
  result: "Neither star appears on another SkyDex page. The original record already listed a magnetic rotator as an alternative. This page makes it the leading explanation."
reported_to: "not yet"
---

## Plain-language summary

In December 2026 we listed two flickering white dwarfs as possible pairs of dead stars circling each other every 23 and 26 minutes. Their brightness swings are far too large for that. A single, fast-spinning star with a magnetic field fits better, but only spectra can settle it.

**What changes.**

- The binary reading of both stars is no longer supported.
- The space density of 6.5 per cubic kiloparsec and the predicted LISA signal strengths (20.6 and 62.4) are withdrawn. They assumed both stars were binaries.
- The periods, amplitudes and positions do not change.

## Introduction

This page corrects our [catalogue of 91,000 white dwarfs](https://doi.org/10.5281/zenodo.25669278), which used Gaia DR4 and ZTF. Tides stretch the stars in a tight pair, so the pair brightens twice per orbit. The record folded both stars on that assumption.

## Methods

We calculated the tidal signal for detached pairs at both periods, seen edge-on, which gives the largest effect. The distorted star ranged from 0.17 to 1.0 solar masses and the companion from 0.4 to 1.2. We used radii of cold white dwarfs, and repeated the calculation with stars 1.5 and 2 times larger, as very young or low-mass ones can be.

## Results

| Star | Observed swing | Largest tidal signal | Ratio | Typical 0.6 solar-mass star |
|---|---:|---:|---:|---:|
| WDJ162124.38+364621.51 | 0.138 mag | 0.008 mag | 18 | 0.0002 mag |
| WDJ032543.48+601549.18 | 0.163 mag | 0.010 mag | 16 | 0.0003 mag |

For an ordinary 0.6 solar-mass star the observed swings are several hundred times too large. Even a 0.17 solar-mass star swollen to twice its cold radius gives at most 0.080 mag, half of what is seen in the closer star.

## Discussion

Spots on a spinning magnetic white dwarf can give swings of this size. If the true variation repeats once per spin, the periods could be half the listed values. Other explanations remain possible: a star feeding on a companion, a grazing eclipse, or a companion heated on one side. Gaia's automatic classifier gives WDJ032543.48+601549.18 a 92% score as a star feeding on a companion, although ZTF shows no outburst. No spectrum of either star has been taken by us, so rotation is not proven.

If neither star is a binary, our search found none, and the 95% upper limit is 9.7 such pairs per cubic kiloparsec for periods of 12 to 60 minutes.

## Corrections

- 2026-12-28: first posted, as a correction to doi 10.5281/zenodo.25669278.
