---
id: stellar-flare-fading-law
name: "A One-Constant Law for How Stellar Flares Fade"
short_description: "Flares on red dwarfs fade as a power of time, not exponentially, and longer flares fade more steeply"
claim: "PySR finds that white-light flares of cool stars fade as (1 + t/τ)^−n, and that the power grows with the square root of the flare's width at half height: n = 1.91 √(W / 6 min). One constant, 1.91 ± 0.06, describes 1,103 TESS flares of 481 stars from the peak down to 1% of it. Without refitting, the law has the lowest chi-square of all shapes tried in 58 flares of 48 new TESS stars (31 for 62 points, published templates 148–783) and in 109 Kepler flares (91 for 61 points, published templates 115–594). Published templates are sums of exponentials with one shape for every width. The law is tested for widths of 3–25 minutes. In flares wider than 8.5 minutes it is still up to 3% of the peak too high at 1–3 widths after the peak."
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Stellar flares
  - M dwarf stars
  - Optical flares
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-29"
viewer: figure
equation:
  latex: '\frac{F(t)}{F_{\mathrm{peak}}} = \left(1+\frac{t}{\tau}\right)^{-n},\qquad n = 1.91\,\sqrt{\frac{W}{6\ \mathrm{min}}},\qquad \tau = \frac{0.81\,W}{2^{1/n}-1}'
  params: '1.91 ± 0.06 is the only free constant · t = time after the peak, W = full width at half height · 0.81 is the share of W that lies after the peak in the average flare, held fixed · W from 3 to 25 min, t from 0.05 to 20 W, stars of about 2900–5800 K'
  baseline: 'Chi-square with free height, new TESS stars / Kepler: this law 31 / 91; Tovar Mendoza+ 2022 148 / 115; Davenport+ 2014 202 / 138; Seli+ 2025 323 / 239; Aizawa+ 2022 783 / 594; two exponentials refitted to our training flares 45 / 102'
images:
  figure: "findings/assets/stellar-flare-fading-law/flares.svg"
  figure_caption: "Animated: a short and a long flare fading, each on its own clock. Circles are medians of 375 and 251 TESS flares, with the light lost in baseline subtraction put back. Lines are the law. The glow is drawn brighter than it is."
  figures:
    - src: "findings/assets/stellar-flare-fading-law/flare_tests.webp"
      caption: "Left: the power measured in groups of flares, with width and time scale left free, and the law. Bars hold 68% of resamples by star. Right: misfit of each shape in the three samples; only the height is fitted. The two refitted shapes and the law were built on the blue sample."
    - src: "findings/assets/stellar-flare-fading-law/flare_search.webp"
      caption: "Left: what the law leaves over in the shortest and longest flares. Right: misfit against formula length in the PySR search on time and width."
summary_rows:
  - label: the constant
    value: "1.91 ± 0.06"
    dim: "1,103 TESS flares, 481 stars. With the power of W free as well: 1.92 ± 0.05 and W^(0.54 ± 0.07)"
  - label: new TESS stars
    value: "58 flares, 48 stars: chi-square 31 for 62 points"
    dim: "Next best: two refitted exponentials 45, Tovar Mendoza+ 2022 148. Refitted constant 1.85 ± 0.19"
  - label: Kepler
    value: "109 flares, 27 stars: chi-square 91 for 61 points"
    dim: "Next best: two refitted exponentials 102, Tovar Mendoza+ 2022 115. Refitted constant 1.99 ± 0.59"
  - label: short and long flares
    value: "power 1.48 under 6 min, 2.33 over 6 min"
    dim: "New stars 1.44 and 2.22, Kepler 1.35 and 2.14"
  - label: planted flares
    value: "no trend with width"
    dim: "3,155 flares with power 1.75 in real light curves give 1.72, 1.77 and 1.75 for short, medium and long ones"
  - label: where it fails
    value: "long flares, 1–3 widths after the peak"
    dim: "Up to 3% of the peak too high. An earlier version with one power for all flares failed in Kepler"
reproduce:
  command: "python3 findings/code/stellar-flare-fading-law/reproduce_flares.py"
  files:
    - path: findings/code/stellar-flare-fading-law/flare_law.py
      label: The law, the published shapes and the baseline step
    - path: findings/code/stellar-flare-fading-law/reproduce_flares.py
      label: Fits, rivals, test samples and controls (seconds)
    - path: findings/code/stellar-flare-fading-law/results_flares.json
      label: Its output
    - path: findings/code/stellar-flare-fading-law/flares.csv
      label: 1,270 flares with height, width and scaled light curve
    - path: findings/code/stellar-flare-fading-law/test_outcomes_flares.csv
      label: Every frozen test with its result, failures included
    - path: findings/code/stellar-flare-fading-law/preregistration_flares.md
      label: The plan and its four amendments
    - path: findings/code/stellar-flare-fading-law/measure_flares.py
      label: From public light curves to flares.csv
    - path: findings/code/stellar-flare-fading-law/light_curves.csv
      label: Names of the light curves
    - path: findings/code/stellar-flare-fading-law/plant_flares.py
      label: Planted flares
    - path: findings/code/stellar-flare-fading-law/pysr_search_flares.py
      label: The PySR searches (minutes)
    - path: findings/code/stellar-flare-fading-law/pysr_front_flares.csv
      label: Misfit against formula length
    - path: findings/code/stellar-flare-fading-law/make_motion_flares.py
      label: Animation
    - path: findings/code/stellar-flare-fading-law/make_figures_flares.py
      label: Figures
  data_inputs: "TESS 20-second light curves, sectors 27–103, and Kepler 1-minute light curves (MAST); flare star list of Seli et al. (2025, Zenodo 14179313); Kepler flare stars of Davenport (2016)"
