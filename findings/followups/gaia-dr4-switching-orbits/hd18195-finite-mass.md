---
parent: gaia-dr4-switching-orbits
id: hd18195-finite-mass
title: "A finite-mass switching orbit in HD 18195 loses linear stability near 80 Earth masses"
kind: follow-up
author: "@uson1x"
date: 2026-12-26
summary: "The model planet alternates between the two stars for 1,000 cycles at 40 Earth masses after adjusting its launch. The same family loses planar linear stability near 80 Earth masses for one input pair and 73 for the other."
evidence:
  - label: HD 18195 model
    value: "Gaia DR4 5079466201014220160 · Ross (3,4) control via Pinho v1.0.2"
  - label: Linear transition
    value: "79.94–79.95 Earth masses at μ = 0.175379, e = 0.08912617510407744"
  - label: Second input set
    value: "72.64–72.65 Earth masses at μ = 0.1754, e = 0.0892"
  - label: At 40 Earth masses
    value: "12 repeats from the test-particle launch, 1,000 of 1,000 after adjustment"
images:
  figure: findings/followups/gaia-dr4-switching-orbits/assets/hd18195-finite-mass/figure.webp
  figure_caption: "One simulated cycle at 40 Earth masses and the larger planar stability index for two sets of stellar orbital parameters."
reproduce:
  command: python3 findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/run.py
  data_inputs: "Shane Ross's seed and Ricardo Pinho's second input set, doi:10.5281/zenodo.25211103. All initial conditions are included."
  files:
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/README.md
      label: Equations, assumptions, dependencies and reproduction notes
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/run.py
      label: Run all stages locally
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/orbit.py
      label: Published input values and coordinate transform
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/family.py
      label: Symmetric periodic orbits and two independent variational integrations
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/audit.py
      label: Fixed-energy section with complex-step derivatives
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/check_other.py
      label: Separate correction for the second stellar orbit
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/trials.py
      label: Crossing sequence and 1,000-cycle perturbation tests
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/figure.py
      label: Rebuild the figure from the modeled trajectories
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/family.csv
      label: 31 masses for the Ross parameters
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/alternate.csv
      label: 62 masses with a different grid and error tolerances
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/rounded.csv
      label: 28 masses for the second input set
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/reduced.csv
      label: Eight independent planar return maps
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/reduced_other.csv
      label: 21 independently adjusted orbits for the second input set
    - path: findings/followups/gaia-dr4-switching-orbits/code/hd18195-finite-mass/trials.csv
      label: 75 integrations with launch and accuracy controls
---

## Findings

Shane Ross's hypothetical planet makes three turns around one star and four around the other in about 203 days. [Ricardo Pinho](https://doi.org/10.5281/zenodo.25211103) tested an Earth-mass version for 50 cycles. This calculation recovers the original massless stability indices and extends the Earth-mass test to **1,000 repeats** with the original launch.

For each mass, the calculation holds the initial stellar orbit fixed and adjusts the planet's position, speed and return time. The three-body system then repeats up to a small rotation. At **40 Earth masses**, the unchanged launch lost the expected crossing order after 12 repeats. The adjusted orbit retained it for all 1,000, even with a separate one-degree tilt or a 0.1% speed reduction. At 75 Earth masses the same tilt broke the pattern after 24 repeats. The test tracks ordered crossings in the rotating frame. Losing that order alone says nothing about escape.

The larger planar stability index crosses 2 between **79.94 and 79.95 Earth masses** for the Ross input. At 80 the growing multiplier is about 1.0072 per cycle, yet the adjusted orbit still passed 1,000 repeats. A finite run can miss a slow instability.

The larger planar indices from DOP853 and REBOUND IAS15 agree to within 10⁻⁸ on both grids. A separate fixed-energy return map confirms the bracket. Pinho's second stellar input pair moves the crossing to **72.64–72.65**. These numerical intervals apply to one family of Newtonian point-mass solutions. They use the parent's mass scale and exclude stellar parameter uncertainties, tides and relativistic effects. The calculation tests a hypothetical orbit only.

**AI disclosure.** OpenAI Codex implemented the simulations, checked the calculations and drafted this follow-up. The independent check uses a different dynamical formulation.
