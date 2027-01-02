---
parent: tic-198487336-eclipsing-binary
id: a-third-body-bends-its-path
title: "TIC 198487336: the orbit holds, and a third body bends its path"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-02
summary: "The pair and its 2.497-day orbit hold. Gaia DR4 shows that a third body bends its path, on an orbit of at least 4.7 years seen nearly edge-on. The eclipse clock also bends by 2 minutes, but we could not prove that the same body causes it."
reproduce:
  command: cd findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/chart.csv
      label: The numbers in the chart
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/get.sh
      label: "Fetches TESS cutouts"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/tap.py
      label: "Gaia archive query"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/nbget.py
      label: "Fetches neighbour stars"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/acc.csv
      label: "Curved path listed in Gaia DR4"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/stars.py
      label: "The star and ten neighbour pairs"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/sunclock.py
      label: "TESS clock"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/lcs.py
      label: "Light curves and eclipse times"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/lcs.txt
      label: "Output"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/depth.py
      label: "Even and odd eclipses"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/depth.txt
      label: "Output"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/clock.py
      label: "Bend of the eclipse clock"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/clock.txt
      label: "Output"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/rv.py
      label: "Gaia speeds"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/rv.txt
      label: "Output"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/ap.py
      label: "Reads Gaia passes"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/outer.py
      label: "Orbit tools"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/nbl.py
      label: "Curved paths, star and neighbours"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/nbl.txt
      label: "Output"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/gaia.py
      label: "Orbits allowed by Gaia alone"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/gaia.txt
      label: "Output"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/long.py
      label: "Common orbit of positions and eclipse times"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/long.txt
      label: "Output"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/size.py
      label: "Common orbit with other sizes"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/size.txt
      label: "Output"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/draw.py
      label: "Random bends and upside-down times"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/draw.txt
      label: "Output"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/lines.py
      label: "Chart"
    - path: findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/lines.txt
      label: "Output"
  data_inputs: "TESS full-frame cutouts of TIC 198487336 (sectors 15, 20, 40, 41, 47, 48, 74, 75) and ten neighbour pairs (MAST); Gaia DR4 single-pass positions and speeds, 64 neighbour stars, table of curved paths (ESA)"
evidence:
  - label: "Even and odd main eclipses"
    value: "11.25 +- 0.05% and 11.27 +- 0.04%; the orbit is 2.497 days, not twice that"
  - label: "Swing in Gaia speeds"
    value: "68 +- 3 km/s (finding: 66 +- 3)"
  - label: "Gain of a curved path in Gaia"
    value: "186; best of 64 neighbour stars 14"
  - label: "Period of the third body"
    value: "at least about 1,700 days"
  - label: "Tilt of its orbit"
    value: "89 to 98 degrees"
  - label: "Bend of the eclipse clock"
    value: "about 2 minutes to each side, 2019 to 2024"
  - label: "Is the bend due to the third body?"
    value: "not proven: 45 of 45 random bends fit a common orbit as well"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/tic-198487336-eclipsing-binary/code/a-third-body-bends-its-path/chart.csv", "x": "x", "y": ["s2", "s3"], "line": ["s1"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "Minutes late"
    series:
      - label: "Main eclipses"
        style: points
        points:
          [[2019.661, -1.476], [2020.023, -1.997], [2021.524, 1.674], [2021.602, 1.781], [2022.043, 1.405], [2022.118, 1.001], [2024.044, -1.3], [2024.123, -1.588]]
      - label: "Second eclipses (errors 0.8 min)"
        style: points
        points:
          [[2019.664, -2.513], [2020.019, -0.267], [2021.527, 1.209], [2021.602, 0.165], [2022.04, 1.595], [2022.122, 1.02], [2024.052, -1.024], [2024.127, -0.63]]
      - label: "Plain bend"
        style: line
        points:
          [[2019.54, -2.445], [2019.6, -2.258], [2019.719, -1.898], [2019.838, -1.556], [2019.898, -1.392], [2020.017, -1.078], [2020.136, -0.782], [2020.196, -0.641],
           [2020.256, -0.505], [2020.315, -0.373], [2020.375, -0.246], [2020.494, -0.006], [2020.613, 0.216], [2020.673, 0.32], [2020.792, 0.514], [2020.911, 0.69],
           [2020.971, 0.77], [2021.031, 0.847], [2021.09, 0.918], [2021.209, 1.048], [2021.269, 1.106], [2021.388, 1.208], [2021.448, 1.252], [2021.507, 1.291],
           [2021.567, 1.326], [2021.627, 1.356], [2021.686, 1.381], [2021.746, 1.402], [2021.806, 1.419], [2021.865, 1.43], [2021.925, 1.437], [2021.984, 1.44],
           [2022.044, 1.438], [2022.104, 1.431], [2022.163, 1.419], [2022.223, 1.403], [2022.282, 1.383], [2022.342, 1.358], [2022.402, 1.328], [2022.461, 1.293],
           [2022.521, 1.254], [2022.58, 1.211], [2022.64, 1.162], [2022.7, 1.109], [2022.759, 1.052], [2022.819, 0.99], [2022.938, 0.852], [2022.998, 0.776],
           [2023.057, 0.695], [2023.117, 0.61], [2023.177, 0.52], [2023.296, 0.326], [2023.355, 0.223], [2023.415, 0.114], [2023.475, 0.001], [2023.594, -0.238],
           [2023.653, -0.365], [2023.713, -0.496], [2023.773, -0.632], [2023.892, -0.918], [2023.951, -1.068], [2024.011, -1.222], [2024.071, -1.381], [2024.19, -1.713],
           [2024.249, -1.886]]
