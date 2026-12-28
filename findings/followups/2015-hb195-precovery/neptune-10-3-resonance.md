---
parent: 2015-hb195-precovery
id: neptune-10-3-resonance
title: "2015 HB195 is in Neptune's 10:3 resonance now, but it may not stay"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: "Answers the entry's open question. All 100 orbits that fit the positions stay locked in the 10:3 resonance with Neptune for 10 million years, forward and backward. Over 100 million years 18 of 50 lose the lock. We also measured the entry's DECam images again."
evidence:
- label: Data checked
  value: The entry's 27 positions (2013-2026), refitted with JPL DE440 planets; its seven DECam images measured again
- label: Locked in 10:3 for 10 million years
  value: 100 of 100 possible orbits, forward and backward
- label: Over 100 million years
  value: 18 of 50 orbits lose the lock at some point
- label: With Minor Planet Center positions alone
  value: 16 of 50, too uncertain to tell
images:
  figure: findings/followups/2015-hb195-precovery/assets/neptune-10-3-resonance/figure.webp
  figure_caption: "Top: the angle between 2015 HB195 and Neptune that tells whether the two are locked. It swings (blue) instead of going round (grey, Neptune's pull switched off). Bottom: semi-major axis of 50 possible orbits over 100 million years."
reproduce:
  command: 'cd findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/ && uv run --with "rebound<5,numpy" python run.py'
  files:
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/README.md
    label: "What each file is, the rule, all runs"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/run.py
    label: "Long runs and the resonance test (quick check without arguments)"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/fit.py
    label: "Orbit fit and the 100 orbits drawn from its errors"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/starts.csv
    label: "Start positions and velocities of all orbits"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/planets.csv
    label: "Start positions of the planets from JPL DE440"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/results.csv
    label: "Result of every orbit in every run"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/quoted.py
    label: "Prints the numbers used in the text"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/curves.csv
    label: "The curves in the figure, 10 million years"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/curves_long.csv
    label: "Orbits followed for 100 million years"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/curves.py
    label: "Makes the two curve tables"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/figure.py
    label: "Draws the figure"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/old_formulas.py
    label: "Neptune's mean distance with Astropy's approximate planets"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/body.json
    label: "Name, resonance and input files"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/remeasured.csv
    label: "Our own positions from the DECam images"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/measure.py
    label: "Measures the body in the DECam images"
  - path: findings/followups/2015-hb195-precovery/code/neptune-10-3-resonance/predicted.csv
    label: "Places predicted without the image in question"
  data_inputs: Positions from the parent entry (MPC, DECam); seven public DECam images (NOIRLab); Gaia DR3; JPL ephemeris DE440
---

## Findings
Nikhil Vinay Sharma's seven DECam positions fixed the orbit of 2015 HB195, which he classed as scattered disk. He asked whether Neptune scatters it or holds it for a time, for example in the 10:3 resonance (three turns for every ten of Neptune). **It is held in the 10:3 resonance now.**

- **Locked.** Our fit to the entry's 27 positions (20 of them from the Minor Planet Center) gives the same orbit (semi-major axis 67.070 ± 0.006 au). We followed 100 orbits drawn from the errors for 10 million years with the Sun and the four giant planets (no Pluto, no passing stars). In all of them the resonant angle swings around 180° and never enters a range at least 86° wide; in a free orbit it goes all the way round. The usual scheme (Gladman et al. 2008) calls this "resonant".
- **Perhaps not for good.** The swing is wide. Of 50 orbits followed for 100 million years, 18 lose the lock at some point, none in the first 10 million. Three smaller runs with other samples gave 2 of 12, 8 of 25 and 3 of 6, so about a third.
- **The class rests on the DECam images,** so we measured all seven again with our own program. The body is there each time (signal-to-noise 7 to 14), within 0.05 arcsec of the entry's position and 0.16 arcsec of the place predicted without that image.

## Checks
Locked means that the angle never enters a range of 60° or more.

| Runs of 10 million years | Locked |
|---|---|
| All 27 positions, forward and backward | 100 of 100, both ways |
| Our own DECam positions instead of the entry's | 50 of 50 |
| Minor Planet Center rows alone (2015 and 2026) | 16 of 50: too uncertain to tell |
| Another integration method (IAS15) | 5 of 5 |
| Neptune without mass | 0 of 20 |
| Semi-major axis (error 0.006) changed by 0.1 / 0.2 / 0.3 or 0.5 au | 20 of 20 / 7 of 20 / 0 of 40 |
| Random orbits of this shape and tilt within 1.5 au (what chance gives) | 24 of 300 |

## Limits
- We used the same images as the entry, not a second telescope.
- Long runs need accurate planet positions. Astropy's "builtin" planets, fine for the entry's fit, make Neptune's orbit up to 0.2 au too small, depending on the start date. Joshua Wolk traced this trap for [ELS25A](https://skydex.org/els25a), whose lock Sam Shapley could not reproduce. For some start dates the error moves the resonance by more than the width of the lock. In our own test, started on 21 November 2025, 18 of 20 orbits still stayed locked.

## Already known
The test is standard, used here for [2017 HT119](https://skydex.org/2017-ht119) (James Guillochon) and [557 survey objects](https://skydex.org/gct-neptune-resonances) (Gioele Cerati). Scattered bodies that stick to a resonance for a while are well known (Lykawka and Mukai 2007; Yu, Murray-Clay and Volk 2018). On 27 December 2026 we found no resonance class for this body in Skydex and its pull requests, ADS, arXiv, GitHub, VizieR or a partial local index of Zenodo. Not checked: SIMBAD, JPL, and the Deep Ecliptic Survey (its page did not open).

Computed by Haden Wasserbaech, working with Claude AI agents. Data: Rubin Observatory positions and the 2015 DECam positions (Minor Planet Center); DECam images found by N. V. Sharma (CTIO, NOIRLab Astro Data Archive); Gaia DR3 (ESA/Gaia/DPAC); JPL DE440 (Park et al. 2021). Software: REBOUND (Rein and Liu 2012).
