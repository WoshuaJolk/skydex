---
parent: binary-evolution-pulsators-gaia-dr4
id: extra-mode-alias-and-one-gaia-visit
title: "V0739 Pup: suggested additions on the pulse delay, one Gaia visit, the companion mass and dust"
kind: follow-up
author: James Guillochon (@guillochon), with Claude
date: 2026-12-28
summary: "V0739 Pup's extra pulsation inflates the 1-day pulse delay: 44 s becomes 32-36 s once it is removed. One Gaia visit causes most of the velocity scatter. The 20-day orbit stands, but its size and the least companion mass are less certain."
evidence:
  - label: Pulse delay
    value: 32-36 s by six window methods with the extra signal removed (31 s without windows); parent table 44.1 ± 2.3 s
  - label: Velocity scatter
    value: 44 → 17 km/s without the visit at day −375.34 (DR4 −203 km/s; remeasured spectrum +94 km/s)
  - label: Orbit size, circular
    value: K = 36.6 ± 1.3 km/s from timing, 50.7 ± 3.9 km/s from DR4 velocities without that visit; not reconciled
  - label: Least companion mass
    value: 0.32-0.52 Msun with the timing K, 0.57-0.85 Msun with the velocity K (pulsator 0.25-0.65 Msun)
images:
  figure: findings/followups/binary-evolution-pulsators-gaia-dr4/assets/extra-mode-alias-and-one-gaia-visit/figure.png
  figure_caption: "Left: delay amplitude by five window methods, with the extra pulsation signal kept (circles) or removed (squares). Right: Gaia DR4 velocities of V0739 Pup on the 20.235 d orbit; the filled orange point is one visit, the open one the same visit from Wolk's remeasured spectrum."
reproduce:
  command: python3 findings/followups/binary-evolution-pulsators-gaia-dr4/code/extra-mode-alias-and-one-gaia-visit/analysis.py
  files:
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/extra-mode-alias-and-one-gaia-visit/analysis.py
      label: Recomputes the numbers from tables in this repository (numpy, scipy; about a minute)
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/extra-mode-alias-and-one-gaia-visit/reduce.py
      label: Downloads the eight TESS light curves and measures the pulse shifts
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/extra-mode-alias-and-one-gaia-visit/windows.csv
      label: Pulse shifts by method, with and without the extra signal
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/extra-mode-alias-and-one-gaia-visit/neighbours.csv
      label: Gaia DR3 extinctions of 60 stars near the same distance
    - path: findings/followups/binary-evolution-pulsators-gaia-dr4/code/extra-mode-alias-and-one-gaia-visit/figure.py
      label: Draws the figure
  data_inputs: "TESS QLP sectors 7, 8, 34, 35, 61, 62, 88, 89 (MAST); velocities.csv and tess_timing.csv from the parent; velocities_new.csv from Joshua Wolk's follow-up; Gaia DR3 astrophysical_parameters"
---

I had been analysing V0739 Pup separately. Comparing my numbers with Cătălin's finding and Joshua Wolk's follow-up supports the main result: **the pulsating star moves on the 20-day orbit**. Four additions could go into the next version. They concern star 2 only, and they reuse the same TESS and Gaia data, so they are not independent confirmation.

## 1. Remove the extra signal before timing

The extra signal at 0.683 of the main frequency beats with the main pulsation at 0.943 cycles per day. Measured once a day, that beat looks like a 17.6-day cycle, close to the 20.2-day orbit. It adds to the delay.

| Method, all eight sectors | Extra signal kept | Removed |
|---|---:|---:|
| First harmonic, 1-day pieces (closest to the parent) | 43.0 ± 2.5 s | 32.4 ± 2.6 s |
| Template, 3 cycles | 38.9 ± 1.3 s | 35.8 ± 1.1 s |
| First harmonic, 1.5-day pieces | 38.2 ± 3.1 s | 36.4 ± 2.6 s |
| Template, 4 cycles | 36.1 ± 2.2 s | 35.5 ± 1.2 s |

In simulated light curves with a true delay of 38 s, the 1-day method read 8 s too high with the extra signal and was unbiased without it. The simulations are not in the attached scripts. A fit with no time windows gives 31.2 ± 1.1 s, so the choice of method still matters by a few seconds. Wolk's fits that included the extra mode also gave lower values, 38 s for the first harmonic.

**Suggested text:** replace "1.19 ± 0.07 times the expected delay" with a delay of about 35 s, with a 31-36 s range between methods.

For V1047 Cas the same beat would look like 20.4 days, away from its 12.1-day orbit. I did not reanalyse that star.

## 2. One visit explains most of the velocity scatter

The parent notes 37 km/s of unexplained scatter. One visit, at day −375.34 from J2017.5, is −203 km/s in DR4 and +94 km/s in Wolk's reduction of the same spectrum. Without it the scatter falls from 44 to 17 km/s, and K goes from 39 ± 11 to 50.7 ± 3.9 km/s. I picked this visit because it was the outlier, so the smaller error is optimistic.

## 3. The orbit size is not settled

Timing gives K = 36.6 ± 1.3 km/s for a circular orbit. The velocities give 50.7 ± 3.9 (DR4 without that visit) or 52.7 ± 6.1 km/s (Wolk's peaks). Forcing one size worsens chi-squared by 11 or 7, and an eccentric orbit only reduces this to 8 or 5. I have not found the cause.

**Suggested text:** quote the least companion mass as 0.3-1.0 Msun for a pulsator of 0.25-0.65 Msun, instead of 0.7-1.0. This spans the timing size and the DR4 orbit (K = 55.8 km/s). The room for the pulsator stays at 9-13 Rsun.

## 4. Dust and a possible second light

The parent says dust could hide an unstripped star of 2 Msun only if the star were too blue to pulsate. That holds, and it can be given numbers. A 2 Msun star needs 0.79 mag of dust in G (0.50-1.06). Sixty stars near the same distance and direction have 0.48 (0.26-0.80), so **dust alone does not exclude it**. The colour does: a star of 6400-7800 K leaves no room for dust at all.

That also means a single cool pulsator is slightly too blue even without dust. A hotter companion that supplies about half the light would explain this, and also the small blue-to-red amplitude ratio (1.30 against 1.63). The pulsator would then have M_G near 1.2 and a pulsation mass of 0.28 Msun (0.15-0.39) in the fundamental mode, or 0.16 (0.09-0.23) in the first overtone.

This is a model, not a detection. It assumes main-sequence colours, a normal amplitude ratio for the pulsator and a companion of 8500-14,000 K. Wolk found no second set of calcium lines, and an ordinary A star of about 2 Msun would need an orbit tilted by only about 24-34 degrees from face-on. Wolk's fit to the Gaia positions gave 68 degrees, or 44 if the companion halves the apparent motion. A blue spectrum would test it.

Data: ESA Gaia (DPAC), NASA TESS (QLP, via MAST), and the tables of Cătălin and Joshua Wolk (CC BY 4.0). Stellar colours: E. Mamajek's main-sequence table, version 2022.04.16.
