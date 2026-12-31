---
id: fermi-blazar-cycles-2020-forecast-test
name: "Gamma-Ray Cycles of 24 Blazars Do Not Forecast the Next Nine Years"
batch_count: 24
short_description: "Gamma-ray 'heartbeats' reported in 24 galaxies in 2020 did not carry on as a group"
claim: "The periods published in 2020 for 24 Fermi blazars, with phase and size fixed from data before November 2017, do not forecast the nine years since. The summed correlation is 0.42, against 0.06 +/- 0.92 for noise and 5.6 +/- 1.2 for steady cycles with rounded periods. If the periods are right to 0.15 yr, at most 9 of the 24 can be steady cycles of the fitted size (95 percent); if they may lie anywhere between the two values the paper gives, at most 14."
claim_type: audit
kind: literature-correction
uat:
  - "Blazars"
  - "Gamma-ray astronomy"
  - "Time series analysis"
  - "Supermassive black holes"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-31"
viewer: data-plot
identifiers:
  - "Penil et al. 2020 (arXiv:2002.00805)"
  - "PG 1553+113"
  - "OJ 014"
  - "PKS 2155-304"
  - "all 24 names in scores.csv"
summary_rows:
  - label: "Summed correlation seen"
    value: "0.42"
    dim: "24 sources; 24 would be perfect"
  - label: "Expected from noise"
    value: "0.06 +/- 0.92"
    dim: "35 percent of noise sets do as well"
  - label: "Expected from steady cycles"
    value: "5.6 +/- 1.2"
    dim: "real period within 0.15 yr of the published one; 10.3 +/- 0.7 if exact"
  - label: "Steady cycles allowed"
    value: "9 of 24 or fewer"
    dim: "95 percent, periods right to 0.15 yr; 14 or fewer for the wider range of periods"
  - label: "Best single source"
    value: "OJ 014, r = 0.48"
    dim: "chance 1 in 39 alone, not unusual among 24"
reproduce:
  command: "python3 findings/code/fermi-blazar-cycles-2020-forecast-test/forecast_test.py"
  files:
    - path: findings/code/fermi-blazar-cycles-2020-forecast-test/scores.csv
      label: The numbers in the chart
    - path: findings/code/fermi-blazar-cycles-2020-forecast-test/forecast_test.py
      label: "Forecast test, noise runs and limits (Python with numpy and scipy, under a minute)"
    - path: findings/code/fermi-blazar-cycles-2020-forecast-test/light_curves.csv
      label: "Monthly gamma-ray flux of the 24 sources, 2008 to 2026"
    - path: findings/code/fermi-blazar-cycles-2020-forecast-test/output.txt
      label: "Printed output of the script"
  data_inputs: "Fermi LAT Light Curve Repository, 30-day bins, fixed photon index, downloaded 2026-12-31. Periods from tables 1 and 2 of arXiv:2002.00805."
credit:
  observed_by: "Fermi Large Area Telescope"
  measured_by: "Fermi LAT Light Curve Repository (light curves); Tim Swanson (The Omega Centauri Society) (forecast test)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Fermi LAT Light Curve Repository"
  release: "as served on 2026-12-31"
  usage_rules: "Public NASA data; cite Abdollahi et al. 2023, ApJS 265, 31."
known_check:
  date: "2026-12-31"
  sources:
    - "arXiv abstract search for blazar quasi-periodic Fermi, 40 newest papers, and web search, 2026-12-31"
    - "arXiv:2211.01894, 2412.05812, 2509.14013, 2602.19214, 2606.15676, 2608.24522, 2610.12356 and 2612.05053"
    - "Local copy of the Skydex index, by blazar and by source name, 2026-12-31"
    - "GitHub project blazar-forecast-test (November 2026), which calibrates a different forecast list"
  result: "The 2020 authors scored peak dates from their later 12-year study in 2026 (19 of 59 supported) and found most candidates not confirmed. No score of the 2020 periods, frozen at the end of their data, was found."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/fermi-blazar-cycles-2020-forecast-test/scores.csv", "x": "variance_explained_before_pct", "y": ["r_observed", "r_steady_median"]}
    mode: "scatter"
    x_label: "Variation explained by the cycle before Nov 2017 (percent)"
    y_label: "Correlation of forecast with later flux"
    series:
      - label: "seen since Nov 2017"
        style: points
        points:
          [[47.8, 0.138], [45, 0.477], [43.8, 0.286], [37.6, -0.111], [33.7, -0.128], [30.6, 0.11], [28.4, 0.077], [27, 0.059],
           [24.8, -0.197], [23.7, 0.015], [23, -0.03], [22.7, -0.051], [22.2, -0.206], [19, 0.04], [17.9, -0.095], [15, 0.178],
           [14.5, -0.02], [12.5, -0.052], [12.2, -0.067], [10.3, -0.037], [8.5, 0.234], [7.9, -0.083], [7.6, -0.038], [0.3, -0.078]]
      - label: "expected from a steady cycle"
        style: points
        points:
          [[47.8, 0.699], [45, 0.66], [43.8, 0.656], [37.6, 0.604], [33.7, 0.582], [30.6, 0.563], [28.4, 0.521], [27, 0.526],
           [24.8, 0.487], [23.7, 0.507], [23, 0.486], [22.7, 0.454], [22.2, 0.47], [19, 0.431], [17.9, 0.402], [15, 0.379],
           [14.5, 0.356], [12.5, 0.338], [12.2, 0.323], [10.3, 0.286], [8.5, 0.263], [7.9, 0.282], [7.6, 0.262], [0.3, -0.014]]
