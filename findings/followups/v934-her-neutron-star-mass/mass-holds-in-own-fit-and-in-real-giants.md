---
parent: v934-her-neutron-star-mass
id: mass-holds-in-own-fit-and-in-real-giants
title: "The neutron star mass holds: 1.61 suns in our own fit, for a giant of 1.6"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "Our own fit of the raw Gaia data and the published speeds gives 1.61 suns for a giant of 1.6, against 1.56 in the entry. The orbit planted in 23 other real red giants gives the right mass back in 22. The mass of the giant stays the main unknown."
reproduce:
  command: cd findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/run.sh
      label: "Runs every test"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/quad.py
      label: "Helper"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/hinkle.py
      label: "Reads the ground speeds from the paper"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/hinkle_rv.csv
      label: "The 172 ground speeds"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/hgca.txt
      label: "Hipparcos and Gaia motions"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/getlike.py
      label: "Picks the control giants and fetches their passes"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/ctl.csv
      label: "The control giants"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/v934.py
      label: "Own joint fit"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/v934.txt
      label: "Its output"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/ctl.py
      label: "Variants, planted copies, orbit planted in real giants"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/ctl.txt
      label: "Its output"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/hip.py
      label: "Check with Hipparcos"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/hip.txt
      label: "Its output"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/halves.py
      label: "Halves of the passes, fit with the mean motion, plot"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/halves.txt
      label: "Its output"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/pts_line.csv
      label: "Points of the plot, this audit"
    - path: findings/followups/v934-her-neutron-star-mass/code/mass-holds-in-own-fit-and-in-real-giants/pts_entry.csv
      label: "Points of the plot, entry"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds and source table; Hinkle et al. 2019 Table 1 (arXiv 1812.08811); Hipparcos-Gaia Catalog of Accelerations (J/ApJS/254/42)"
plot:
  mode: scatter
  x_label: "Mass of the giant (suns)"
  y_label: "Mass of the neutron star (suns)"
  series:
    - label: "This audit"
      color: "#2855A7"
      style: line
      points:
        - [1.0, 1.281]
        - [1.1, 1.34]
        - [1.2, 1.397]
        - [1.3, 1.452]
        - [1.4, 1.505]
        - [1.5, 1.557]
        - [1.6, 1.608]
        - [1.7, 1.658]
        - [1.8, 1.706]
        - [1.9, 1.754]
        - [2.0, 1.8]
        - [2.1, 1.846]
        - [2.2, 1.891]
    - label: "Entry"
      color: "#C2410C"
      style: points
      points:
        - [1.4, 1.46]
        - [1.6, 1.56]
        - [1.8, 1.65]
evidence:
  - label: "Neutron star, giant of 1.6 suns"
    value: "1.61 ± 0.03 suns; entry 1.56 ± 0.04 ± 0.03"
  - label: "Orbit of the giant"
    value: "7.01 ± 0.09 mas at 559 parsecs; entry 6.92 ± 0.11 at 554"
  - label: "Mean motion 1991 to 2016"
    value: "agrees to 0.06 mas per year (not used in the fit)"
  - label: "Planted in 23 real red giants"
    value: "middle 1.61 for a true 1.61; one star fails (2.80)"
  - label: "Main unknown"
    value: "mass of the giant: 1.4 to 1.7 suns gives 1.51 to 1.66"
---

## Findings

The entry holds. We wrote our own fit of the raw Gaia data and the published speeds. We get a neutron star of **1.61 suns if the giant has 1.6 suns**. The entry gives 1.56 ± 0.04 ± 0.03. The two agree within their errors.

