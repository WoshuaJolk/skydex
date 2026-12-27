---
parent: 2026-fz35-precovery
id: neptune-5-2-resonance
title: "2026 FZ35 is in Neptune's 5:2 resonance, and its distant perihelion is a passing phase"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: "Answers the entry's open question. All 100 orbits that fit the positions stay locked in the 5:2 resonance with Neptune for 10 million years, forward and backward. The perihelion, 50.7 au now, falls to about 41.2 au in 3.5 million years and rises again."
evidence:
- label: Data checked
  value: The entry's 27 positions (2015-2026), refitted with JPL DE440 planets
- label: Locked in 5:2 for 10 million years
  value: 100 of 100 possible orbits, forward and backward
- label: Over 200 million years
  value: 6 of 25 orbits lose the lock at some point
- label: Without positions measured by the entry's author
  value: 50 of 50
- label: Perihelion
  value: 50.7 au now, about 41.2 au in 3.5 million years, near 51 au again after 7.4 to 8.6 million
images:
  figure: findings/followups/2026-fz35-precovery/assets/neptune-5-2-resonance/figure.webp
  figure_caption: "Top: the angle between 2026 FZ35 and Neptune that tells whether the two are locked. It swings (blue) instead of going round (grey, Neptune's pull switched off). Bottom: the perihelion over the same time."
reproduce:
  command: 'cd findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/ && uv run --with "rebound<5,numpy" python run.py'
  files:
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/README.md
    label: "What each file is, the rule, all runs"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/run.py
    label: "Long runs and the resonance test (quick check without arguments)"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/fit.py
    label: "Orbit fit and the 100 orbits drawn from its errors"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/starts.csv
    label: "Start positions and velocities of all orbits"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/planets.csv
    label: "Start positions of the planets from JPL DE440"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/results.csv
    label: "Result of every orbit in every run"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/quoted.py
    label: "Prints the numbers used in the text"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/curves.csv
    label: "The curves in the figure, 10 million years"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/curves_long.csv
    label: "Orbits followed for 100 million years"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/curves.py
    label: "Makes the two curve tables"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/figure.py
    label: "Draws the figure"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/old_formulas.py
    label: "Neptune's mean distance with Astropy's approximate planets"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/body.json
    label: "Name, resonance and input files"
  - path: findings/followups/2026-fz35-precovery/code/neptune-5-2-resonance/remeasured.csv
    label: "Two DECam positions by Gioele Cerati (arXiv:2611.38833)"
  data_inputs: Positions from the parent entry (MPC, DECam); two DECam positions from arXiv:2611.38833; JPL ephemeris DE440
---

## Findings
Gioele Cerati ([arXiv:2611.38833](https://arxiv.org/abs/2611.38833), 28 November 2026) found 2026 FZ35 in two DECam images of 2018 and 2019, called the match probable, and gave a semi-major axis of 55.404 ± 0.004 au. Nikhil Vinay Sharma's entry reached the same orbit with five DECam positions from 2015 to 2019. He left open whether the body is in the 5:2 resonance with Neptune (two turns for every five of Neptune) today, or was dropped near it long ago. **It is in the resonance today.**

- **Locked.** Our fit to the entry's 27 positions (22 of them from Rubin) gives the same orbit (semi-major axis 55.404 ± 0.003 au). We followed 100 orbits drawn from the errors for 10 million years with the Sun and the four giant planets (no Pluto, no passing stars). In all of them the resonant angle swings around 180° and never enters a range at least 168° wide; in a free orbit it goes all the way round. The usual scheme (Gladman et al. 2008) calls this "resonant", not "detached".
- **The perihelion (the point of the orbit nearest the Sun) moves.** 50.7 au is near the top of a cycle. In all 100 orbits it falls to about 41.2 au in 3.5 million years and peaks again near 51 au after 7.4 to 8.6 million. The eccentricity (0 for a circle) goes from 0.085 to 0.26 and back.

## Checks
Locked means that the angle never enters a range of 60° or more.

| Runs of 10 million years | Locked |
|---|---|
| All 27 positions, forward and backward | 100 of 100, both ways |
| No position by the entry's author: Minor Planet Center rows and two positions by Gioele Cerati | 50 of 50 |
| Minor Planet Center rows alone (84 days) | 5 of 50: too short to tell |
| Another integration method (IAS15) | 5 of 5 |
| Neptune without mass | 0 of 20 |
| Semi-major axis (error 0.003) changed by -0.05 / +0.05 / 0.1 to 0.5 au | 10 of 10 / 1 of 10 / 0 of 80 |
| Random orbits of this shape and tilt within 1.5 au (what chance gives) | 4 of 300 |

## Limits
- Cerati calls his two identifications probable, and only his 2019 position comes from an image the entry did not use.
- The lock may not last. Over 200 million years 6 of 25 orbits lost it at some point, the first after 64 million years; an earlier run with another sample gave 9 of 25. All stayed within 0.06 au of the resonance (55.38 au), and most perihelion cycles took 8 to 10 million years.
- Long runs need accurate planet positions. Astropy's "builtin" planets, fine for the entry's fit, make Neptune's orbit up to 0.2 au too small, depending on the start date, and broke the lock in our test (0 of 20). Joshua Wolk traced this trap for [ELS25A](https://skydex.org/els25a), whose lock Sam Shapley could not reproduce.

## Already known
Such cycles are a known effect of a resonance and the Kozai mechanism (a slow exchange between the tilt and the roundness of an orbit) acting together (Gomes et al. 2008; Gomes 2011). Sheppard, Trujillo and Tholen (2016) describe one, 38 to 58 au, for some possible orbits of 2014 FZ71 (4:1). The 77 members of the 5:2 resonance in [Li et al. (2026)](https://arxiv.org/abs/2601.15012) all have eccentricities above 0.2; FZ35 is rounder than that now, but no longer when its perihelion is lowest (0.26). The test is standard, used here for [2017 HT119](https://skydex.org/2017-ht119) (James Guillochon) and [557 survey objects](https://skydex.org/gct-neptune-resonances) (Gioele Cerati). On 27 December 2026 we found no resonance class for this body in Skydex and its pull requests, ADS, arXiv, GitHub, VizieR or a partial local index of Zenodo. Not checked: SIMBAD, JPL, and the Deep Ecliptic Survey (its page did not open).

Computed by Haden Wasserbaech, working with Claude AI agents. Data: Rubin Observatory and DECam positions (Minor Planet Center; N. V. Sharma; G. Cerati); JPL DE440 (Park et al. 2021). Software: REBOUND (Rein and Liu 2012).
