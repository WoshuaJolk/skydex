---
parent: gaia-dr4-5703765158055858944-dark-companion
id: distance-from-real-stars
title: "Black hole candidate holds up: real stars of the same colour put it far enough away for a dark companion of about 7 Suns"
kind: follow-up
author: "Cătălin (@carpati360), with Claude (Anthropic)"
date: 2026-12-30
summary: "Separate code on Gaia's raw positions finds the same orbit. Its distance, now taken from about 3,000 real stars instead of models, gives a dark companion of 7.2 Suns (5.2 to 10.1). Only a metal-poor star with an unrelated neighbour would leave good room for less than 3."
evidence:
  - label: "Orbit, Gaia and the entry's image positions"
    value: "7.6 years, e 0.60; chi2 957 without an orbit, 328 with it, for 357 values (entry: 7.6 years, e 0.60)"
  - label: "Dark companion, distance from real stars of the same colour"
    value: "7.2 Suns; 5.2 to 10.1 (68%), 3.7 to 15 (95%); 0.7% chance below 3 (entry, from models: 5.5, 3.9 to 7.8)"
  - label: "Dark companion, adding the distance of the neighbour star"
    value: "7.5 Suns; 6.0 to 9.7 (68%), 4.9 to 12.6 (95%) (entry: 6.9, 5.5 to 8.9)"
  - label: "Dark companion, positions only"
    value: "4.1 Suns; 2.8 to 6.7 (68%); 21% chance below 3"
  - label: "If the star is a metal-poor dwarf"
    value: "3.4 Suns; 2.6 to 4.6 (68%); 32% chance below 3"
  - label: "Same-colour stars faint enough for a 2-Sun companion"
    value: "16 of 2,992, or 1 of 2,907 with the best distances"
  - label: "One / two / three ordinary stars instead"
    value: "chi2 worse by at least 103 / 33 / 14, their own light included"
