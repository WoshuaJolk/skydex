---
parent: desi-j1502-hydrogen-only-star-candidate
id: iron-in-the-other-15-candidates
title: "Iron itself appears in the other 15 candidates: about 1/16,000 of the Sun on average"
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-27'
summary: "The 15 candidates that rested on calcium in DESI alone average [Fe/H] = -4.2 +/- 0.2 from their iron lines. J1426+5201 is confirmed, three look weaker than claimed, and the mass of the star behind J1502+3505 stays open."
images:
  figure: findings/followups/desi-j1502-hydrogen-only-star-candidate/assets/iron-in-the-other-15-candidates/iron-appears.webp
  figure_caption: "Real data. Each frame adds one more candidate, and all its iron lines are combined. Real iron must appear at zero offset from the speed of the star; the rest of the curve shows the noise."
evidence:
- label: Mean iron of the 15
  value: "[Fe/H] = -4.2 +/- 0.2 (1D LTE), 5 to 7 sigma; 3 to 4 sigma with equal weight per star"
- label: Check on 31 published stars
  value: "published means -2.86 and -3.40 come back as -2.80 and -3.35"
- label: Confirmed
  value: "J1426+5201, [Fe/H] = -4.2 +/- 0.2 from its own iron lines"
- label: Weakened
  value: "J1610+0419, J1215-0532 and J0229+0220: iron near -3.2 to -3.8"
- label: Unusual
  value: "J1624+3507: magnesium near 1/30 of the Sun at 5 sigma, no iron (< -3.4, 2 sigma)"
- label: Star behind J1502+3505
  value: "pair-instability explosion excluded; mass not measured (10 to 75 Suns)"
reproduce:
  command: python3 findings/followups/desi-j1502-hydrogen-only-star-candidate/code/iron-in-the-other-15-candidates/mean_iron.py
  files:
  - path: findings/followups/desi-j1502-hydrogen-only-star-candidate/code/iron-in-the-other-15-candidates/README.md
    label: Methods, what failed, and data credits
  - path: findings/followups/desi-j1502-hydrogen-only-star-candidate/code/iron-in-the-other-15-candidates/fifteen_results.csv
    label: Results star by star
  - path: findings/followups/desi-j1502-hydrogen-only-star-candidate/code/iron-in-the-other-15-candidates/mean_iron.py
    label: Fetches the 46 DESI spectra and measures the mean iron
  - path: findings/followups/desi-j1502-hydrogen-only-star-candidate/code/iron-in-the-other-15-candidates/iron_stars.csv
    label: The 46 stars
  - path: findings/followups/desi-j1502-hydrogen-only-star-candidate/code/iron-in-the-other-15-candidates/iron_model.csv
    label: Model iron lines
  - path: findings/followups/desi-j1502-hydrogen-only-star-candidate/code/iron-in-the-other-15-candidates/sloan_calcium.py
    label: Calcium in six Sloan spectra
  - path: findings/followups/desi-j1502-hydrogen-only-star-candidate/code/iron-in-the-other-15-candidates/first_supernova.py
    label: Compares J1502+3505 with explosion models
  - path: findings/followups/desi-j1502-hydrogen-only-star-candidate/code/iron-in-the-other-15-candidates/element_limits.csv
    label: Element values on three scales, with sources
  data_inputs: "DESI DR1 healpix coadds; SDSS DR20 spectra; StarFit 0.19.1 explosion models"
---

## Why

Fifteen of the 19 candidates rested on one weak calcium line in DESI spectra. Calcium only hints at iron. We looked for iron itself, for spectra of the same stars from other telescopes, and for what better models say about J1502+3505. The tests were written down before measuring. What failed or was added later is listed in the README.

## The 15 candidates

![Left: strength of all iron lines together, for the 15 candidates and two groups of published stars. Right: which masses of a first star fit J1502+3505, for three ways to set the abundances.](findings/followups/desi-j1502-hydrogen-only-star-candidate/assets/iron-in-the-other-15-candidates/mean-iron.webp)

- **Together** their iron lines give [Fe/H] = -4.2 +/- 0.2, about 1/16,000 of the Sun. A second analysis with separate code, given the spectra without names, found -4.19. J1426+5201 carries about 41% of the weight, so this describes the group, not each star.
- **Confirmed:** J1426+5201, with its own iron lines at 4.5 to 4.8 sigma and [Fe/H] = -4.2 +/- 0.2.
- **Supported:** J1647+0241 (no iron, < -4.3 at 2 sigma), J0946-0340, J1435+5037, J1228+4912 and J0006+2724. For the last two, three Sloan spectra each show the calcium line 2.4 to 2.8 sigma below the limit.
- **Weakened:** J1610+0419 and J1215-0532 show iron at -3.2 to -3.5, more than their calcium suggested. For J0229+0220 two analyses disagree (-3.8 and -3.4).
- **Unusual:** J1624+3507 has two magnesium lines at 5 sigma, [Mg/H] about -1.5 (-2.0 to -1.2), and a carbon band, but no iron. It may be a relative of J1222+4525 and needs a sharper spectrum.
- **Undecided:** J0028-0151, J0217+1859, J0407-0254, J1604+0932 and J1632+0612.

## What made J1502+3505

With three-dimensional, non-equilibrium corrections iron is below -4.4, and carbon drops from -1.7 to about -2.6. One ordinary first supernova that swallowed most of its metals then fits well (p = 0.5, against 0.004 before). Two mixed supernovae, or one with a small leak of inner material, fit on every scale. A pair-instability explosion is excluded on every scale. The allowed masses run from about 10 to 75 Suns, so the preference for 55 to 75 Suns on the main page does not hold up. The carbon scale decides: if atomic carbon lines are right, a single leaking star needs at least about 30 to 40 Suns.

## Limits

- LAMOST and MMT spectra and J-PLUS photometry were too noisy to test any of the 15.
- One published star near -3.6 fails our Sloan calcium test, so that test can wrongly reject. It confirmed none of 25 ordinary stars.
- Spectra of J0006+2724 (WHT, 2018) and J0946-0340 (Subaru, 2023), taken by other teams before us, exist but were not used.

Measured by Wentao Li, with Claude Opus 5.6 (Anthropic). J1502+3505 was chosen and observed with Keck by Adam Burgasser's team in May 2025, before we did. Sloan, LAMOST and MMT teams also observed some of these stars first.
