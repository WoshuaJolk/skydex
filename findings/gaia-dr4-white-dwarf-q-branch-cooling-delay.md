---
id: gaia-dr4-white-dwarf-q-branch-cooling-delay
name: "Heavy white dwarfs in Gaia DR4 speed up where their cores crystallise"
short_description: "Heavy white dwarfs move faster once their cores start to crystallise, as if some had stopped cooling for 8 billion years"
subtitle: "1.08 to 1.23 solar masses · speed step 13.8 ± 1.5 km/s (6.2σ) · fitted delay 8.2 to 8.8 Gyr · first fixed fit found no delay at 250 pc"
claim: "Gaia DR4 white dwarfs of 1.08 to 1.23 solar masses on the Q branch move 13.8 ± 1.5 km/s faster than those just above it (6.2 sigma). After a faint-limit error was corrected, carbon-oxygen models fit a cooling delay of 8.2 to 8.8 billion years. The first fit, fixed in advance, found no delay in the main 250 pc sample."
claim_type: independent test of a published result
status: reported
kind: white-dwarf-population
uat:
  - White dwarf stars
  - Stellar kinematics
  - Stellar evolution
  - Stellar populations
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-28"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-white-dwarf-q-branch-cooling-delay/figure.webp
  figure_caption: "Left: mean sideways speed across the branch. Right: fitted share of delayed stars in each sample"
  crosshair: false
coords: null
identifiers: []
summary_rows:
  - label: "speed step"
    value: "13.8 ± 1.5 km/s, 6.2σ"
    dim: "134 stars above the branch, 1,185 on it, inside 250 pc"
  - label: "cooling delay"
    value: "8.2 ± 0.5 Gyr at 250 pc; 8.8 ± 0.6 at 150 pc"
    dim: "after correcting the faint limit"
  - label: "first fixed fit"
    value: "no delay in 9 of 12 versions"
    dim: "the model stopped at G = 20.2 but the data did not"
  - label: "share of delayed stars"
    value: "8% to 47%"
    dim: "falls as the sample volume grows; not explained"
  - label: "oxygen-neon cores"
    value: "no delay fitted"
    dim: "a fit to one set of models, not a measurement of core type"
reproduce:
  command: "python3 findings/code/gaia-dr4-white-dwarf-q-branch-cooling-delay/verify_finding.py"
  files:
    - path: findings/code/gaia-dr4-white-dwarf-q-branch-cooling-delay/verify_finding.py
      label: "Recomputes the quoted numbers from the tables (standard library only)"
    - path: findings/code/gaia-dr4-white-dwarf-q-branch-cooling-delay/speed_profile.csv
      label: "Mean sideways speed in 14 brightness steps across the branch"
    - path: findings/code/gaia-dr4-white-dwarf-q-branch-cooling-delay/speed_zones.csv
      label: "Mean speeds above, on and below the branch"
    - path: findings/code/gaia-dr4-white-dwarf-q-branch-cooling-delay/cooling_delay_fits.csv
      label: "All 25 cooling-delay fits, including the first run that found none"
  repo: null
  data_inputs: "Gaia DR4 positions, parallaxes, motions and photometry; public Montreal white dwarf cooling models"
credit:
  observed_by: "ESA Gaia mission"
  prior_work: "Cooling delay on the Q branch: Cheng et al. (2019), Gaia DR2"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Gaia DR4"
  release: "Gaia Data Release 4"
  usage_rules: "All inputs are public archive products."
known_check:
  date: "2026-12-28"
  sources:
    - "Existing SkyDex pages searched by topic"
  result: "The delay itself was reported by Cheng et al. (2019) from Gaia DR2 and is not new. No SkyDex page repeats the test with DR4. ADS, OpenAlex and arXiv were not searched for other DR4 studies."
reported_to: "not yet"
---

## Plain-language summary

White dwarfs are dead stars that cool for billions of years. Some heavy ones seem to stop cooling for a very long time as their cores turn solid. Old stars tend to move faster, and Gaia DR4 shows a clear jump in speed just where this pause should happen.

**Read this first.**

- **The first fit found no delay.** In 9 of 12 versions fixed in advance, including the main 250 pc sample, the best fit was zero. We then found that the model stopped at magnitude 20.2 while the data went deeper. The delays quoted here come from a rerun with matched limits, made after seeing the data.
- **The share of delayed stars is unstable.** It is 47% within 100 pc, 20% within 150 pc and 8% within 250 pc.
- **Speeds alone give weaker support** for a delay: 3.1σ, not 6 to 8σ.

## Introduction

Heavy white dwarfs pile up in a band of the Gaia colour and brightness diagram called the Q branch. [Cheng et al. (2019)](https://arxiv.org/abs/1905.12710) found that some of them move too fast for their apparent age, and inferred a delay of about 8 billion years. Neon-rich material sinking inside the freezing core ([Blouin et al. 2021](https://arxiv.org/abs/2103.12892)) could supply the energy. We repeat the test with Gaia DR4.

## Methods

We selected clean white dwarfs of 1.08 to 1.23 solar masses within 250 pc. Sideways speeds were measured relative to nearby stars and corrected for the Sun's motion. The link between speed and age came from 50,314 lighter white dwarfs outside the test range. A joint fit to brightness and speed gave the delay and the share of delayed stars.

## Results

| Position | Stars | Mean speed (km/s) |
|---|---:|---:|
| Above the branch, core still liquid | 134 | 18.7 ± 1.3 |
| On the branch | 1,185 | 32.5 ± 0.7 |
| Below the branch | 439 | 34.3 ± 1.0 |

The step of 13.8 ± 1.5 km/s stands at 6.2σ against 10,000 shuffles of the stars. With matched limits, all 12 carbon-oxygen fits give delays of 7.4 to 9.0 billion years. Oxygen-neon models give no delay, because their cores freeze at a brightness where the stars still move slowly.

## Discussion

The step supports a long pause during crystallisation. It does not prove the cause. Speeds stay high below the branch, as they also would if ordinary ageing contributed. The best model still predicts fewer stars at the peak than observed (about 125 against 157 per step). Between 0.90 and 1.08 solar masses the 250 pc fits run into the edge of the allowed range, so the delay is only measured for the heavier stars. The oxygen-neon result shows that one set of models fails, not that each star has a carbon-oxygen core.
