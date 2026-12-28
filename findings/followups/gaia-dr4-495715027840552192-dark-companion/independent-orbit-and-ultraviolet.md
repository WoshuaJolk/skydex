---
parent: gaia-dr4-495715027840552192-dark-companion
id: independent-orbit-and-ultraviolet
title: "Independent check: the orbit holds, a lens is ruled out, and ultraviolet images show no hot companion"
kind: follow-up
author: "Tharindu Jayasinghe (@tjayasinghe)"
date: 2026-12-28
summary: "A separate fit with 269 ZTF and all 44 Pan-STARRS1 exposures gives a dark companion of 8.9 (5.7–15.4) solar masses, limit 4.0. Gaia's light curve rules out a lens. A weak near-UV source lies 4.6″ away; the far-UV shows nothing."
repo: "https://github.com/tjayasinghe/longarc/tree/ac1216c439666c8e82f7348d940b9202bd3ea961"
evidence:
  - label: Companion mass
    value: "8.9 (5.7–15.4) solar masses; 97.5% lower limit 4.0"
  - label: If the star is metal-poor
    value: "5.0 (3.7–7.3) solar masses; lower limit 2.9"
  - label: Period
    value: "15 (11–31) yr; last closest approach 2015.6 (2015.4–2015.7)"
  - label: Gaia fit
    value: "χ² 1,537 → 182 for 214 transits; 60 neighbours gain 21 (median), 199 at most"
  - label: Dark lens
    value: "excluded: it needs a 43% brightening, and Gaia's G light is steady to 0.7%"
  - label: Ultraviolet (GALEX)
    value: "weak near-UV source 4.6″ from the star; no far-UV light (AB > 22.1, 95%)"
  - label: Metal content
    value: "[M/H] −0.15 (−0.39 to 0.06) from Gaia's low-resolution spectrum"
reproduce:
  command: "python3 findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/fit_orbit.py"
  files:
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/fit_orbit.py
      label: Orbit fit, posterior and fixed-mass tests (a few minutes on four cores)
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/results.json
      label: Output of the script
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/lens_test.py
      label: Dark lens against positions and light (seconds)
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/galex_light.py
      label: Near-UV and far-UV light at the star (seconds)
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/gaia_transits.csv
      label: 214 Gaia DR4 transits, reduced
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/ground_positions.csv
      label: 44 Pan-STARRS1 and 269 ZTF positions
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/gaia_brightness.csv
      label: Gaia G light of each transit
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/galex_counts.csv
      label: GALEX counts around the star
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/absolute_magnitude.csv
      label: Expected brightness of the star, normal and metal-poor
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/comparison_stars.csv
      label: The same Gaia fit on 60 neighbours
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/simulated_orbits.csv
      label: Simulated light companions
    - path: findings/followups/gaia-dr4-495715027840552192-dark-companion/code/independent-orbit-and-ultraviolet/metallicity_test_stars.csv
      label: Stars of known metal content, measured the same way
  data_inputs: "Gaia DR4 epoch astrometry, photometry and spectra (ESA); Pan-STARRS1 DR2 and GALEX GR6 (MAST); ZTF (IRSA); SEGUE (SDSS DR18)"
images:
  figure: findings/followups/gaia-dr4-495715027840552192-dark-companion/assets/independent-orbit-and-ultraviolet/sky-orbit.webp
  figure_caption: "The path on the sky. Left: all positions. Right: the best orbit, Gaia's positions, and other orbits that the data allow (faint)."
---

## Findings

Andrew Montague's result holds up. This check uses separate code (longarc), its own ground positions and more of them.

- **The orbit is real.** The two Gaia fields of view predict each other, and so do odd and even visits. None of 60 neighbours shows anything similar.
- **The mass agrees.** All positions give 8.9 (5.7–15.4) solar masses (entry: 10.1, 5.8–20.6). Holding the companion at 2 or 3 solar masses costs Δχ² 13 and 5 from positions alone, and 17 and 6 with the star's expected brightness. In 160 simulated orbits with companions of 1.4–3 solar masses, none reached the lower limit of 4.0.
- **A dark lens is excluded.** The entry left it open at Δχ² 14. A lens that fits the positions would have brightened the star by 43%, but its light is steady to 0.7%. A lens weak enough for the light is worse than the orbit by 22 and needs an absurd Einstein radius of 0.12″. A passing blended star is worse by 313.

![Companion mass. (a) What the data allow. (b) Cost of holding the companion at a given mass.](findings/followups/gaia-dr4-495715027840552192-dark-companion/assets/independent-orbit-and-ultraviolet/companion-mass.webp)

## The ultraviolet source

The GALEX catalogue lists a near-UV source (AB 21.55 ± 0.46) that the entry does not mention.

- **It is probably not the star.** The light peaks 4.6″ away, where a simulated source at the star's place lands in about 1% of cases. A source this strong appears near 0.7% of blank places. Pan-STARRS shows nothing there (g > 23.1).
- **There is no sign of a hot companion.** A hot white dwarf giving all the near-UV light should add 6–8 far-UV counts; the 95% limit is 6.3. A fainter white dwarf is still possible, but not a hot stripped star.
- **It could hint at a metal-poor star,** which would give 7–12 near-UV counts at its own place, against 12 ± 5 measured and 2–4 for solar metals. That matters, because a metal-poor star is nearer and its companion lighter. Gaia's spectrum, fitted with [VariXP](https://github.com/tjayasinghe/VariXP), argues against it: [M/H] −0.15 (−0.39 to 0.06). In the same fit of 15 stars of known metal content and like brightness, all 9 below −0.75 came out at −0.9 or lower. A mildly metal-poor star (−0.5) remains possible.

![(a) near-UV, (b) far-UV and (c) optical images, with the star (solid) and the UV source (dashed). (d) Counts measured at the star and expected.](findings/followups/gaia-dr4-495715027840552192-dark-companion/assets/independent-orbit-and-ultraviolet/ultraviolet.webp)

## Limits

- **The mass rests on 2015.** Without Gaia's data before 2016.0 the lower limit falls to 0.6 solar masses.
- **Half of the visits is too few.** Odd visits alone prefer 91 (22–386) solar masses and even visits 4.5 (3.0–8.0), so they barely overlap.
- **Ground positions barely test the orbit.** They fit a sudden change of motion as well. Gaia excludes that by 66 in χ².
- **Formal limits are slightly optimistic** for light companions: the true mass lay below the 97.5% limit in 5–50% of the look-alike simulations.
- A pair of neutron stars is unlikely but not excluded. No usable spectrum was found.

## What would decide it

A spectrum would give the star's metal content, and velocities the orbit. The expected change from 2027.2 is 3.4 (1.0–9.1) km/s in one year and 7.1 (2.0–21.3) km/s in two.
