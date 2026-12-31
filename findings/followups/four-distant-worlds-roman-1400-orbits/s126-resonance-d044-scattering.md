---
parent: four-distant-worlds-roman-1400-orbits
id: s126-resonance-d044-scattering
title: "Simulated: R1400-S126 keeps step with Neptune, 3 orbits to its 5, and Neptune is scattering R1400-D044"
kind: follow-up
author: "@lbillings-pixel with Claude (Anthropic)"
date: "2026-12-31"
summary: "S126 is held in Neptune's 3:5 resonance in 99 of 102 simulated orbits, and in 98 through all 100 million years. D044 is scattering in all 102; within 100 million years 33 of them meet our limits for a lost orbit. The class of D026 stays open."
evidence:
- label: S126, 3:5 resonance
  value: "Held in 99 of 102 orbits for the first 10 million years, and in 98 through every 10-million-year window to 100 million"
- label: S126 with Neptune's mass set to zero
  value: "Held in 0 of 20 orbits"
- label: D044, scattering
  value: "102 of 102 orbits (Gladman et al. 2008)"
- label: D044, lost by our limits within 100 million years
  value: "33 of 102 orbits"
reproduce:
  command: python3 findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/verify.py
  data_inputs: "Orbits of S126, D044 and D026 from two follow-ups on the parent page (orbits-d026-d044-and-check, five-orbits-older-images); planets and test objects from JPL Horizons"
  files:
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/chart.csv
    label: The numbers in the chart
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/verify.py
    label: Recomputes this page's numbers from the tables (Python 3, no packages)
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/README.md
    label: What each file is, and how to run the simulation again
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/rules.md
    label: Rules written before the runs, with the later change
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/copies.csv
    label: Result for each simulated orbit
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/windows.csv
    label: Orbits held by a resonance in each 10-million-year window
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/controls.csv
    label: The same simulation on 16 objects with a published class
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/step_test.csv
    label: The test of the time step
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/sim.py
    label: The simulation (REBOUND)
viewer_data:
  plot:
    made_from: {"file": "findings/followups/four-distant-worlds-roman-1400-orbits/code/s126-resonance-d044-scattering/chart.csv", "x": "myr", "line": ["s126_in_step_pct", "d044_left_pct"]}
    mode: "scatter"
    x_label: "Million years from now"
    y_label: "Per cent of simulated orbits"
    series:
      - label: "S126: in step with Neptune in the 10 million years before"
        style: line
        points:
          [[10, 97.1], [30, 97.1], [40, 98], [60, 98], [70, 97.1], [80, 97.1], [90, 96.1], [100, 97.1]]
      - label: "D044: not yet lost by our limits"
        style: line
        points:
          [[10, 98], [20, 97.1], [30, 93.1], [40, 91.2], [50, 86.3], [60, 84.3], [70, 83.3], [80, 80.4], [90, 74.5], [100, 67.6]]
---

## Result

Our [earlier page](https://skydex.org/four-distant-worlds-roman-1400-orbits#followup-orbits-d026-d044-and-check) left two questions open: whether S126 is in Neptune's 3:5 resonance, and whether D044 is scattering or protected by a resonance. We followed 61 orbits of each that start from @guillochon's solution and 41 that start from ours, under the pull of the Sun and the four giant planets.

- **S126 is in the 3:5 resonance.** It goes round the Sun 3 times while Neptune goes round 5 times. 99 of the 102 orbits are held for the first 10 million years: 58 of 61 from @guillochon's solution and all 41 from ours, both best orbits among them. Held means that the resonance angle leaves at least 40 degrees of the circle empty; for the two best orbits it leaves 229 and 231. 98 are held in every 10-million-year window up to 100 million years. In a scan of 31 evenly spaced semi-major axes, the 12 orbits from 42.16 to 42.38 au are held; S126 is at 42.30 au.
- **The size of the orbit alone doesn't do it, and it isn't an artefact.** With the place on the orbit and its orientation drawn at random, 11 of 60 orbits are held. With Neptune's mass set to zero, 0 of 20 are.
- **D044 is scattering.** Its semi-major axis changes by more than 1.5 au within 10 million years, the limit of Gladman et al. (2008), in all 102 orbits. The 1:3 resonance, the only one close enough for our rules to test, holds none of them.
- **A third of D044's orbits meet our limits for a lost orbit.** Within 100 million years 33 of the 102 do. The first sign is a closest approach to the Sun below 15 au in 22, a semi-major axis above 2,000 au in 9, and an unbound orbit in 2. 7 of the 22 end the run bound and back outside 15 au, so not all 33 have left the Solar System.

**D026 stays open.** None of its 102 orbits scatters, but the weak 2:15 resonance holds 33 of them for the first 10 million years. 17 of 60 orbits with random angles are held too, so that says little. Its link is also the least certain of the three.

## Checks

The rules were written before any run. The same code gives the best orbits of all 16 test objects the class published by Bannister et al. (2018), with both integrators.

**One accuracy test failed.** The planned step of 0.4 years was too coarse for objects that cross Neptune's path: the semi-major axes of three test objects differed by up to 1.6 au after 30,000 years, where we allowed 0.05. So before any run of the three, we changed the method for D044: IAS15 for the first 10 million years, and MERCURIUS with a step of 0.1 years for the run to 100 million. The second finds 100 of 102 scattering in the first 10 million years.

## Caveats

- All of this holds only if the published orbits are right.
- D044's path is chaotic. The numbers are shares of possible futures, not a prediction.
- The rules defined "lost" for a longer run that we didn't make. We counted losses at 100 million years after seeing the results.
- The copies of @guillochon's solution are spread by 0.04 au in semi-major axis (0.2 au for D026), the least errors the main page advises. The copies of ours follow our fit's own errors.
- Passing stars, the Galaxy, Pluto and other small bodies are left out. This says nothing about how the two got their orbits.

Sources: Gladman et al. 2008 (The Solar System Beyond Neptune); Bannister et al. 2018 (ApJS 236, 18).
