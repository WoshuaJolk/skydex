---
parent: six-stars-faded-away-hendrik
id: ophiuchus-star-back-since-2020-with-slow-waves
title: "J173200.6-093946: back since spring 2020, with slow waves, no orbital signal, and no other gap on images since 1954"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "ZTF shows the return of this Ophiuchus star in spring 2020 and slow waves since then, with a dip of about a quarter in 2023. No period of 1 to 12 hours shows up. The star was present on every older image from 1954 to 2014. A gas-fed pair and dust both remain possible."
reproduce:
  command: cd findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves && sh fetch.sh && python3 al.py && python3 per.py && python3 two.py z_oph two_oph.json && python3 img.py && python3 fin.py && python3 bias.py && python3 plates.py
  files:
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/fetch.sh
      label: "Gets the public data"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/al.py
      label: "Turns the ZTF alerts into a table"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/alerts.csv
      label: "ZTF alerts, r (2) and g (1)"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/per.py
      label: "Period search over a wide range"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/fin.py
      label: "Yearly light, colour, quick changes, period limit"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/fin.txt
      label: "Output of fin.py"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/bias.py
      label: "Tests how the detection limit changes the colour result"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/bias.txt
      label: "Output of bias.py"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/zall.py
      label: "Gets ZTF images"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/two.py
      label: "Fits the star and field stars in each image"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/img.py
      label: "Light by year from the images, with field stars"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/img.txt
      label: "Output of img.py"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/plates.py
      label: "Star on old sky survey plates"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/plates.txt
      label: "Output of plates.py"
    - path: findings/followups/six-stars-faded-away-hendrik/code/ophiuchus-star-back-since-2020-with-slow-waves/e_gaia.csv
      label: "Gaia DR4 points of the entry, used again"
  data_inputs: "ZTF alerts (ALeRCE) and images (IRSA); Pan-STARRS DR2; Digitized Sky Survey plates (STScI); NOIRLab Source Catalog DR2; Gaia DR3 star list and Gaia DR4 photometry of the entry"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Light (1 = level of 2022)"
  series:
    - label: "ZTF alerts r, 10-day medians"
      color: "#dc2626"
      style: points
      points:
        - [2020.394, 0.623]
        - [2020.453, 0.642]
        - [2020.478, 0.748]
        - [2020.507, 0.688]
        - [2020.535, 0.736]
        - [2021.094, 1.007]
        - [2021.099, 1.09]
        - [2021.225, 0.908]
        - [2021.248, 1.114]
        - [2021.276, 0.879]
        - [2021.302, 0.987]
        - [2021.338, 1.051]
        - [2021.353, 0.916]
        - [2021.414, 1.009]
        - [2021.44, 0.99]
        - [2021.462, 1.03]
        - [2021.494, 1.122]
        - [2021.52, 1.081]
        - [2021.579, 1.024]
        - [2021.625, 1.027]
        - [2021.647, 1.094]
        - [2021.685, 1.021]
        - [2021.712, 1.135]
        - [2021.739, 1.121]
        - [2022.151, 1.017]
        - [2022.264, 1.023]
        - [2022.288, 1.033]
        - [2022.315, 1.13]
        - [2022.342, 0.997]
        - [2022.368, 1.097]
        - [2022.393, 1.023]
        - [2022.423, 0.973]
        - [2022.453, 1.036]
        - [2022.48, 1.084]
        - [2022.501, 0.97]
        - [2022.536, 1.055]
        - [2022.565, 0.957]
        - [2022.586, 0.948]
        - [2022.619, 0.965]
        - [2022.644, 0.818]
        - [2022.665, 0.974]
        - [2022.727, 0.951]
        - [2022.751, 0.843]
        - [2023.066, 0.805]
        - [2023.082, 0.847]
        - [2023.274, 0.714]
        - [2023.303, 0.828]
        - [2023.322, 0.747]
        - [2023.383, 0.762]
        - [2023.409, 0.74]
        - [2023.437, 0.845]
        - [2023.469, 0.765]
        - [2023.484, 0.718]
        - [2023.523, 0.727]
        - [2023.545, 0.694]
        - [2023.597, 0.7]
        - [2023.655, 0.688]
        - [2023.705, 0.783]
        - [2024.04, 0.739]
        - [2024.237, 0.92]
        - [2024.263, 0.938]
        - [2024.289, 0.804]
        - [2024.308, 1.037]
        - [2024.343, 0.932]
        - [2024.364, 0.983]
        - [2024.399, 0.994]
        - [2024.418, 0.907]
        - [2024.447, 0.978]
        - [2024.478, 0.969]
        - [2024.51, 1.028]
        - [2024.529, 1.098]
        - [2024.561, 1.043]
        - [2024.588, 0.929]
        - [2024.614, 0.99]
        - [2024.641, 1.07]
        - [2024.665, 0.933]
        - [2024.698, 0.929]
        - [2025.054, 1.349]
        - [2025.136, 1.127]
        - [2025.224, 0.965]
        - [2025.27, 0.976]
        - [2025.303, 0.988]
        - [2025.331, 0.982]
        - [2025.358, 1.004]
        - [2025.382, 1.032]
        - [2025.406, 0.976]
        - [2025.434, 0.991]
        - [2025.461, 0.966]
        - [2025.488, 1.048]
        - [2025.514, 0.977]
        - [2025.543, 0.901]
        - [2025.574, 0.907]
        - [2025.625, 0.84]
        - [2025.653, 0.79]
        - [2025.683, 0.905]
        - [2025.706, 0.949]
        - [2025.738, 0.89]
        - [2026.054, 0.856]
        - [2026.096, 0.811]
        - [2026.149, 0.842]
        - [2026.207, 0.897]
        - [2026.229, 0.816]
        - [2026.288, 0.863]
        - [2026.312, 0.845]
        - [2026.338, 0.928]
        - [2026.364, 0.872]
        - [2026.388, 0.861]
        - [2026.426, 0.882]
        - [2026.447, 0.809]
        - [2026.474, 0.841]
        - [2026.505, 0.953]
        - [2026.531, 0.935]
        - [2026.555, 0.928]
        - [2026.587, 0.923]
        - [2026.608, 0.939]
        - [2026.638, 0.865]
        - [2026.665, 0.925]
    - label: "ZTF alerts g, 10-day medians"
      color: "#16a34a"
      style: points
      points:
        - [2020.315, 0.722]
        - [2020.399, 0.677]
        - [2020.449, 0.643]
        - [2020.48, 0.816]
        - [2020.537, 0.756]
        - [2021.138, 1.476]
        - [2021.216, 1.148]
        - [2021.276, 0.958]
        - [2021.298, 1.062]
        - [2021.357, 1.169]
        - [2021.384, 1.235]
        - [2021.416, 1.081]
        - [2021.434, 1.012]
        - [2021.498, 1.245]
        - [2021.522, 1.179]
        - [2021.58, 1.109]
        - [2021.6, 1.092]
        - [2021.658, 1.122]
        - [2021.684, 1.218]
        - [2022.264, 1.084]
        - [2022.318, 1.11]
        - [2022.394, 0.952]
        - [2022.424, 1.029]
        - [2022.508, 1.065]
        - [2022.563, 0.866]
        - [2022.584, 0.998]
        - [2022.623, 0.847]
        - [2022.641, 0.917]
        - [2022.668, 1.022]
        - [2022.719, 0.9]
        - [2023.302, 0.728]
        - [2023.319, 0.817]
        - [2023.384, 0.78]
        - [2023.405, 0.794]
        - [2023.468, 0.783]
        - [2023.483, 0.798]
        - [2023.546, 0.805]
        - [2023.622, 0.598]
        - [2024.261, 0.909]
        - [2024.343, 0.988]
        - [2024.365, 0.974]
        - [2024.417, 0.914]
        - [2024.447, 1.038]
        - [2024.509, 0.886]
        - [2024.589, 1.014]
        - [2024.642, 1.012]
        - [2024.668, 1.058]
        - [2025.161, 1.105]
        - [2025.227, 1.166]
        - [2025.27, 1.031]
        - [2025.389, 1.083]
        - [2025.406, 0.979]
        - [2025.46, 1.252]
        - [2025.49, 1.227]
        - [2025.512, 1.01]
        - [2025.545, 0.993]
        - [2025.573, 1.032]
        - [2025.625, 0.89]
        - [2025.713, 0.917]
        - [2026.229, 0.755]
        - [2026.288, 0.969]
        - [2026.303, 0.986]
        - [2026.363, 0.938]
        - [2026.388, 1.035]
        - [2026.448, 0.943]
        - [2026.471, 1.005]
        - [2026.509, 0.995]
        - [2026.533, 0.992]
        - [2026.554, 1.117]
        - [2026.586, 1.005]
        - [2026.609, 0.983]
        - [2026.668, 0.87]
    - label: "ZTF images r"
      color: "#111827"
      style: points
      points:
        - [2018.27, 0.044]
        - [2018.305, 0.016]
        - [2018.349, -0.021]
        - [2018.392, -0.097]
        - [2018.423, 0.004]
        - [2018.466, -0.05]
        - [2018.474, -0.001]
        - [2018.507, 0.018]
        - [2018.617, -0.044]
        - [2019.313, -0.013]
        - [2019.553, 0.05]
        - [2019.561, 0.07]
        - [2020.178, 0.159]
        - [2020.487, 0.574]
        - [2021.347, 0.931]
        - [2021.352, 0.908]
        - [2021.415, 1.027]
        - [2021.524, 1.13]
        - [2021.53, 1.149]
        - [2021.535, 1.181]
        - [2021.672, 1.095]
        - [2022.261, 1.003]
        - [2022.335, 1.056]
        - [2022.392, 1.036]
        - [2022.543, 0.966]
        - [2022.595, 0.929]
        - [2022.638, 0.82]
        - [2022.644, 0.879]
        - [2022.655, 0.908]
        - [2022.66, 0.997]
        - [2022.666, 1.033]
        - [2022.748, 0.709]
        - [2023.302, 0.959]
        - [2023.304, 0.834]
        - [2023.307, 0.939]
        - [2023.315, 0.786]
        - [2023.474, 0.607]
        - [2023.479, 0.691]
        - [2023.567, 0.769]
        - [2023.588, 0.67]
        - [2023.682, 0.631]
        - [2023.698, 0.844]
        - [2024.216, 0.861]
        - [2024.35, 0.934]
        - [2024.375, 1.054]
        - [2024.41, 0.728]
        - [2024.495, 1.04]
        - [2024.517, 1.058]
        - [2024.531, 1.181]
        - [2024.533, 1.14]
        - [2024.673, 1.033]
        - [2025.229, 1.002]
        - [2025.325, 1.117]
        - [2025.42, 1.01]
        - [2025.467, 1.087]
        - [2025.483, 1.163]
        - [2025.642, 0.777]
        - [2025.653, 0.748]
        - [2025.658, 1.051]
        - [2025.661, 0.695]
        - [2026.212, 0.773]
        - [2026.22, 0.848]
        - [2026.234, 0.7]
        - [2026.291, 0.838]
        - [2026.442, 0.806]
        - [2026.461, 0.876]
        - [2026.474, 0.825]
        - [2026.507, 0.869]
        - [2026.51, 0.937]
        - [2026.526, 0.974]
        - [2026.535, 0.982]
        - [2026.537, 0.996]
        - [2026.548, 0.838]
        - [2026.627, 0.913]
    - label: "Gaia G (own scale)"
      color: "#6b7280"
      style: points
      points:
        - [2015.142, 1.074]
        - [2015.221, 1.161]
        - [2015.282, 1.011]
        - [2015.677, 0.997]
        - [2015.678, 0.935]
        - [2015.766, 0.932]
        - [2015.766, 1.02]
        - [2015.817, 0.948]
        - [2015.817, 0.978]
        - [2016.17, 0.984]
        - [2016.261, 0.971]
        - [2016.575, 0.903]
        - [2016.575, 0.658]
        - [2016.576, 0.748]
        - [2016.576, 0.635]
        - [2016.597, 0.694]
        - [2016.598, 0.834]
        - [2016.598, 0.634]
        - [2016.706, 0.684]
        - [2016.706, 0.617]
        - [2016.812, 0.653]
        - [2016.812, 0.786]
        - [2016.835, 0.713]
        - [2016.835, 0.689]
        - [2016.836, 0.617]
        - [2016.836, 0.648]
        - [2017.071, 0.245]
        - [2017.071, 0.269]
