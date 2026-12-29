---
parent: four-distant-worlds-roman-1400-orbits
id: d031-billion-years
title: "Simulated for a billion years, R1400-D031's orbit stays well outside Neptune's"
kind: follow-up
author: "@lbillings-pixel with Claude (Anthropic)"
date: "2026-12-29"
summary: "The published orbit and 100 copies within its errors all last 1 billion years. The closest approach to the Sun stays at 40.1-48.1 au. One common test calls the orbit detached; an older, stricter one calls most copies scattering."
evidence:
- label: Survival
  value: "101 of 101 copies last 1 billion years"
- label: Closest approach to the Sun
  value: "40.1 to 48.1 au in all copies; Neptune is at 30 au"
- label: Semi-major axis
  value: "239 au at the start; largest change in any copy about 13 au"
- label: Class
  value: "Scattering in 0 of 101 copies (Khain et al. 2020) or in 74 of 101 (Gladman et al. 2008)"
reproduce:
  command: python3 findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/verify.py
  data_inputs: "Orbit of R1400-D031 from the parent page (orbits.csv, 29 December 2026); planet positions and masses from JPL Horizons"
  files:
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/perihelion.csv
    label: The numbers in the chart
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/verify.py
    label: Recomputes this page's numbers from the tables (Python 3, no packages)
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/README.md
    label: What each file is, and how to run the simulation again
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/rules.md
    label: Rules written before the runs, with the later change
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/copies.csv
    label: Result for each copy
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/resonance_stays.csv
    label: Copies held for a time by a resonance with Neptune, first 100 million years
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/resonance_stays_1gyr.csv
    label: The same over 1 billion years, from coarser samples
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/controls.csv
    label: The same simulation on orbits with a known answer
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/controls_numerics.txt
    label: Checks of step size, energy and Pluto's resonance
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/sim.py
    label: The simulation (REBOUND)
