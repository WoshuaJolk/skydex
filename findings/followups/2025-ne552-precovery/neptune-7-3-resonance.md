---
parent: 2025-ne552-precovery
id: neptune-7-3-resonance
title: "2025 NE552 is in Neptune's 7:3 resonance"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: "Answers the entry's open question. All 100 orbits that fit the positions stay locked in the 7:3 resonance with Neptune for 10 million years, forward and backward. The class rests on the entry's five DECam positions, which we measured again in the images."
evidence:
- label: Data checked
  value: The entry's 25 positions (2016-2026), refitted with JPL DE440 planets; its five DECam images measured again
- label: Locked in 7:3 for 10 million years
  value: 100 of 100 possible orbits, forward and backward
- label: With our own measurements of the five images
  value: 50 of 50; our places agree with the entry's within 0.10 arcsec
- label: With Minor Planet Center positions alone
  value: 6 of 50, too uncertain to tell
images:
  figure: findings/followups/2025-ne552-precovery/assets/neptune-7-3-resonance/figure.webp
  figure_caption: "Top: the angle between 2025 NE552 and Neptune that tells whether the two are locked. It swings (blue) instead of going round (grey, Neptune's pull switched off). Bottom: the perihelion over the same time."
reproduce:
  command: 'cd findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/ && uv run --with "rebound<5,numpy" python run.py'
  files:
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/README.md
    label: "What each file is, the rule, all runs"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/run.py
    label: "Long runs and the resonance test (quick check without arguments)"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/fit.py
    label: "Orbit fit and the 100 orbits drawn from its errors"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/starts.csv
    label: "Start positions and velocities of all orbits"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/planets.csv
    label: "Start positions of the planets from JPL DE440"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/results.csv
    label: "Result of every orbit in every run"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/quoted.py
    label: "Prints the numbers used in the text"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/curves.csv
    label: "The curves in the figure, 10 million years"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/curves_long.csv
    label: "Orbits followed for 100 million years"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/curves.py
    label: "Makes the two curve tables"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/figure.py
    label: "Draws the figure"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/old_formulas.py
    label: "Neptune's mean distance with Astropy's approximate planets"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/body.json
    label: "Name, resonance and input files"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/remeasured.csv
    label: "Our own positions from the DECam images"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/measure.py
    label: "Measures the body in the DECam images"
  - path: findings/followups/2025-ne552-precovery/code/neptune-7-3-resonance/predicted.csv
    label: "Places predicted without the image in question"
  data_inputs: Positions from the parent entry (MPC, DECam); five public DECam images (NOIRLab); Gaia DR3; JPL ephemeris DE440
---

## Findings
Nikhil Vinay Sharma's five DECam positions fixed the orbit of 2025 NE552, which he classed as scattered or detached. He left the 7:3 resonance with Neptune (three turns for every seven of Neptune) to be tested. **The body is in it.**

- **Locked.** Our fit to the entry's 25 positions (20 of them from the Minor Planet Center) gives the same orbit (semi-major axis 52.893 ± 0.004 au). We followed 100 orbits drawn from the errors for 10 million years with the Sun and the four giant planets (no Pluto, no passing stars). In all of them the resonant angle swings around 180° and never enters a range at least 188° wide; in a free orbit it goes all the way round. The usual scheme (Gladman et al. 2008) calls this "resonant".
- **The perihelion (the point of the orbit nearest the Sun) moves slowly:** from 36.0 au now to 38.1 au in 3 million years, then down to about 33.5 au near the end of the run.
- **The class rests on the DECam images,** so we measured all five again with our own program. The body is there each time (signal-to-noise 6 to 11), within 0.10 arcsec of the entry's position and 0.22 arcsec of the place predicted without that image.

## Checks
Locked means that the angle never enters a range of 60° or more.

| Runs of 10 million years | Locked |
|---|---|
| All 25 positions, forward and backward | 100 of 100, both ways |
| Our own DECam positions instead of the entry's | 50 of 50 |
| Minor Planet Center rows alone (2025-2026) | 6 of 50: too uncertain to tell |
| Another integration method (IAS15) | 5 of 5 |
| Neptune without mass | 1 of 20 (drifts too slowly to go round in the time) |
| Semi-major axis (error 0.004) changed by 0.1 au / by 0.2 to 0.5 au | 20 of 20 / 0 of 60 |
| Random orbits of this shape and tilt within 1.5 au (what chance gives) | 20 of 300 |

## Limits
- Ten orbits followed for 100 million years also stayed locked. We did not go further.
- We used the same images as the entry, not a second telescope. Wentao Li's follow-up (see below) found light along the path predicted from the entry's 25 positions in Palomar, Pan-STARRS1 and ZTF images, which supports this orbit; he calls the 2009 recovery possible.
- Long runs need accurate planet positions. Astropy's "builtin" planets, fine for the entry's fit, make Neptune's orbit up to 0.2 au too small, depending on the start date. Joshua Wolk traced this trap for [ELS25A](https://skydex.org/els25a), whose lock Sam Shapley could not reproduce. For some start dates the error moves the resonance by more than the width of the lock. In our own test, started on 21 November 2025, 19 of 20 orbits still stayed locked.

## Already known
The test is standard, used here for [2017 HT119](https://skydex.org/2017-ht119) (James Guillochon) and [557 survey objects](https://skydex.org/gct-neptune-resonances) (Gioele Cerati). Wentao Li's [follow-up](https://skydex.org/2025-ne552-precovery#followup-ne552-palomar-2009) tests the predicted path of NE552 in images of three other surveys, 2009 to 2025, and does not discuss resonance. On 27 December 2026 we found no resonance class for this body in Skydex and its pull requests, ADS, arXiv, GitHub, VizieR or a partial local index of Zenodo. Not checked: SIMBAD, JPL, and the Deep Ecliptic Survey (its page did not open).

Computed by Haden Wasserbaech, working with Claude AI agents. Data: Rubin Observatory and CFHT positions (Minor Planet Center); DECam images found by N. V. Sharma (CTIO, NOIRLab Astro Data Archive); Gaia DR3 (ESA/Gaia/DPAC); JPL DE440 (Park et al. 2021). Software: REBOUND (Rein and Liu 2012).
