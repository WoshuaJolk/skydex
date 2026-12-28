---
parent: tic-365050914-triple
id: ztf-sees-the-same-turning-orbit
title: "ZTF and Gaia, without TESS, see the same turning orbit from 2014 to 2025"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry's turning orbit rests on TESS alone. ZTF light from 2018 to 2025 gives the same rate on its own: cos i falls by 0.0031 a year. The main eclipse grew from about 24% to about 34%. Gaia visits from 2014 to 2020 agree too."
reproduce:
  command: cd findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit && sh fetch.sh && python3 zfit.py && for a in bands size 'year 1' 'year 2' 'year 3' 'year 4'; do python3 ctl.py $a; done && python3 tb.py && python3 raw.py
  files:
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/fetch.sh
      label: "Downloads the public data"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/ep.py
      label: "Gaia DR4 visits"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/quad.py
      label: "Helper for the Gaia files"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/zfit.py
      label: "Eclipse model and the ZTF fit"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/zfit.txt
      label: "Output of zfit.py"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/ctl.py
      label: "Controls: single bands, eclipse types, seasons, star sizes, shuffled years"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/ctl.txt
      label: "Output of ctl.py"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/tb.py
      label: "Tilt over time in the three-star solutions of the entry"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/tb.txt
      label: "Output of tb.py"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/raw.py
      label: "Raw depths, the neighbour star and the Gaia test"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/raw.txt
      label: "Output of raw.py"
    - path: findings/followups/tic-365050914-triple/code/ztf-sees-the-same-turning-orbit/plot.json
      label: "Tilt per ZTF season, TESS values and model line"
  data_inputs: "ZTF public light curves (IRSA); Gaia DR4 epoch photometry; tilt values, eclipse clock and three-star solutions from the entry"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Tilt of the pair's orbit (degrees, 90 = edge-on)"
  series:
    - label: "Three-star model of the entry"
      color: "#257de0"
      style: line
      points:
        - [2014.004, 84.875]
        - [2014.059, 84.884]
        - [2014.114, 84.89]
        - [2014.168, 84.893]
        - [2014.223, 84.893]
        - [2014.278, 84.891]
        - [2014.333, 84.892]
        - [2014.387, 84.937]
        - [2014.442, 84.968]
        - [2014.497, 84.971]
        - [2014.552, 84.988]
        - [2014.606, 85.0]
        - [2014.661, 85.008]
        - [2014.716, 85.012]
        - [2014.771, 85.014]
        - [2014.825, 85.013]
        - [2014.88, 85.011]
        - [2014.935, 85.02]
        - [2014.99, 85.082]
        - [2015.044, 85.086]
        - [2015.099, 85.098]
        - [2015.154, 85.113]
        - [2015.209, 85.124]
        - [2015.264, 85.13]
        - [2015.318, 85.133]
        - [2015.373, 85.134]
        - [2015.428, 85.133]
        - [2015.483, 85.131]
        - [2015.537, 85.157]
        - [2015.592, 85.211]
        - [2015.647, 85.208]
        - [2015.702, 85.224]
        - [2015.756, 85.237]
        - [2015.811, 85.246]
        - [2015.866, 85.251]
        - [2015.921, 85.254]
        - [2015.975, 85.254]
        - [2016.03, 85.251]
        - [2016.085, 85.254]
        - [2016.14, 85.303]
        - [2016.194, 85.327]
        - [2016.249, 85.332]
        - [2016.304, 85.348]
        - [2016.359, 85.36]
        - [2016.413, 85.368]
        - [2016.468, 85.372]
        - [2016.523, 85.373]
        - [2016.578, 85.372]
        - [2016.632, 85.37]
        - [2016.687, 85.382]
        - [2016.742, 85.444]
        - [2016.797, 85.444]
        - [2016.851, 85.457]
        - [2016.906, 85.472]
        - [2016.961, 85.482]
        - [2017.016, 85.488]
        - [2017.07, 85.491]
        - [2017.125, 85.491]
        - [2017.18, 85.49]
        - [2017.235, 85.489]
        - [2017.29, 85.518]
        - [2017.344, 85.567]
        - [2017.399, 85.564]
        - [2017.454, 85.581]
        - [2017.509, 85.594]
        - [2017.563, 85.602]
        - [2017.618, 85.607]
        - [2017.673, 85.609]
        - [2017.728, 85.609]
        - [2017.782, 85.606]
        - [2017.837, 85.61]
        - [2017.892, 85.663]
        - [2017.947, 85.68]
        - [2018.001, 85.687]
        - [2018.056, 85.703]
        - [2018.111, 85.715]
        - [2018.166, 85.722]
        - [2018.22, 85.725]
        - [2018.275, 85.727]
        - [2018.33, 85.725]
        - [2018.385, 85.723]
        - [2018.439, 85.738]
        - [2018.494, 85.799]
        - [2018.549, 85.795]
        - [2018.604, 85.81]
        - [2018.658, 85.825]
        - [2018.713, 85.835]
        - [2018.768, 85.84]
        - [2018.823, 85.843]
        - [2018.877, 85.843]
        - [2018.932, 85.841]
        - [2018.987, 85.841]
        - [2019.042, 85.875]
        - [2019.097, 85.917]
        - [2019.151, 85.915]
        - [2019.206, 85.932]
        - [2019.261, 85.945]
        - [2019.316, 85.953]
        - [2019.37, 85.957]
        - [2019.425, 85.959]
        - [2019.48, 85.958]
        - [2019.535, 85.956]
        - [2019.589, 85.961]
        - [2019.644, 86.016]
        - [2019.699, 86.028]
        - [2019.754, 86.037]
        - [2019.808, 86.053]
        - [2019.863, 86.064]
        - [2019.918, 86.07]
        - [2019.973, 86.073]
        - [2020.027, 86.074]
        - [2020.082, 86.072]
        - [2020.137, 86.071]
        - [2020.192, 86.089]
        - [2020.246, 86.147]
        - [2020.301, 86.142]
        - [2020.356, 86.157]
        - [2020.411, 86.172]
        - [2020.465, 86.181]
        - [2020.52, 86.186]
        - [2020.575, 86.189]
        - [2020.63, 86.188]
        - [2020.684, 86.186]
        - [2020.739, 86.187]
        - [2020.794, 86.226]
        - [2020.849, 86.26]
        - [2020.903, 86.26]
        - [2020.958, 86.278]
        - [2021.013, 86.29]
        - [2021.068, 86.298]
        - [2021.123, 86.302]
        - [2021.177, 86.303]
        - [2021.232, 86.302]
        - [2021.287, 86.299]
        - [2021.342, 86.307]
        - [2021.396, 86.364]
        - [2021.451, 86.369]
        - [2021.506, 86.38]
        - [2021.561, 86.396]
        - [2021.615, 86.407]
        - [2021.67, 86.413]
        - [2021.725, 86.416]
        - [2021.78, 86.416]
        - [2021.834, 86.414]
        - [2021.889, 86.412]
        - [2021.944, 86.434]
        - [2021.999, 86.489]
        - [2022.053, 86.483]
        - [2022.108, 86.499]
        - [2022.163, 86.513]
        - [2022.218, 86.522]
        - [2022.272, 86.527]
        - [2022.327, 86.529]
        - [2022.382, 86.528]
        - [2022.437, 86.526]
        - [2022.491, 86.527]
        - [2022.546, 86.571]
        - [2022.601, 86.597]
        - [2022.656, 86.6]
        - [2022.71, 86.617]
        - [2022.765, 86.629]
        - [2022.82, 86.636]
        - [2022.875, 86.64]
        - [2022.93, 86.641]
        - [2022.984, 86.639]
        - [2023.039, 86.637]
        - [2023.094, 86.647]
        - [2023.149, 86.706]
        - [2023.203, 86.705]
        - [2023.258, 86.718]
        - [2023.313, 86.734]
        - [2023.368, 86.744]
        - [2023.422, 86.749]
        - [2023.477, 86.752]
        - [2023.532, 86.752]
        - [2023.587, 86.749]
        - [2023.641, 86.748]
        - [2023.696, 86.774]
        - [2023.751, 86.823]
        - [2023.806, 86.818]
        - [2023.86, 86.835]
        - [2023.915, 86.848]
        - [2023.97, 86.857]
        - [2024.025, 86.861]
        - [2024.079, 86.863]
        - [2024.134, 86.862]
        - [2024.189, 86.859]
        - [2024.244, 86.862]
        - [2024.298, 86.909]
        - [2024.353, 86.928]
        - [2024.408, 86.933]
        - [2024.463, 86.95]
        - [2024.517, 86.962]
        - [2024.572, 86.969]
        - [2024.627, 86.972]
        - [2024.682, 86.972]
        - [2024.736, 86.971]
        - [2024.791, 86.968]
        - [2024.846, 86.981]
        - [2024.901, 87.039]
        - [2024.956, 87.035]
        - [2025.01, 87.049]
        - [2025.065, 87.065]
        - [2025.12, 87.074]
        - [2025.175, 87.079]
        - [2025.229, 87.082]
        - [2025.284, 87.081]
        - [2025.339, 87.079]
        - [2025.394, 87.078]
        - [2025.448, 87.108]
        - [2025.503, 87.151]
        - [2025.558, 87.147]
        - [2025.613, 87.164]
        - [2025.667, 87.177]
        - [2025.722, 87.185]
        - [2025.777, 87.189]
        - [2025.832, 87.19]
        - [2025.886, 87.189]
        - [2025.941, 87.186]
        - [2025.996, 87.19]
        - [2026.051, 87.241]
        - [2026.105, 87.254]
        - [2026.16, 87.261]
        - [2026.215, 87.278]
        - [2026.27, 87.289]
        - [2026.324, 87.295]
        - [2026.379, 87.298]
        - [2026.434, 87.298]
        - [2026.489, 87.296]
        - [2026.543, 87.293]
        - [2026.598, 87.309]
        - [2026.653, 87.366]
        - [2026.708, 87.359]
        - [2026.762, 87.374]
        - [2026.817, 87.389]
        - [2026.872, 87.398]
        - [2026.927, 87.403]
        - [2026.982, 87.405]
        - [2027.036, 87.404]
        - [2027.091, 87.402]
        - [2027.146, 87.402]
        - [2027.201, 87.436]
        - [2027.255, 87.471]
        - [2027.31, 87.469]
        - [2027.365, 87.487]
        - [2027.42, 87.5]
        - [2027.474, 87.507]
        - [2027.529, 87.511]
        - [2027.584, 87.511]
        - [2027.639, 87.51]
        - [2027.693, 87.507]
        - [2027.748, 87.513]
        - [2027.803, 87.566]
        - [2027.858, 87.572]
        - [2027.912, 87.582]
        - [2027.967, 87.599]
        - [2028.022, 87.609]
        - [2028.077, 87.615]
        - [2028.131, 87.617]
        - [2028.186, 87.617]
        - [2028.241, 87.614]
        - [2028.296, 87.612]
        - [2028.35, 87.631]
        - [2028.405, 87.685]
        - [2028.46, 87.677]
        - [2028.515, 87.694]
        - [2028.569, 87.708]
    - label: "TESS (entry)"
      color: "#f47230"
      style: points
      points:
        - [2019.656, 86.015, 0.08]
        - [2019.799, 86.084, 0.088]
        - [2021.597, 86.432, 0.075]
        - [2022.63, 86.496, 0.079]
        - [2022.706, 86.696, 0.088]
        - [2022.786, 86.674, 0.076]
        - [2024.117, 86.871, 0.088]
        - [2024.193, 86.821, 0.082]
        - [2024.267, 86.806, 0.094]
        - [2024.645, 86.963, 0.067]
        - [2024.713, 86.995, 0.093]
        - [2024.786, 86.933, 0.091]
    - label: "ZTF, this work"
      color: "#dc2626"
      style: points
      points:
        - [2018.6, 85.929, 0.109]
        - [2019.66, 86.17, 0.109]
        - [2020.55, 86.244, 0.12]
        - [2021.53, 86.474, 0.103]
        - [2022.59, 86.652, 0.126]
        - [2023.6, 86.83, 0.149]
        - [2024.58, 87.019, 0.126]
        - [2025.53, 87.117, 0.126]