evidence:
  - label: "Return"
    value: "0.16 of normal light on 6 March 2020, about 0.55 on 16 April, full by 2021"
  - label: "Dip in 2023"
    value: "r 19.46 against 19.16 in 2022 and 19.21 in 2024"
  - label: "Same in 74 images, 2023"
    value: "0.78 +- 0.05 of normal; field stars steady to about 1%"
  - label: "Period of 1 to 12 hours"
    value: "none; a wave of half-height 0.05 mag would have been found"
  - label: "Colour change g/r in the waves"
    value: "about 1.1 after correction; normal dust gives 1.3 to 1.4"
  - label: "Older images with the star present"
    value: "1954, 1982, 1989, 1997, 2010 to 2014"
---

The entry lists six stars that faded away. This report covers only one, J173200.6-093946 in Ophiuchus. The entry suggests a close pair in which gas flows onto a compact star. **The star is back and has stayed. I found no sign of an orbit, so the pair is still not proven.** I did not test the other five stars.

## Findings

**1. The full story in time.**

| When | Light |
|---|---|
| 1954, 1982, 1989, 1997 (plates) | present, close to its later brightness |
| 2010 to 2014 (Pan-STARRS, DECam) | present and steady |
| Early 2015 to March 2016 (Gaia) | normal |
| July to November 2016 | about 0.7 of normal |
| January 2017 | about 0.25 |
| April to September 2018 | 0.00 +- 0.02 |
| 6 March 2020 | 0.16 |
| 16 April 2020 | about 0.55 |
| 2021 and later | back to normal, with slow waves |

