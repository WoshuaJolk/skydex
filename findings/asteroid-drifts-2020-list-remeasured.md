---
id: asteroid-drifts-2020-list-remeasured
name: "Asteroid Drifts of 2020: 91 Missing From Today's List, Re-measured"
batch_count: 91
short_description: "Sunlight slowly moves asteroids. New values for 91 shifts of 2020 that are not on JPL's list"
claim: "Of 247 near-Earth asteroid drifts published in 2020, 91 are not on the JPL list of December 2026. New orbit fits to all 91 show 10 with the same sign at over 3 errors and 19 at 2 to 3 errors. Another 28 should show at over 3 errors if the 2020 value were right, and do not. For 34 the data cannot tell. JPL lists none of the 19 asteroids that the 2020 paper itself marked as drifting too fast."
claim_type: audit
kind: literature-correction
uat:
  - "Near-Earth objects"
  - "Asteroid dynamics"
  - "Orbit determination"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
viewer: data-plot
identifiers:
  - "Greenberg et al. 2020 (AJ 159, 92; arXiv:1708.05513)"
  - "(136793) 1997 AQ18"
  - "(5131) 1990 BG"
  - "(162463) 2000 JH5"
  - "all 247 in drifts.csv"
summary_rows:
  - label: "Missing from JPL today"
    value: "91 of 247"
    dim: "ESA lists 6 of them, Bennu included"
  - label: "Re-measured: seen"
    value: "10 of 91"
    dim: "over 3 errors, same sign; 19 more at 2 to 3 errors"
  - label: "Tested and not seen"
    value: "28 of 91"
    dim: "the 2020 value would now stand at over 3 errors"
  - label: "Cannot tell"
    value: "34 of 91"
    dim: "the errors are still too large to test the 2020 value"
  - label: "Marked as too fast in 2020"
    value: "0 of 19 on JPL's list"
    dim: "the paper's own warning flag"
reproduce:
  command: "python3 findings/code/asteroid-drifts-2020-list-remeasured/score.py"
  files:
    - path: findings/code/asteroid-drifts-2020-list-remeasured/chart.csv
      label: The numbers in the chart
    - path: findings/code/asteroid-drifts-2020-list-remeasured/score.py
      label: "Every number in this entry, from the table (Python with numpy, seconds)"
    - path: findings/code/asteroid-drifts-2020-list-remeasured/drifts.csv
      label: "All 247: drift in 2020, at JPL today, and in the new fits"
    - path: findings/code/asteroid-drifts-2020-list-remeasured/orbit_fit.py
      label: "Orbit and drift fit to optical positions, about 30 seconds each"
    - path: findings/code/asteroid-drifts-2020-list-remeasured/get_observations.py
      label: "Download of the positions from the Minor Planet Center"
    - path: findings/code/asteroid-drifts-2020-list-remeasured/output.txt
      label: "Printed output of score.py"
  data_inputs: "Minor Planet Center observations API; JPL small-body database query for A2, 2026-12-31; JPL DE440s; star-catalogue corrections of Eggl et al. 2020 (JPL bias.dat); table 1 of Greenberg et al. 2020 from VizieR."
credit:
  observed_by: "Observers who report to the Minor Planet Center"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Minor Planet Center astrometry; JPL Small-Body Database"
  release: "as served on 2026-12-31"
  usage_rules: "Public data."