reproduce:
  command: cd findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars && python3 audit.py
  files:
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/chart.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/audit.py
      label: The whole analysis (numpy, scipy, pandas; about 12 minutes)
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/fetch_gaia.py
      label: Makes the tables from the Gaia archive (needs astropy)
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/gaia_passes.csv
      label: 79 Gaia DR4 passes, from the raw readings
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/same_colour_stars.csv
      label: Gaia DR4 stars of the same colour within 4 degrees
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/stars_with_similar_motion.csv
      label: Field stars that move like the neighbour
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/close_pairs.csv
      label: Close pairs of field stars
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/orbit.json
      label: "Output: The orbit and its tests"
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/distance.json
      label: "Output: Distance from real stars, and the neighbour"
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/mass.json
      label: "Output: Mass of the companion, and ordinary stars instead"
    - path: findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/planted.json
      label: "Output: Test with planted companions"
  data_inputs: "Gaia DR4 epoch astrometry and gaiadr4.gaia_source; image positions measured by the author of the entry (findings/code/gaia-dr4-5703765158055858944-dark-companion/ground_positions.csv)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-5703765158055858944-dark-companion/code/distance-from-real-stars/chart.csv", "x": "mass", "line": ["positions_only", "brightness", "both", "metal_poor_dwarf"], "log": "x"}
    mode: "scatter"
    x_label: "Mass of the dark companion (Suns)"
    y_label: "Chance that it is lighter (%)"
    x_log: true
    highlight_x: [1.0, 3.0]
    series:
      - label: "Positions only"
        style: line
        points:
          [[1, 0], [1.413, 0.04], [1.68, 0.3], [1.78, 0.57], [1.885, 1.01], [1.997, 1.76], [2.116, 2.84], [2.241, 4.22],
           [2.374, 6.47], [2.515, 9.08], [2.664, 12.5], [2.823, 16.29], [2.99, 20.62], [3.355, 30.44], [3.766, 41.66], [3.989, 46.91],
           [4.226, 51.97], [4.476, 57.36], [4.742, 62.53], [5.322, 71.69], [5.637, 75.39], [5.972, 78.76], [6.326, 81.66], [6.702, 84.28],
           [7.099, 86.34], [7.521, 88.62], [7.967, 90.48], [8.44, 91.95], [8.941, 93.1], [9.471, 94.16], [10.033, 95.06], [10.629, 95.89],
           [11.259, 96.55], [11.927, 97.12], [12.635, 97.5], [13.385, 98.01], [15.021, 98.66], [17.857, 99.21], [20.039, 99.32], [22.488, 99.55],
           [26.733, 99.63], [30, 99.77]]
      - label: "Distance from real stars of the same colour"
        style: line
        points:
          [[1, 0], [2.116, 0.05], [2.515, 0.21], [2.823, 0.45], [3.168, 0.93], [3.355, 1.3], [3.555, 1.85], [3.766, 2.6],
           [3.989, 3.54], [4.226, 5], [4.476, 7.1], [4.742, 10.13], [5.024, 13.51], [5.637, 23.59], [6.326, 35.34], [6.702, 42.19],
           [7.099, 48.69], [7.521, 56.56], [7.967, 63.88], [8.44, 69.75], [9.471, 79.34], [10.033, 83.37], [10.629, 87.05], [11.259, 89.91],
           [11.927, 92.22], [12.635, 93.72], [13.385, 95.46], [15.021, 97.56], [16.856, 98.58], [17.857, 98.96], [20.039, 99.21], [22.488, 99.58],
           [30, 99.85]]
      - label: "Real stars and the neighbour"
        style: line
        points:
          [[1, 0], [3.168, 0], [3.766, 0.04], [3.989, 0.12], [4.226, 0.38], [4.476, 0.84], [4.742, 1.93], [5.024, 3.32],
           [5.322, 6.55], [5.637, 10.31], [5.972, 15.84], [6.326, 21.75], [6.702, 30.05], [7.099, 38.86], [7.521, 49.87], [7.967, 59.87],
           [8.44, 68.28], [8.941, 75.17], [9.471, 81.76], [10.033, 86.98], [10.629, 91.24], [11.259, 94.3], [11.927, 96.27], [12.635, 97.54],
           [13.385, 98.42], [15.021, 99.55], [17.857, 99.94], [30, 100]]
      - label: "If the star is a metal-poor dwarf"
        style: line
        points:
          [[1, 0], [1.497, 0.04], [1.68, 0.15], [1.78, 0.36], [1.885, 0.75], [1.997, 1.55], [2.116, 2.84], [2.241, 4.68],
           [2.374, 8.01], [2.515, 12.07], [2.664, 17.7], [2.823, 24.01], [2.99, 31.24], [3.168, 39.47], [3.355, 47.25], [3.555, 55.89],
           [3.766, 63.83], [3.989, 70.83], [4.226, 76.78], [4.476, 82.4], [4.742, 86.94], [5.024, 90.53], [5.322, 93.36], [5.637, 95.32],
           [5.972, 96.83], [6.326, 97.89], [6.702, 98.62], [7.521, 99.42], [7.967, 99.62], [8.941, 99.86], [11.259, 99.99], [30, 100]]
---

## What this adds

Tharindu Jayasinghe (@tjayasinghe) found this star and measured its place in the Pan-STARRS1 and DECam images. We reduced the Gaia positions again from the raw readings and wrote our own fit. For the images we use his positions and his error estimates; we did not measure them again.

The mass depends mostly on the distance. The entry takes it from the star's spectrum, colours and model stars. We take it from real stars instead.

## The orbit is the same

- **Same answer.** All data give 7.6 years, e 0.60 and 2.45 mas, as in the entry. In 300 scrambled versions of the Gaia data the best chi2 is 383, against 73 for the real data on the same grid.
- **The images fix the period.** Gaia alone allows 6 years as well as 50. With the images, 10 years is worse than 7.4 by 11 in chi2.
- **Bad readings.** We leave out the same two Gaia passes as the entry. Leaving out none, two others, or four, changes the masses below by 11% or less when a distance is used.

## How far is it?

