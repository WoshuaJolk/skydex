---
id: gaia-dr4-six-candidates-second-companion
name: Six Gaia planet candidates that one companion cannot explain
batch_count: 6
short_description: "Six stars with a Gaia planet candidate seem to have another, more distant companion"
claim: >-
  For 6 of 86 Gaia DR4 planet candidates with a favored orbit and Hipparcos data, no single companion fits both the Gaia
  single-visit positions and the motion since 1991 (chi-square rises by 38 to 210, limit 30 set in advance). HD 50445
  may be affected by systematic errors and HD 123800 is marginal. All further companions are candidates; public
  automatic fits had listed them before. If the listed orbit of HD 93650 is real, its velocity should change by 280 to
  560 m/s between January and mid-June 2027, but this date is not robust.
claim_type: confirmation
kind: exoplanet
uat:
  - Exoplanet systems
  - Astrometric exoplanet detection
  - Proper motions
moving: false
discoverer: "Hendrik Baacke (@henba1)"
discovered_date: "2026-12-28"
viewer: data-plot
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - HD 47748
  - Gaia DR4 966886855903063808
  - HD 20776
  - Gaia DR4 5053432480088544640
  - HD 50445
  - Gaia DR4 5578901662668400640
  - HD 123603
  - Gaia DR4 6121483060105219712
  - HD 93650
  - Gaia DR4 1054163580654597760
  - HD 123800
  - Gaia DR4 5896493912742921088
summary_rows:
  - label: one companion not sufficient
    value: 6 of 86 stars
    dim: "9 with a limit of 20, 5 with a limit of 40"
  - label: HD 20776, inner companion
    value: 6.6 Jupiter masses, about 1290 d
    dim: "median 6.0 to 8.6 when a third of the data is left out"
  - label: HD 20776, outer companion
    value: 7 to 48 Jupiter masses
    dim: "95%; up to about 150 when a third of the data is left out"
  - label: HD 93650, closest approach
    value: 2027.11 (2026.94 to 2027.26)
    dim: "95%, all data; not constrained when any third is left out"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-six-candidates-second-companion/chart.csv", "x": "listed_period_d", "y": ["above_limit", "below_limit"], "line": ["limit"], "log": "x"}
    mode: "scatter"
    x_label: "Listed period (days)"
    y_label: "Rise of chi-square when Hipparcos is added"
    x_log: true
    series:
      - label: "One companion is not sufficient"
        style: points
        points:
          [[716.8, 209.8], [737.82, 37.6], [813.78, 67.6], [898.29, 58.6], [1245.5, 118.7], [1362.9, 71.4]]
      - label: "Other stars tested"
        style: points
        points:
          [[24.46, 1.3], [88.16, 2.1], [90.08, 1.1], [106.56, 0.1], [147.97, 2.5], [293.64, 2.4], [329.99, 3.1], [424.27, 2.2],
           [518.58, 1.5], [581.99, 0.4], [588.41, 1.4], [612.08, 28.5], [649.18, 0.4], [661.92, 4.9], [702.4, 4.7], [710.83, 0.3],
           [788.18, 0.2], [790.88, 0.1], [794.21, 5.7], [798.21, 2.2], [800.24, 4.4], [804.67, 15.4], [819.82, 1.5], [839.46, 0.9],
           [849.1, 1.4], [860.77, 9.5], [886.02, 14.3], [890.01, 0.3], [900.58, 0.1], [929.14, 0.7], [931.62, 1.2], [949.37, 2.2],
           [973.16, 1.4], [990.3, 1], [995.16, 6.1], [1136.2, 0.5], [1151.9, 1.4], [1165.5, 0.5], [1171.3, 1.5], [1180.2, 0.6],
           [1183.5, 2.1], [1204.2, 27.9], [1228.6, 20.8], [1235.8, 0.9], [1273.3, 1], [1291.5, 3.9], [1313, 0.4], [1315.5, 2.4],
           [1343.1, 0.5], [1379.1, 0.1], [1402.6, 0.9], [1449.7, 0.5], [1457.8, 0.3], [1486.6, 0.1], [1510.8, 3.9], [1540.4, 8.4],
           [1542.7, 0.4], [1574.3, 1.1], [1639.7, 0.9], [1649.9, 7.7], [1658.5, 9.7], [1670.2, 3.9], [1701.7, 1.3], [1735.4, 0],
           [1812.4, 0], [1834.9, 0.3], [1856.1, 0.6], [1890.9, 0.7], [1937.5, 0.4], [2007, 17.7], [2052.7, 3], [2268.8, 1.7],
           [2285.1, 0.2], [2373.7, 0.2], [2483.5, 6.9], [2652.5, 2.4], [2741.2, 9], [2813.3, 1.1], [3015.6, 0.6], [3167.2, 3.3]]
      - label: "Limit set in advance"
        style: line
        points:
          [[24.46, 30], [3167.2, 30]]