known_check:
  date: "2026-12-31"
  sources:
    - "arXiv abstract search for Yarkovsky detections, 40 newest papers, and web search, 2026-12-31"
    - "ESA NEO Coordination Centre orbit files of the 91 asteroids, 2026-12-31"
    - "arXiv:2311.10175 (ESA procedure) and arXiv:2411.09750 (Gaia positions)"
    - "Local copy of the Skydex index, by Yarkovsky, drift and asteroid name, 2026-12-31"
  result: "No later score of the 2020 list was found. JPL and ESA publish the drifts they accept, without a value for those they do not."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/asteroid-drifts-2020-list-remeasured/chart.csv", "x": "drift_2020", "y": ["missing_from_jpl", "listed_at_jpl"]}
    mode: "scatter"
    x_label: "Drift published in 2020 (0.0001 au per million years)"
    y_label: "Drift measured now, same units"
    series:
      - label: "missing from JPL's list today"
        style: points
        points:
          [[-11.29, -10.64], [-2.26, -1.55], [-4.86, -1.53], [16.28, 4.24], [25.07, 1.78], [-17.87, -26.12], [-13.11, -10.67], [-5.14, -3.44],
           [12.81, 12.72], [-14.72, 2.02], [-16.21, -0.4], [-12.22, -3.68], [-6.35, -5.26], [-19.22, -6.83], [-14.08, -11.71], [12.44, 7.84],
           [12.75, -2.8], [-37.71, -28.26], [-3.92, 2.38], [8.6, -0.21], [-7.06, 2.55], [11.84, 7.1], [7.54, 0.8], [-17.82, -9.39],
           [-6.65, -5.77], [-6, -9.63], [-15.42, -15.4], [-17.06, -6.61], [-31.29, -27.85], [-32.45, -5.45], [11.29, 5.04], [-6.71, -2.98],
           [-1.6, -1.23], [-14.35, -5.78], [-10.55, -9.5], [-29.45, -10.71], [-0.05, 2.15], [-12.17, -13.66], [-10.92, 2.88], [-22.79, -9.64],
           [26.08, 5.22], [-17.79, -4.68], [-56.44, -22.38], [-6.27, -1.75], [12.19, 11.92], [-31.92, -9.87], [-5.41, -1.8], [-12.01, -5.23],
           [34.1, 35.02], [-38.2, -22.99], [-12.44, -8.67], [-28.09, -0.63], [-8.95, 1.89], [-16.65, -6.87], [13.6, 6.42], [18.7, 26.64],
           [-26.02, -18.03], [49.52, -2.88], [-20.06, -4.08], [-20.47, -5.09], [-97.09, -9.98], [25.48, 20.32], [-34.91, -21.82], [31.87, 8.67],
           [-10.5, -5.72], [34.67, 17.39], [31.39, -3.7], [-36.8, -14.62], [-34.23, -10.08], [-38.48, -29], [-50.08, -16.04], [35.71, 15.45],
           [-21.42, -25.41], [-60.34, -16.53], [-1.43, -8.61], [-20.06, 11.08], [-9.33, -5.03], [38.47, 45.79], [-11.89, -8.24], [-48.53, -41.08],
           [-32.77, -16.2], [56.04, 11.22], [-34.96, 28.54], [10.13, 3.93], [-1.04, -0.1], [-38.42, -39.34], [-9.38, -3.17], [-17.72, -13.21],
           [-51.25, -73.74], [-42.91, -26.91]]
      - label: "still on JPL's list"
        style: points
        points:
          [[-4.47, -4.82], [-3.75, -5.01], [-25.43, -24.92], [-38.61, -19.6], [-5.1, -4.84], [-1.21, -4], [-5.18, -7.05], [3.36, 7.48],
           [-10.03, -12.92], [-19.16, -20.2], [-5.23, -4.59], [-6.18, -5.55], [-3.21, -4.17], [-11.4, -20.9], [16.25, 17.49], [18.36, 26.55],
           [-30.62, -10.23], [-14.5, -13.58], [-0.82, 3.67], [-18.29, -18.34], [29.18, 34.3], [-19.02, -17.72], [-17.45, -22.82], [-62.53, -56.53],
           [-24.97, -39.26], [-27.37, -24.17], [38.18, 42.53], [32.95, 30.62], [-33.82, -23.17], [37.93, 35.04], [15.34, -8.29], [33.76, 31.88],
           [11.66, 14.39], [-29.65, -39.44], [-31.77, -32.8], [-48.47, -50.81], [-79.85, -79.3], [-88.44, -79.31], [39.66, 46.62], [-15.93, -26.46]]