**From its brightness.** We took the 2,992 Gaia stars within 4 degrees that have the same colour, lie 0.8 to 1.25 kpc away behind the same dust, and have good distances. They show how bright such a star really is. With the thinning of the Galaxy along this direction, the star's parallax should be 0.30 mas (0.24 to 0.35). We used no models of stars, no spectrum and no motion. Dust or colour off by 0.03 magnitudes moves this to 0.28 or 0.33.

The orbit itself asks for 0.46 ± 0.08, which is 1.7 sigma higher. Both are used together below.

**How faint would it have to be?** A companion of 2 Suns needs a parallax near 0.56. The star would then be 1.3 magnitudes fainter than normal for its colour. Only 16 of the 2,992 stars are that faint, and 1 of the 2,907 with the best distances.

**From the star next to it.** The star 8.8 arcseconds away differs in motion from the centre of the orbit by 0.19 mas/yr (chi2 3.7 for two values). An unrelated star would match this well in about 1 case in 1,500 (1 in 2,000 if its parallax must fit too). Among similar pairs in the field, 63 to 86% are real, depending on how closely they must match. The entry gives 67 to 93%.

## Mass of the dark companion

The chart shows the chance that the companion is lighter than a given mass. The shaded part is below 3 Suns, where it need not be a black hole.

| Distance from | Mass (68%) | 95% | Below 3 Suns | Below 3 Suns, if heavier ones are 100 times rarer |
| --- | --- | --- | --- | --- |
| Positions only | 4.1 (2.8 to 6.7) | 2.1 to 12.6 | 21% | 96% |
| Real stars of the same colour | 7.2 (5.2 to 10.1) | 3.7 to 15 | 0.7% | 40% |
| Neighbour | 7.0 (5.4 to 9.2) | 4.4 to 12.4 | under 0.1% | 0.8% |
| Both | 7.5 (6.0 to 9.7) | 4.9 to 12.6 | under 0.1% | under 0.1% |
| Metal-poor dwarf, no neighbour | 3.4 (2.6 to 4.6) | 2.1 to 6.2 | 32% | 98% |

- **The distance decides.** The positions alone do not show a black hole. If companions are also weighted by how common each mass is, as the entry does, its results file gives only 2.0 Suns for the positions alone. The page does not mention this. Once a distance is added, those weights hardly matter.
- **The last column is an extreme test**, not a measured rate. It shows that the neighbour matters: without it, the answer depends on how rare black holes are.
- **The weak point is a metal-poor star.** Such dwarfs are fainter at the same colour, so the star would be nearer and the companion lighter. Its motion looks like that of a normal disc star, but nobody has measured its metals.
- **Parts of the data agree.** Odd or even Gaia passes, Pan-STARRS1 or DECam alone, or no passes near closest approach give 6.9 to 9.7 Suns with the brightness distance.
- **Not ordinary stars.** One, two or three stars no heavier than the visible one fit the positions worse by at least 103, 33 and 14 in chi2, for light that grows as mass to the 4th up to the 8th power.
- **Test with planted companions.** We planted dark companions of known mass in simulated data, 60 each, with the brightness distance. Those of 1.4 and 2 Suns never came out as heavy as this one. At 3 Suns 3 did, at 7 Suns 29.

## Limits

- The visible star is taken as 0.8 Suns. With 0.7 or 0.95 the masses change by 1 to 6%.
- The upper limit is soft, above all without the neighbour.
- We did not show that the two stars are bound. If they are a pair, the black hole must have formed almost without a kick, as the entry says.
- Two other AI models worked blind on anonymous copies of the same tables, with their own code. They found the same orbit and 6.2 and 7.2 Suns with the brightness distance, 7.4 and 7.6 with both distances. They also showed us that poor distances had made our count of faint stars too high, and that our first metal-poor test was too mild. Both are corrected here. They have not checked this final version, and no outside astronomer has.

## Next steps

- **One spectrum of the star** would measure its metals and close the main way out.
- **Its speed** should change by several km/s within a year or two, as the entry predicts. The same speed for the neighbour would confirm the pair.
