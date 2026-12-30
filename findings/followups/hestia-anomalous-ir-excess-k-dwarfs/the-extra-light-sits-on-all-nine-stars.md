---
parent: hestia-anomalous-ir-excess-k-dwarfs
id: the-extra-light-sits-on-all-nine-stars
title: "The extra infrared light sits on all nine stars; chance galaxies can't explain them as a group"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "We measured where the extra 12-micrometer light of the nine D1 stars sits: on the star, within 0.3 to 0.7 arcseconds. Galaxies bright enough to imitate it are rare that close. By our count at least seven of the nine excesses belong to their stars."
evidence:
  - label: The extra light
    value: "27 to 58 errors strong in WISE's 12-micrometer pictures of 2010, after the star's own share (8 to 35 in 100) is taken off"
  - label: The count
    value: "40 circles of 1 degree drawn by lot. Hotter excesses (color between 12 and 22 micrometers, W3-W4, below 1.8; the first five stars of the table): 2.0 such sources per square degree, 1.9 expected within 2 arcseconds, 0.23 within 0.70. Cooler ones (the last four): 4.4, 4.0 expected, 0.28 within 0.53"
  - label: The stars counted
    value: "All main-sequence stars at 100 to 300 parsecs down to G = 15.5, more than 20 degrees from the Milky Way's plane, also those without an excess: a bright galaxy would lift any of them into the list"
  - label: "Test: known dust disks"
    value: "Of 40 young stars in Upper Scorpius 30 came out on the star (at least 30 had to), 1 beside it, 8 unclear, 1 lost at its picture's edge. The tests, their marks and the split into two groups were fixed before we measured the nine. One line of the program was repaired after that, before any test star was measured"
  - label: "Test: made-up galaxies"
    value: "180 within 2 arcseconds of ordinary stars: 88 in 100 seen beside the star, 11 taken for on the star, nearly all of them set closer than 0.8 arcseconds"
  - label: "Test: Hephaistos D"
    value: "The 12-micrometer center (0.69 arcseconds east, 0.90 north, error 0.46, against the star's place of 2010) lies on the side of Webb's galaxy (0.21 east, 0.59 north in that year; Zackrisson and others 2026, arXiv 2607.09460), 1.2 errors from it. By its own limits the program answers 'can't tell' here, and not 'on the star'. Corrected: the first version compared our place of 2010 with the galaxy's place of 2025, and the star has moved in between"
  - label: Earlier work on these stars
    value: "Share of the 12-micrometer light that falls on the star. Ricardo Pinho's table (tractor_fstar_w3): 1.00 for Hestia-2, 0.998 for 1768914166695591296, 0.97 for 4404112795931977984, 0.96 for 1227155036451758208, 0.94 for 6308812594204740352. The D1 note's table (frac_W3_on_star): 1.03 to 1.18 for the nine, and 1 is all of it"
  - label: Earlier work on the method
    value: "Ren and others 2026 (arXiv 2607.03619) compared WISE's places with Gaia's for the Hephaistos stars before us, without taking the star's own light off. Counting over all stars follows Zackrisson and others 2026"
  - label: Measured again
    value: "Two other agents with programs of their own: 0.48 and 0.41 arcseconds for 4418985580479758976, 0.32 for Hestia-2, 0.34 for 4582145718700356096, 0.16 for 4404112795931977984. At most 0.11 arcseconds separate their places from ours (again.csv)"
  - label: Data
    value: "WISE Atlas pictures and AllWISE catalog (NASA, JPL-Caltech, UCLA), Gaia DR3 (ESA, DPAC), disk stars from Luhman and Mamajek 2012"
reproduce:
  command: python3 findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/recount.py
  data_inputs: "The attached tables are enough. They were made from public WISE and Gaia data"
  files:
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/chart.csv
      label: The numbers in the chart
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/recount.py
      label: Counts the numbers of this follow-up again (plain Python, no packages)
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/centers.csv
      label: "The nine stars: place of the extra light, error, limit"
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/centers.py
      label: Makes that table from the two below (numpy, scipy)
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/pictures.csv
      label: "WISE at 12 micrometers around the nine stars, pixel by pixel"
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/stars.csv
      label: "The star's place in each piece and the shift of the picture"
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/make_pictures.py
      label: Makes those two from the public WISE pictures and Gaia
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/stars-list.csv
      label: "The nine stars: places and AllWISE magnitudes"
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/circles.csv
      label: Sources and stars in 40 circles by lot and around the nine
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/make_circles.py
      label: Makes that table from AllWISE and Gaia
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/made-up.csv
      label: The 180 made-up galaxies
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/made_up.py
      label: Makes that table
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/again.csv
      label: "Four of the nine, measured by two other agents"
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/disks.csv
      label: The stars with known dust disks
    - path: findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/hephaistos.csv
      label: The seven Hephaistos stars, measured the same way
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hestia-anomalous-ir-excess-k-dwarfs/code/the-extra-light-sits-on-all-nine-stars/chart.csv", "x": "magnitude_of_extra_light", "y": ["distance", "farthest"], "line": ["could_hide"], "err": "error"}
    mode: "scatter"
    x_label: "Brightness of the extra light at 12 micrometers (magnitude; left is brighter)"
    y_label: "Arcseconds from the star"
    series:
      - label: "Measured distance from the star"
        style: points
        points:
          [[7.44, 0.14, 0.13], [8.2, 0.01, 0.15], [8.43, 0.22, 0.15], [8.45, 0.06, 0.12], [8.57, 0.1, 0.14], [8.91, 0.21, 0.18], [9.3, 0.17, 0.13], [9.39, 0.28, 0.18],
           [9.53, 0.44, 0.17]]
      - label: "Farthest the light can be (95 of 100)"
        style: points
        points:
          [[7.44, 0.33], [8.2, 0.38], [8.43, 0.43], [8.45, 0.3], [8.57, 0.36], [8.91, 0.46], [9.3, 0.35], [9.39, 0.53],
           [9.53, 0.7]]
      - label: "How far out a galaxy could hide (D1 note)"
        style: line
        points:
          [[7.44, 2], [9.53, 2]]