viewer_data:
  plot:
    made_from: {"file": "findings/followups/four-distant-worlds-roman-1400-orbits/code/d031-billion-years/perihelion.csv", "x": "myr", "line": ["highest", "published", "lowest", "neptune"]}
    mode: "scatter"
    x_label: "Million years from now"
    y_label: "Closest approach to the Sun (au)"
    series:
      - label: "Farthest of the 101 copies"
        style: line
        points:
          [[5, 43.95], [15, 44.25], [25, 44.26], [35, 44.24], [45, 44.33], [55, 44.46], [65, 44.54], [75, 44.59],
           [85, 44.6], [95, 44.74], [105, 44.74], [115, 44.66], [125, 44.83], [135, 45.05], [145, 45.29], [155, 45.46],
           [165, 45.36], [175, 45.33], [185, 45.1], [195, 45.47], [205, 45.63], [215, 45.75], [225, 45.72], [235, 45.7],
           [245, 45.64], [255, 45.42], [265, 45.55], [275, 45.41], [285, 45.41], [295, 45.92], [305, 46.19], [315, 46.2],
           [325, 46.13], [335, 46.08], [345, 45.89], [355, 46.07], [365, 46.32], [375, 46.52], [385, 46.67], [395, 46.76],
           [405, 46.81], [415, 46.81], [425, 46.78], [435, 46.69], [445, 46.54], [455, 46.35], [465, 46.12], [475, 45.86],
           [485, 45.84], [495, 45.94], [505, 45.96], [515, 45.92], [525, 45.89], [535, 45.59], [545, 45.45], [555, 45.38],
           [565, 45.38], [575, 45.71], [585, 45.9], [595, 45.89], [605, 45.71], [615, 45.59], [625, 45.46], [635, 45.97],
           [645, 46.54], [655, 46.83], [665, 47.23], [675, 47.46], [685, 47.78], [695, 47.82], [705, 47.74], [715, 47.46],
           [725, 47.07], [735, 46.87], [745, 46.94], [755, 47.13], [765, 47.68], [775, 48.01], [785, 48.06], [795, 48.04],
           [805, 47.8], [815, 47.53], [825, 47.34], [835, 47.3], [845, 47.53], [855, 47.72], [865, 47.82], [875, 47.82],
           [885, 47.73], [895, 47.54], [905, 47.7], [915, 47.74], [925, 47.71], [935, 47.6], [945, 47.57], [955, 47.68],
           [965, 47.68], [975, 47.41], [985, 47.36], [995, 47.01]]
      - label: "The published orbit"
        style: line
        points:
          [[5, 43.69], [15, 44.05], [25, 44.17], [35, 44.13], [45, 44.02], [55, 43.62], [65, 43.52], [75, 43.74],
           [85, 44.04], [95, 44.36], [105, 44.25], [115, 43.82], [125, 43.51], [135, 43.43], [145, 43.52], [155, 43.74],
           [165, 44.09], [175, 44.26], [185, 43.96], [195, 43.39], [205, 43.27], [215, 43.44], [225, 43.81], [235, 44.12],
           [245, 44.15], [255, 44.01], [265, 43.76], [275, 43.66], [285, 43.61], [295, 43.84], [305, 44.37], [315, 44.52],
           [325, 44.25], [335, 43.84], [345, 43.58], [355, 43.7], [365, 44.21], [375, 44.57], [385, 44.53], [395, 44.18],
           [405, 43.76], [415, 43.63], [425, 43.76], [435, 44.21], [445, 44.51], [455, 44.4], [465, 43.97], [475, 43.59],
           [485, 43.59], [495, 43.79], [505, 44.23], [515, 44.54], [525, 44.48], [535, 44.05], [545, 43.67], [555, 43.63],
           [565, 44.05], [575, 44.43], [585, 44.63], [595, 44.57], [605, 44.26], [615, 43.98], [625, 43.85], [635, 44.17],
           [645, 44.63], [655, 44.82], [665, 44.66], [675, 44.31], [685, 43.93], [695, 43.91], [705, 44.09], [715, 44.42],
           [725, 44.41], [745, 44.41], [755, 44.46], [765, 44.54], [785, 44.48], [795, 44.5], [805, 44.49], [815, 44.46],
           [825, 44.37], [845, 44.17], [855, 44.26], [865, 44.14], [875, 43.76], [885, 43.47], [895, 43.43], [905, 43.62],
           [915, 43.9], [925, 44.24], [935, 44.2], [945, 43.8], [955, 43.42], [965, 43.34], [975, 43.64], [985, 44.11],
           [995, 44.29]]
      - label: "Nearest of the 101 copies"
        style: line
        points:
          [[5, 43.36], [15, 43.26], [25, 43.06], [35, 42.87], [45, 42.8], [55, 42.63], [65, 42.12], [75, 41.89],
           [85, 41.9], [95, 42.15], [105, 42.43], [115, 42.27], [125, 41.87], [135, 41.77], [145, 41.82], [155, 42.01],
           [165, 41.61], [175, 41.55], [185, 41.61], [195, 41.98], [205, 42.17], [215, 42.15], [225, 41.7], [235, 41.61],
           [245, 41.67], [255, 42.02], [265, 42.32], [275, 41.91], [285, 41.7], [295, 41.71], [305, 41.91], [315, 41.89],
           [325, 41.97], [335, 41.73], [345, 41.72], [355, 41.94], [365, 42.33], [375, 41.91], [385, 41.63], [395, 41.6],
           [405, 41.8], [415, 42.18], [425, 42.07], [435, 41.58], [445, 41.52], [455, 41.57], [465, 41.88], [475, 42.12],
           [485, 41.69], [495, 41.41], [505, 41.4], [515, 41.65], [525, 41.55], [535, 41.57], [545, 41.43], [555, 41.32],
           [565, 41.36], [575, 41.59], [585, 41.59], [595, 41.89], [605, 41.75], [615, 41.7], [625, 41.7], [635, 41.69],
           [645, 41.73], [655, 41.73], [665, 41.81], [675, 41.69], [685, 41.69], [695, 41.78], [705, 41.41], [715, 41.41],
           [725, 41.48], [735, 41.51], [745, 41.62], [755, 41.75], [765, 41.61], [775, 41.59], [785, 41.65], [795, 41.91],
           [805, 41.88], [815, 41.58], [825, 41.53], [835, 41.55], [845, 41.43], [855, 41.42], [865, 41.27], [875, 41.2],
           [885, 41.08], [895, 41.16], [905, 40.81], [915, 40.57], [935, 40.59], [945, 40.61], [955, 40.48], [965, 40.19],
           [975, 40.06], [985, 40.06], [995, 40.3]]
      - label: "Neptune, average distance"
        style: line
        points:
          [[5, 30.1], [15, 30.12], [25, 30.1], [35, 30.11], [45, 30.11], [55, 30.1], [65, 30.13], [75, 30.09],
           [85, 30.13], [95, 30.1], [115, 30.12], [125, 30.1], [135, 30.12], [145, 30.12], [155, 30.11], [165, 30.12],
           [175, 30.1], [195, 30.12], [205, 30.1], [215, 30.12], [235, 30.1], [245, 30.12], [255, 30.09], [265, 30.11],
           [275, 30.11], [285, 30.1], [295, 30.13], [305, 30.11], [325, 30.11], [335, 30.1], [345, 30.13], [355, 30.1],
           [365, 30.12], [375, 30.12], [385, 30.09], [395, 30.12], [405, 30.1], [415, 30.12], [425, 30.11], [435, 30.11],
           [445, 30.12], [455, 30.11], [475, 30.11], [485, 30.12], [495, 30.1], [505, 30.12], [515, 30.09], [525, 30.12],
           [535, 30.09], [545, 30.13], [555, 30.1], [565, 30.11], [575, 30.1], [585, 30.12], [595, 30.1], [605, 30.12],
           [615, 30.11], [635, 30.11], [645, 30.1], [655, 30.12], [665, 30.11], [675, 30.13], [685, 30.1], [695, 30.12],
           [705, 30.09], [715, 30.13], [725, 30.09], [735, 30.13], [745, 30.1], [755, 30.11], [765, 30.09], [775, 30.11],
           [785, 30.11], [795, 30.12], [805, 30.11], [815, 30.13], [825, 30.09], [835, 30.11], [865, 30.11], [875, 30.1],
           [885, 30.12], [895, 30.09], [905, 30.13], [915, 30.09], [925, 30.13], [935, 30.09], [945, 30.12], [955, 30.09],
           [965, 30.12], [975, 30.1], [985, 30.13], [995, 30.12]]