evidence:
  - label: "Change of cos i per year, ZTF"
    value: "-0.0031 +- 0.0002"
  - label: "The same, TESS (entry)"
    value: "-0.0031 +- 0.0002"
  - label: "Fixed orbit in ZTF"
    value: "worse by 236 in chi-square"
  - label: "100 tests with shuffled years"
    value: "largest slope 0.0026"
  - label: "Tilt of the pair, ZTF"
    value: "85.9 degrees (2018) to 87.1 degrees (2025)"
  - label: "Neighbour star in ZTF"
    value: "no eclipse (0.0 +- 0.3%)"
---

The entry says that a third star slowly turns the orbit of this pair, so the eclipses get deeper. All of that evidence comes from TESS. TESS also has a problem here: a star of magnitude 14.9 only 19 arcseconds away falls on the same pixels. I tested the claim with two surveys that separate the stars: ZTF and Gaia.

## Findings

**1. ZTF finds the same turn.** I used 2,680 good ZTF measurements in three colours, from March 2018 to October 2025. I took only the eclipse clock and a rough star size from the entry.

| | Change of cos i per year |
|---|---|
| ZTF, this work | -0.0031 +- 0.0002 |
| TESS, entry | -0.0031 +- 0.0002 |

An orbit that does not turn is worse by 236 in chi-square.

