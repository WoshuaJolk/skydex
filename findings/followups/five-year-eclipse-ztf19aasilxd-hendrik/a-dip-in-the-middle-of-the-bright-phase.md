---
parent: five-year-eclipse-ztf19aasilxd-hendrik
id: a-dip-in-the-middle-of-the-bright-phase
title: "ZTF19aasilxd: the bright phase in the middle of the eclipse has two peaks with a deep dip between them"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The bright phase of 2021 is two peaks of about 0.75 and 0.86 of normal light, 22 days apart. Between them the star fell to 0.26. This dip lies near the middle of the whole eclipse. No other eclipse shows on old images, so the period is at least 14.7 years."
reproduce:
  command: cd findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase && sh fetch.sh && python3 zget.py && python3 zall.py && python3 two.py z two.json && python3 two.py zz two_all.json && python3 curve.py && python3 times.py
  files:
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/fetch.sh
      label: "Gets the catalogues and plates"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/zget.py
      label: "Chooses and gets the sharpest ZTF images of each phase"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/zall.py
      label: "Gets one ZTF image per night, 2019 to 2024"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/two.py
      label: "Fits the star, the close neighbour and field stars in each image"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/sum.py
      label: "Neighbour test by phase"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/sum.txt
      label: "Output of sum.py"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/curve.py
      label: "Builds the light curve"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/curve.csv
      label: "Light of the star in 437 images"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/times.py
      label: "Times, colour, neighbours"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/times.txt
      label: "Output of times.py"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/plates.py
      label: "Star on the old sky survey plates"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/plates.txt
      label: "Output of plates.py"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/period.py
      label: "Periods that are still possible"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/period.txt
      label: "Output of period.py"
    - path: findings/followups/five-year-eclipse-ztf19aasilxd-hendrik/code/a-dip-in-the-middle-of-the-bright-phase/e_gaia.csv
      label: "Gaia DR4 points of the entry, used again"
  data_inputs: "ZTF images and light curves (IRSA); Pan-STARRS DR2; Digitized Sky Survey plates (STScI); Gaia DR3 star list and Gaia DR4 photometry of the entry; NOIRLab Source Catalog DR2"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Light (1 = normal)"
  series:
    - label: "ZTF r, star alone"
      color: "#dc2626"
      style: points
      points:
        - [2018.2723, 1.058]
        - [2018.2724, 1.03]
        - [2018.379, 0.991]
        - [2018.4227, 1.025]
        - [2018.431, 0.959]
        - [2018.4417, 1.028]
        - [2018.4499, 1.012]
        - [2018.4771, 0.97]
        - [2018.4772, 0.978]
        - [2018.5947, 1.027]
        - [2018.5977, 1.051]
        - [2018.6001, 1.068]
        - [2018.6739, 1.036]
        - [2018.6739, 1.069]
        - [2019.2688, 0.626]
        - [2019.2852, 0.505]
        - [2019.3318, 0.446]
        - [2019.337, 0.487]
        - [2019.3401, 0.49]
        - [2019.4109, 0.41]
        - [2019.4193, 0.372]
        - [2019.4245, 0.381]
        - [2019.4272, 0.372]
        - [2019.4354, 0.336]
        - [2019.4382, 0.384]
        - [2019.4464, 0.398]
        - [2019.474, 0.367]
        - [2019.4848, 0.326]
        - [2019.4957, 0.285]
        - [2019.4984, 0.32]
        - [2019.5039, 0.316]
        - [2019.5174, 0.345]
        - [2019.5203, 0.329]
        - [2019.523, 0.367]
        - [2019.5257, 0.345]
        - [2019.5284, 0.24]
        - [2019.5503, 0.359]
        - [2019.553, 0.248]
        - [2019.5585, 0.252]
        - [2019.5639, 0.296]
        - [2019.5667, 0.357]
        - [2019.5695, 0.344]
        - [2019.575, 0.315]
        - [2019.5803, 0.287]
        - [2019.5831, 0.211]
        - [2019.5886, 0.243]
        - [2019.5913, 0.261]
        - [2019.5941, 0.326]
        - [2019.5995, 0.309]
        - [2019.6323, 0.243]
        - [2019.6458, 0.348]
        - [2019.6542, 0.249]
        - [2019.657, 0.183]
        - [2019.6679, 0.254]
        - [2019.7689, 0.216]
        - [2020.2519, 0.122]
        - [2020.3147, 0.054]
        - [2020.3147, -0.042]
        - [2020.3228, 0.054]
        - [2020.3309, 0.145]
        - [2020.3665, 0.076]
        - [2020.375, 0.051]
        - [2020.3887, 0.046]
        - [2020.394, 0.075]
        - [2020.405, 0.147]
        - [2020.4431, 0.098]
        - [2020.4516, 0.106]
        - [2020.4593, 0.125]
        - [2020.465, 0.055]
        - [2020.4675, 0.081]
        - [2020.4784, 0.126]
        - [2020.4867, 0.081]
        - [2020.5143, 0.155]
        - [2020.5196, -0.016]
        - [2020.5196, -0.024]
        - [2020.5277, 0.065]
        - [2020.5277, 0.065]
        - [2020.5305, 0.061]
        - [2020.5358, 0.09]
        - [2020.5358, 0.125]
        - [2020.5445, 0.109]
        - [2020.5471, 0.07]
        - [2020.5745, 0.076]
        - [2020.5962, 0.151]
        - [2020.6015, -0.02]
        - [2020.607, 0.135]
        - [2020.6124, 0.125]
        - [2020.6124, 0.129]
        - [2020.6289, 0.039]
        - [2020.6343, 0.131]
        - [2020.6453, 0.123]
        - [2020.6506, 0.026]
        - [2020.6726, 0.09]
        - [2021.2211, 0.173]
        - [2021.2594, 0.019]
        - [2021.2621, 0.016]
        - [2021.2649, 0.099]
        - [2021.2811, 0.069]
        - [2021.2811, 0.15]
        - [2021.314, 0.048]
        - [2021.3414, 0.034]
        - [2021.3468, 0.215]
        - [2021.3605, 0.083]
        - [2021.366, 0.02]
        - [2021.3769, 0.205]
        - [2021.3824, 0.1]
        - [2021.407, 0.027]
        - [2021.4151, 0.038]
        - [2021.4207, 0.062]
        - [2021.4261, 0.155]
        - [2021.4261, 0.193]
        - [2021.4343, 0.092]
        - [2021.4423, 0.092]
        - [2021.4643, 0.07]
        - [2021.4999, 0.103]
        - [2021.5053, 0.078]
        - [2021.5108, 0.028]
        - [2021.5163, 0.009]
        - [2021.5189, 0.074]
        - [2021.5244, 0.139]
        - [2021.5272, 0.097]
        - [2021.5298, 0.125]
        - [2021.5352, 0.091]
        - [2021.582, 0.096]
        - [2021.5872, 0.065]
        - [2021.6008, 0.046]
        - [2021.6063, 0.072]
        - [2021.6145, 0.149]
        - [2021.6173, 0.004]
        - [2021.62, 0.028]
        - [2021.6256, 0.098]
        - [2021.6364, 0.101]
        - [2021.6392, 0.031]
        - [2021.6445, -0.03]
        - [2021.6501, 0.036]
        - [2021.6666, -0.009]
        - [2021.6883, 0.748]
        - [2021.6884, 0.747]
        - [2021.7075, 0.612]
        - [2021.7104, 0.368]
        - [2021.7157, 0.261]
        - [2021.7213, 0.431]
        - [2021.7267, 0.644]
        - [2021.7457, 0.833]
        - [2021.7486, 0.855]
        - [2021.7513, 0.571]
        - [2021.7567, 0.489]
        - [2021.8387, 0.053]
        - [2021.8415, 0.069]
        - [2022.2477, 0.06]
        - [2022.2587, 0.055]
        - [2022.3105, 0.027]
        - [2022.3188, 0.077]
        - [2022.3297, 0.041]
        - [2022.3352, 0.088]
        - [2022.3489, 0.073]
        - [2022.3516, 0.005]
        - [2022.3543, -0.002]
        - [2022.3625, 0.046]
        - [2022.4009, 0.064]
        - [2022.4091, 0.072]
        - [2022.4172, 0.073]
        - [2022.4306, 0.05]
        - [2022.4306, 0.005]
        - [2022.4361, 0.038]
        - [2022.4418, 0.139]
        - [2022.4582, 0.017]
        - [2022.4637, 0.137]
        - [2022.4692, 0.116]
        - [2022.4746, 0.053]
        - [2022.4746, 0.067]
        - [2022.4829, 0.041]
        - [2022.4937, 0.04]
        - [2022.4993, 0.032]
        - [2022.5046, 0.085]
        - [2022.5102, 0.001]
        - [2022.5374, 0.032]
        - [2022.5455, 0.099]
        - [2022.5565, 0.063]
        - [2022.5675, 0.025]
        - [2022.5729, 0.106]
        - [2022.5866, 0.037]
        - [2022.595, 0.116]
        - [2022.6165, 0.024]
        - [2022.6223, 0.068]
        - [2022.6278, 0.112]
        - [2022.6413, 0.076]
        - [2022.6466, 0.047]
        - [2022.6522, 0.11]
        - [2022.6575, 0.038]
        - [2022.6658, 0.067]
        - [2022.6713, 0.125]
        - [2022.7179, 0.016]
        - [2022.7232, 0.093]
        - [2022.7259, 0.05]
        - [2022.7396, -0.034]
        - [2022.7423, 0.063]
        - [2022.7479, 0.056]
        - [2022.7724, 0.138]
        - [2023.2087, 0.111]
        - [2023.2387, 0.18]
        - [2023.2689, -0.012]
        - [2023.2854, 0.054]
        - [2023.2963, 0.055]
        - [2023.3018, -0.003]
        - [2023.3072, 0.092]
        - [2023.3127, 0.084]
        - [2023.3182, 0.006]
        - [2023.3263, -0.007]
        - [2023.3592, 0.09]
        - [2023.3646, 0.075]
        - [2023.3728, 0.016]
        - [2023.3784, 0.068]
        - [2023.3837, -0.001]
        - [2023.3892, 0.129]
        - [2023.3892, 0.096]
        - [2023.3946, 0.071]
        - [2023.4001, 0.074]
        - [2023.4056, 0.097]
        - [2023.433, 0.062]
        - [2023.4492, 0.006]
        - [2023.452, 0.009]
        - [2023.4629, 0.122]
        - [2023.466, 0.111]
        - [2023.4739, 0.004]
        - [2023.4766, -0.037]
        - [2023.4795, 0.055]
        - [2023.4847, 0.17]
        - [2023.515, -0.008]
        - [2023.5203, 0.055]
        - [2023.5203, 0.011]
        - [2023.5257, 0.042]
        - [2023.5312, 0.039]
        - [2023.5366, 0.102]
        - [2023.5366, 0.107]
        - [2023.5423, 0.042]
        - [2023.545, 0.084]
        - [2023.5476, 0.018]
        - [2023.5502, 0.037]
        - [2023.5531, 0.032]
        - [2023.5558, 0.036]
        - [2023.5611, 0.044]
        - [2023.5638, 0.031]
        - [2023.5694, 0.049]
        - [2023.5859, 0.064]
        - [2023.5916, -0.03]
        - [2023.5969, 0.023]
        - [2023.5969, 0.06]
        - [2023.6051, 0.009]
        - [2023.6133, 0.096]
        - [2023.6188, 0.087]
        - [2023.6242, 0.044]
        - [2023.679, 0.108]
        - [2023.6816, 0.04]
        - [2023.6871, 0.066]
        - [2023.6925, 0.039]
        - [2023.6979, 0.022]
        - [2023.7034, 0.092]
        - [2023.7062, 0.023]
        - [2023.7088, 0.065]
        - [2023.7145, 0.158]
        - [2023.7279, 0.048]
        - [2023.7307, 0.043]
        - [2023.7335, 0.127]
        - [2023.7363, 0.143]
        - [2023.7416, 0.113]
        - [2023.7553, 0.123]
        - [2023.7609, 0.326]
        - [2023.7827, 0.074]
        - [2023.8373, 0.225]
        - [2023.8401, 0.129]
        - [2023.8428, 0.273]
        - [2023.8456, 0.128]
        - [2024.2164, 0.797]
        - [2024.2216, 0.782]
        - [2024.2354, 0.842]
        - [2024.2408, 0.88]
        - [2024.2573, 0.883]
        - [2024.2681, 0.88]
        - [2024.2846, 0.739]
        - [2024.2926, 0.851]
        - [2024.3009, 0.843]
        - [2024.3064, 0.938]
        - [2024.3284, 0.954]
        - [2024.3365, 0.963]
        - [2024.3529, 0.955]
        - [2024.3612, 0.943]
        - [2024.3666, 0.817]
        - [2024.3692, 0.916]
        - [2024.3802, 1.009]
        - [2024.465, 0.949]
        - [2024.5305, 1.015]
        - [2024.5388, 1.0]
        - [2024.558, 0.912]
        - [2024.5633, 0.972]
        - [2024.569, 1.032]
        - [2024.629, 1.073]
        - [2024.7027, 0.965]
        - [2025.5354, 0.936]
        - [2025.5408, 1.0]
        - [2025.5627, 0.902]
        - [2025.5846, 0.975]
        - [2025.6091, 0.996]
        - [2025.6857, 0.976]
    - label: "ZTF i, star alone"
      color: "#7c3aed"
      style: points
      points:
        - [2020.342, 0.024]
        - [2020.3912, 0.094]
        - [2020.3913, 0.085]
        - [2020.3913, 0.122]
        - [2020.3913, 0.109]
        - [2020.5414, 0.134]
        - [2020.5414, 0.135]
        - [2020.5414, 0.129]
        - [2025.5381, 0.968]
        - [2025.5381, 0.954]
        - [2025.5407, 1.05]
        - [2025.5407, 1.057]
        - [2025.5462, 1.061]
        - [2025.56, 0.938]
        - [2025.5628, 0.932]
        - [2025.5708, 1.048]
        - [2025.5735, 0.913]
        - [2025.5735, 0.975]
        - [2025.5763, 0.969]
        - [2025.5791, 1.025]
        - [2025.5791, 1.099]
        - [2025.6091, 1.062]
    - label: "Gaia G"
      color: "#6b7280"
      style: points
      points:
        - [2017.2049, 1.004]
        - [2017.3402, 1.02]
        - [2017.3404, 1.015]
        - [2017.3409, 1.006]
        - [2017.6074, 0.975]
        - [2017.6076, 0.983]
        - [2017.6081, 0.993]
        - [2017.6083, 1.0]
        - [2017.738, 1.021]
        - [2017.7382, 1.019]
        - [2017.847, 1.016]
        - [2017.8475, 1.013]
        - [2017.8477, 1.0]
        - [2017.8482, 0.994]
        - [2017.8484, 1.006]
        - [2017.8489, 0.993]
        - [2017.8491, 0.988]
        - [2017.8495, 0.984]
        - [2017.8598, 1.032]
        - [2017.86, 1.054]
        - [2017.8605, 1.026]
        - [2017.8607, 1.026]
        - [2017.8612, 1.031]
        - [2017.8614, 1.037]
        - [2017.8619, 1.03]
        - [2017.8621, 1.033]
        - [2018.1031, 1.04]
        - [2018.1036, 1.04]
        - [2018.1038, 1.031]
        - [2018.2336, 0.977]
        - [2018.2338, 0.963]
        - [2018.6273, 0.996]
        - [2018.6275, 1.006]
        - [2018.7669, 0.989]
        - [2018.7671, 0.978]
        - [2019.1243, 0.936]
        - [2019.1245, 0.923]
        - [2019.1784, 0.891]
        - [2019.1786, 0.884]
        - [2019.262, 0.739]
        - [2019.6334, 0.266]
        - [2019.6336, 0.24]
        - [2019.691, 0.254]
        - [2019.6912, 0.254]
        - [2019.7746, 0.254]
        - [2019.7748, 0.269]