reproduce:
  command: python3 findings/code/gaia-dr4-six-candidates-second-companion/count.py
  files:
    - path: findings/code/gaia-dr4-six-candidates-second-companion/chart.csv
      label: The numbers in the chart
    - path: findings/code/gaia-dr4-six-candidates-second-companion/count.py
      label: Recounts the result from the table
    - path: findings/code/gaia-dr4-six-candidates-second-companion/companion_search.csv
      label: Fits of all 86 stars with one companion, without and with Hipparcos
  repo: https://doi.org/10.5281/zenodo.25721739
  data_inputs: >-
    Gaia DR4 EPOCH_ASTROMETRY, nss_two_body_orbit and gaia_exoplanet_candidates (Gaia archive); Hipparcos-Gaia Catalog
    of Accelerations, VizieR J/ApJS/254/42; SOPHIE velocities, VizieR J/A+A/616/A7. Code and posterior samples are in
    the Zenodo record.
credit:
  observed_by: "ESA Gaia (DPAC), ESA Hipparcos, SOPHIE"
  measured_by: "Hendrik Baacke, with Claude Code (Anthropic)"
  found_by: "The inner candidates are by the Gaia Collaboration. Further companions were first listed by the automatic fits of Exopost. The test with one companion is by Hendrik Baacke, with Claude Code (Anthropic)."
data:
  survey: Gaia, Hipparcos
  release: Gaia DR4 (December 2026)
  usage_rules: Public data. Cite Gaia, Hipparcos and Brandt (2021) when reusing.
known_check:
  date: "2026-12-29"
  sources:
    - "arXiv, Zenodo, GitHub and Exopost, by star (25 to 28 December)"
    - "Skydex, all entries, by HD name and Gaia DR4 identifier (29 December)"
  result: >-
    Exopost has listed further companions for all six stars since 4 December, so this is a test and not a discovery.
    The velocity test of Wentao Li (Skydex) supports the inner orbit of HD 47748. No earlier list of explicit tests with one companion found.
reported_to: "Zenodo, 28 December 2026, doi:10.5281/zenodo.25721739"
---

## Plain-language summary
Gaia found signs of a planet or a small star around each of these six stars. Their paths since 1991 bend in a way that this one companion cannot explain, so something else, farther out, probably pulls on them too.

## Introduction
A companion on an orbit much longer than Gaia's 5.5 years only shows up as a slow change of the star's motion. Comparing Gaia with positions from Hipparcos around 1991 makes this change visible.

## Methods
We fitted one companion of any period between 300 days and 300 years to the Gaia positions alone, and then together with the motion since Hipparcos. If chi-square rises by more than 30, one companion is not sufficient. As a check of the adopted errors, only 2% of 2,989 DR4 orbits with short periods differ from the motion since Hipparcos by more than 3 sigma.

## Results
| Star | Listed period (d) | Rise of chi-square |
|---|---|---|
| HD 47748 | 717 | 210 |
| HD 20776 | 1245 | 119 |
| HD 50445 | 1363 | 71 |
| HD 123603 | 814 | 68 |
| HD 93650 | 898 | 59 |
| HD 123800 | 738 | 38 |

For HD 20776, two companions fit well: one of about 6.6 Jupiter masses at 1290 days and one of 7 to 48 Jupiter masses farther out. For a star outside this list, HD 58551, one companion of about 0.16 solar masses at 38 years explains the astrometry without the shorter listed orbits.

## Discussion
The result depends on the errors adopted for the motion since Hipparcos: if the added error is doubled, three of the six fall below the limit. Four velocities of HD 93650 from 2007 to 2017 are flat, which the listed orbit allows only if it is very eccentric. None of the inner companions of HD 20776 and HD 93650 is confirmed by velocities. The work was done with an AI agent under the author's direction and has not been peer reviewed. About 15 velocities of HD 93650 with 20 m/s precision, from January to June 2027, would test its orbit.
