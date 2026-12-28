---
parent: fashi-dr2-lsdr10-hi-udgs-and-dark-halos
id: galaxies-near-three-dark-halos
title: Three of the five dark-halo candidates have a galaxy at their velocity within 80 arcsec
kind: correction
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: DESI DR1 has galaxies within 50 km/s of J021718, J095135 and J163400, 26 to 79 arcsec from the listed positions and inside the FAST beam. The listed isolation of 906 to 1,569 kpc does not hold. Whether the gas belongs to these galaxies is not shown.
reproduce:
  command: cd findings/followups/fashi-dr2-lsdr10-hi-udgs-and-dark-halos/code/galaxies-near-three-dark-halos/ && python3 check.py
  files:
  - path: findings/followups/fashi-dr2-lsdr10-hi-udgs-and-dark-halos/code/galaxies-near-three-dark-halos/README.md
    label: What each file is, the rules, and the chance estimate
  - path: findings/followups/fashi-dr2-lsdr10-hi-udgs-and-dark-halos/code/galaxies-near-three-dark-halos/check.py
    label: Recomputes the quoted numbers
  - path: findings/followups/fashi-dr2-lsdr10-hi-udgs-and-dark-halos/code/galaxies-near-three-dark-halos/galaxies.csv
    label: The galaxies near the five candidates
  - path: findings/followups/fashi-dr2-lsdr10-hi-udgs-and-dark-halos/code/galaxies-near-three-dark-halos/all_23_clouds.csv
    label: Results for all 23 clouds checked on Skydex
  - path: findings/followups/fashi-dr2-lsdr10-hi-udgs-and-dark-halos/code/galaxies-near-three-dark-halos/chance_rings.csv
    label: Galaxies at the velocity in rings round FASHI sources
  - path: findings/followups/fashi-dr2-lsdr10-hi-udgs-and-dark-halos/code/galaxies-near-three-dark-halos/galaxy_distances.csv
    label: How far ordinary FASHI DR2 sources lie from their galaxy
  - path: findings/followups/fashi-dr2-lsdr10-hi-udgs-and-dark-halos/code/galaxies-near-three-dark-halos/make_figure.py
    label: Draws the figure
  data_inputs: DESI DR1 and SDSS DR17 redshifts; Legacy Surveys DR10 pictures, magnitudes and photometric redshifts; FASHI DR2 Table 2
images:
  figure: findings/followups/fashi-dr2-lsdr10-hi-udgs-and-dark-halos/assets/galaxies-near-three-dark-halos/figure.webp
  figure_caption: 'The five candidates on Legacy Surveys pictures (north up, east left). The upper three have a galaxy at the velocity of the gas; the lower two have a blue galaxy without a redshift. Pictures: Legacy Surveys / D. Lang (Perimeter Institute).'
evidence:
- label: J021718.17+093239.2
  value: galaxy 26 arcsec east (7 kpc), -31 km/s from the gas
- label: J095135.74-051842.3
  value: galaxies 71 arcsec southeast and 79 southwest (55 and 60 kpc), +47 and -42 km/s
- label: J163400.61+085138.2
  value: galaxy 72 arcsec south (46 kpc), -1 km/s; its redshift is weak
- label: Expected as mere neighbours
  value: 0.2 to 1.1 among the 12 FASHI and ALFALFA clouds in areas with redshifts; 3 found
- label: Undecided
  value: J020836.23-103006.0 and J103555.24-091617.6, each with a blue galaxy about 70 arcsec south
---

## Findings
The parent entry searched NED for galaxies at the velocity of the gas and found none. It does not list DESI redshifts among its sources. DESI DR1 has these:

| Candidate | Galaxy | From listed position | Galaxy minus gas | Isolation in entry |
|---|---|---|---|---|
| J021718.17+093239.2 | r 17.7 | 26" E, 7 kpc | -31 km/s | 906 kpc |
| J095135.74-051842.3 | r 17.5 | 79" SW, 60 kpc | -42 km/s | 1,249 kpc |
| | r 19.1 | 71" SE, 55 kpc | +47 km/s | |
| J163400.61+085138.2 | r 19.0 | 72" S, 46 kpc | -1 km/s | 1,569 kpc |
| | r 16.9, outside the beam | 115" NE, 74 kpc | +18 km/s | |

(r: red magnitude; kpc: distance on the sky.)

- **What this changes.** These three are not isolated as listed, and "starless" is unproven: the FAST beam (half-width 87") takes in the galaxies.
- **A galaxy 70" away can be the source.** For [ordinary FASHI DR2 sources](https://skydex.org/fashi-alfalfa-position-dependence#followup-offset-changes-with-declination) like these, about 4 percent of the matching galaxies are 65-87" away, half of them to the south.
- **Undecided.** J020836.23-103006.0 and J103555.24-091617.6 each have a blue galaxy (r 18.2) 71" and 68" away, without a measured redshift. Rough redshifts from their colours allow the velocity of the gas. A spectrum of each would decide.

## Limits
- We have no gas map of these three, so the galaxies may be neighbours and not the source. Galaxies cluster: 0.2 to 1.1 such neighbours are expected among the 12 FASHI and ALFALFA clouds in areas with redshifts, and we found three. One or more may be a neighbour.
- J021718 is the closest match, but its line (173 km/s) is wider than its galaxy should give (roughly 100).
- The redshift south of J163400 is weak: DESI's quality value, delta chi2, is 36, below the 40 that DESI asks for in its bright-galaxy sample (Hahn et al. 2023, AJ 165, 253). We use it because it agrees with the gas within 1 km/s. The redshift of the galaxy 115" northeast is secure, so the listed isolation fails either way. The source may blend both galaxies.
- We had seen these galaxies in pictures before we fixed the rules.

## The wider check
We checked 23 clouds posted on Skydex as starless or dark (table attached). WALLABY maps settle three more: [J123905-022950 and J130810+044441](https://skydex.org/tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies#followup-gas-lies-on-galaxies), and [J131854-183512](https://skydex.org/wallaby-four-isolated-hi-dark-halos#followup-j131854-gas-of-eso-576-g030). Four show no galaxy at their velocity to r 20; none of these four is in FASHI DR2, as Wentao Li and Ruturaj Bhosale had already reported here. The other 13, among them the two above, are undecided for lack of redshifts.

## Already known
We found no earlier report of these galaxies in Skydex, GitHub, ADS, arXiv or Zenodo (26 and 27 December 2026); SIMBAD was offline. Carl Zimmerman's public note (GitHub, 22 December) lists the same 23 clouds and expects some to be two sources in one beam, without naming galaxies.

Measured by Haden Wasserbaech, working with Claude AI agents. Data: DESI DR1 (DESI Collaboration 2026, AJ 171, 285; CC BY 4.0); SDSS; Legacy Surveys / D. Lang (Perimeter Institute); Astro Data Lab and SPARCL at NSF NOIRLab; ALFALFA (Haynes et al. 2018); FASHI DR1 and DR2 (Zhang et al. 2024, 2026). This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST). FAST is a Chinese national mega-science facility, operated by the National Astronomical Observatories of Chinese Academy of Sciences (NAOC).