| | This audit | Entry |
|---|---|---|
| Period (days) | 4455 | 4454 ± 28 |
| Eccentricity | 0.287 | not quoted |
| Tilt from the plane of the sky (degrees) | 12.5 | 12.7 ± 0.4 |
| Giant's orbit (mas) | 7.01 ± 0.09 | 6.92 ± 0.11 |
| Giant's orbit (au) | 3.92 | 3.84 |
| Distance (parsecs) | 559 ± 5 | 554 ± 6 |
| Neutron star, giant of 1.4 suns | 1.51 | 1.46 |
| Neutron star, giant of 1.6 suns | 1.61 ± 0.03 | 1.56 ± 0.04 |
| Neutron star, giant of 1.8 suns | 1.71 | 1.65 |

**The mass of the giant is still the main unknown.** Hinkle et al. (2019) give 1.4 to 1.7 suns for the giant. That alone moves the neutron star from 1.51 to 1.66. We agree with the entry on this point.

**The parallax correction matters too.** Gaia parallaxes carry a small offset that depends on brightness and colour. We used the value Gaia lists for this star (0.052 mas). With no correction the mass is 1.68, with 0.080 mas it is 1.57.

## How we did it

We fitted 101 Gaia passes, 83 Gaia speeds and the 172 ground speeds in Table 1 of Hinkle et al. (2019) in one model. The size of the orbit on the sky and the speeds share one tilt and one distance. The 420-day wobble of the speeds is fitted at the same time. The entry has 138 Gaia transits, because our quality filter is stricter.

**Hipparcos agrees, mostly.** We did not use these motions in the fit (mas per year, east and north):

| | Orbit predicts | Seen |
|---|---|---|
| Mean motion 1991 to 2016 | −11.21 ± 0.03, −2.17 ± 0.03 | −11.26 ± 0.01, −2.13 ± 0.02 |
| Hipparcos, 1991 | −8.9 ± 0.3, −5.5 ± 0.2 | −7.6 ± 0.5, −5.6 ± 0.8 |
| Gaia EDR3, 2016 | −8.82 ± 0.02, −5.56 ± 0.02 | −8.73 ± 0.06, −5.57 ± 0.07 |

The mean motion agrees to 0.06 mas per year. The 1991 motion to the east is about 2.5 errors off. The entry reports the same (2.7). When we add the mean motion to the fit, the neutron star has 1.61 to 1.63 suns.

## Controls

**The orbit planted in real giants.** V934 Her is bright and red, and the surface of such a star can shift its position. So we planted this orbit, with a true mass of 1.61 suns, in the raw Gaia data of 23 other bright red giants with similar colour and parallax.

- The middle result is 1.61 suns. 68% lie between 1.60 and 1.66.
- 22 of 23 lie between 1.58 and 1.68.
- One star (Gaia DR4 1796428246887247744) gives 2.80. Its own positions scatter by 0.19 mas before we plant anything, 3.5 times more than any other star here. It may be a binary itself. V934 Her shows only 0.05 mas of extra scatter around its orbit.

**Leaving data out** (giant of 1.6 suns):

| Change | Neutron star |
|---|---|
| Without the Gaia speeds | 1.61 |
| Without the oldest ground speeds (CfA) | 1.60 |
| Speed swing 20% smaller or larger than the sky orbit needs | 1.64 or 1.60 |
| First half of the Gaia passes | 1.48 |
| Second half of the Gaia passes | 1.76 |

The two halves look far apart, but each half covers only a small part of the 12-year orbit. In 72 planted copies each half has an error of 0.13. A gap this large appears in 21% of them.

## Limits

- Gaia DR4 covers less than half of the orbit. The period comes mostly from the ground speeds.
- Our errors do not include the parallax correction or the mass of the giant.
- We used the same Gaia data and the same ground speeds as the entry. Only the code and the choice of passes are independent.
- The planted test uses giants without a known companion (RUWE below 1.6). It does not cover a giant that is less steady than those.
- The Zenodo archive has the code only, not the data tables and chains that its README describes. We read that code but did not run it.

## Next steps

- A better mass for the giant. This helps more than anything else.
- The full Gaia data (DR5) covers most of one orbit and will test the tilt and size without the speeds.
- The author could add the missing data tables to the archive.
