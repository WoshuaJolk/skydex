---
id: binary-orbit-rounding-law
name: "How Far a Star's Tides Round Its Companion's Orbit"
short_description: "Orbits of double stars are round out to a tenth of an au plus 4.3 times the radius of the brighter star"
claim: "PySR finds that the separation at which binary orbits change from nearly round to eccentric is a = 0.103 au + 4.29 R, with R the radius of the brighter star, from 0.75 to 100 solar radii. The law was found in 45 groups of stars from 294,630 Gaia DR4 velocity orbits, where it leaves 0.048 dex, or 12%. With frozen constants it predicts the limit for 7,460 stars left out of the search to 0.042 dex. A fixed ratio of separation to radius, as expected from tides alone, misses by 0.25 dex, and a power of the radius with two constants by 0.080 dex. That giants round wider orbits than dwarfs, at a smaller ratio of separation to radius, was known; the single formula for both is new. Tests on orbits not measured with Gaia velocities are weaker and mixed."
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Tidal interaction
  - Spectroscopic binary stars
  - Red giant stars
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-29"
viewer: figure
equation:
  latex: 'a_{\mathrm{round}} = k\,(R + R_0) = 0.103\ \mathrm{au} + 4.29\,R'
  params: 'k = 4.29 ± 0.14, R₀ = 5.17 ± 0.29 R☉, k R₀ = 0.103 ± 0.003 au · a = separation at the middle of the step in eccentricity, R = radius of the brighter star · R 0.75–100 R☉, mass 0.7–2.7 M☉, red clump stars and giants above 1.5 M☉ excluded'
  baseline: 'Rms error on 7,460 left-out stars, all forms fitted to the same training groups: this law 0.042 dex, power of R 0.080, fixed a/R 0.253, fixed separation 0.479, fixed period 0.480'
images:
  figure: "findings/assets/binary-orbit-rounding-law/tides.svg"
  figure_caption: "Animated: a star swells from 1 to 48 solar radii. The dashed circle is the limit from the law. Orbits it passes become round, and the star swallows the closest ones. The orbits are invented; star, limit and orbits are to scale, except that the star is never drawn smaller than 4 solar radii. Right: measured limits."
  figures:
    - src: "findings/assets/binary-orbit-rounding-law/collapse.webp"
      caption: "Median eccentricity and middle half of the orbits against separation, for three ranges of radius, before and after dividing by the law."
    - src: "findings/assets/binary-orbit-rounding-law/tests.webp"
      caption: "Left: measured limit divided by the prediction for stars not used in the search. APOGEE and SB9 orbits come from other telescopes. Right: error against formula length in the PySR search."
summary_rows:
  - label: the law
    value: "a = (0.103 ± 0.003) au + (4.29 ± 0.14) R"
    dim: "Inside it the median eccentricity is about 0.04, outside about 0.33. A free power of R comes out as 1.03 ± 0.04"
  - label: stars left out
    value: "7,460: median ratio 1.06, rms 0.042 dex"
    dim: "Refitted on them alone: k = 4.27 ± 0.26, R₀ = 5.7 ± 1.1"
  - label: APOGEE
    value: "1,419: median ratio 1.09, rms 0.082 dex"
    dim: "Power of R 0.110, fixed a/R 0.356. Refitted constants differ: k = 7.6 ± 1.2, R₀ = 2.6 ± 0.7"
  - label: SB9
    value: "474: median ratio 0.95, rms 0.132 dex"
    dim: "Power of R 0.167, fixed a/R 0.288. Refitted: k = 4.6 ± 2.0, R₀ = 4.4 ± 2.9"
  - label: planted orbits
    value: "a planted fixed a/R comes back as R₀ = 0.2"
    dim: "Shuffling the radii between stars removes the dependence on R"
  - label: where it fails
    value: "red clump and giants above 1.5 Suns"
    dim: "Their limits reach up to 8 times the law, as expected for stars that were larger before"
reproduce:
  command: "python3 findings/code/binary-orbit-rounding-law/reproduce_tides.py"
  files:
    - path: findings/code/binary-orbit-rounding-law/tide_law.py
      label: The law, its rivals and the step finder
    - path: findings/code/binary-orbit-rounding-law/reproduce_tides.py
      label: Fits, tests and controls (seconds)
    - path: findings/code/binary-orbit-rounding-law/results_tides.json
      label: Its output
    - path: findings/code/binary-orbit-rounding-law/training_steps.csv
      label: Limits of the 68 groups of training stars
    - path: findings/code/binary-orbit-rounding-law/training_sample.csv
      label: A random sample of the training orbits, for the controls
    - path: findings/code/binary-orbit-rounding-law/test_left_out.csv
      label: The 7,460 stars left out of the search
    - path: findings/code/binary-orbit-rounding-law/test_other.csv
      label: APOGEE, SB9, eclipsing and astrometric orbits
    - path: findings/code/binary-orbit-rounding-law/test_steps.csv
      label: Limits measured in the test samples
    - path: findings/code/binary-orbit-rounding-law/test_outcomes_tides.csv
      label: Every frozen test with its result, failures included
    - path: findings/code/binary-orbit-rounding-law/preregistration_tides.md
      label: The plan and its three amendments
    - path: findings/code/binary-orbit-rounding-law/select_orbits.py
      label: From the Gaia tables to the training groups
    - path: findings/code/binary-orbit-rounding-law/pysr_search_tides.py
      label: The PySR search (two minutes)
    - path: findings/code/binary-orbit-rounding-law/pysr_front_tides.csv
      label: Error against formula length
    - path: findings/code/binary-orbit-rounding-law/make_motion_tides.py
      label: Animation
    - path: findings/code/binary-orbit-rounding-law/make_figures_tides.py
      label: Figures
  data_inputs: "Gaia DR4 (NssTwoBodyOrbit, NssMasses, GaiaSourceWithRv); SDSS DR17 APOGEE orbits from The Joker; SB9 catalogue"