So the star went down over more than half a year, and it came back faster. It was below half of its light for about three years.

**2. Slow waves since the return.** These are yearly medians from the ZTF alerts.

| Year | r | g |
|---|---|---|
| 2020 | 19.58 | 20.46 |
| 2021 | 19.13 | 19.96 |
| 2022 | 19.16 | 20.08 |
| 2023 | **19.46** | **20.32** |
| 2024 | 19.21 | 20.09 |
| 2025 | 19.21 | 20.03 |
| 2026 | 19.30 | 20.10 |

In 2023 the star lost about a quarter of its light, and then recovered. It has not switched off again up to September 2026.

**3. No orbital signal.** Close pairs of this kind have orbits of a few hours. I searched 1,145 points for periods from 1 to 12 hours. The best peak is no higher than in shuffled data. I also added made-up waves. A half-height of 0.05 mag was found in 40 of 40 tests, and 0.04 mag in 37 of 40.

**4. No quick flicker seen.** Two r points of the same night, more than half an hour apart, differ by 0.14 mag on average (48 pairs). The stated errors alone would allow 0.23. Stars fed by gas usually flicker, but a flicker below about 0.1 mag would be hidden here.

**5. Colour does not decide it.** When the star fades by 1 mag in r, g seems to fade by only 0.91 +- 0.06. This looks like a clear "no" to dust, which gives 1.3 to 1.4. **But it is mostly an effect of the detection limit:** faint g points are missing. With made-up data and the real limits, a true value of 1.1 gives the measured 0.90 +- 0.08. A true 1.35 gives 1.07 +- 0.11. So normal dust is less likely, but not excluded.

