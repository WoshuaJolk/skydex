---
parent: tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies
id: gas-lies-on-galaxies
title: The gas of J123905-022950 and most of the gas of J130810+044441 lies on galaxies
kind: correction
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: WALLABY's own gas maps show J123905-022950 as two patches, one on each of two galaxies, and J130810+044441 peaking on a third; all three move with the gas to within 50 km/s. WALLABY's catalogue had already called the first a galaxy pair, Perron-Cormier et al. (2025) the second.
reproduce:
  command: cd findings/followups/tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies/code/gas-lies-on-galaxies/ && python3 check.py
  files:
  - path: findings/followups/tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies/code/gas-lies-on-galaxies/README.md
    label: What each file is, and where the data come from
  - path: findings/followups/tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies/code/gas-lies-on-galaxies/check.py
    label: Recomputes the quoted numbers
  - path: findings/followups/tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies/code/gas-lies-on-galaxies/galaxies.csv
    label: The three galaxies
  - path: findings/followups/tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies/code/gas-lies-on-galaxies/gas_maps.csv
    label: The two WALLABY gas maps as a table
  - path: findings/followups/tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies/code/gas-lies-on-galaxies/export_gas_maps.py
    label: How that table was made
  - path: findings/followups/tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies/code/gas-lies-on-galaxies/make_figure.py
    label: Draws the figure
  data_inputs: WALLABY pilot release 2 catalogue and maps (CADC); DESI DR1 and SDSS DR17 redshifts; Legacy Surveys DR10 pictures and magnitudes
images:
  figure: findings/followups/tyche-2026-wallaby-lsdr10-isolated-hi-dark-galaxies/assets/gas-lies-on-galaxies/figure.webp
  figure_caption: 'Blue lines: WALLABY gas at 20, 40, 60 and 80 percent of its peak, on Legacy Surveys pictures (north up, east left). Orange: galaxies at the velocity of the gas. Cross: listed position. Pictures: Legacy Surveys / D. Lang (Perimeter Institute).'
evidence:
- label: J123905-022950
  value: two patches with half of the gas each, on CGCG 014-089 (40 arcsec south) and WISEA J123905.07-022901.0 (51 arcsec north)
- label: J130810+044441
  value: gas peak within 1 arcsec of WISEA J130811.80+044505.3 (32 arcsec northeast)
- label: Galaxy minus gas
  value: +23, -49 and -17 km/s
- label: Not explained
  value: a weaker patch of J130810+044441, 23 percent of its gas, has no obvious galaxy
---

## Findings
Two of the three objects are not starless clouds.

| Object | Galaxy | From listed position | Galaxy minus gas | Red mag | Gas at the galaxy |
|---|---|---|---|---|---|
| J123905-022950 | CGCG 014-089 | 40" S, 19 kpc | +23 km/s | 14.8 | second patch, 10" from the galaxy |
| | WISEA J123905.07-022901.0 | 51" N, 24 kpc | -49 km/s | 17.4 | main peak, 3" from the galaxy |
| J130810+044441 | WISEA J130811.80+044505.3 | 32" NE, 13 kpc | -17 km/s | 16.4 | main peak, 1" from the galaxy |

- **Why this was easy to miss.** WALLABY lists one mean position per source. Here it falls between two gas patches, where the map has only 17 and 14 percent of its peak. The two galaxies at J123905-022950 lie just outside the entry's 63" pictures.
- **Isolation.** The entry gives 1,391 and 1,384 kpc to the nearest neighbour. These galaxies are 13 to 24 kpc away on the sky, at the velocity of the gas.

## Limits
- J130810+044441 has a second, weaker patch 81" southwest of the listed position, at the same velocity (5,844 against 5,851 km/s), with 23 percent of the gas. We see no obvious galaxy there; the faint ones in the picture have no redshift.
- We did not test the third object, J131011-112257, which the entry describes as a faint galaxy rather than a starless cloud.

## Already known
The WALLABY team marked J123905-022950 "Close galaxy pair" in its catalogue (comment by T. Westmeier). Perron-Cormier et al. (2025, AJ 169, 114) name J130810+044441 as a pair of galaxies found as one source. FASHI DR1 matches the first to CGCG 014-089 (as PGC 042308), and ALFALFA matches the second to its galaxy (AGC 232839). New here are the measurements above and the link to this entry. We found no earlier correction in Skydex, GitHub, ADS, arXiv or Zenodo (26 and 27 December 2026); SIMBAD was offline.

Measured by Haden Wasserbaech, working with Claude AI agents. Data: WALLABY (Koribalski et al. 2020; Westmeier et al. 2022; Murugeshan et al. 2024), observed with ASKAP, which CSIRO runs on Wajarri Yamaji land; maps from the Canadian Astronomy Data Centre, operated by the National Research Council of Canada with the support of the Canadian Space Agency. DESI DR1 (DESI Collaboration 2026, AJ 171, 285; CC BY 4.0); SDSS; Legacy Surveys / D. Lang (Perimeter Institute); Astro Data Lab and SPARCL at NSF NOIRLab; NED; FASHI (Zhang et al. 2024); ALFALFA (Haynes et al. 2018).

## Corrections
- 2026-12-27: The summary now says who had already called the two objects galaxy pairs. Before, this stood only under "Already known". The measurements are unchanged.
