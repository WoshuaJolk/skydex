---
parent: gaia-dr4-277802646532785920
id: weight-limit-and-speed-test
title: "Black hole candidate Gaia DR4 277802646532785920: at least 2.6 Suns, and the planned 2027 speed cannot decide"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "My own fit of the entry's data gives an unseen side of at least 2.6 Suns (95%) or 1.7 (99.7%). A black hole is possible but not proven. The planned speed test for 2027 fails: 3 Suns fits any speed from -30.5 to -25 km/s. Gaia passes up to 2025 would decide."
reproduce:
  command: cd findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test && python3 fit.py && python3 runs.py speed && python3 more.py speed && python3 orbits.py && python3 future.py 3.0 && python3 future.py 10.5
  files:
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/fit.py
      label: "Orbit fit of the passes and speeds for each weight"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/fit.txt
      label: "Output of fit.py"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/runs.py
      label: "Assumptions, best orbits, simulations"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/assumptions.txt
      label: "Output of runs.py var a and b"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/best_orbits.txt
      label: "Output of runs.py speed"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/best.json
      label: "Best orbit for each weight"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/simulation.txt
      label: "Output of runs.py sim"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/more.py
      label: "APOGEE tests and allowed speeds in 2027"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/apogee.txt
      label: "Output of more.py apo a and b"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/speed.txt
      label: "Output of more.py speed"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/speed2.json
      label: "Allowed speeds, all numbers"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/orbits.py
      label: "Orbits that reach a chosen speed in 2027"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/orbits.txt
      label: "Output of orbits.py"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/future.py
      label: "Which future data would decide"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/future.txt
      label: "Output of future.py"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/uc4.csv
      label: "UCAC4 row of the star"
    - path: findings/followups/gaia-dr4-277802646532785920/code/weight-limit-and-speed-test/plot.json
      label: "Plot data"
  data_inputs: "epoch_al.csv and epoch_rv.csv of the entry (55 Gaia DR4 passes, 31 speeds from Gaia, APOGEE and LAMOST); UCAC4 position"
plot:
  mode: scatter
  x_label: "Speed of the giant in 2027.0 (km/s)"
  y_label: "Cost of this speed in chi2 (0 = best fit of all)"
  series:
    - label: "Unseen side of 3.0 Suns"
      color: "#9ca3af"
      style: line
      points:
        - [-31.0, 12.31]
        - [-30.75, 8.1]
        - [-30.5, 4.47]
        - [-30.25, 3.43]
        - [-30.0, 3.04]
        - [-29.75, 2.79]
        - [-29.5, 2.65]
        - [-29.25, 2.58]
        - [-29.0, 2.57]
        - [-28.75, 2.6]
        - [-28.5, 2.66]
        - [-28.25, 2.74]
        - [-28.0, 2.83]
        - [-27.75, 2.94]
        - [-27.5, 3.05]
        - [-27.25, 3.17]
        - [-27.0, 3.29]
        - [-26.75, 3.41]
        - [-26.5, 3.53]
        - [-26.25, 3.64]
        - [-26.0, 3.76]
        - [-25.75, 3.88]
        - [-25.5, 3.99]
        - [-25.25, 4.1]
    - label: "Unseen side of 6.0 Suns"
      color: "#f59e0b"
      style: line
      points:
        - [-31.0, 18.05]
        - [-30.75, 13.23]
        - [-30.5, 9.11]
        - [-30.25, 5.75]
        - [-30.0, 3.07]
        - [-29.75, 1.01]
        - [-29.5, 0.0]
        - [-29.25, 0.7]
        - [-29.0, 0.39]
        - [-28.75, 0.22]
        - [-28.5, 0.22]
        - [-28.25, 0.36]
        - [-28.0, 0.52]
        - [-27.75, 0.67]
        - [-27.5, 0.84]
        - [-27.25, 1.0]
        - [-27.0, 1.17]
        - [-26.75, 1.33]
        - [-26.5, 1.49]
        - [-26.25, 1.65]
        - [-26.0, 1.8]
        - [-25.75, 1.95]
        - [-25.5, 2.1]
        - [-25.25, 2.24]
        - [-25.0, 2.38]
    - label: "Unseen side of 8.5 Suns"
      color: "#dc2626"
      style: line
      points:
        - [-31.0, 20.9]
        - [-30.75, 16.13]
        - [-30.5, 11.93]
        - [-30.25, 8.32]
        - [-30.0, 5.31]
        - [-29.75, 2.93]
        - [-29.5, 1.23]
        - [-29.25, 0.07]
        - [-29.0, 0.38]
        - [-28.75, 0.29]
        - [-28.5, 0.3]
        - [-28.25, 0.48]
        - [-28.0, 0.71]
        - [-27.75, 0.98]
        - [-27.5, 1.25]
        - [-27.25, 1.53]
        - [-27.0, 1.81]
        - [-26.75, 2.08]
        - [-26.5, 2.36]
        - [-26.25, 2.66]
        - [-26.0, 2.9]
        - [-25.75, 3.16]
        - [-25.5, 3.42]
        - [-25.25, 3.67]
        - [-25.0, 3.91]