---

## Plain-language summary
Some galaxies fire a jet at us, and a few of these jets seem to brighten and fade on a regular beat of one to four years. A beat could mean two giant black holes in orbit. If the beats listed in 2020 were steady, they should predict what came next. As a group they do no better than chance.

## Introduction
Peñil et al. (2020, ApJ 896, 134, arXiv:2002.00805) listed 24 jetted galaxies with signs of a cycle in nine years of Fermi data that ended in October 2017. The data now cover twice that time. In June 2026 the same group reported that most earlier candidates are not confirmed by the longer record (arXiv:2606.15676). They also checked peak dates taken from a 12-year study, and 19 of 59 were supported. A December 2026 paper (arXiv:2612.05053) shows that noise alone would give 17 to 24. It also freezes the 2015 period of PG 1553+113, 2.18 years, as we do here, and finds a match with later data at 2.1 to 2.3 sigma. We ask a narrower question with a measured power: what do all 24 periods of 2020, frozen, say about the data that came after?

## Methods
We used monthly fluxes from the Fermi LAT Light Curve Repository. For each source we kept the 2020 period and fitted the phase and size of a sine to data before 1 November 2017. The score is the correlation of that sine with the logarithm of the later flux. We made 30,000 false light curves per source from noise fitted to the early data, and kept those with a similar sine before the cut, because the real sources were picked for having one. A second set had the same noise plus a steady cycle. The published periods are rounded to 0.1 year, so a third set drew the real period from a range of 0.15 year on either side. For seven sources a second method in the same paper gives a period that differs by more than that, so a last set covers both values.

## Results
The 24 correlations sum to 0.42. Noise gives 0.06 +/- 0.92, and 35 percent of noise sets do as well or better. Steady cycles give 10.3 +/- 0.7 if the published periods are exact and 5.6 +/- 1.2 if they are rounded; none of 200,000 sets of either kind fell as low as the real one. Without PG 1553+113 the sum is 0.29 and the result is the same. Mixed sets show that 10 or more steady cycles among the 24 are excluded at 95 percent. With the wider range of periods the limit is 15 or more, and 20 or more if the cycles are also half the fitted size. No single source stands out: OJ 014 is the best, with r = 0.48 and a chance of 1 in 39, and the best of 24 is expected to reach about that.

PG 1553+113, the best known case, has r = 0.14. Its later data do follow a sine of the same size, with a period near 2.06 years in place of 2.2, so its beat ran ahead of the forecast by about a fifth of a cycle. The 2015 value of 2.18 years does better (r = 0.35 in arXiv:2612.05053), which shows how much a small change of period matters.

## Discussion
The result applies to the set and to cycles of the fitted size. Sources chosen for a strong cycle tend to have a fitted size that is too large, so weaker cycles, cycles that wander, and a few real ones are still possible. Noise runs that match PG 1553+113 are rare (34 of 30,000), so its own chance value is uncertain. The 2020 study used photons above 1 GeV and ours are from 0.1 to 100 GeV, so a cycle seen only at high energy would be missed. PKS 0454-234 shows almost no 2.6-year cycle in this flux series even before 2017; most methods in the paper gave 2.4 years for it, and one gave 3.5. PG 1246+586 is 2.2 years in one table of the paper and 2.0 in another; we used 2.0. Upper limits enter at half their value; using the full value or leaving them out changes nothing.

*AI assistance: AI models (Claude, Anthropic) did the data retrieval, coding, checks and drafting under the author's direction; the author takes responsibility for all claims.*