---

## What holds

**All nine excesses** of the [D1 note](https://skydex.org/hestia-anomalous-ir-excess-k-dwarfs#followup-d1-sed-screen) and its [correction](https://skydex.org/hestia-anomalous-ir-excess-k-dwarfs#followup-d1-correction). An excess is infrared light beyond what the star itself should give. With the star's own light taken off, a clear spot remains in WISE's 12-micrometer pictures of all nine. Dust, first on the note's list of causes, stays the likeliest.

## What we add

**A galaxy behind the star, second on that list, can't explain the nine as a group.** The note says that 0.7% of stars have a galaxy within 2 arcseconds, "enough to account for the 8 survivors on its own". By number alone that holds. The place of the light speaks against it.

**1. The number.** The 0.7% counts every galaxy that Legacy DR10 shows at 12 micrometers, about 7,300 per square degree. Sources as bright and as red as the extra light are far rarer, 2 to 4. Still, about 6 of 945,000 ordinary stars as near and as bright as the nine (down to G = 15.5) would have one within 2 arcseconds.

**2. The place.** We measured the middle of the extra light against Gaia's place of the star (arcseconds):

| Gaia DR3 | Distance | Error | At most |
|---|--:|--:|--:|
| 3258544344053011584 | 0.01 | 0.15 | 0.38 |
| 6308812594204740352 | 0.10 | 0.14 | 0.36 |
| 5628404318169472 (Hestia-2) | 0.21 | 0.18 | 0.46 |
| 1768914166695591296 | 0.22 | 0.15 | 0.43 |
| 4418985580479758976 | 0.44 | 0.17 | 0.70 |
| 1281536228726977024 | 0.06 | 0.12 | 0.30 |
| 4404112795931977984 | 0.14 | 0.13 | 0.33 |
| 1227155036451758208 | 0.17 | 0.13 | 0.35 |
| 4582145718700356096 | 0.28 | 0.18 | 0.53 |

"At most": light from farther out would look this close in fewer than 5 of 100 cases.

That near, we expect only about 0.5 such galaxies behind all 945,000 stars. Three or more would come up in 1 to 2 of 100 cases. **So by our count at least seven of the nine excesses belong to their stars.** Our plan had judged hotter and cooler excesses apart; the sum over all nine came later.

## What was known before

- The D1 note's table gives the 12-micrometer light to the star in all nine cases. [Ricardo Pinho's scorecard](https://skydex.org/technosignature-claims-scorecard-2026) of December 13 does so for five (94 to 100%, [table](https://github.com/rpinho/technosignature-claims-scorecard-2026/blob/main/out/posthoc.csv)). Both divide it among listed sources, so a galaxy too close to be listed stays hidden. The galaxy that the scorecard flags 2.8 arcseconds from 1768914166695591296 isn't the source.
- Three pages of single stars give a center, 0.2 to 0.6 arcseconds from the star: [6308812594204740352](https://skydex.org/gaia-dr4-6308812594204740352), [4404112795931977984](https://skydex.org/gaia-dr4-4404112795931977984) and [1227155036451758208](https://skydex.org/elg-4-j141635). The first, the third and [1768914166695591296](https://skydex.org/gaia-dr4-1768914166695591296) also count bright red sources nearby, each for its own star.

**Our part:** all nine measured in one way, with errors and limits, and one count over all stars that could have made the list.

## What we can't show

- One of the nine can still be a chance galaxy (4 in 10). 4418985580479758976 is the least clear.
- Anything about Hestia-1, which isn't among the nine.
- What the extra light is. A close companion, or anything else that near, would look the same.
- Visible neighbors had been sorted out beforehand. So "on the star" counts only together with the number of galaxies.

Made with AI agents. No journal has reviewed it.
