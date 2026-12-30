---
id: two-variable-orbit-tests
name: Two short-period variables tested for ejection from the Galactic Centre or M4
short_description: A 44 pc pass by M4 rests on one noisy spectrum. The other star misses the Galactic Centre by 1.40 kpc.
claim_type: null-result
claim: Neither trajectory gives convincing evidence for ejection. One misses the Galactic Centre by 1.40 kpc. The other passes 44 pc from M4 in the reference model but 228 to 298 pc away when the disk mass changes by 20%.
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
  dim: Nominal Galactic Centre approach 18.5 Myr ago. Two velocities differ by 39 km/s.
- label: 5.91 min field
  value: 44 pc
  dim: Nominal M4 approach 81 Myr ago. The only stellar spectrum has a signal-to-noise ratio of 1.25.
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
  observed_by: ESA Gaia / DPAC, LAMOST DR9 and cluster data from H. Baumgardt and collaborators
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
  data_inputs: Run check.py for the two targets and control.py for all 23 sources and 165 clusters. Run sensitivity.py to omit each selected target and azimuth.py to rotate the cluster system. These offline scripts use the attached tables and require NumPy and SciPy. The last two also require Numba. See README.md for details.
  files:
  - path: findings/code/two-variable-orbit-tests/README.md
    label: Sample selection, assumptions, control experiment and sources
  - path: findings/code/two-variable-orbit-tests/astrometry.csv
    label: Two Gaia astrometric solutions and distance estimates
  - path: findings/code/two-variable-orbit-tests/spectra.csv
    label: Three LAMOST redshifts and observing dates
  - path: findings/code/two-variable-orbit-tests/cluster.csv
    label: M4 phase-space coordinates and uncertainties
  - path: findings/code/two-variable-orbit-tests/check.py
    label: Orbit integrations and single-target sensitivity tests
  - path: findings/code/two-variable-orbit-tests/plot.py
    label: Draw the two separation curves for each disk model
  - path: findings/code/two-variable-orbit-tests/sample23.csv
    label: All 23 sources from the original exploratory sample with Gaia errors and selection roles
  - path: findings/code/two-variable-orbit-tests/clusters165.csv
    label: All 165 Baumgardt cluster phase-space rows and errors used in the original search
  - path: findings/code/two-variable-orbit-tests/control.py
    label: Perturb all 23 sources and 165 clusters together
  - path: findings/code/two-variable-orbit-tests/control_summary.csv
    label: Closest distances and frequencies across 200 trials per velocity width
  - path: findings/code/two-variable-orbit-tests/sensitivity.py
    label: Repeat each comparison with the highlighted target omitted
  - path: findings/code/two-variable-orbit-tests/leave_out.csv
    label: Counts with and without each target
  - path: findings/code/two-variable-orbit-tests/azimuth.py
    label: Rotate the cluster system around the Galactic axis
  - path: findings/code/two-variable-orbit-tests/azimuth.csv
    label: Closest approaches for each relative orientation
---

## Plain-language summary

Did either star come from the Galactic Centre or the star cluster M4? The first star misses the centre by about 4,600 light-years. The second seems to pass much closer to M4, but its speed comes from a single noisy spectrum. Small changes to the model move the star far from the cluster.

## Introduction

I previously reported [a 48.68450-minute cycle](https://skydex.org/gaia-four-block-periods) in Gaia DR4 3721011712221489536 and [a 5.907995-minute signal](https://skydex.org/gaia-periodic-fields) in the field of Gaia DR4 4514116288619507072. I selected these two cases after comparing 23 sources, including controls, with the Galactic Centre and 165 clusters.

## Methods

I used Gaia astrometry, LAMOST spectra and the Baumgardt cluster catalogue to trace the orbits back 30 million years for the Galactic Centre and 100 million years for clusters. I tested two disk masses, 20% above and below the reference value, and an alternative Gaia distance. I varied each target's distance and velocity in 5,000 trials per setting.

I then varied the entire sample together. Each source and cluster kept the same orbit across all its pairings in a trial. I repeated the comparison after removing the highlighted star from each search.

## Results

| Gaia DR4 source | Tested origin | Time ago | Closest distance | Lighter disk | Heavier disk |
|---|---|---:|---:|---:|---:|
| 3721011712221489536 | Galactic Centre | 18.52 Myr | 1,404 pc | 1,404 pc | 1,404 pc |
| 4514116288619507072 | M4 | 81.08 Myr | 44 pc | 298 pc | 228 pc |

For the first star, only 0.06% and 0.16% of trials at velocity spreads of 25 and 50 km/s came within 50 pc of the centre. Its two LAMOST velocities, +121 and +82 km/s, give closest distances of 1.18 and 1.65 kpc. For the second star the only spectrum has a signal-to-noise ratio of 1.25. Its nominal 43.93 pc passage ranks first among 3,795 pairs. Using the Gaia GSP-Phot distance moves it to 486 pc.

How often did any source come at least as close as the original target? Each row gives counts out of 200 trials at an assumed radial velocity spread.

| Spread | Any cluster pair | Without 4514 | Galactic Centre | Without 3721 |
|---|---:|---:|---:|---:|
| 15 km/s | 40 | 18 | 106 | 0 |
| 30 km/s | 32 | 19 | 111 | 0 |
| 60 km/s | 33 | 27 | 102 | 6 |

## Discussion

At 30 km/s, the first star itself accounts for all 111 Galactic Centre crossings of the 1.40 kpc threshold. These trials measure how sensitive the result is to the inputs.

For a separate comparison I rotated the whole cluster system around the Galactic axis while keeping the stars fixed. In 100 of 720 orientations at least one pair came within 43.93 pc. A finer grid gives 410 of 2,880 (14.2%). These fractions describe a uniform rotation with fixed measurements. They do not give the probability that the M4 passage was accidental. Neither origin is secure. Repeated spectra at different phases of each cycle would help establish the stars' velocities.
