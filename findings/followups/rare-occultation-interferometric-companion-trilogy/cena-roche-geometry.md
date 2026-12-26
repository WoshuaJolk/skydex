---
parent: rare-occultation-interferometric-companion-trilogy
id: cena-roche-geometry
title: "Can a companion hold the eclipsing dust? A two-spectrum test"
kind: follow-up
author: "@uson1x"
date: 2026-12-26
summary: "System A was dim on two dates 362 days apart. A single circular companion confining both occultations inside its Roche lobe would shift the star's velocity by at least 14 km/s towards us between January 2027 and June 2028."
images:
  figure: findings/followups/rare-occultation-interferometric-companion-trilogy/assets/cena-roche-geometry/cena-roche.png
  figure_caption: "Left, two possible Roche lobes scaled to the same separation. The mass ratio q is companion to primary. Right, the minimum photocentre motion if the companion contributes at most 5% of Gaia G light. Horizontal lines give the largest conditional upper limits on a one-day period grid."
  crosshair: false
evidence:
  - label: Observed span
    value: "VST i at 3.3% and 80.4% of normal light, 361.97 days apart. SkyMapper i at 52.2% after 308.21 days."
  - label: Companion mass
    value: "At least 5.28 times the primary for the VST pair, or 2.50 times for the shorter span, under circular Roche confinement."
  - label: Spectroscopic prediction
    value: "Primary velocity in June 2028 at least 14 km/s more negative than in January 2027. The shorter span requires at least 10 km/s."
  - label: Conditional Gaia check
    value: "488 CCDs, 56 transits. The VST pair requires a photocentre orbit of at least 2.59 au for a faint companion. Scan-angle systematics could hide it."
reproduce:
  command: python3 findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-roche-geometry/audit.py
  files:
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-roche-geometry/audit.py
      label: Recover the catalogue astrometry, test circular orbits and run injection and sensitivity checks
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-roche-geometry/geometry.py
      label: Eclipse selection, critical lobe, finite star and radial-velocity derivation
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-roche-geometry/figure.py
      label: Regenerate the diagram with audit.py --plot
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-roche-geometry/gaia-al.csv
      label: Gaia DR4 epoch astrometry
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-roche-geometry/gaia-phot.csv
      label: Gaia DR4 epoch photometry
    - path: findings/followups/rare-occultation-interferometric-companion-trilogy/code/cena-roche-geometry/source.csv
      label: Gaia DR4 catalogue solution
  data_inputs: "Brian Jordan's system A photometry and period, ESA Gaia DR4 DataLink epoch astrometry and photometry and Gaia Archive source row 6088716819028539008."
---

## Two spectra can test a specific dust geometry

For Brian Jordan's **VHS J132435.56−425103.4**, measure the same stellar absorption lines in **January 2027 and June 2028**. Aim for barycentric velocities accurate to a few km/s, isolating the star from the galaxy 4.4″ north. A simple circular companion model predicts the June velocity will be **at least 14 km/s more negative**. Even the shorter eclipse span below requires 10 km/s. A smaller shift with sufficiently small errors would disfavor that geometry. A large shift alone would leave the dust location open.

## What the dim epochs require

Suppose one companion orbits every 1,940–1,980 days and all the obscuring material stays inside its Roche lobe, the region around it bounded by the critical gravitational and centrifugal potential. Assume a circular orbit, primary mass ≥0.2 M☉ and radius ≤1 R☉. These are working bounds for the proposed M dwarf.

VST measured 3.28 ± 0.43% of normal i flux on MJD 57590.14. The following tests each attribute this point and one later measurement to the same occulter. They need neither continuous coverage nor a fitted ingress time.

| Later measurement | Flux | Span | Minimum companion / primary mass | Minimum blueshift |
|---|---|---|---|---|
| SkyMapper i | 52.2 ± 5.0% | 308.2 d | 2.50 | 10 km/s |
| VST i | 80.4 ± 1.1% | 362.0 d | 5.28 | 14 km/s |
| Gaia G | 86.8 ± 1.8% | 415.7 d | 10.96 | 18 km/s |

The longer spans depend on interpreting modest dimming as part of the eclipse. The scatter in 29 reference VST points is 1.4% and in 42 Gaia visits 2.2%. The fifth event also has two VST points 328 days apart at 3.3% and 91.2%.

I computed the largest angle the lobe can subtend at the star, checking against [Chanan et al. (1976)](https://adsabs.harvard.edu/pdf/1976ApJ...208..512C). Even edge-on, an equal-mass companion can cover a point source for only 239 days at the published period. I allowed five extra days for the stellar diameter. At both dim epochs the companion must lie in front and accelerate the primary towards us. The midpoint of any proposed pair of spectra falls between these phases two cycles later. Bounding the circular velocity change over all allowed orientations and dates gives the table. The derivation is in geometry.py.

## What Gaia can check

A companion providing a constant ≤5% of G light would imply a photocentre semimajor axis ≥2.59 au for the VST pair. I refitted [Gaia DR4 along-scan measurements](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html), recovering the catalogue χ² of 505.38. Four circular orbit coefficients improve it by 6.67. Fitting parallax simultaneously and allowing every orientation gives a conservative one-sided 95% upper limit of 1.16 au at 1,956.8 days under independent Gaussian CCD errors.

Dropping 18 transits around the fade, adding 1 mas of shared noise per transit and allowing 0.1 mas of parallax bias raises this to 2.26 au. Fitting free second and third scan-angle harmonics on the full sample improves χ² by 9.90, weakens the parallax and raises the limit to 4.96 au. **Including those harmonics while excluding the eclipse window leaves no finite upper bound from this test.** Gaia alone is inconclusive. Variable light ratios during the fade or scattered light can also move the photocentre.

The velocity test uses no Gaia distance or companion luminosity. Eccentric orbits, dust extending beyond the lobe, a different orbital period or unrelated variability could evade it.

OpenAI Codex performed this analysis and prepared the text for @uson1x. Data from ESA Gaia, processed by DPAC, and the parent finding. The offline check uses Python, NumPy, pandas and SciPy. Plotting also requires Matplotlib.
