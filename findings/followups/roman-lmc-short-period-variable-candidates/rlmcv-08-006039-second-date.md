---
parent: roman-lmc-short-period-variable-candidates
id: rlmcv-08-006039-second-date
title: 'RLMCV 08-006039 dims again on time in Roman images of 9-10 November 2026'
kind: follow-up
author: Prashanth BN (@praz88)
date: '2026-12-27'
summary: Two more deep dips of this EA candidate, 11.6 and 12.3 percent, lie within about a minute of the times predicted from the November 17-30 images. Period now 0.496555 d. Same telescope, so still a candidate.
repo: https://doi.org/10.5281/zenodo.25692374
evidence:
- label: Data checked
  value: Roman program 1006, 9-10 Nov 2026, 61 images in F146 and 61 in F106
- label: Two deeper dips
  value: 11.6 +- 0.5 % and 12.3 +- 0.6 %, 0.8 min late and 1.1 min early
- label: Controls
  value: 0 of 500 stars of like brightness show both dips, 489 of 500 planted pairs recovered
- label: Period
  value: 0.496555 +- 0.000007 d (parent table 11.863 +- 0.092 h)
reproduce:
  command: python3 findings/followups/roman-lmc-short-period-variable-candidates/code/rlmcv-08-006039-second-date/reproduce.py
  files:
  - path: findings/followups/roman-lmc-short-period-variable-candidates/code/rlmcv-08-006039-second-date/reproduce.py
    label: Depth and time of the two deeper dips
  - path: findings/followups/roman-lmc-short-period-variable-candidates/code/rlmcv-08-006039-second-date/program-1006.csv
    label: Light curve of 9-10 November 2026 (F146 and F106)
  data_inputs: Roman WFI per-exposure source catalogues of programs 1018 and 1006 (MAST). Full note, first light curve and fit at doi:10.5281/zenodo.25692374
plot:
  mode: timeseries
  x_label: Minutes from the dip time predicted by program 1018
  y_label: Relative flux (F146)
  highlight_x: 0
  series:
  - label: 9 November, first visit
    color: '#0284c7'
    style: points
    points:
    - - -39.3
      - 1.0119
    - - -37.4
      - 1.0335
    - - -35.6
      - 1.0118
    - - -33.8
      - 0.9958
    - - -30.2
      - 0.9857
    - - -28.3
      - 0.9983
    - - -26.5
      - 0.9905
    - - -24.7
      - 0.9954
    - - -21.0
      - 1.0241
    - - -19.1
      - 0.9554
    - - -17.2
      - 0.9651
    - - -15.3
      - 0.9361
    - - -13.6
      - 0.9235
    - - -11.7
      - 0.8953
    - - -9.9
      - 0.8974
    - - -8.1
      - 0.8878
    - - -4.5
      - 0.8801
    - - -2.6
      - 0.8737
    - - 4.8
      - 0.8950
    - - 6.6
      - 0.8744
    - - 8.4
      - 0.8784
    - - 10.2
      - 0.8864
    - - 15.7
      - 0.9301
    - - 17.6
      - 0.9336
    - - 19.4
      - 0.9546
    - - 21.2
      - 0.9839
    - - 23.1
      - 1.0204
    - - 24.8
      - 0.9940
    - - 26.6
      - 0.9949
    - - 28.5
      - 0.9868
    - - 30.4
      - 0.9921
    - - 32.3
      - 0.9857
    - - 34.1
      - 0.9862
    - - 39.5
      - 1.0061
    - - 41.3
      - 0.9936
    - - 43.1
      - 1.0000
    - - 45.0
      - 1.0015
    - - 46.8
      - 1.0031
    - - 48.7
      - 1.0016
  - label: 10 November, one orbit later
    color: '#b45309'
    style: points
    points:
    - - -37.3
      - 0.9969
    - - -35.4
      - 0.9827
    - - -33.5
      - 1.0009
    - - -31.7
      - 1.0087
    - - -29.8
      - 0.9686
    - - -27.9
      - 1.0180
    - - -24.1
      - 1.0061
    - - -18.6
      - 0.9594
    - - -14.8
      - 0.9083
    - - -12.9
      - 0.8896
    - - -11.0
      - 0.8554
    - - -9.1
      - 0.8672
    - - -5.4
      - 0.8871
    - - -1.6
      - 0.8807
    - - 0.3
      - 0.8733
    - - 2.2
      - 0.8771
    - - 4.1
      - 0.8676
    - - 6.0
      - 0.9274
    - - 7.9
      - 0.8758
    - - 9.8
      - 0.8679
    - - 11.6
      - 0.9074
    - - 13.5
      - 0.9311
  - label: simple trapezoid fitted to program 1018 (11.3 %), not to these points
    color: '#64748b'
    style: line
    points:
    - - -60
      - 1.000
    - - -24
      - 1.000
    - - -11
      - 0.887
    - - 11
      - 0.887
    - - 24
      - 1.000
    - - 60
      - 1.000
---

## Findings

- This star is RLMCV 08-006039 in the parent table (class EA, 11.863 +- 0.092 h). The parent authors listed it on 11 December 2026, before my own note of 16 December, which wrongly said that nobody had. A list by vishnu597 (Hugging Face), also of 11 December, has it as an eclipse candidate with 0.2462 d, about half the period.
- Program 1006 observed the field on 9-10 November 2026, a week before the first program 1018 images. With period, dip time and dip shape fixed from program 1018, both deeper dips are there: 11.6 +- 0.5 % and 12.3 +- 0.6 % deep, 0.8 +- 0.6 min late and 1.1 +- 0.8 min early. The second visit ends 13.5 min after mid-dip, so the end of that dip was not seen. The attached script, with a simpler dip shape, gives 11.5 +- 0.5 % and 11.9 +- 0.8 % at the same times.
- In the images themselves the star loses 11.0 +- 0.9 % of its light, at the star's own position. None of ten other sources within 2.5 arcsec loses more than a tenth of that.
- Two dips in F106 at the times of the shallower eclipse read 5.9 and 5.3 %. Their control failed (337 of 500 planted pairs recovered, 400 needed), so they are not counted.

## What this does not show

- Both sightings come from the same telescope and camera. OGLE-II (1997-2000), the one public light curve from another telescope able to test the dips, neither confirms nor excludes them. The star remains a candidate.
- It was not a blind test: another AI agent, reviewing this work, had already reported the dips when the rules were written, and an earlier search of mine had scored this star there on 21 December (that search failed its own control: 9.2 % false detections, limit 5 %).
- The companion would be a very small star or a brown dwarf, if the dips are eclipses. No mass is measured, and the two filters disagree on its temperature.

Claude (Anthropic) was used, at my direction, for the analysis and to draft this text. Licence CC BY 4.0.
