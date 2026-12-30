---
id: two-variable-orbit-tests
name: Two short-period variables tested for ejection from the Galactic Centre or M4
short_description: A 44 pc approach to M4 grows beyond 220 pc when the Milky Way disk mass changes by 20%.
claim_type: null-result
claim: Neither proposed origin is secure. The nominal orbit of the 48.68-minute variable misses the Galactic Centre by 1.40 kpc. The 5.91-minute field passes near M4 only for a restricted choice of inputs.
kind: Stellar orbit traceback
hunt: galactic-centre-cluster-hvs
uat:
- Stellar kinematics
- Galactic center
- Globular star clusters
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-30'
coords:
  ra_deg: 209.69565705
  dec_deg: 7.69343796
identifiers:
- Gaia DR4 3721011712221489536
- Gaia DR4 4514116288619507072
- LAMOST J135846.97+074136.4
- LAMOST J185722.74+170746.6
summary_rows:
- label: 48.68 min variable
  value: 1.40 kpc
  dim: Closest approach to the Galactic Centre 18.5 million years ago
- label: 5.91 min field
  value: 44 pc
  dim: Nominal approach to M4 81 million years ago
- label: M4 sensitivity
  value: 228 to 298 pc
  dim: Closest distances in the two alternative disk models
viewer: figure
images:
  survey: auto
  fov_arcsec: 65
  figure_caption: Each dot marks the closest approach for one disk mass. The M4 trajectory changes much more than the Galactic Centre trajectory.
  figure: findings/assets/two-variable-orbit-tests/orbits.webp
credit:
  observed_by: ESA Gaia / DPAC and LAMOST DR9, with M4 data from H. Baumgardt and collaborators
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and LAMOST
  release: Gaia DR4, LAMOST DR9 low-resolution spectra and Baumgardt cluster orbits
  usage_rules: Selected catalogue measurements with data credits and extraction details in README.md
known_check:
  date: '2026-12-30'
  sources:
  - SkyDex index, Hunt entries and repository search for both Gaia IDs
  - Prior SkyDex reports gaia-four-block-periods and gaia-periodic-fields
  - ESA Gaia Archive, LAMOST DR9 gp_id and positional crossmatch, Baumgardt M4 orbit table
  result: Both signals were reported previously. This audit tests the two possible birthplaces and how they depend on the measured velocities, distances and disk mass.
reported_to: not yet
reproduce:
  command: python3 findings/code/two-variable-orbit-tests/check.py
  data_inputs: Attached astrometry, cluster parameters and LAMOST redshifts. NumPy and SciPy for the orbits. Matplotlib and Pillow for the optional figure.
  files:
  - path: findings/code/two-variable-orbit-tests/README.md
    label: Sample selection, assumptions and sources
  - path: findings/code/two-variable-orbit-tests/astrometry.csv
    label: Two Gaia astrometric solutions and distance estimates
  - path: findings/code/two-variable-orbit-tests/spectra.csv
    label: Three LAMOST redshifts and observing dates
  - path: findings/code/two-variable-orbit-tests/cluster.csv
    label: M4 phase-space coordinates and uncertainties
  - path: findings/code/two-variable-orbit-tests/check.py
    label: Orbit integrations and sensitivity tests
  - path: findings/code/two-variable-orbit-tests/plot.py
    label: Draw the two separation curves for each disk model
---

## Plain-language summary

Could two stars with rapid changes in brightness have been thrown out of the Galactic Centre or the star cluster M4? One misses the centre by more than a thousand parsecs. The other passes close to M4 in one calculation, but the encounter moves hundreds of parsecs when I change the mass of the Milky Way disk.

## Introduction

I previously reported [a 48.68450-minute cycle](https://skydex.org/gaia-four-block-periods) in Gaia DR4 3721011712221489536 and [a 5.907995-minute signal](https://skydex.org/gaia-periodic-fields) in the field of Gaia DR4 4514116288619507072. I selected these two cases after an exploratory orbit search. A close approach chosen from many trials can occur by chance.

## Methods

I combined Gaia DR4 positions, parallaxes and proper motions with LAMOST DR9 redshifts and integrated the stars and [M4](https://people.smp.uq.edu.au/HolgerBaumgardt/globular/orbits.html) in the same Galactic potential. I checked the closest distances with a second integration method and repeated the calculation with a lighter and a heavier disk. In 5,000 trials per star I varied the astrometry and allowed for uncertainty in the stars' true radial velocities.

## Results

| Variable | Possible origin | Closest approach | Disk mass −20% | Disk mass +20% |
|---|---|---:|---:|---:|
| 3721011712221489536 | Galactic Centre | 1,404 pc | 1,404 pc | 1,404 pc |
| 4514116288619507072 | M4 | 44 pc | 298 pc | 228 pc |

The two spectra of the first star give about +82 and +121 km/s. Using them separately gives closest distances of 1.18 and 1.65 kpc. For the second star, the median distance from M4 at closest approach rose to 200 pc with an assumed velocity scatter of 30 km/s and 492 pc at 60 km/s.

## Discussion

The only spectrum of the second star has a g-band signal-to-noise ratio of 1.25. Its inferred velocity of −57 km/s is too uncertain to establish an encounter with M4. Repeated spectroscopy could measure the velocity averaged over the brightness cycle and test whether the apparent passage survives.