evidence:
  - label: "Weight of the unseen side"
    value: "At least 2.6 Suns (95%), 1.7 (99.7%); entry: 3.14 (95%)"
  - label: "Cost of 3.0 Suns, in chi2"
    value: "2.9 (0 is the best fit, at 6 to 10 Suns)"
  - label: "2027.0 speed allowed for 3.0 Suns"
    value: "-30.5 to -25.0 km/s, chi2 changes by about 2 at most"
  - label: "Forecasts in the entry"
    value: "-26.4 km/s (black hole), -29.0 km/s (3.0 Suns)"
  - label: "Yearly speeds from 2027 to 2030"
    value: "3.0 Suns still costs only 2.7 to 4.8"
  - label: "Gaia passes up to 2025 instead"
    value: "The wrong weight costs 11 or more"
---

The entry says that a red giant circles an unseen side of 10.6 Suns: a black hole and a hidden A star of 1.6 Suns. It also says that a system of 3.0 Suns without a black hole is not excluded. One speed in 2027 should settle it. I fitted the entry's own data with my own program to test the weight and this plan.

## Findings

**The lower limit drops.** I fitted one orbit to the 55 Gaia passes and 31 speeds, for each weight from 0.6 to 45 Suns. I took 2.0 Suns for the giant, as the entry does. Gaia parallaxes have a small known offset. Gaia DR4 lists -0.059 mas for this star, on a parallax of 0.733 mas. I corrected for it.

| Weight of the unseen side (Suns) | Cost in chi2 |
|---|---|
| 1.75 | 8.4 |
| 2.5 | 4.3 |
| 3.0 | 2.9 |
| 4.5 | 0.9 |
| 6.0 | 0.2 |
| 8.5 | 0 |
| 12 | 0.5 |
| 28 | 3.7 |

The usual limits are a cost of 3.84 (95%) and 8.8 (99.7%). So the unseen side has at least 2.6 Suns (95%) or 1.7 Suns (99.7%). The entry has 3.14 (95%). With the raw parallax I get 3.4 and 2.1. So the entry most likely left the offset out, and its limit is too high.

**There is no measured value, only a lower limit.** From 4.5 to 18 Suns the cost changes by less than 2. The value of 10.6 comes from the data together with the starting assumptions of the entry's method. My fit allows up to about 29 Suns (95%).

**The planned speed test cannot decide.** The entry compares its black hole orbit (-26.4 km/s in 2027.0) with one orbit of 3.0 Suns (-29.0 km/s). But many orbits of 3.0 Suns fit. I forced the fit to reach each speed in 2027.0:

| Speed in 2027.0 (km/s) | Cost with 3.0 Suns | Cost with 8.5 Suns | Difference |
|---|---|---|---|
| -29.0 | 2.6 | 0.4 | 2.2 |
| -28.0 | 2.8 | 0.7 | 2.1 |
| -27.0 | 3.3 | 1.8 | 1.5 |
| -26.5 | 3.5 | 2.4 | 1.1 |
| -25.5 | 4.0 | 3.4 | 0.6 |

