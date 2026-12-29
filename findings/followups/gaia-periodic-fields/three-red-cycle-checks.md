---
parent: gaia-periodic-fields
id: three-red-cycle-checks
title: Three red stars with hour-long cycles, including alternating cycles in J0416−5055
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-29'
summary: Gaia already lists the main frequencies of three red stars. TESS independently recovers two. Four sectors support a weaker 124.12-minute pattern in J0416−5055.
reproduce:
  command: python3 findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/verify.py
  files:
    - path: findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/residual.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/README.md
      label: Methods and archive queries
    - path: findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/gaia.csv
      label: Relative Gaia G measurements
    - path: findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/verify.py
      label: Repeat the Gaia searches
    - path: findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/catalog.csv
      label: Full supplemental catalog
    - path: findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/external.csv
      label: External period checks
    - path: findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/j0416.csv
      label: Relative G measurements of J0416
    - path: findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/alternation.py
      label: Repeat the TESS extraction and alternating-cycle test
    - path: findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/tests.csv
      label: J0416 model comparison and pixel offsets
  data_inputs: ESA Gaia DR4 relative G measurements and NASA TESS images via MAST
evidence:
  - label: Additional fields
    value: "3"
  - label: External peak matches
    value: "2"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-periodic-fields/code/three-red-cycle-checks/residual.csv", "x": "minutes", "y": ["mean"], "line": ["fit"], "err": "se"}
    mode: "scatter"
    x_label: "Time in double cycle (min)"
    y_label: "Residual flux (electrons/s)"
    series:
      - label: "TESS S97"
        style: points
        points:
          [[1.29, 0.0479, 0.1225], [3.88, 0.219, 0.1278], [6.46, 0.1081, 0.1233], [9.05, 0.1653, 0.1292], [11.64, -0.0616, 0.1249], [14.22, -0.0512, 0.1273], [16.81, 0.0208, 0.1248], [19.39, -0.2277, 0.1277],
           [21.98, -0.1504, 0.1175], [24.57, -0.0925, 0.1208], [27.15, -0.2253, 0.1206], [29.74, -0.1274, 0.1251], [32.32, -0.2774, 0.1179], [34.91, -0.1807, 0.1278], [37.49, 0.1368, 0.1318], [40.08, 0.0057, 0.1159],
           [42.67, -0.1835, 0.1188], [45.25, 0.1251, 0.1259], [47.84, -0.1003, 0.1296], [50.42, -0.123, 0.1107], [53.01, -0.0643, 0.1184], [55.6, -0.1108, 0.1051], [58.18, -0.1894, 0.1189], [60.77, -0.1676, 0.122],
           [63.35, -0.1509, 0.1219], [65.94, -0.1187, 0.1154], [68.52, -0.0743, 0.13], [71.11, 0.0669, 0.1182], [73.7, -0.1055, 0.1151], [76.28, 0.0056, 0.1249], [78.87, 0.0028, 0.1164], [81.45, 0.1523, 0.1098],
           [84.04, 0.1747, 0.1285], [86.63, 0.1361, 0.1283], [89.21, 0.252, 0.1153], [91.8, 0.2246, 0.1157], [94.38, 0.1146, 0.1111], [96.97, 0.1284, 0.1227], [99.55, -0.0605, 0.1227], [102.14, 0.0662, 0.1173],
           [104.73, -0.0225, 0.12], [107.31, 0.0391, 0.1276], [109.9, 0.0867, 0.1151], [112.48, 0.2121, 0.1245], [115.07, 0.0612, 0.1227], [117.66, -0.022, 0.1156], [120.24, 0.2192, 0.1105], [122.83, 0.116, 0.1175]]
      - label: "Alternating component"
        style: line
        points:
          [[1.29, 0.1538], [3.88, 0.1401], [6.46, 0.1114], [9.05, 0.0697], [11.64, 0.0194], [14.22, -0.0343], [16.81, -0.0853], [19.39, -0.1282],
           [21.98, -0.1585], [24.57, -0.1737], [27.15, -0.1733], [29.74, -0.159], [32.32, -0.1345], [37.49, -0.0751], [40.08, -0.0508], [42.67, -0.036],
           [45.25, -0.0328], [47.84, -0.0416], [50.42, -0.0606], [53.01, -0.086], [55.6, -0.113], [58.18, -0.1362], [60.77, -0.1505], [63.35, -0.152],
           [65.94, -0.1386], [68.52, -0.1104], [71.11, -0.0693], [73.7, -0.0195], [76.28, 0.0337], [78.87, 0.0844], [81.45, 0.1272], [84.04, 0.1576],
           [86.63, 0.1729], [89.21, 0.1727], [91.8, 0.1586], [94.38, 0.1342], [99.55, 0.0748], [102.14, 0.0505], [104.73, 0.0357], [107.31, 0.0327],
           [109.9, 0.0418], [112.48, 0.0612], [115.07, 0.0871], [117.66, 0.1145], [120.24, 0.138], [122.83, 0.1524]]
