---
parent: gaia-dr4-6420781429541419136
id: a-1998-position-prefers-a-lighter-companion
title: "A position from 1998 prefers a lighter companion, about 1.5 to 1.6 suns instead of 1.9 to 2.5"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "Gaia covers about half of this orbit or less, so its mass follows the assumed period. The star position of 1998, checked on 211 neighbours, prefers about 10 years and 1.5 to 1.6 suns. Heavier companions remain possible."
reproduce:
  command: cd findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/quad.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/lit.py
      label: "Helper: companions that shine"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/fit1.py
      label: "Joint orbit and period scan, Gaia only"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/fit1.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/cal.py
      label: "UCAC5 and SPM4 against Gaia for the neighbours"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/cal.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/past.py
      label: "Old motions that each period predicts"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/past.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/walk.py
      label: "All orbits that fit, with and without 1998"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/walk.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/kinds.py
      label: "Kinds of companions, planted orbits, speeds in 2027"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/kinds.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/pts.py
      label: "Makes the points of the plot"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/pts_gaia.csv
      label: "Points of the plot, Gaia only"
    - path: findings/followups/gaia-dr4-6420781429541419136/code/a-1998-position-prefers-a-lighter-companion/pts_1998.csv
      label: "Points of the plot, with 1998"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds and source table; UCAC5; SPM4; Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Mass of the dark companion (suns)"
  y_label: "Cost (chi2 above the best)"
  series:
    - label: "Gaia only"
      color: "#2855A7"
      style: line
      points:
        - [1.08, 11.2]
        - [1.24, 3.8]
        - [1.41, 1.2]
        - [1.57, 0.2]
        - [1.73, 0.0]
        - [1.88, 0.1]
        - [2.08, 0.4]
        - [2.3, 0.8]
        - [2.67, 1.6]
        - [3.09, 2.5]
        - [3.76, 3.7]
    - label: "With the 1998 position"
      color: "#C2410C"
      style: line
      points:
        - [1.08, 10.0]
        - [1.24, 3.6]
        - [1.4, 0.2]
        - [1.55, 0.0]
        - [1.68, 2.0]
        - [1.8, 4.7]
        - [1.97, 6.2]
        - [2.19, 5.1]
        - [2.53, 4.0]
        - [2.79, 9.6]
evidence:
  - label: "Companion, Gaia only"
    value: "2.05 suns (95%: 1.27 to 4.10)"
  - label: "Companion, with the 1998 position"
    value: "1.61 suns (95%: 1.28 to 2.65)"
  - label: "Same, two odd speeds left out"
    value: "1.52 suns (95%: 1.21 to 1.89)"
  - label: "Check of the 1998 position"
    value: "211 neighbours agree with Gaia to 0.6 mas per year"
  - label: "Speed in spring 2027"
    value: "-25 km/s (light) or about -9 (heavy)"
---

## Findings

The entry says that this star has a dark companion of 1.9 to 2.5 suns on an orbit of 10 to 13 years. Gaia watched it for only about five years, so it saw about half of one orbit, or less. We checked how firm the mass is. Then we added a position from 1998.

**1. Gaia alone does not fix the period, and so not the mass.** We fitted 128 raw Gaia passes and 65 speeds. The companion is dark in this table. Every period from 9 to 18 years fits almost equally well, and the mass follows the period:

| Period (years) | Companion (suns) | Cost, Gaia only | Cost, with the 1998 position |
|---:|---:|---:|---:|
| 7 | 1.08 | 11.2 | 10.0 |
| 8 | 1.24 | 3.8 | 3.6 |
| 9 | 1.41 | 1.2 | 0.2 |
| 10 | 1.57 | 0.2 | 0 |
| 12 | 1.88 | 0.1 | 4.7 |
| 13.35 (Gaia catalogue) | 2.08 | 0.4 | 6.2 |
| 18 | 2.67 | 1.6 | 4.0 |
| 22 | 3.09 | 2.5 | 9.6 |
| 30 | 3.76 | 3.7 | 24.3 |

(Cost is the extra chi2 above the best fit. The masses are from the fits without 1998. With 1998 they are up to 0.7 lower at the longest periods.)

**2. The 1998 position prefers a shorter orbit and a lighter companion.** The UCAC5 catalogue measured where the star was in 1998. The star's path since then depends on the period.

| Data | Period (years) | Companion (suns, 68%) | 95% range |
|---|---:|---:|---:|
| Gaia only, all speeds | 13.1 | 2.05 (1.60 to 2.90) | 1.27 to 4.10 |
| **With 1998, all speeds** | **10.4** | **1.61 (1.43 to 2.40)** | **1.28 to 2.65** |
| Gaia only, two odd speeds left out | 11.5 | 1.74 (1.49 to 2.09) | 1.25 to 2.40 |
| **With 1998, two odd speeds left out** | **9.9** | **1.52 (1.35 to 1.70)** | **1.21 to 1.89** |

So the best mass drops from about 2 suns to 1.5 or 1.6. A mass near 2.5 is not ruled out if all speeds count. Then a second group of orbits near 18 years survives.

**3. The companion does not have to be a dead star.** We compared kinds of companions, with the 1998 position and without the two odd speeds:

| Companion | Extra chi2 against a dark one |
|---|---:|
| One normal star | +115 |
| Two equal normal stars (1.35 suns together) | +4.5 |
| Three equal normal stars | -0.1 |
| Normal star with a white dwarf of 0.8 suns or more | 0 |

One normal star is ruled out. Two small normal stars are less likely, but possible. The entry also keeps two K stars as an option.

**4. When to observe.** All speeds together, without 1998, give two groups for spring 2027: about -9 km/s for companions above 1.9 suns, and about -25 for lighter ones. With the 1998 position, and without the two odd speeds, we expect -25 (95%: -26 to -20).

## How we did it

- We fitted one orbit to Gaia's raw passes and speeds with our own code. The visible star has 1.25 +- 0.07 suns, as in the entry. The parallax correction is 0.055 mas.
- Random walks through all orbits that fit gave the ranges.
- The two odd speeds are from December 2017 and March 2019. The entry flags them too. Dropping them is a choice, so we show both versions. The speeds also need extra noise of 2.8 km/s (all) or 1.7 km/s (two dropped).

## Controls

- **Is the 1998 position good enough?** We compared UCAC5 with Gaia for 211 normal stars of similar brightness within about one degree. The motions agree to 0.68 and 0.57 mas per year. The catalogue itself claims an error of 1.0. We removed the small mean offset (0.10 and -0.26) and used the measured scatter as our error.
- **Planted orbits.** We planted companions of 1.52 and 1.95 suns with fresh noise. The method found 1.55 (1.33 to 1.76) and 1.96 (1.73 to 2.50). So it is not biased toward light companions.
- **An even older catalogue.** SPM4 has positions from 1972. For its neighbours the scatter is 2 to 2.4 mas per year, which is too large to help. We did not use it.
- **Old speeds.** RAVE and GALAH (DR3 and DR4) have no speed for this star.

## Limits

- The result rests on one old catalogue. A wrong 1998 position of this single star would change it.
- UCAC5 uses the first Gaia position of 2015 as its second point. We took that point to be on the orbit.
- All orbits here are longer than the time that Gaia covers.

## Next steps

- Take one or two spectra in 2027 with an error below 1 km/s. A speed near -9 km/s would bring the heavy companion back. A speed near -25 km/s would support 1.5 suns.
- Give the mass as "1.2 to 2.7 suns" until then.