---

## Findings

**The finding holds: the pair is real and its orbit takes 2.497 days. We add a third body. Gaia DR4 lists a curved path for this star, which the finding does not mention, and Gaia's single passes confirm it. The eclipse clock also bends, but we could not prove that the two belong together.**

**1. The short orbit is right.** If the true orbit were twice as long, eclipses next to each other could differ. They do not:

| | Even eclipses | Odd eclipses |
|---|---|---|
| Main, light lost | 11.25 ± 0.05% | 11.27 ± 0.04% |
| Second, light lost | 1.69 ± 0.03% | 1.71 ± 0.03% |

Gaia's own speeds for 42 visits give a swing of 68 ± 3 km/s on this orbit. The finding measured 66 ± 3 from the spectra.

**2. Something else pulls on the pair.** The finding checked Gaia's table of two-body orbits. The star stands in another table, for curved paths (significance 26). We looked at the 85 single passes ourselves. A straight path leaves 0.089 mas of unexplained scatter. A curved one leaves none, and the fit improves by 186 (in −2 ln likelihood). Among 64 ordinary stars nearby the best gain is 14.

**3. What Gaia alone says about the third body.**

| | |
|---|---|
| Period | at least about 1,700 days (4.7 years); no upper limit |
| Tilt of its orbit | 89 to 98 degrees, for periods from 1,700 to 20,000 days |
| Mass, if it gives no light | at least about 0.05 suns; more for long periods |

So the outer orbit is seen nearly edge-on, like the pair itself. A third star that gives light would be heavier than this limit.

**4. The eclipse clock bends.** From 2019 to 2024 the main eclipses move from 2 minutes early to 1.8 minutes late and back to 1.6 minutes early (chart). A steady clock misses the times badly (chi-squared 528 for 13). A simple bend brings this to 50. The second eclipses, much weaker, follow the same curve on their own (chi-squared 5 for 7, against 18 for 6 with a steady clock).

## A test that failed

We first fitted one outer orbit to the positions and the eclipse times together. It fits very well: 92 for 101 data points, with a dark star of about 0.13 to 0.16 suns on an orbit of 7 to 8 years. **This looked like a proof, but it is not:**

- We replaced the eclipse times by random bends. All 45 fitted as well.
- The eclipse times turned upside down fit equally well. This alone says nothing, because positions on the sky cannot tell near from far.
- The size seen by Gaia may be 0.1 to 5 times the size seen in the eclipses. The fit stays good.

The reason is simple. Gaia watched from 2014 to 2019, TESS from 2019 to 2024, and an orbit of free shape can join almost any two curves. We therefore give no orbit and no mass from this fit.

## Controls

- **TESS clock.** We timed ten neighbour pairs in the same sectors. Two had no usable period. Two of the others are steady, within 0.1 and 0.3 minutes, so the clock of TESS is not to blame.
- **Bends are common.** The other six wander by 0.6 to 3.4 minutes. Most are close pairs with periods around or below one day, where star spots and gas can shift eclipses. A bend alone is therefore weak evidence for a third star.

## Tests that did not settle anything

- **Gaia's speeds.** They scatter by about 12 km/s more than their errors. The second star's faint lines may disturb them. A steady drift of −10 ± 4 km/s per 1,000 days is only a hint.
- **Steady change of the period.** A plain bend may also mean a slowly shrinking orbit of the pair. More years are needed to tell.

## Limits

- Limits on period and mass come from single passes with an assumed extra scatter of 0.01 mas and a pair of 1.5 to 2.1 suns. The pair has not been weighed.
- For periods near the lower limit the orbit must be oval (0.5 to 0.6).
- Our program left out sector 14, as the finding did.
- One web search found no earlier report of a third body here.

## Next steps

- Time a few main eclipses each year. If a third star causes the bend, the clock must turn back. A bend that goes on means something else.
- Gaia's full ten years will cover much more of the outer orbit.

## Correction

- 2 January 2027: the first version listed the upside-down test as if it counted against the common orbit. It always gives the same fit, so it is no test. The random bends are, and the conclusion stays.