credit:
  observed_by: "NASA TESS and Kepler"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "TESS, Kepler"
  release: "TESS SPOC 20-second light curves; Kepler DR25 1-minute light curves"
  usage_rules: "All inputs are public."
known_check:
  date: "2026-12-29"
  sources:
    - "Entries of this hunt on Skydex; web searches for flare templates, power-law decay and shape against duration"
    - "Davenport et al. (2014); Gryciuk et al. (2017); Kashapova et al. (2021); Tovar Mendoza et al. (2022); Aizawa et al. (2022, arXiv:2206.12847); Howard & MacGregor (2022, arXiv:2110.13155); Yang et al. (2023); Bruno et al. (2024, arXiv:2403.17065); Kowalski (2024); Seli et al. (2025, arXiv:2412.12989); ZTF flares (2026, arXiv:2609.24335)"
  result: "Published white-light templates are exponentials, alone, in pairs or smoothed, with one shape for all widths. Seli et al. (2025) let the shape change with the star's temperature. No shifted power law whose power depends on the flare's width was found."
reported_to: "not yet"
---

## Plain-language summary

Small red stars throw off sudden flashes of light called flares. Astronomers draw every flare from the same stencil, built from exponential curves, the way a hot drink cools. We found that flares fade differently: as a power of time, with a long tail, and long flares drop more steeply than short ones. One number is enough to describe more than a thousand flares.

## Introduction

Flares are found, measured and removed with templates. The standard one joins two exponentials (Davenport et al. 2014), and later versions smooth it (Tovar Mendoza et al. 2022) or change it with the star's temperature (Seli et al. 2025). All give a flare of 3 minutes and one of 15 minutes the same shape once their widths are matched. We asked PySR what the data prefer.

## Methods

We searched public 20-second TESS light curves of flaring stars for single flares, 3–25 minutes wide, that rise at least 30 times above the noise. A parabola fitted to quiet light before and after was subtracted, and each flare was scaled to its own height and width. PySR first looked for height as a function of time, then of time and width.

Subtracting the parabola removes part of a slow tail. Flares planted in real light curves show that this raises the measured power by about 0.2, so every formula, ours and the published ones, was passed through the same step before being compared.

## Results

| chi-square, only the height fitted | TESS, used to build (155 points) | TESS, new stars (62) | Kepler (61) |
|---|---:|---:|---:|
| **This law (1 constant)** | **210** | **31** | **91** |
| Two exponentials, refitted (4) | 657 | 45 | 102 |
| One power for all widths, 7/4 (1) | 736 | 51 | 153 |
| Tovar Mendoza+ 2022 | 2158 | 148 | 115 |
| Davenport+ 2014 | 2227 | 202 | 138 |
| Seli+ 2025, 3000–3500 K | 2440 | 323 | 239 |
| Aizawa+ 2022 | 8886 | 783 | 594 |
| One exponential | 9085 | 959 | 864 |

Long flares are steeper in cooler and hotter stars, in small and big flares, and when only stars that show both kinds are used (1.52 and 2.15). Shuffling the widths among flares removes the difference (−0.03 ± 0.09).

## Discussion

**This is the third version of the formula.** PySR's first answer was a plain inverse square, (1 + t/τ)^−2. It passed on 369 unseen TESS flares and failed on Kepler. Planted flares then showed the bias of the baseline step, and the power became 7/4. That passed on 348 more flares, but splitting all TESS flares by width showed that one power is not enough. The final law was frozen before any light curve of the new stars was opened and before the Kepler flares were split by width. Some of those Kepler flares had been used in the earlier tests. The new-star sample is small.

The first version was also tried on single flares. The smoothed template of Tovar Mendoza et al. fitted slightly more than half of them better, because real peaks are rounded and ours is sharp. The law describes the fading, not the rise.

We have no derivation. Gas that loses energy by recombination fades as a power of time rather than exponentially, which may be the reason, but why long flares fade more steeply is open. Flares with several peaks were left out, and fast flares under 3 minutes need finer sampling than TESS offers. A template with a tail like this one should change flare energies and the search for planets hidden in the light of active stars.
