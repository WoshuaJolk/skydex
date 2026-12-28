---
parent: gaia-dr4-4858371279004216192
id: light-of-the-companion
title: "Neutron star candidate Gaia DR4 4858371279004216192: the companion gives 5% of the light, so it is not one dark body"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry used the raw Gaia parallax. With Gaia's own offset, the orbit shows that the companion gives 5.2 +- 1.6% of the light. Two hidden normal stars of about 0.7 Suns, or a white dwarf and a normal star, fit. A neutron star is not needed."
reproduce:
  command: cd findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion && python3 light.py && python3 robust.py && python3 mix.py
  files:
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/light.py
      label: "Orbit on the sky against the orbit from the speeds, for all seven stars"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/light.txt
      label: "Output of light.py"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/robust.py
      label: "Controls, normal pairs, other assumptions"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/robust.txt
      label: "Output of robust.py"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/mix.py
      label: "Fit of a dark body plus one hidden normal star"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/mix.txt
      label: "Output of mix.py"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/control.py
      label: "Makes the control sample from the Gaia query"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/control.txt
      label: "Output of control.py"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/controls.csv
      label: "Control binaries"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/nss.csv
      label: "Gaia DR4 orbits"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/src.csv
      label: "Gaia DR4 source rows"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/mass.csv
      label: "Gaia DR4 mass table rows"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/eem.txt
      label: "Brightness of normal stars by weight (E. Mamajek)"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/gaia_queries.txt
      label: "Gaia queries"
    - path: findings/followups/gaia-dr4-4858371279004216192/code/light-of-the-companion/plot.json
      label: "Plot data"
  data_inputs: "Gaia DR4 nss_two_body_orbit, nss_masses, gaia_source; table of normal stars by E. Mamajek (Pecaut and Mamajek 2013)"
