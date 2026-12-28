---
id: nearby-supernovae-desi-bao-dark-energy-sensitivity
name: "The hint of changing dark energy leans on nearby supernovae and one DESI galaxy bin"
short_description: "An offset for nearby supernovae removes most of the DES hint that dark energy changes. The Union3 hint stays"
subtitle: "DES-Y5: improvement 15.40 falls to 3.47 with one free offset · Union3: 11.78 rises to 12.11 · DESI without its z = 0.71 bin: 3.2σ falls to 2.4σ"
claim: "One free brightness offset for supernovae below redshift 0.1 removes 77.5% of the DES-Y5 preference for evolving dark energy (chi-square improvement 15.40 to 3.47). Union3 shows no such drop (11.78 to 12.11). An independent measurement of 5.73 million DESI DR1 objects agrees with the published distances and shows that the z = 0.71 galaxy bin carries much of the signal."
claim_type: independent test of a published result
status: reported
kind: cosmology
uat:
  - Dark energy
  - Type Ia supernovae
  - Baryon acoustic oscillations
  - Astrostatistics
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-28"
viewer: figure
images:
  figure: findings/assets/nearby-supernovae-desi-bao-dark-energy-sensitivity/figure.webp
  figure_caption: "Dark-energy fits to four supernova sets, before and after a free offset for supernovae below redshift 0.1"
  crosshair: false
coords: null
identifiers: []
summary_rows:
  - label: "DES-Y5"
    value: "improvement 15.40 → 3.47"
    dim: "77.5% removed by one free offset below z = 0.1"
  - label: "Union3"
    value: "improvement 11.78 → 12.11"
    dim: "does not weaken with the offset"
  - label: "DES-Y5 minus Pantheon+"
    value: "0.037 mag larger below z = 0.1"
    dim: "190 shared supernovae below z = 0.1 and 143 above"
  - label: "DESI DR1 distances"
    value: "agree with the published values"
    dim: "5,727,573 objects in six bins; our 2D errors are wider"
  - label: "without the z = 0.71 bin"
    value: "3.2σ → 2.4σ"
    dim: "with DES-Y5; imaging weights make no difference"
reproduce:
  command: "python3 findings/code/nearby-supernovae-desi-bao-dark-energy-sensitivity/verify_finding.py"
  files:
    - path: findings/code/nearby-supernovae-desi-bao-dark-energy-sensitivity/verify_finding.py
      label: "Recomputes the quoted numbers from the tables (standard library only)"
    - path: findings/code/nearby-supernovae-desi-bao-dark-energy-sensitivity/supernova_fits.csv
      label: "Fits for four supernova sets with fixed, offset and high-redshift-only treatments"
    - path: findings/code/nearby-supernovae-desi-bao-dark-energy-sensitivity/overlap_offsets.csv
      label: "Mean distance differences for supernovae shared between releases"
    - path: findings/code/nearby-supernovae-desi-bao-dark-energy-sensitivity/desi_dr1_bao_distances.csv
      label: "Our DESI DR1 distances beside the published values"
    - path: findings/code/nearby-supernovae-desi-bao-dark-energy-sensitivity/bao_dark_energy_tests.csv
      label: "Dark-energy fits with DESI bins or weights removed"
  repo: null
  data_inputs: "Pantheon+, DES-Y5, DES-Dovekie and Union3 public distances; DESI DR1 clustering catalogues; compressed Planck 2018 constraints"
credit:
  observed_by: "DES, Pantheon+, Union3 and DESI collaborations; ESA Planck mission"
  prior_work: "Overlap offset: Efstathiou (2024)"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "DESI DR1, DES-Y5, Pantheon+ and Union3"
  release: "DESI Data Release 1; public supernova releases, 2022 to 2025"
  usage_rules: "All inputs are public archive products."
known_check:
  date: "2026-12-28"
  sources:
    - "arXiv papers on the offset (2408.07175, 2501.06664) and the four supernova data papers"
    - "Existing SkyDex pages, including desi-inverse-ladder-survey-test"
  result: "Efstathiou (2024) reported an offset of this size first, and the DES team has replied. This page repeats the test and adds Union3, DES-Dovekie and an independent DESI measurement. ADS and OpenAlex were not searched."
reported_to: "not yet"
---

## Plain-language summary

Some data suggest that dark energy changes with time. We tested which measurements that hint depends on. For one supernova set, a small brightness offset in the nearest supernovae removes most of it. For another set the hint stays. The DESI galaxy map contributes mostly through one distance bin.

**Read this first.**

- **This shows sensitivity, not a mistake.** It does not say which supernova calibration is right, and it does not identify a cause in any instrument.
- **Union3 behaves the other way.** Its preference does not weaken when the offset is free.
- **No fit reached our preset threshold** of 23.6 (about 4.5σ), before or after any change.
- **The offset is not our discovery.** [Efstathiou (2024)](https://arxiv.org/abs/2408.07175) reported it, and the [DES team replied](https://arxiv.org/abs/2501.06664) that selection and modelling explain much of it.

## Introduction

[DESI](https://arxiv.org/abs/2404.03002) measures distances from a standard length in the galaxy map. Combined with supernovae and the cosmic microwave background, DESI DR1 mildly prefers dark energy that changes over constant dark energy. Supernovae below redshift 0.1 set the zero point for that comparison.

## Methods

We fitted constant and changing dark energy to four supernova sets with the same DESI and Planck inputs. The score is the improvement in chi-square for two extra parameters. We then let supernovae below redshift 0.1 shift by one free offset. Separately, we measured the DESI DR1 distances ourselves from 5,727,573 galaxies and quasars. That pipeline first recovered 11 of 12 published control results and 282 of 300 simulations, with no false signal in 2,000 trials.

## Results

| Supernova set | As published | Free nearby offset | Only z above 0.1 |
|---|---:|---:|---:|
| DES-Y5 | 15.40 | 3.47 | 2.97 |
| DES-Dovekie | 9.56 | 3.27 | 2.69 |
| Pantheon+ | 6.38 | 4.43 | 4.75 |
| Union3 | 11.78 | 12.11 | 6.65 |

Shared supernovae show the same effect directly: DES-Y5 minus Pantheon+ is 0.037 mag larger below redshift 0.1 than above. A host-galaxy mass step changes little.

![Six DESI DR1 distance bins measured independently](findings/assets/nearby-supernovae-desi-bao-dark-energy-sensitivity/bao_six_bins.webp)

Our DESI distances agree with the published ones. With our distances and DES-Y5, changing dark energy is preferred at 3.2σ (3.6σ with the published distances). Dropping the z = 0.71 bin gives 2.4σ, and dropping both bins between 0.4 and 0.8 gives 2.1σ. Removing the imaging weights changes nothing (3.2σ).

## Discussion

The hint depends on which nearby supernovae are used and how they are tied to distant ones. The two parts of this page use slightly different inputs, so 15.40 and 12.90 for DES-Y5 should not be compared directly. One oddity needs work: in the z = 0.51 bin, the northern and southern sky differ by 3.8σ in our analysis. Our errors on the two-direction distances are up to about twice the official ones, and the nearest bin fits poorly (chi-square 110 for 21 degrees of freedom).