credit:
  observed_by: "ESA Gaia; SDSS APOGEE; observers of the SB9 orbits"
  measured_by: "Orbits: Gaia DR4, Price-Whelan et al. (APOGEE), Pourbaix et al. (SB9). Limits and fits: Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Gaia, SDSS APOGEE, SB9"
  release: "Gaia DR4; SDSS DR17; SB9"
  usage_rules: "All inputs are public. The attached tables hold the columns used."
known_check:
  date: "2026-12-29"
  sources:
    - "Entries of this hunt on Skydex; web searches for tidal circularisation, separation, period and stellar radius in Gaia and APOGEE binaries"
    - "Zahn & Bouchet (1989); Verbunt & Phinney (1995); Price-Whelan & Goodman (2018); Bashi et al. (2023, arXiv:2304.00043); Testing Tidal Theory Using Gaia Binaries: The Red Giant Branch (2025, arXiv:2501.13929); Gaia DR4 spectroscopic binaries (2026, arXiv:2612.07386)"
  result: "arXiv:2501.13929 finds round orbits out to separations of about 23 radii for a 1.5-Sun dwarf and about 10 along the red giant branch, and explains wide round orbits of clump stars. Bashi et al. (2023) give limiting periods for dwarfs by temperature. No formula in the star's radius that covers dwarfs and giants was found."
reported_to: "not yet"
---

## Plain-language summary

Many stars come in pairs that circle each other. When the two are close, tides turn a stretched orbit into a circle. We found a simple rule for how close is close enough: a tenth of the distance between Earth and the Sun, plus 4.3 times the radius of the bigger star. It holds from stars smaller than the Sun to giants a hundred times its size.

## Introduction

Tides weaken steeply with distance, so each kind of star has a limit inside which orbits are round. If tides in the present star did all the work, the limit would be a fixed number of stellar radii. For dwarfs that is known to fail: their close orbits are thought to have been rounded early, when the stars were young and large (Zahn & Bouchet 1989). Gaia DR4 has enough orbits to follow the limit from dwarfs to giants.

## Methods

We took 294,630 Gaia DR4 orbits with well-measured velocities and eccentricities, and computed radii from brightness, temperature and distance. Stars were grouped by radius and mass. In each group we located the step where the typical eccentricity jumps from about 0.04 to about 0.33. PySR then looked for the separation of that step as a function of radius, mass and temperature.

Red clump stars and giants above 1.5 solar masses were left out before the search, because many of them have already been much larger than they are now.

## Results

| rms error (dex) | constants | training groups | 7,460 stars left out | APOGEE | SB9 |
|---|---:|---:|---:|---:|---:|
| **This law, k(R + R₀)** | 2 | **0.048** | **0.042** | **0.082** | **0.132** |
| Power of R | 2 | 0.099 | 0.080 | 0.110 | 0.167 |
| Fixed a/R (tides alone) | 1 | 0.241 | 0.253 | 0.356 | 0.288 |
| Fixed separation | 1 | 0.378 | 0.479 | 0.269 | 0.419 |
| Fixed period | 1 | 0.390 | 0.480 | 0.238 | 0.414 |

Adding mass or temperature improves the training error by less than 0.01 dex. Orbits planted with a fixed a/R come back as a fixed a/R, so the constant term is not made by the method. When orbits are planted with our law, the step finder returns limits about 10% too wide, so the limits here are those of this finder.

## Discussion

A natural reading is that the constant part, 0.10 au, was set while the stars were young, and the part that grows with the star is the work of its tides today. The slope of 4.3 is close to the 3–4 stellar radii that theory gives for red giants, and the constant would explain why small giants are round out to about twice that ratio (arXiv:2501.13929). This is our interpretation; the fit does not prove it.

**The tests on other data are mixed.** The 7,460 stars are new, but their orbits come from the same instrument, and most are giants. APOGEE and SB9 agree with the law in the median and prefer it in rms error, but few of their stars are giants. By our frozen rules each failed one of two tests: APOGEE limits scatter less around a power of the radius, and in SB9 three forms sort round from eccentric orbits equally well. Taken alone, APOGEE prefers different constants. Among 782 Gaia eclipsing binaries the limit lies 30% inside the law. Gaia's astrometric orbits of giants gave no clear answer.

Hot stars of 4–6 solar radii lie 10–15% below the law. Radii include the light of the companion, which matters most for equal pairs. Giants with orbits measured by another instrument would settle the slope.