---

## Result

@guillochon's orbit puts R1400-D031 on a 239 au path whose nearest point to the Sun is at 43 au. We asked whether such an orbit lasts. We followed it and 100 copies, shifted at random by its errors, for 1 billion years under the pull of the Sun and the four giant planets.

- **It lasts.** No copy is lost. The closest approach to the Sun stays between 40.1 and 48.1 au in all of them.
- **Its size changes little.** The semi-major axis moves by at most about 13 au. At the end, the middle two-thirds of the copies have changed by -1.1 to +3.0 au.
- **Its class depends on the definition.** Khain et al. (2020), for orbits this large, call it scattering if the semi-major axis changes by more than 3.75 per cent (9 au) in 100 million years. No copy does; the largest change is 4.9 au. By that test it is detached. Gladman et al. (2008) use 1.5 au in 10 million years. By that test 74 of 101 copies scatter, the published orbit among them (1.7 au).
- **Neptune can hold it for a time, but not for good.** In the first 100 million years, 27 copies are held for a time by a weak resonance with Neptune, mostly 67:3 or 45:2. Over the billion years at least 84 copies are, the published orbit among them (67:3, from about 720 to 840 million years). The longest stay is about 220 million years.

Twenty more copies, spread ten times wider in semi-major axis (2 au), agree: none is lost and none scatters by the first test, but 10 do by the second.

## Checks

The rules were written before any run. The same code lets the orbit of 2013 SY99 wander by hundreds of au and leaves that of 2012 VP113 in place, in line with Bannister et al. (2017). It keeps Pluto in its 3:2 resonance, and it scatters all 20 copies of D031 when we move its closest approach to 34 au.

## Caveats

- The orbit is chaotic. After a few million years each path, the published one included, is one possible history and not a prediction.
- One billion years is not the 4.6 billion of the Solar System.
- Passing stars, the Galaxy, small bodies and any undiscovered planet are left out. This says nothing about how D031 got its orbit.
- The parent page gives errors but not how they are linked, so the spread of the copies is our choice: 0.2 au in semi-major axis, as it advises.
- We counted the resonance stays after seeing the results. The rules covered only the first 10 million years and three resonances (2 copies held). The billion-year count rests on coarser samples than the first.
- One accuracy limit in the rules was missed: the planets' energy wobbles by up to 1.3 parts in a million, not 0.1. It does not drift.

Sources: Khain et al. 2020 (arXiv:2001.06060); Gladman et al. 2008 (The Solar System Beyond Neptune); Bannister et al. 2017 (arXiv:1704.01952).