**2. You can see it without a model.** This is the light lost within 18 minutes of the middle.

| | 2018-2019 | 2024-2025 |
|---|---|---|
| Main eclipse, green | 24.6 +- 1.0% (9 points) | 35.2 +- 1.5% (5) |
| Main eclipse, red | 24.2 +- 0.6% (10) | 32.6 +- 2.0% (4) |
| Second eclipse, green | 15.3 +- 0.5% (14) | 19.9 +- 1.7% (2) |

**3. The three-star model of the entry passes two new tests.** ZTF adds a season before the first TESS data and one after the last.

| Season | ZTF tilt | Entry model |
|---|---|---|
| 2018 | 85.9 +- 0.1 degrees | 85.8 |
| 2025 | 87.1 +- 0.1 degrees | 87.1 |

All eight seasons together give a chi-square of 4.8 against that model, with nothing adjusted.

**4. Gaia agrees back to 2014.** I took the star sizes and the turn from ZTF and compared them with 105 Gaia visits from 2014 to 2020. In the 15 visits inside eclipses, the scatter is 0.7% with the turn. With the orbit fixed at its 2021 tilt it is 2.2%.

## Controls

- **Shuffled years.** I gave the ZTF seasons random years 100 times. The largest slope was 0.0026, and most were below 0.002. The real one is 0.0031.
- **Neighbour star.** At the times of the main eclipses it loses 0.0 +- 0.3% (green) and -0.2 +- 0.2% (red). So the eclipses belong to the right star.
- **Each colour alone.** Green gives -0.0031 +- 0.0004, red gives -0.0031 +- 0.0002.
- **Seasons left out.** Without 2018 the slope is -0.0030, without 2025 it is -0.0031.
- **Star sizes.** With almost no limits on the sizes and the light of the stars, the slope is still -0.0031 +- 0.0003.

## Limits

- The main eclipses alone give -0.0036 +- 0.0004 and the second eclipses alone -0.0020 +- 0.0005. Both show the turn, but they differ by 2.5 sigma. Spots on the stars or an imperfect light model could do that.
- The errors come from the scatter of the data. The seasons share the same star sizes, so they can all be off together by about 0.1 degrees.
- Few ZTF points fall in the middle of an eclipse in each year.
- ZTF cannot tell the two solutions of the entry apart (34 or 141 degrees between the orbits). Their tilts differ by less than 0.05 degrees in all these years.
- I did not test the eclipse times or the masses.

## Next steps

- At this rate the orbit is edge-on around 2041, close to the entry's "about 2040". The eclipses should keep getting deeper until then.
- One good light curve per year from a small telescope is enough to follow it.
- Only spectra or many more years can choose between the two solutions.
