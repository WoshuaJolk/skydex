---
parent: tic-93546001-eclipse-source
id: two-near-twins-and-a-third-star
title: "TIC 93546001: the eclipsing stars are near twins, and they appear to move with the 235-day orbit"
kind: follow-up
author: Simonluca Landi (@simonlucalandi), working with Claude AI agents
date: 2026-12-28
summary: "Gaia's spectra show that the eclipses come from two similar stars of about 0.90 and 0.85 Suns. The pair also seems to swing with Gaia's 235-day orbit, probably pulled by a small third star. That last part is provisional."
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

Mehul Rao showed that the 2.789-day eclipses come from the fainter star, B, and asked whether velocities support another companion. We looked at Gaia's 27 raw spectra of B. The eclipses and their source are Mehul Rao's finding, not ours.

## What we found

**The eclipsing stars are near twins.** Two sets of lines move back and forth in step with the eclipses. Two moving stars fit the spectra much better than one (chi-square better by 96).

| | Star 1 | Star 2 |
|---|---|---|
| Share of the light | 54% | 46% |
| Swing, km/s | 88 (81 to 97) | 94 (87 to 102) |
| Mass, Suns | 0.90 (0.82 to 1.00) | 0.85 (0.75 to 0.98) |

The masses assume an orbit seen edge-on. The ranges come from resampling the visits.

**A third star probably pulls on the pair.** Gaia sees B circle on the sky every 235 days. If an unseen star causes this, the pair should swing by 9.5 km/s. The spectra give 12.3 ± 3.4 km/s. A dark star of about 0.47 Suns (0.43 to 0.52), such as a red dwarf, would explain the size of the orbit.

## How sure are we?

- **The twins: well supported.** With the dates shuffled, the best of 20 fits is worse by 70 in chi-square. The split between the two masses is looser than their sum: the earlier visits give swings of 90 and 91 km/s, the later ones 72 and 116.
- **The outer motion: provisional.** Of 400 random orbits, 2 fit as well as Gaia's. With Gaia's period and a random phase, 67 of 400 do. The eclipse times agree (1.8 ± 0.6 minutes, 1.7 expected), but they depend on which TESS sectors are used.
- **Five stars, but perhaps not one system.** The brighter star, A, has its own 152-day Gaia orbit, so A and B hold at least five stars. They move almost together, but we cannot say that they are bound.

## What would settle it

Sharp spectra of B alone on two dates about 118 days apart, at the two extremes of the outer motion. The average speed of the pair should change by about 19 km/s.

## Correction, 28 December 2026

The first version added the barycentric correction to the Gaia visit times twice, an error of up to 3.4 minutes for this star. With the correct times, three values change in the last digit and no conclusion changes. The text was also shortened; the full list of controls is printed by `analyze.py`.