**6. The star is hot.** Its colour is g-r 0.7. The dust maps give a reddening E(B-V) of 0.8 in this direction. If all that dust lies in front of the star, its own g-r is about -0.1. This supports the entry, which calls it blue. On the blue plate of 1954, which also records near-ultraviolet light, it looks about one magnitude brighter than its g value.

## What it means

A gas-fed pair that sometimes switches off (the VY Sculptoris type) still fits: a hot star, long gaps, slow waves. Dust passing in front of a hot star also still fits. The missing orbital signal is no proof against a pair, because pairs seen from above show almost none.

## Controls

- **Images against alerts.** I measured 74 ZTF r images on my own, without the alerts. They give 0.78 +- 0.05 in 2023, 0.97 in 2022 and 1.04 in 2024.
- **Field stars.** Ten field stars in the same images have yearly medians within about 1% of their normal level.
- **Shuffled data and made-up signals** for the period, and **made-up data with real limits** for the colour.
- **Plates.** The star was compared with nearby stars of known brightness on each plate.

## Limits

- The alerts need a clear detection. Faint nights are missing, mostly in g.
- The image server was very slow today. I used 74 r images of 276 possible nights.
- The star is near the limit of the old plates. They show that it was there, but not its exact brightness. A gap of a few years between the plates would be missed.
- The period search covers steady waves only.

## Next steps

- **One spectrum decides it.** Hydrogen or helium emission lines mean a gas-fed pair. A normal hot star means dust.
- One night of fast images on a larger telescope would show or exclude flicker.
- Watch for the next fade. ZTF object name: ZTF20aavdasu.
