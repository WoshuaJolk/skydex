---
parent: magnetic-white-dwarf-lines-between-exposures
id: j1637-1905-light-cycle
title: "J1637+1905 brightens every 213.39 minutes in Gaia and ZTF"
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-28'
summary: "Gaia and two ZTF filters show a 213.39-minute cycle. If it held back to 2010, three SDSS spectra from one night show weaker line patterns near maximum light and two from the next show stronger patterns near minimum."
images:
  figure: findings/followups/magnetic-white-dwarf-lines-between-exposures/assets/j1637-1905-light-cycle/j1637.webp
  figure_caption: "At left, the same light cycle in three bands over a combined 11 years. At right, five earlier SDSS spectra folded on the light curve alone. The vertical bars show measurement uncertainties in the line pattern. The horizontal bars illustrate the uncertainty shared by all five phases under a steady period."
  fov_arcsec: 36
evidence:
  - label: Star
    value: WDJ163757.59+190526.13 (Gaia DR4 4563431652837573760)
  - label: Independent strongest periods
    value: "Gaia G 213.39353 min, ZTF g 213.39293 min, ZTF r 213.39286 min"
  - label: Combined light cycle
    value: "213.39314 min across 2,313 measurements in these three bands"
  - label: Predicted phases in 2010
    value: "First night 0.881, 0.958, 0.035. Second night 0.496, 0.573. Phase zero is brightest in ZTF g."
reproduce:
  command: python3 findings/followups/magnetic-white-dwarf-lines-between-exposures/code/j1637-1905-light-cycle/verify.py
  files:
  - path: findings/followups/magnetic-white-dwarf-lines-between-exposures/code/j1637-1905-light-cycle/verify.py
    label: Independent period searches and extrapolation to SDSS
  - path: findings/followups/magnetic-white-dwarf-lines-between-exposures/code/j1637-1905-light-cycle/photometry.csv
    label: Relative brightness in Gaia G and ZTF g, r and i
  - path: findings/followups/magnetic-white-dwarf-lines-between-exposures/code/j1637-1905-light-cycle/spectroscopy.csv
    label: Five measurements from Haden Wasserbaech with converted times
  - path: findings/followups/magnetic-white-dwarf-lines-between-exposures/code/j1637-1905-light-cycle/plot.py
    label: Recreate the figure
  - path: findings/followups/magnetic-white-dwarf-lines-between-exposures/code/j1637-1905-light-cycle/README.md
    label: Data sources, time conversions and tests
  data_inputs: "ESA Gaia DR4 epoch photometry and classifier features, ZTF public light curves via IRSA, and the parent entry's SDSS exposure table."
---

## A clock for the changing spectrum

Haden Wasserbaech found changes in the absorption lines of J1637+1905 and asked how fast they repeat. The star's **brightness** offers a period to test. Gaia DR4 already lists a matching frequency in its classifier features. I recovered the cycle independently in two ground-based light curves and used them with Gaia to predict when the earlier spectra fell in the cycle.

| Band | Points | Strongest period (minutes) | Bright to faint (mag) |
|---|---:|---:|---:|
| Gaia G | 127 | 213.39353 | 0.063 |
| ZTF g | 1,001 | 213.39293 | 0.050 |
| ZTF r | 1,185 | 213.39286 | 0.055 |

Each half of each series also picks out 213.39 minutes to within 0.005 minute. The sparser ZTF i series (224 points) favours 246.36 minutes. I left it out of the joint fit.

## Where the five spectra fall

I used only the brightness measurements to set the period and phase. Assuming a steady cycle, the three SDSS exposures on the first night bracket maximum light. The two on the second night fall close to minimum light. The average strength of the line pattern, weighted by the reported errors, changes from **7% below** the reference to **11% above** it. Resampling the photometry by observing day puts the extrapolated phases within about 0.06 cycle of the prediction in the central 68% of fits.

The spectra predate the first Gaia point by over four years. The two phase groups coincide with two different nights, so a change between nights could also explain the contrast. [Wasserbaech’s original table](https://github.com/macrogrants/skydex/blob/main/findings/code/magnetic-white-dwarf-lines-between-exposures/magnetic_stars.csv) gives p = 0.0283 for variation within nights. A single night of spectra covering two 3.56-hour cycles could test whether the lines weaken at both brightness maxima.

The parent sample lists this star as magnetic (DBH). [Bédard et al. (2020)](https://doi.org/10.3847/1538-4357/abafbe) proposed a DA+DB pair for SDSS J163757.58+190526.1. The light cycle provides a way to test these interpretations. Its origin in rotation or orbital motion remains open.

## Corrections

2026-12-29. Clarified that five spectra span two nights and added the original within-night test.
