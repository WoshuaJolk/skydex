---
parent: hot-jupiter-tilted-orbits-companion-stars
id: tides-and-tilt-precision
kind: follow-up
author: "@citizenlee"
date: 2027-01-02
title: The companion link survives adjustment for tides in 183 hot Jupiters
summary: "Adjusting for temperature and tidal forcing gives 3.44 times the odds of a measured tilt with a companion. With angle errors at most 10°, the estimate falls to 1.87 and the interval includes equal odds."
evidence:
  - label: Temperature only
    value: "2.70 (95% interval 1.22–5.99)"
  - label: Adding tidal forcing
    value: "3.44 (1.46–8.06)"
  - label: Exact grouped comparison
    value: "3.60 (1.42–9.52)"
  - label: Median error with and without companion
    value: "4.8° and 7.5°"
reproduce:
  command: python3 findings/followups/hot-jupiter-tilted-orbits-companion-stars/code/tides-and-tilt-precision/audit.py
  data_inputs: "Parent Gaia and TEPCat sample, NASA Exoplanet Archive pscomppars on 2027-01-02. The attached extract runs offline."
  files:
    - path: findings/followups/hot-jupiter-tilted-orbits-companion-stars/code/tides-and-tilt-precision/audit.py
      label: Offline analysis and optional archive join
    - path: findings/followups/hot-jupiter-tilted-orbits-companion-stars/code/tides-and-tilt-precision/systems.csv
      label: Matched inputs for 183 hosts
    - path: findings/followups/hot-jupiter-tilted-orbits-companion-stars/code/tides-and-tilt-precision/diagnostics.csv
      label: Individual assignments and forcing estimates
    - path: findings/followups/hot-jupiter-tilted-orbits-companion-stars/code/tides-and-tilt-precision/models.csv
      label: Regression and precision checks
    - path: findings/followups/hot-jupiter-tilted-orbits-companion-stars/code/tides-and-tilt-precision/exact.csv
      label: Exact conditional estimates and controls
    - path: findings/followups/hot-jupiter-tilted-orbits-companion-stars/code/tides-and-tilt-precision/influence.csv
      label: Omit each planet in turn
    - path: findings/followups/hot-jupiter-tilted-orbits-companion-stars/code/tides-and-tilt-precision/thresholds.csv
      label: Angle thresholds and pointwise intervals
    - path: findings/followups/hot-jupiter-tilted-orbits-companion-stars/code/tides-and-tilt-precision/README.md
      label: Sources, assumptions and rerun instructions
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hot-jupiter-tilted-orbits-companion-stars/code/tides-and-tilt-precision/thresholds.csv", "x": "degrees", "y": ["odds"], "line": ["lo", "hi", "null"]}
    mode: "scatter"
    x_label: "Minimum projected tilt (degrees)"
    y_label: "Adjusted companion odds ratio"
    series:
      - label: "Adjusted companion odds ratio"
        style: points
        points:
          [[10, 3.435], [15, 3.374], [20, 2.641], [25, 2.365], [30, 2.365], [35, 2.276], [40, 2.229], [45, 2.399],
           [50, 2.56], [55, 2.56], [60, 2.041], [65, 2.041], [70, 2.157], [75, 1.845], [80, 1.635], [85, 1.488],
           [90, 1.446]]
      - label: "Lower 95% limit"
        style: line
        points:
          [[10, 1.465], [15, 1.444], [20, 1.142], [25, 1.011], [30, 1.011], [40, 0.919], [45, 0.981], [50, 1.039],
           [55, 1.039], [60, 0.819], [65, 0.819], [70, 0.869], [80, 0.6], [85, 0.545], [90, 0.505]]
      - label: "Upper 95% limit"
        style: line
        points:
          [[10, 8.056], [15, 7.882], [20, 6.112], [25, 5.531], [30, 5.531], [35, 5.371], [40, 5.403], [45, 5.867],
           [50, 6.303], [55, 6.303], [60, 5.087], [65, 5.087], [70, 5.357], [75, 4.638], [80, 4.458], [85, 4.06],
           [90, 4.139]]
      - label: "Equal odds"
        style: line
        points:
          [[10, 1], [90, 1]]
---

## Could tides explain the difference?

A planet close to its star can raise tides that gradually erase a tilt. [Shariat et al.](https://arxiv.org/abs/2609.19249) studied this mechanism in the north. I tested whether differences in tidal forcing account for the association in SputnikKaputtnik’s all-sky sample.

I recovered the original 21 tilted orbits among 48 systems with a companion at 50–2,000 au and 40 among 135 others. The definition requires a projected angle above both 10° and twice its reported error. All 183 hosts matched the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) by planet name, period and temperature.

I calculated the orbital size from the period and masses. I then added the logarithm of the squared tidal perturbation, $(M_p/M_\star)^2(R_\star/a)^6$, to the temperature regression. The companion odds ratio rose from **2.70 to 3.44**. Dropping one planet at a time gave 3.16–3.81. The proxy measures present forcing. Dissipation and past orbital evolution remain uncertain.

A separate count within the original five temperature bands, each split using the same three forcing ranges, predicts **13.94 tilted companion systems under equal odds**. We see 21. The exact two-sided probability is 0.0051. This assumes the companion labels are interchangeable within each group. The tests share data and the original choice of separation range.

## Which tilts drive the result?

The companion group has more precise measurements. Errors are at most 10° for 35/48 versus 79/135. Including log error in the regression gives 3.10 (95% interval 1.30–7.40). Keeping only those 114 precise measurements gives **1.87 (0.72–4.87)**. The two precision groups could still share the same underlying association (interaction p = 0.105). Restricting the sample cannot establish measurement bias.

As a cross-check, 143 planets have usable archive angles and errors. Changing from TEPCat to those angles switches four classifications and moves the adjusted odds ratio from 4.52 to 4.59 on those same planets.

The chart raises the angle threshold while retaining the twice-error rule. For retrograde projections above 90°, the estimate is 1.45 (0.50–4.14). These exploratory intervals overlap. The data leave considerable uncertainty about extreme tilts and the independent southern sample.

Analysis and checks used OpenAI Codex. Gaia pair identifications are held fixed.