evidence:
  - label: "Two peaks in the bright phase"
    value: "9 September 2021 (0.75) and 1 October 2021 (0.86)"
  - label: "Dip between them"
    value: "about 19 September 2021, down to 0.26 of normal light"
  - label: "Middle of the whole eclipse"
    value: "between 2 August and 8 October 2021"
  - label: "Light left in the dark phase, r"
    value: "5 to 10%, after removing a neighbour 1.6 arcsec away"
  - label: "Fastest change"
    value: "0.29 +- 0.07 of normal light in one day"
  - label: "Shortest possible period"
    value: "14.7 years"
---

The entry reports an eclipse of about five years with a short bright phase in the middle. It suggests a dust disk with a central hole. I went back to the ZTF images and measured the star and its close neighbours together. **The eclipse is real. The bright phase is not one peak but two, with a deep dip between them.**

## Findings

**1. Two peaks and a dip.** These are the r-band nights. 1 is normal light.

| Night (2021) | Light |
|---|---|
| 1 September | -0.01 +- 0.04 |
| 9 September | 0.75 +- 0.03 |
| 16 September | 0.61 +- 0.02 |
| 17 September | 0.37 +- 0.03 |
| 19 September | **0.26 +- 0.09** |
| 21 September | 0.43 +- 0.03 |
| 23 September | 0.64 +- 0.05 |
| 30 September | 0.83 +- 0.04 |
| 1 October | 0.86 +- 0.03 |
| 2 October | 0.57 +- 0.07 |
| 4 October | 0.49 +- 0.03 |
| 3 November | 0.05 +- 0.04 |

