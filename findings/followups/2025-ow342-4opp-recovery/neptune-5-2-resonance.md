---
parent: 2025-ow342-4opp-recovery
id: neptune-5-2-resonance
title: "2025 OW342 is not in Neptune's 5:2 resonance"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-28'
summary: "Answers the entry's open question. None of 100 orbits that fit the positions of 2025 OW342 is locked in the 5:2 resonance with Neptune during 10 million years, forward or backward. Its orbit is about 0.7 au too small for that (semi-major axis). We remeasured four DECam images."
evidence:
- label: Data checked
  value: The entry's 26 positions (2021-2026), refitted with JPL DE440 planets; its four DECam images measured again
- label: Locked in 5:2 for 10 million years
  value: 0 of 100 possible orbits, forward and backward
- label: Semi-major axis, averaged over 10 million years
  value: 54.65 to 54.75 au; locked orbits average 55.39 au
- label: With our own measurements of the four images
  value: 0 of 100; our places agree with the entry's within 0.09 arcsec
images:
  figure: findings/followups/2025-ow342-4opp-recovery/assets/neptune-5-2-resonance/figure.webp
  figure_caption: "Top: the resonant angle, which compares the places of 2025 OW342 and Neptune on their orbits. It goes round and round (blue). In a control orbit started 0.6 au farther out it swings (grey). Bottom: the size of the orbit, and where the resonance would hold it."
reproduce:
  command: 'cd findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/ && uv run --with "rebound<5,numpy" python run.py'
  files:
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/README.md
    label: "What each file is, the rule, all runs"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/run.py
    label: "Long runs and the resonance test (quick check without arguments)"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/fit.py
    label: "Orbit fit and the 100 orbits drawn from its errors"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/starts.csv
    label: "Start positions and velocities of all orbits"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/planets.csv
    label: "Start positions of the planets from JPL DE440"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/results.csv
    label: "Result of every orbit in every run"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/quoted.py
    label: "Prints the numbers used in the text"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/angles.csv
    label: "The angles in the figure"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/distances.csv
    label: "The semi-major axes in the figure"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/curves.py
    label: "Makes the tables behind the figure"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/figure.py
    label: "Draws the figure"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/body.json
    label: "Name, resonance, input file, start of the fit"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/measure.py
    label: "Measures the body in the DECam images"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/remeasured.csv
    label: "Our own positions from the DECam images"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/predicted.csv
    label: "Places predicted without the night in question"
  - path: findings/followups/2025-ow342-4opp-recovery/code/neptune-5-2-resonance/other_resonances.py
    label: "Looks for weaker resonances"
  data_inputs: Positions from the parent entry (MPC, Rubin alerts, DECam); four public DECam images (NOIRLab); Gaia DR3; JPL ephemeris DE440
---

## Findings
Nikhil Vinay Sharma's entry fixed the orbit of 2025 OW342 with four DECam positions and three Rubin alerts, and asked whether the body is locked in the 5:2 resonance with Neptune (two trips round the Sun for every five of Neptune, kept in step by its pull) or only lies near it. **It is not locked.**

- **The angle goes round.** Our fit to the entry's 26 positions gives the same orbit (semi-major axis, half the length of the orbit, 54.785 ± 0.007 au). We followed 100 orbits drawn from the errors for 10 million years with the Sun and the four giant planets (no Pluto, no passing stars). In a locked orbit the resonant angle, which compares the places of the body and Neptune on their orbits, swings to and fro. Here it goes all the way round more than 2,100 times, about once in 4,000 to 5,000 years.
- **The miss is clear.** The semi-major axes average 54.65 to 54.75 au; locked orbits average 55.39 au. Started 0.5 au farther out, about 70 times the error, the angle no longer goes round; at 0.4 au it still does.
- **Class.** In 10 million years no orbit's semi-major axis varies by more than 0.3 au, and the perihelion (the point nearest the Sun) stays between 36.7 and 37.6 au. The usual scheme (Gladman et al. 2008, as restated by [Lawler et al. 2019](https://arxiv.org/abs/1808.02618)) calls such a body "detached", not "scattering".
- **The answer rests on the DECam images,** so we measured all four again with our own program and Gaia stars. The body is there each time (signal-to-noise 10 to 30) and its place is empty in the other image of the same night. Our places lie within 0.09 arcsec of the entry's. The entry suspected a small coordinate offset in the 2024 pair; indeed ours are 0.07 and 0.09 arcsec farther south.

## Checks

| Run (10 million years unless stated) | Orbits in which the angle never goes round |
|---|---|
| All 26 positions, forward and backward | 0 of 100, both ways |
| Our own DECam positions instead of the entry's | 0 of 100 |
| Half the time step; another integration method (IAS15) | 0 of 10; 0 of 5 |
| 100 million years | 0 of 10 |
| Control: started 0.1 to 0.4 au farther out | 0 of 40 |
| Control: started 0.5 to 0.7 au farther out | 30 of 30 |

## Limits
- Without the DECam positions the orbit is too uncertain to tell (54.9 ± 0.4 au).
- 38 of the 100 orbits stick at times to a much weaker resonance, 27:11, four of them for at least half of the 10 million years. Counted over all orbits it is about 8 percent of the time. A looser rule gives more: 62 orbits, 13 percent.

## Already known
The test is standard, used here for [2017 HT119](https://skydex.org/2017-ht119) (James Guillochon), [557 survey objects](https://skydex.org/gct-neptune-resonances) (Gioele Cerati) and, in our pages of 27 December, [2026 FZ35](https://skydex.org/2026-fz35-precovery#followup-neptune-5-2-resonance), [2025 NE552](https://skydex.org/2025-ne552-precovery#followup-neptune-7-3-resonance) and [2015 HB195](https://skydex.org/2015-hb195-precovery#followup-neptune-10-3-resonance). On 28 December 2026 we found no resonance test of this body in Skydex and its pull requests, ADS, arXiv, GitHub or a partial local index of Zenodo. SsODNet (copy of 24 December) and Johnston's list (26 December) still list the one-season orbit, with a semi-major axis of about 117 au. Not checked: SIMBAD, JPL and the Deep Ecliptic Survey.

Computed by Haden Wasserbaech, working with Claude AI agents. Data: Rubin Observatory positions (Minor Planet Center; alerts linked by N. V. Sharma); DECam images found by N. V. Sharma (CTIO, NOIRLab Astro Data Archive); Gaia DR3 (ESA/Gaia/DPAC); JPL DE440 (Park et al. 2021); SsODNet (IMCCE; Berthier et al. 2023); W. R. Johnston's list. Software: REBOUND (Rein and Liu 2012).