---

## Plain-language summary
Sunlight warms an asteroid, and the heat it gives off pushes it a little, enough to shift its orbit over years. A 2020 study listed this shift for 247 asteroids near Earth. About a third of them are not on NASA's list today. We measured those again and give a value for each. Some shifts are still there, some are not, and for many the data cannot say.

## Introduction
Greenberg et al. (2020, AJ 159, 92, arXiv:1708.05513) listed asteroids whose orbits fit better with a drift at p = 0.05 or less and that passed further checks. JPL lists 156 of the 247 on 31 December 2026. JPL and ESA give no value for a drift they do not list, so a reader cannot tell what happened to the other 91. We did not check which of the 247 JPL listed in 2020.

## Methods
We fitted the orbit and a sideways push that falls with the square of distance to all optical positions at the Minor Planet Center, with planets, ten large asteroids and relativity. As a test we fitted 40 of the 156 listed asteroids, drawn at random: 37 agree with JPL within 2 errors, and the largest gap is 3.0. A second program with other weights gave matching results for four of the five missing asteroids it was run on. For (415711) 1998 WT7 it gave 9.8 +/- 2.8 against 15.5 +/- 3.0. We first planned to use only asteroids with 4 or more years of newer data. That holds for 80 of the 91, and among those the four counts below become 9, 19, 28 and 24. The three-error classes were chosen after the first fits.

## Results
Ten of the 91 show a drift at over 3 errors with the 2020 sign, and 19 are at 2 to 3. For 28 others the 2020 value would now stand at over 3 errors, and the drift is under 2 errors or has the other sign. For the last 34 the errors are too large to test the old value. Nine asteroids have no newer positions at all (see drifts.csv).

| Asteroid | Drift 2020 | Drift now |
|---|---|---|
| (5131) 1990 BG * | -16.2 +/- 6.5 | -0.4 +/- 4.7 |
| (162463) 2000 JH5 * | -28.1 +/- 11.6 | -0.6 +/- 3.8 |
| (65690) 1991 DG | -32.5 +/- 13.1 | -5.5 +/- 3.5 |
| (136793) 1997 AQ18 | -22.8 +/- 5.3 | -9.6 +/- 3.8 |

(Drift in 0.0001 au per million years. * marked in 2020 as too fast for sunlight. One asteroid with a drift beyond 100 is left off the chart.)

The 2020 paper marked 19 asteroids whose drift would need an unusually strong push. JPL lists none of them. Of the 2020 drifts of 3 errors or more, 76 of 84 are listed, against 80 of 163 weaker ones. The p-values of 2020 sort the asteroids equally well. ESA also accepts drifts partly on drift over error, and if JPL does too, this split says more about the list than about the asteroids.

## Discussion
A cut at p = 0.05 favours values that came out too high. In simple models where all drifts are real, 25 to 41 percent would now fall under 3 errors; 36 percent of the drifts claimed from optical data are missing. So the weak ones may still exist at a smaller size, and this is no evidence against the 2020 work. Among strong drifts, 2 to 3 should be missing and 8 are. Six of those 8 still show in our fits, and ESA lists 4 of them, so for these the cause is more likely the rules of the list. Bennu is one: JPL models its drift in another way.

The classes depend on the weights. Positions scatter by half the errors we assume, though our final errors are close to JPL's. With errors cut to match the scatter, about half of the 91 would pass 3 errors. Seven of the 91 were claimed from radar, which we did not fit. (153814) 2001 WN5 shows +35 +/- 9, very fast for its size of 0.9 km, and the signal vanishes without the positions of 2001. Its close pass in June 2028 can test it.

*AI assistance: AI models (Claude, Anthropic) did the data retrieval, coding, checks and drafting under the author's direction; the author takes responsibility for all claims.*