The ZTF catalogue shows the same dip. On 21 September two separate ZTF fields both give 0.39 there (this includes the neighbour).

**2. The dip is near the middle of the eclipse.** The star passed half light on the way down on 29 April 2019 (+- 7 days). It passed half light on the way up between 6 November 2023 and 20 March 2024. So the middle lies between 2 August and 8 October 2021. The dip is at about 19 September 2021, inside this range. The two peaks lie about 11 days on each side of it.

This looks like a hole or gap with something in its centre. A small inner disk around a hidden companion would do this. That is my reading, not a proof.

**3. The dark phase is not fully dark.** Pan-STARRS shows a faint star 1.6 arcsec to the west, with r 21.4. ZTF cannot separate it, so its light is mixed in. In my fits it gives a steady 5 to 6% of the normal light in the long phases. Without it, the star itself still keeps 5 to 10% in r. The lower value comes from one way to remove the neighbour, the higher from another. So the true depth is about 2.5 to 3.1 magnitudes, a bit more than the 2.3 of the entry.

**4. The fall is slower than the rise.** The first fading shows in Gaia in February 2019, and the floor was reached by about April 2020. That is about 14 months. The rise took about 6 to 8 months, from autumn 2023 to April or May 2024.

**5. Very fast changes.** From 1 to 2 October 2021 the star lost 0.29 +- 0.07 of its normal light in one day. For this, an edge must cross the star in at most about 4.4 days. The eclipse lasts more than 1,600 days between the half-light points. So the hiding object is several hundred times wider than the star, along the path.

