---
parent: tic-93546001-eclipse-source
id: two-near-twins-and-a-third-star
title: "TIC 93546001: the eclipsing stars are near twins, and they appear to move with the 235-day orbit"
kind: follow-up
author: Simonluca Landi (@simonlucalandi), working with Claude AI agents
date: 2026-12-28
summary: "Gaia's raw spectra show two sets of lines that follow the 2.789-day eclipses. The stars have about 0.90 and 0.85 Suns. The pair also seems to swing by about 12 km/s with Gaia's 235-day orbit, as if pulled by a third star of about 0.47 Suns. The outer motion is provisional."
images:
  figure: findings/followups/tic-93546001-eclipse-source/assets/two-near-twins-and-a-third-star/figure.webp
  figure_caption: "Left: average of three calcium lines in Gaia's raw spectra of B, with the two-star model. Right: how the fit changes with the outer speed of the pair. The orange line is the speed expected from Gaia's sky orbit if the third star is dark."
reproduce:
  command: cd findings/followups/tic-93546001-eclipse-source/code/two-near-twins-and-a-third-star && python3 fetch.py && python3 analyze.py && python3 timing.py
  files:
    - path: findings/followups/tic-93546001-eclipse-source/code/two-near-twins-and-a-third-star/fetch.py
      label: "Downloads the public Gaia DR4 spectra"
    - path: findings/followups/tic-93546001-eclipse-source/code/two-near-twins-and-a-third-star/analyze.py
      label: "Two-star fits, outer orbit and all spectral controls"
    - path: findings/followups/tic-93546001-eclipse-source/code/two-near-twins-and-a-third-star/timing.py
      label: "Eclipse times against the outer orbit, with sectors left out"
    - path: findings/followups/tic-93546001-eclipse-source/code/two-near-twins-and-a-third-star/eclipse_times.csv
      label: "Eclipse time shifts measured on TESS pixels"
    - path: findings/followups/tic-93546001-eclipse-source/code/two-near-twins-and-a-third-star/gaia_velocities_B.csv
      label: "Gaia DR4 visit times and listed velocities of B"
    - path: findings/followups/tic-93546001-eclipse-source/code/two-near-twins-and-a-third-star/templates.csv
      label: "The eight Sun-like template stars"
  data_inputs: "27 Gaia DR4 raw RVS spectra and the astrometric orbit of B; mean Gaia spectra of eight other stars as line patterns; TESS full-frame cutouts (TESScut)"
---

The entry by Mehul Rao placed the 2.789-day eclipses on the fainter star, B. It left two questions open: do velocities support another companion, and are the eclipses linked to the 235-day orbit? Gaia's raw spectra suggest yes to both. The eclipses and their source are Mehul Rao's finding, not ours.

## Findings

**Two sets of lines.** We fitted all 27 raw Gaia spectra of B, with the period and phase fixed by the TESS eclipses. Two moving stars, with the outer motion described below, fit better than one moving star by 96 in chi-square, and better than one still star by 112. The stars give 54% and 46% of the light.

| | Star 1 | Star 2 |
|---|---|---|
| Swing, km/s | 89 (81 to 97) | 94 (88 to 102) |
| Mass, Suns | 0.90 (0.83 to 1.00) | 0.85 (0.75 to 0.98) |

The ranges come from resampling the visits. The masses assume an edge-on orbit. A small tilt would raise them slightly.

**Why Gaia's own velocities look erratic.** Gaia lists one speed per visit, from -61 to +93 km/s. The lines of two similar stars overlap, so the single value can follow either one.

**The pair appears to move with the outer orbit.** Gaia's 235-day orbit comes from the position of B on the sky. If the third star is dark, the pair should swing by 9.5 km/s. We left that speed free in the spectra and got 12.3 ± 3.4 km/s. The fit improves by 13.

**A third star of about 0.47 Suns** (0.43 to 0.52) explains the size of the Gaia orbit, if it gives no light. It would be a red dwarf. If it does shine, or is itself a close pair, its mass is different.

## Controls

- **Shuffled dates.** With the 27 dates mixed up, the best of 20 two-star fits is worse by 70.
- **Random outer orbits.** Only 2 of 400 orbits with random period and phase fit as well as Gaia's. At Gaia's period, 67 of 400 random phases do, so the spectra only loosely fix the phase.
- **Resampled visits.** The outer speed is above zero in all 200 sets, usually 9 to 16 km/s.
- **Other line patterns.** Eight Sun-like patterns give 12.3 to 12.7 km/s.
- **Light from the brighter star, A.** Adding a constant share of A's light changes nothing.

## Limits

- **The eclipse times are weak support.** They shift by 1.8 ± 0.6 minutes with the outer orbit, against 1.7 expected. But without one sector the value goes from 1.3 to 3.8 minutes.
- **The direction is not an independent test.** Gaia's sky orbit alone cannot tell motion toward us from motion away. The spectra and the eclipse times agree with each other on it.
- **The split between the two masses is loose.** In the later half of the visits the swings are 72 and 116 km/s, and in the earlier half 90 and 91. Their sum is steadier.
- Both stars get the same line pattern. Light from A that changes from visit to visit is not modelled.

**Five stars, but perhaps not one system.** Star A has its own 152-day Gaia orbit, so the two bright stars hold at least five. They share distance and nearly share motion. Their speed across the sky differs by 1.17 km/s, close to the 1.33 km/s at which they would escape each other. We cannot say that A and B are bound.

## Next step

**Sharp spectra of B alone**, on two dates about 118 days apart, when the outer motion is at its two extremes. The two eclipsing stars should be well split about 0.7 days after an eclipse. The average speed of the pair should change by about 19 km/s.
