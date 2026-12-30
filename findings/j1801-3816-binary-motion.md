---
id: j1801-3816-binary-motion
name: J1801+3816, a candidate high-velocity eclipsing binary with an 8.22-hour orbit
short_description: At its estimated distance, this pair moves at least 312 km/s through the Galaxy even if its orbit skews the spectra.
claim_type: link
claim: At 4.31 kpc, the Gaia proper motion of CRTS J180110.2+381629 implies a minimum Galactocentric speed of 312.5 km/s over all systemic radial velocities. Three LAMOST spectra cover only one side of the orbit.
kind: High-velocity eclipsing binary
uat:
- Eclipsing binary stars
- Stellar kinematics
- Radial velocity
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-30'
coords:
  ra_deg: 270.2926609
  dec_deg: 38.27478918
identifiers:
- Gaia DR4 4609973602084394752
- Gaia DR3 4609973602084394752
- CRTS J180110.2+381629
- LAMOST J180110.24+381629.3
- ZTF J180110.23+381629.3
- ASAS-SN J180110.27+381629.4
- ATO J270.2926+38.2748
summary_rows:
- label: Minimum Galactic speed
  value: 312.5 km/s
  dim: At 4.31 kpc. The 16th and 84th percentiles of the minimum are 282 and 348 km/s.
- label: Eclipse cycle
  value: 493.22829 min
  dim: Known EW binary. Local fit to 1,427 ZTF r measurements.
- label: Three spectra
  value: One night
  dim: The orbital motion and the radial velocity of the pair remain entangled.
viewer: figure
images:
  survey: auto
  fov_arcsec: 65
  figure: findings/assets/j1801-3816-binary-motion/motion.webp
  figure_caption: The shaded strips show the three LAMOST exposures on the ZTF light curve. Below, each possible radial velocity of the pair gives a Galactic speed. The band shows the effect of varying the parallax by one standard error.
credit:
  observed_by: ESA Gaia and DPAC, LAMOST, Zwicky Transient Facility and Catalina Surveys
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77), kinematic analysis of a known eclipsing binary
data:
  survey: Gaia, LAMOST and ZTF
  release: Gaia DR4, LAMOST DR12 v2.0 and single exposures from SEDR5, ZTF public light curves from IRSA
  usage_rules: Selected measurements and derived line profiles with archive links and credits in README.md
known_check:
  date: '2026-12-30'
  sources:
  - SIMBAD, VSX 391022, Catalina, ASAS-SN, ZTF, Gaia eclipsing binary catalogue
  - Li et al. 2021 and Marchetti et al. 2019 high-velocity samples
  - SkyDex public index, 35 relevant entries including follow-ups, and GitHub ID search
  result: Catalina and other surveys already reported the eclipses. I found no dedicated velocity study in these checks. The contribution is a speed bound and an orbital phase test. No priority claim for the star or its variability.
reported_to: not yet
reproduce:
  command: python3 findings/code/j1801-3816-binary-motion/check.py
  data_inputs: Offline with NumPy, SciPy and Astropy. Run balmer.py for the spectra and plot.py with Matplotlib to draw the figure.
  files:
  - path: findings/code/j1801-3816-binary-motion/README.md
    label: Source queries, coordinates, assumptions and sensitivity tests
  - path: findings/code/j1801-3816-binary-motion/check.py
    label: Speed minimization, correlated error draws and eclipse timing
  - path: findings/code/j1801-3816-binary-motion/gaia.csv
    label: Astrometry, eclipse solution and radial velocity flags
  - path: findings/code/j1801-3816-binary-motion/ztf_r.csv
    label: ZTF r photometry before quality cuts
  - path: findings/code/j1801-3816-binary-motion/exposures.csv
    label: Three exposures, catalogue velocities and line fits
  - path: findings/code/j1801-3816-binary-motion/windows.csv
    label: Normalized hydrogen line profiles for all three exposures
  - path: findings/code/j1801-3816-binary-motion/balmer.py
    label: Four-line fit with and without outlier rejection
  - path: findings/code/j1801-3816-binary-motion/balmer.csv
    label: Individual and joint line measurements at three window widths
  - path: findings/code/j1801-3816-binary-motion/plot.py
    label: Rebuild the light curve and Galactic speed figure
---

## Plain-language summary

How fast does a pair of stars travel together when each star also races around the other? For J1801+3816, its motion across the sky alone puts a useful lower limit on its speed through the Milky Way.

## Introduction

[Catalina](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/213/9) recorded the eclipses of CRTS J180110.2+381629 years ago. Its [LAMOST spectrum](https://www.lamost.org/dr12/v2.0/spectrum/view?obsid=154311158) gives a striking radial velocity of −489 km/s. I asked how much of the case for high speed survives if the orbit affects that measurement.

## Methods

I used Gaia DR4 positions and motions to calculate the speed relative to the Galactic centre for every possible radial velocity of the pair. I varied the parallax and both components of proper motion together in 100,000 trials. I also fitted the known cycle to 1,427 ZTF red measurements and measured four hydrogen lines in each of three LAMOST exposures.

## Results

At the distance of 4.31 kpc from the corrected parallax, the pair moves across our line of sight at 411 km/s relative to the Sun. After accounting for the Sun's motion, the minimum Galactic speed is **312.5 km/s**. The middle 68% of the trials gave minima between 282 and 348 km/s.

| Distance estimate | Distance (kpc) | Minimum Galactic speed (km/s) |
|---|---:|---:|
| Bailer-Jones geometric | 4.14 | 297 |
| Gaia DR4 corrected parallax | 4.31 | 312.5 |
| Gaia photometric estimate | 4.35 | 316 |

The ZTF fit gives a cycle of 493.22829 minutes. All three exposures on 2013 May 20 fall near the same peak in orbital speed along our line of sight.

| Exposure | Estimated phase | Catalogue (km/s) | Hydrogen lines (km/s) |
|---|---:|---:|---:|
| 1 | 0.231 | −519 ± 16 | −496 ± 19 |
| 2 | 0.294 | −506 ± 15 | −491 ± 19 |
| 3 | 0.366 | −445 ± 25 | −463 ± 29 |

## Discussion

The hydrogen lines confirm a large blueshift, but the apparent change over the night depends on how the lines are measured. Gaia flags its own radial velocity as invalid. Spectra near the opposite orbital phase would help separate the motion of the pair from the motion of its stars.