**6. No earlier eclipse found.** The star was at normal light on plates from August 1980 and September 1996. The plate of May 1952 also fits normal light. Pan-STARRS (2009 to 2014), two DECam nights (2015 and 2016) and Gaia (2014 to 2018) all show it bright. If the eclipse repeats, the period is at least 14.7 years. Many longer periods are still open, for example 27 to 33 years and 44 to 67 years.

**7. Colour.** In 2020 the fade in r was 1.2 +- 0.1 times the fade in i. Normal dust gives 1.35, and dust with larger grains about 1.25. The data fit both within the errors.

## Controls

- **Neighbours.** I measured 20 field stars in the same images. On the nights of the bright phase, 18 of them stay between 0.8 and 1.2. The two others are noisy.
- **False neighbour.** The same fit with a false neighbour on the other side of the star gives about -1%, not +5%.
- **Field stars with a false neighbour** give between -4% and +9%, mostly within 3%. So the amount of light of the real neighbour is uncertain by a few percent. Pan-STARRS gives 6% on its own.
- **Plates.** The star was compared with 200 or more nearby stars of known brightness on each plate.

## Limits

- The dip rests on five r nights between 16 and 23 September. The g images are too noisy to show it.
- No useful r nights exist between 1 and 9 September and between 4 October and 3 November. So the outer edges of the two peaks are only roughly known.
- The end of the eclipse fell into a winter gap. This is why its middle is uncertain by about a month.
- In 1952 the star is faint on the plate, and about one in four random places is as bright. That date is weak evidence.
- The period limit assumes that every eclipse looks like this one.

## Next steps

- A spectrum of the star now. It gives the type and size, and with them the speed and size of the disk.
- Infrared images of the bright phase, if any exist, would show whether the centre is warm.
- More old plates between 1950 and 2009 would remove more periods.