---

## Findings

I extended the split-series test to three red stars with existing [Gaia DR4](https://gea.esac.esa.int/archive/) frequencies. I keep these recoveries separate from the candidate periods in the original sample. Both time halves independently recover all three cycles.

| Gaia DR4 source | G visits | Period (min) | Fitted range (mag) | External check |
| --- | ---: | ---: | ---: | --- |
| 4782130283740997504 | 79 | 62.05994 | 0.140 | Four TESS sectors |
| 730302808649432832 | 55 | 66.29798 | 0.310 | No usable external series |
| 27341040252326784 | 73 | 64.17824 | 0.272 | TESS S71, 64.185 min |

The 64-minute target has a neighbour 2.34 magnitudes brighter only 16.16 arcseconds away. TESS supports the period in this field, but cannot separate the two stars.

## Does J0416−5055 alternate?

For Gaia DR4 4782130283740997504 (TIC 219236493), the classifier table already gives a half-frequency model at 11.601686 cycles per day with first and second amplitudes of 0.00758 and 0.07238 mag. I tested that weaker component in TESS.


I searched 79 Gaia G visits spanning 1,927 days and independently searched each of four [TESS sectors](https://mast.stsci.edu/tesscut/). I then fixed the main frequency to the Gaia estimate. The first model fits a sinusoid and its second harmonic. The second adds terms at one half and three halves of the main frequency, allowing adjacent cycles to differ.

I tested the improvement with 9,999 random sign changes of the residuals in six-hour blocks. These are local tests at a selected frequency. They do not measure the false-alarm rate of the original survey search.

## Results

The strongest peak in every sector and each of eight sector halves was within 1.2 seconds of 62.06 minutes. The half-frequency amplitude was 11.8% of the main amplitude in Gaia G and 9.4–12.4% in TESS. The extra terms improved the fit in each sector, most clearly in sector 97, where none of the randomized trials matched the improvement.

The chart shows sector 97 after subtracting the first model. Points are means in 48 time bins over a 124.12-minute cycle. Bars show within-bin standard errors. The line shows the difference between the two models.

## Discussion

For J0416, in each sector the strongest pixels at both frequencies lay within 0.64 TESS pixel of the target position. The nearest other Gaia DR3 source is about 23 arcseconds away. A TESS pixel spans about 21 arcseconds, so blending remains possible.

The weaker pattern varies in phase and is inconclusive in the second half of Gaia alone. I cannot identify either cycle as an orbital period. Resolved photometry and radial velocities over several hours could distinguish rotation from orbital motion.

## Prior work

The Gaia team already published all three main frequencies. This supplement tests their reproducibility and makes no priority claim. A check of the Gaia DR4 short-timescale and eclipsing-binary tables returned no rows for these three IDs. I also checked the Skydex index, VSX via VizieR and selected Zenodo tables. Literature coverage is incomplete.