plot:
  mode: scatter
  x_label: "Period (days)"
  y_label: "Orbit on the sky / orbit from speeds (1 = dark companion)"
  series:
    - label: "Control binaries with faint companions (250 of 2010)"
      color: "#9ca3af"
      style: points
      points:
        - [670, 1.15]
        - [481, 1.162]
        - [463, 1.053]
        - [766, 1.022]
        - [1487, 0.962]
        - [424, 0.999]
        - [1091, 0.931]
        - [1101, 0.933]
        - [370, 0.995]
        - [298, 1.022]
        - [405, 0.956]
        - [515, 0.989]
        - [549, 0.961]
        - [478, 0.972]
        - [557, 1.049]
        - [910, 0.993]
        - [458, 1.053]
        - [1068, 1.032]
        - [445, 0.976]
        - [846, 1.05]
        - [347, 0.995]
        - [628, 0.997]
        - [951, 0.951]
        - [1236, 0.972]
        - [1013, 1.096]
        - [1078, 0.944]
        - [415, 1.063]
        - [1193, 1.05]
        - [1243, 0.868]
        - [719, 1.059]
        - [317, 0.924]
        - [849, 1.025]
        - [846, 1.01]
        - [251, 0.931]
        - [614, 1.046]
        - [1020, 1.1]
        - [759, 0.939]
        - [259, 1.103]
        - [452, 0.94]
        - [1151, 1.106]
        - [722, 1.025]
        - [417, 0.986]
        - [897, 0.977]
        - [508, 0.943]
        - [824, 1.163]
        - [1130, 0.96]
        - [259, 0.979]
        - [723, 0.954]
        - [608, 0.94]
        - [976, 1.003]
        - [702, 1.072]
        - [256, 0.997]
        - [608, 0.943]
        - [434, 1.036]
        - [1420, 1.105]
        - [331, 0.994]
        - [315, 1.001]
        - [1059, 1.044]
        - [1079, 0.978]
        - [818, 1.105]
        - [959, 1.014]
        - [1091, 1.012]
        - [1074, 1.021]
        - [1128, 1.048]
        - [558, 0.986]
        - [1185, 0.591]
        - [305, 1.049]
        - [1398, 0.46]
        - [275, 1.074]
        - [711, 0.879]
        - [625, 1.049]
        - [1279, 0.988]
        - [1458, 0.9]
        - [999, 0.981]
        - [604, 1.129]
        - [786, 1.059]
        - [272, 0.99]
        - [841, 1.032]
        - [269, 1.215]
        - [267, 1.011]
        - [1172, 1.114]
        - [1127, 1.047]
        - [282, 1.009]
        - [516, 1.034]
        - [296, 0.936]
        - [338, 0.962]
        - [708, 0.913]
        - [425, 0.987]
        - [532, 1.012]
        - [811, 0.951]
        - [486, 0.656]
        - [444, 1.013]
        - [285, 0.885]
        - [834, 0.857]
        - [1048, 0.921]
        - [429, 0.995]
        - [295, 0.959]
        - [328, 0.945]
        - [1144, 1.027]
        - [472, 1.062]
        - [741, 1.086]
        - [853, 0.969]
        - [417, 0.766]
        - [420, 0.974]
        - [440, 0.869]
        - [457, 0.432]
        - [474, 1.1]
        - [649, 1.039]
        - [717, 1.02]
        - [432, 0.957]
        - [326, 1.01]
        - [556, 1.091]
        - [271, 0.952]
        - [456, 0.818]
        - [505, 1.05]
        - [428, 1.0]
        - [328, 1.031]
        - [541, 0.94]
        - [779, 1.004]
        - [911, 0.983]
        - [667, 0.995]
        - [475, 1.025]
        - [297, 0.943]
        - [340, 1.161]
        - [547, 1.007]
        - [567, 0.86]
        - [1067, 0.79]
        - [881, 0.947]
        - [402, 0.978]
        - [348, 1.079]
        - [320, 1.085]
        - [253, 1.018]
        - [572, 1.025]
        - [1248, 1.002]
        - [1032, 0.687]
        - [363, 0.99]
        - [273, 1.007]
        - [959, 1.034]
        - [1153, 1.023]
        - [490, 1.024]
        - [825, 1.08]
        - [739, 1.014]
        - [1103, 0.973]
        - [532, 1.042]
        - [802, 0.982]
        - [411, 0.969]
        - [466, 1.082]
        - [1412, 1.003]
        - [834, 1.008]
        - [706, 1.025]
        - [606, 1.129]
        - [605, 0.964]
        - [1139, 1.108]
        - [1130, 0.505]
        - [555, 1.052]
        - [638, 0.961]
        - [454, 1.012]
        - [1152, 1.02]
        - [675, 0.993]
        - [1086, 1.071]
        - [505, 0.952]
        - [709, 1.032]
        - [721, 0.991]
        - [453, 0.537]
        - [709, 1.009]
        - [791, 1.002]
        - [503, 1.022]
        - [746, 1.018]
        - [833, 1.018]
        - [806, 0.972]
        - [696, 0.957]
        - [861, 0.964]
        - [765, 0.372]
        - [1157, 0.96]
        - [680, 0.992]
        - [277, 1.067]
        - [1092, 0.882]
        - [578, 1.071]
        - [533, 0.991]
        - [716, 0.84]
        - [454, 1.034]
        - [651, 1.138]
        - [562, 0.979]
        - [332, 1.009]
        - [510, 0.996]
        - [996, 0.951]
        - [275, 0.958]
        - [348, 1.109]
        - [456, 1.037]
        - [842, 1.03]
        - [1026, 0.936]
        - [1330, 0.925]
        - [1138, 0.944]
        - [949, 1.021]
        - [900, 1.011]
        - [1361, 0.932]
        - [826, 0.993]
        - [1202, 0.262]
        - [952, 1.014]
        - [995, 0.967]
        - [550, 1.042]
        - [881, 0.974]
        - [932, 1.001]
        - [470, 0.964]
        - [1008, 0.953]
        - [838, 0.955]
        - [653, 0.984]
        - [475, 0.879]
        - [1078, 0.96]
        - [1002, 0.28]
        - [255, 0.881]
        - [1442, 0.976]
        - [902, 0.989]
        - [1097, 1.02]
        - [1038, 0.952]
        - [500, 0.93]
        - [324, 0.957]
        - [627, 0.982]
        - [584, 1.051]
        - [561, 0.926]
        - [939, 1.123]
        - [751, 0.978]
        - [547, 0.973]
        - [769, 1.09]
        - [1120, 0.977]
        - [525, 1.047]
        - [422, 1.014]
        - [567, 0.962]
        - [411, 1.016]
        - [836, 0.949]
        - [341, 1.064]
        - [752, 0.968]
        - [1065, 1.093]
        - [934, 1.004]
        - [590, 1.257]
        - [868, 1.047]
        - [795, 1.064]
        - [340, 0.994]
        - [410, 0.976]
        - [423, 1.054]
        - [1191, 0.899]
        - [310, 0.999]
        - [1257, 0.875]
        - [282, 1.005]
        - [373, 0.568]
        - [294, 1.058]
        - [596, 1.027]
        - [517, 1.02]
        - [416, 1.02]
        - [885, 0.91]
    - label: "Six sister entries"
      color: "#2563eb"
      style: points
      points:
        - [1169.5, 0.922]
        - [456.1, 0.924]
        - [314.9, 1.015]
        - [644.6, 0.927]
        - [1290.6, 0.873]
        - [909.2, 0.875]
    - label: "4858371279004216192"
      color: "#dc2626"
      style: points
      points:
        - [795.4, 0.905]
