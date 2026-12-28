---
parent: gaia-dr4-585288662443369344
id: light-of-the-companion
title: "Neutron star candidate Gaia DR4 585288662443369344: a white dwarf and a normal star fit, like in six similar entries"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry used the raw Gaia parallax. With Gaia's offset, the companion gives about 8% of the light. A white dwarf of 1.1 Suns with a hidden star of 0.9 Suns fits. I also tested six sister entries. None of the seven needs a neutron star."
reproduce:
  command: cd findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion && python3 light.py && python3 robust.py && python3 mix.py
  files:
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/light.py
      label: "Orbit on the sky against the orbit from the speeds, for all seven stars"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/light.txt
      label: "Output of light.py"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/robust.py
      label: "Controls, normal pairs, other assumptions"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/robust.txt
      label: "Output of robust.py"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/mix.py
      label: "Fit of a dark body plus one hidden normal star"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/mix.txt
      label: "Output of mix.py"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/control.py
      label: "Makes the control sample from the Gaia query"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/control.txt
      label: "Output of control.py"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/controls.csv
      label: "Control binaries"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/nss.csv
      label: "Gaia DR4 orbits"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/src.csv
      label: "Gaia DR4 source rows"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/mass.csv
      label: "Gaia DR4 mass table rows"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/eem.txt
      label: "Brightness of normal stars by weight (E. Mamajek)"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/gaia_queries.txt
      label: "Gaia queries"
    - path: findings/followups/gaia-dr4-585288662443369344/code/light-of-the-companion/plot.json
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
        - [795.4, 0.905]
    - label: "585288662443369344"
      color: "#dc2626"
      style: points
      points:
        - [909.2, 0.875]
evidence:
  - label: "Orbit on the sky / orbit from speeds"
    value: "0.875 +- 0.047 with the offset (0.936 raw); 1 = dark"
  - label: "Light of the companion"
    value: "8 +- 3.5% of the star; Gaia DR4 mass table: 7.6% (4 to 11%)"
  - label: "Weight if fully dark"
    value: "1.6 Suns (entry: 1.88)"
  - label: "Best fit with a hidden normal star"
    value: "Dark body of 1.06 Suns (0.92 to 1.28) and a star of 0.89"
  - label: "All seven entries together"
    value: "Mean light 4.3 +- 1.0%; seven random controls look like this in 0.1% of cases"
---

The entry says that a star of 1.36 Suns circles a dark companion of 1.88 Suns, maybe a neutron star. The main proof is a comparison. The orbit on the sky follows the light of both stars. The orbit from the speeds follows only the visible star. If both have the same size, the companion is dark. The same author has six more entries of this kind without a follow-up, so I tested all seven.

## Findings

**The entry used the raw parallax.** The size on the sky needs the distance. Gaia parallaxes have a small known offset, and Gaia DR4 lists it for each star. Here the parallax is 0.891 mas and the offset is -0.062 mas. I get these results (1 means a dark companion, less than 1 means that it shines):

| Star | Ratio, raw | Ratio, with offset | Light of the companion | Gaia DR4 mass table |
|---|---|---|---|---|
| **585288662443369344** | 0.94 | 0.875 +- 0.047 | 8.0 +- 3.5% | 7.6% (4.0 to 11.4) |
| 4858371279004216192 | 0.95 | 0.905 +- 0.026 | 5.2 +- 1.6% | 5.1% (3.5 to 6.8) |
| 4798783250633738496 | 0.92 | 0.873 +- 0.052 | 7.3 +- 3.5% | 7.2% (3.6 to 11.1) |
| 3082412751767070720 | 0.96 | 0.924 +- 0.044 | 4.3 +- 2.7% | 3.9% (1.2 to 6.5) |
| 1874164131285937408 | 0.98 | 0.922 +- 0.068 | 4.3 +- 4.1% | 4.5% (0.2 to 8.7) |
| 345412574298262656 | 0.98 | 0.927 +- 0.074 | 3.9 +- 4.2% | 4.9% (-1.3 to 11.8) |
| 3138415654972991488 | 1.04 | 1.015 +- 0.050 | -0.7 +- 2.4% | -0.9% (-3.5 to 1.8) |

The entries give this ratio the other way round. Their value for this star is 1.044, close to the inverse of my raw value (1.07). Gaia's own mass table uses the offset and agrees with me.

**Six of the seven companions seem to shine.** For most stars alone, the sign is weak (1 to 2.7 errors). But together the mean light is 4.3 +- 1.0%.

**No neutron star is needed.** I fitted a dark body together with one hidden normal star. The ranges are 90%.

| Star | Entry | If fully dark | Dark body, with a hidden star |
|---|---|---|---|
| **585288662443369344** | 1.88 | 1.6 | 1.06 (0.92 to 1.28) |
| 4858371279004216192 | 1.53 | 1.3 to 1.35 | 0.72 (0.62 to 0.84) |
| 4798783250633738496 | 1.57 | 1.3 | 0.68 (0.58 to 0.84) |
| 3082412751767070720 | 1.50 | 1.35 | 0.82 (0.72 to 1.16) |
| 1874164131285937408 | 1.50 | 1.35 | 0.72 (0.62 to 1.22) |
| 345412574298262656 | 1.40 | 1.3 | 0.60 (0.50 to 1.14) |
| 3138415654972991488 | 1.35 | 1.35 | 1.14 (0.72 to 1.20) |

All these dark bodies can be white dwarfs, which go up to about 1.4 Suns. Even if the companions are fully dark, six of the seven have only 1.3 to 1.35 Suns. This is also within the range of white dwarfs.

**For 585288662443369344:** if the companion is fully dark, it has 1.6 Suns. That is a neutron star or two white dwarfs. It misses the data by 2.3 errors. A white dwarf of 1.06 Suns with a star of 0.89 Suns fits better. A pair of two equal normal stars does not fit. It would give too much light for its weight.

## Controls

- **Control binaries.** I made the same test on 4211 Gaia DR4 binaries of the same solution type, with faint companions of 0.2 to 0.55 Suns and similar parallaxes. The ratio must be close to 1. With the raw parallax it is 1.023 +- 0.001. With the offset it is 0.998 +- 0.001. If all these companions are small normal stars, their own light should give 0.986. So an error of about 1% may remain. This is much smaller than the effect here, and it would hide light, not add it.
- **Outliers.** Some normal binaries miss the ratio by more than their errors say. 2.7% are more than 3.3 errors too low. So I did not rely on the errors alone. I drew seven random controls many times. In only 0.1% of the draws the middle value was as low as for the seven entries.
- **Other assumptions.** A normal pair stays excluded for this star if normal stars are 0.3 mag fainter than my table, if there is no dust, or if the visible star is 0.2 Suns lighter.

## Limits

- The result needs the parallax offset. With the raw parallaxes, all seven stars fit a dark companion.
- The offset is an average. For one star it can differ a little.
- The weights of the visible stars come from Gaia models. I used those of the Gaia DR4 mass table.
- I used the Gaia tables and not the single measurements, because the Gaia server for single passes did not answer.
- For this star alone, a fully dark companion is not excluded.

## Next steps

- Take a spectrum in red or infrared light and look for the lines of a star of about 0.9 Suns. It would give about 8% of the visible light, and more in the infrared.
- 3138415654972991488 is the only one of the seven with no sign of light. It is the best one to follow as a single dark body, but its weight fits a heavy white dwarf.
