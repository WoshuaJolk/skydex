---
id: gaia-dr4-long-orbits-hipparcos-test
name: Half of the Gaia DR4 orbits of bright stars near 5.5 years conflict with Hipparcos
short_description: "Many Gaia orbits about as long as the mission do not fit where the star was in 1991"
claim: >-
  Of 855 Gaia DR4 astrometric orbits with listed periods of 1500 to 2200 days and Hipparcos data, 467 (55%) conflict
  with the mean motion since 1991 at more than 3 sigma, against 64 of 2,989 (2%) at 100 to 1300 days. In a new fit of
  the Gaia single-visit positions together with that motion, no orbit within 25% of the listed period is acceptable for
  445 of the 855 (52%), against 15 of 300 (5%) in a short-period control sample. Periods up to five times longer
  leave 5% without an acceptable orbit, so many listed periods are probably too short.
claim_type: measurement
kind: catalog audit
uat:
  - Astrometric binary stars
  - Orbit determination
  - Proper motions
  - Exoplanet catalogs
moving: false
discoverer: "Hendrik Baacke (@henba1)"
discovered_date: "2026-12-29"
viewer: data-plot
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
  - label: listed values, 1500 to 2200 d
    value: 467 of 855 in conflict
    dim: "55%, above 3 sigma"
  - label: listed values, 100 to 1300 d
    value: 64 of 2,989 in conflict
    dim: "2%"
  - label: new fit, within 25% of the listed period
    value: 445 of 855 rejected
    dim: "52%; control sample 15 of 300 (5%)"
  - label: new fit, up to 2, 3 and 5 times the period
    value: 25%, 9% and 5% rejected
    dim: "control sample 5% each"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-long-orbits-hipparcos-test/share_by_period.csv", "x": "period_d", "y": ["percent_in_conflict"], "err": "error", "log": "x"}
    mode: "scatter"
    x_label: "Listed period (days)"
    y_label: "Orbits in conflict with Hipparcos (%)"
    x_log: true
    highlight_x: [1500.0, 2200.0]
    series:
      - label: "Listed Gaia orbits"
        style: points
        points:
          [[141, 1.8, 0.5], [283, 1.9, 0.5], [529, 1.6, 0.5], [837, 2.1, 0.6], [1140, 6.5, 1.7], [1396, 5.3, 2], [1549, 18.8, 4.7], [1649, 55.4, 4.7],
           [1749, 61, 3.8], [1849, 63.8, 3.8], [1949, 62.4, 4.1], [2098, 48.5, 3.5], [2345, 31.2, 3.5], [2739, 17.1, 2.9], [3873, 8.5, 1.8]]
reproduce:
  command: python3 findings/code/gaia-dr4-long-orbits-hipparcos-test/share_by_period.py
  files:
    - path: findings/code/gaia-dr4-long-orbits-hipparcos-test/share_by_period.csv
      label: The numbers in the chart
    - path: findings/code/gaia-dr4-long-orbits-hipparcos-test/share_by_period.py
      label: Recomputes the counts of this entry from the tables
    - path: findings/code/gaia-dr4-long-orbits-hipparcos-test/orbits.csv
      label: Comparison of 7,361 DR4 orbits with the motion since Hipparcos
    - path: findings/code/gaia-dr4-long-orbits-hipparcos-test/joint_fit_hipparcos.csv
      label: New fits of the 855 long orbits and 300 control orbits
  repo: https://github.com/henba1/gaia-dr4-hipparcos-orbits
  data_inputs: >-
    Gaia DR4 nss_two_body_orbit and EPOCH_ASTROMETRY (Gaia archive); Hipparcos-Gaia Catalog of Accelerations,
    VizieR J/ApJS/254/42; OpenOrbit v2.4, arXiv:2612.30798
credit:
  observed_by: "ESA Gaia (DPAC), ESA Hipparcos"
  measured_by: "Hendrik Baacke, with Claude Code (Anthropic)"
  found_by: "Hendrik Baacke, with Claude Code (Anthropic). The orbits are by the Gaia Collaboration."
data:
  survey: Gaia, Hipparcos
  release: Gaia DR4 (December 2026)
  usage_rules: Public data. Cite Gaia, Hipparcos and Brandt (2021) when reusing.
known_check:
  date: "2026-12-29"
  sources:
    - "arXiv, Zenodo, GitHub and Skydex, searched for tests of DR4 orbits (four rounds, 25 to 29 December)"
    - "Full text of five DR4 papers: arXiv:2612.02792, 2612.04623, 2612.06171, 2612.27324, 2612.04723"
  result: >-
    No earlier count of DR4 orbits against Hipparcos found. NASA ADS was not searched. Already known: the excess of
    orbits near 1,800 days (OpenOrbit), the mechanism and the joint test for single stars (Decin et al.,
    arXiv:2612.08306), a conflict with Hipparcos beyond 3 sigma for 47% of 2,288 DR3 orbits (HipTyc v0.4),
    and the share of false orbits by period from velocities (Wentao Li, Skydex, 27 December).
reported_to: "Zenodo, 29 December 2026, doi:10.5281/zenodo.25754779"
---

## Plain-language summary
Gaia watched the sky for five and a half years, and many of the orbits it lists take about as long as that. For about half of these orbits around bright stars, the listed motion does not fit where the star was in 1991, probably because the real orbit is longer.

## Introduction
An orbit that is not completed within the data can look like a shorter one. Hipparcos measured the positions of bright stars around 1991, which gives a test that does not use Gaia's own time series.

## Methods
We compared the proper motion of each listed orbit with the mean motion between Hipparcos and Gaia, after allowing for the largest difference the orbit itself can cause. We then fitted one companion to the Gaia single-visit positions of the 855 long orbits and of 300 short ones as a control, with and without the motion since Hipparcos. A period counts as rejected if chi-square is more than 11.8 above that of the best fit to Gaia alone.

## Results
The conflicts rise from 2% at 100 to 1300 days to about 60% at 1600 to 2000 days, and fall again to 9% above 3000 days. The new fit rejects 52% of the listed long periods, but only 25%, 9% and 5% if periods up to 2, 3 and 5 times the listed one are allowed. The long-period flag of OpenOrbit, which uses Gaia data alone, agrees: the fit rejects 76% of the flagged periods and 10% of the unflagged ones.

## Discussion
A conflict means a wrong period or a further companion, not that the star has no companion, and the fit does not give the true period. If the listed Gaia errors are 2.3 times too small, the share falls from 55% to 46%. A velocity test of 314,149 DR4 orbits by Wentao Li finds 12% false at 1500 to 2200 days; the samples differ, and we have not tested why the shares do. The results hold only for stars bright enough for Hipparcos. The work was done with an AI agent under the author's direction and has not been peer reviewed. Velocities over several years would decide single cases.

## Corrections
- 2026-12-29: Added the DOI of the paper, [10.5281/zenodo.25754779](https://doi.org/10.5281/zenodo.25754779). No other change.