evidence:
  - label: "Orbit on the sky / orbit from speeds"
    value: "0.905 +- 0.026 with the offset (0.946 raw); 1 = dark"
  - label: "Light of the companion"
    value: "5.2 +- 1.6% of the star; Gaia DR4 mass table: 5.1% (3.5 to 6.8%)"
  - label: "Two equal normal stars"
    value: "Fit: 1.44 Suns together, 5.7% of the light"
  - label: "White dwarf and a normal star"
    value: "Fit: 0.72 (0.62 to 0.84) and 0.80 Suns"
  - label: "Control: 4211 similar binaries"
    value: "Ratio 1.023 raw, 0.998 with the offset"
---

The entry says that a star of 1.40 Suns circles a dark companion of 1.53 +- 0.10 Suns, maybe a neutron star. The main proof is a comparison. The orbit on the sky follows the light of both stars. The orbit from the speeds follows only the visible star. If both have the same size, the companion is dark. I repeated this test.

## Findings

**The companion is probably not dark.** The size on the sky needs the distance. Gaia parallaxes have a small known offset, and Gaia DR4 lists it for each star. Here the parallax is 1.384 mas and the offset is -0.063 mas.

| Parallax used | Orbit on the sky / orbit from speeds | Meaning |
|---|---|---|
| Raw | 0.946 | Nearly dark |
| **With the Gaia DR4 offset** | **0.905 +- 0.026** | The companion gives 5.2 +- 1.6% of the light |

The entry gives 1.045 +- 0.031, which is this ratio the other way round with the raw parallax. The mass table of Gaia DR4 uses the offset. It lists 5.1% (3.5 to 6.8%) of light for this companion.

**Normal stars and white dwarfs can explain it.**

| Companion | Fit (chi2, lower is better) | Weights (Suns) |
|---|---|---|
| One dark body | 10.0 | 1.35 |
| Two equal normal stars | 2.6 | 0.72 + 0.72 |
| White dwarf and a normal star | 0.0 | 0.72 (0.62 to 0.84) and 0.80 (0.71 to 0.88) |

The last model has one more free number, so it fits best by design. But both models with hidden stars fit much better than one dark body. And if the companion were fully dark, its weight would be only about 1.3 Suns. This is also possible for a white dwarf.

## Controls

- **Control binaries.** I made the same test on 4211 Gaia DR4 binaries of the same solution type, with faint companions of 0.2 to 0.55 Suns and similar parallaxes. The ratio must be close to 1. With the raw parallax it is 1.023 +- 0.001. With the offset it is 0.998 +- 0.001. If all these companions are small normal stars, their own light should give 0.986. So an error of about 1% may remain. This is much smaller than the effect here, and it would hide light, not add it.
- **Outliers.** A few normal binaries miss the ratio by more than their errors say. This star is 3.7 errors below 1. Of 2010 controls, 2.7% are more than 3.3 errors below their expected value. For the 374 controls with very stretched orbits like this one, it is also 2.7%. So this star alone is a strong hint, but not a proof. Some of these controls may also have hidden light.
- **Sister entries.** Six more entries of the same author have the same type of companion. Five of them also have a ratio below 1. The table is in my follow-up on Gaia DR4 585288662443369344.
- **Other assumptions.** The fit of a normal pair stays good (chi2 of 6.0 or less) if normal stars are 0.3 mag fainter, if there is no dust, or if the visible star is 0.1 to 0.2 Suns lighter or 0.1 heavier. With half of the offset, one dark body has 6.2 and a normal pair 4.5.

## Limits

- The result needs the parallax offset. With the raw parallaxes, all seven stars fit a dark companion.
- The offset is an average. For one star it can differ a little.
- The weights of the visible stars come from Gaia models. I used those of the Gaia DR4 mass table.
- I used the Gaia tables and not the single measurements, because the Gaia server for single passes did not answer.

## Next steps

- Take a red or infrared spectrum. A star of 0.7 to 0.8 Suns gives more light there than in visible light. If the companion is a close pair, its lines move within hours or days.
- Update the mass in the entry with the parallax offset.
