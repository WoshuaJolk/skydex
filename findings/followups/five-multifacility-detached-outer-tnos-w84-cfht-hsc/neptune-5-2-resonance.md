---
parent: five-multifacility-detached-outer-tnos-w84-cfht-hsc
id: neptune-5-2-resonance
title: "2025 ND190 is in Neptune's 5:2 resonance"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-28'
summary: "The entry calls 2025 ND190 detached. All 100 orbits that fit its positions stay locked in the 5:2 resonance with Neptune for 10 million years, forward and backward. The same holds without any position measured by the entry's author."
evidence:
- label: Data checked
  value: 32 of the entry's 33 positions of 2025 ND190 (2019-2025), refitted with JPL DE440 planets
- label: Locked in 5:2 for 10 million years
  value: 100 of 100 possible orbits, forward and backward
- label: Without positions measured by the entry's author
  value: 100 of 100
- label: Over 100 million years
  value: 10 of 10
- label: Perihelion
  value: 40.9 au now, between 39.5 and 42.0 au over 100 million years
images:
  figure: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/assets/neptune-5-2-resonance/figure.webp
  figure_caption: "Top: the resonant angle, which compares the places of 2025 ND190 and Neptune on their orbits. Locked, it swings (blue); with Neptune's pull switched off it goes round (grey). Bottom: the perihelion over the same time."
reproduce:
  command: 'cd findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/ && uv run --with "rebound<5,numpy" python run.py'
  files:
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/README.md
    label: "What each file is, the rule, all runs"
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/run.py
    label: "Long runs and the resonance test (quick check without arguments)"
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/fit.py
    label: "Orbit fit and the 100 orbits drawn from its errors"
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/starts.csv
    label: "Start positions and velocities of all orbits"
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/planets.csv
    label: "Start positions of the planets from JPL DE440"
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/results.csv
    label: "Result of every orbit in every run"
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/quoted.py
    label: "Prints the numbers used in the text"
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/curves.csv
    label: "The curves in the figure"
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/curves.py
    label: "Makes the tables behind the figure"
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/figure.py
    label: "Draws the figure"
  - path: findings/followups/five-multifacility-detached-outer-tnos-w84-cfht-hsc/code/neptune-5-2-resonance/body.json
    label: "Name, resonance, input file, start of the fit"
  data_inputs: Positions from the parent entry (MPC, Isolated Tracklet File, DECam); JPL ephemeris DE440
---

## Findings
Nikhil Vinay Sharma's entry fixed the orbit of 2025 ND190 with five DECam positions and a DECam tracklet of 2021 (two positions) from the Minor Planet Center's file of unlinked detections. That orbit stands. Only one word needs correcting: "detached", by which the entry means a perihelion (the orbit's nearest point to the Sun) beyond 40 au. **The body is in the 5:2 resonance with Neptune: two turns for every five of Neptune.** The usual scheme (Gladman et al. 2008) first asks, with runs of 10 million years, whether a body is resonant; "detached" is a class for those that are not ([Lawler et al. 2019](https://arxiv.org/abs/1808.02618)).

- **Locked.** Our fit gives the entry's orbit (semi-major axis, half the length of the orbit, 55.378 ± 0.004 au). We followed 100 orbits drawn from the errors for 10 million years with the Sun and the four giant planets (no Pluto, no passing stars). In all of them the resonant angle, which compares the places of the body and Neptune on their orbits, swings around 180° and never enters a range at least 142° wide; in a free orbit it goes all the way round.
- **It does not rest on the entry's own measurements.** Rubin's 2025 positions and the 2021 tracklet alone give 55.39 ± 0.02 au and the same class. But then it rests on that tracklet, which the entry's author linked to the body: Rubin's positions alone decide nothing (2 of 50).
- **Two lists differ because their orbit is older.** SsODNet (copy of 24 December) has "Resonant>7:3", Johnston's list (26 December) "other TNO", both with a semi-major axis of 53.1 au. The four weeks of 2025 alone leave that uncertain by several au.

## Checks
Locked means that the angle never enters a range of 60° or more.

| Run (10 million years unless stated) | Locked |
|---|---|
| 32 positions, forward and backward | 100 of 100, both ways |
| No position measured by the entry's author | 100 of 100 |
| Rubin positions of 2025 alone | 2 of 50 |
| Half the time step; another integration method (IAS15) | 10 of 10; 5 of 5 |
| 100 million years | 10 of 10 |
| 100 million years, Neptune without mass | 0 of 20 |
| Semi-major axis (error 0.004) changed by 0.05 or 0.1 / by 0.2 to 0.5 au | 40 of 40 / 0 of 60 |
| Random orbits of this shape and tilt within 1.5 au (what chance gives) | 27 of 300 |

## Limits
- This is an ordinary member: Volk and Van Laerhoven (2024) list 56 bodies in the 5:2 resonance, five of them with perihelion beyond 40 au.
- We left out one Rubin position (9 July 2025, 09:05 UT). It lies 0.6 arcsec off the fitted orbit and is about 1.5 magnitudes brighter than the others in its filter. With it the orbit is the same.
- Today the angle is near the end of a swing, where the period is almost exactly the resonant one. Without Neptune's pull it then turns so slowly that this control needs 100 million years.

## Already known
The test is standard, used here for [2017 HT119](https://skydex.org/2017-ht119) (James Guillochon), [557 survey objects](https://skydex.org/gct-neptune-resonances) (Gioele Cerati) and, in our pages of 27 December, [2026 FZ35](https://skydex.org/2026-fz35-precovery#followup-neptune-5-2-resonance), [2025 NE552](https://skydex.org/2025-ne552-precovery#followup-neptune-7-3-resonance) and [2015 HB195](https://skydex.org/2015-hb195-precovery#followup-neptune-10-3-resonance). On 28 December 2026 we found no 5:2 label for this body in Skydex and its pull requests, ADS, arXiv, GitHub, SsODNet, Johnston's list or a partial local index of Zenodo. Not checked: SIMBAD, JPL and the Deep Ecliptic Survey.

Computed by Haden Wasserbaech, working with Claude AI agents. Data: Rubin Observatory positions and the 2021 DECam tracklet (Minor Planet Center); DECam positions by N. V. Sharma; JPL DE440 (Park et al. 2021); SsODNet (IMCCE; Berthier et al. 2023); W. R. Johnston's list. Software: REBOUND (Rein and Liu 2012).