The difference stays small, and it even shrinks toward the black hole forecast. So a speed of -26.4 km/s would not prove a black hole, and -29.0 would not exclude one. An example with 3.0 Suns: a period of 29 years and an eccentricity of 0.08 give -26.5 km/s in 2027.0. This is an ordinary orbit, and its chi2 is 77.7 for 86 measurements.

**More Gaia passes would decide.** I added made-up future data to the real data. They came from an orbit of 3.0 Suns, then from one of 10.5 Suns. Then I fitted all weights again.

| Added data | True 3.0: cost of 8.5 Suns | True 3.0: cost of 3.0 | True 10.5: cost of 3.0 Suns |
|---|---|---|---|
| One speed in 2027 | 0.2 | 2.6 | 2.2 |
| Speeds in 2027 and 2028 | 0.2 | 2.6 | 2.6 |
| Four speeds, 2027 to 2030 | 0.0 | 2.7 | 4.8 |
| Gaia passes up to 2025 | 30 | 0.5 | 11 |
| Gaia passes up to 2025 and one speed in 2027 | 57 | 0 | 155 |

If the true weight is 3.0 Suns, four years of speeds would still slightly prefer a black hole. With Gaia passes up to 2025, the wrong answer is clearly worse in both cases. Then one speed in 2027 helps a lot.

## Controls

- **Other assumptions.** The table shows the lower limits in Suns.

| Change | 95% | 99.7% |
|---|---|---|
| Giant of 1.2 Suns | 2.1 | 1.3 |
| Giant of 1.6 Suns | 2.4 | 1.5 |
| Giant of 2.4 Suns | 2.9 | 1.9 |
| Extra error of 0.02 mas for each pass | 2.4 | 1.5 |
| Free offset of the Gaia speeds | 2.6 | 1.7 |
| APOGEE releases may differ by 1 km/s | 2.7 | 1.7 |
| Period of 60 years at most | 2.4 | 1.6 |
| Without the LAMOST speed | 2.1 | 1.5 |
| Without the APOGEE speed of 2023 | 2.8 | 1.2 or less |
| Without the APOGEE speeds of 2012 | 2.4 | 1.2 or less |
| Without any APOGEE speed | 1.3 | 1.2 or less |

- **APOGEE matters.** Without all four APOGEE speeds my limit drops to 1.3 Suns, less than the A star alone. The entry gives 2.98 for Gaia alone. I do not find this. The parallax offset explains only a small part of this. The two methods also treat the limit differently.
- **Simulations.** I made 60 data sets with a true weight of 1.75 Suns, and 60 with 3.0. In each group, only one showed a cost as large as the real one. So the data do prefer more than 3 Suns, at a level of about 2%. That is a good hint and not a proof.

## Limits

- I used the calibrated passes and speeds as the entry gives them. I did not check them against the Gaia archive, because the server for single passes did not answer.
- I did not test the hidden A star. I take it as given.
- My costs are upper values, since a better orbit may exist that my search missed. This cannot weaken the result for 3.0 Suns in 2027. I started the forced search from two orbits for each weight.
- The simulations start their search from a few orbits only. The share of 2% is rough.
- The future Gaia passes repeat the known ones five years later. They have no noise. The real ones will differ.
- The old UCAC4 position does not help. All weights miss it by 2 to 3 errors in declination.

## Next steps

- Do not read a speed near -26.4 km/s as proof of a black hole. Take the speed anyway, because it becomes strong together with later Gaia data.
- Repeat the fit when Gaia passes after 2019 are public.
- Take blue spectra over a few weeks, as the entry proposes. A fast change of the A star's speed would show the black hole directly, without the long orbit.

## Corrections

- 2026-12-27: The first version said that the entry's lower limit holds (3.4 Suns at 95%). This was my mistake. I had used the raw Gaia parallax without its offset. With the offset the limit is 2.6 Suns. The result for the 2027 speed test does not change.
