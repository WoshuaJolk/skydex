---
parent: gaia-dr4-2870538750879109504-dusty-episode
id: very-small-grains-since-2012
title: "The dust in front of this star has very small grains, and the dimming began in 2012, after full light in 2010 and 2011"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Three data sets show that the dust dims blue light much more than red, more than normal interstellar dust or soot. Old images show full light in 2010 and 2011 and a fade from 2012. Jumps of 1 mag in the PTF catalogue in 2011 are not real."
reproduce:
  command: cd findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012 && python3 colour.py && python3 level.py && python3 more.py && sh images.sh && python3 phot.py
  files:
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/colour.py
      label: "Colour of the dust, ZTF and Gaia"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/colour.txt
      label: "Output of colour.py"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/level.py
      label: "Old brightness against 2022"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/level.txt
      label: "Output of level.py"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/level.csv
      label: "Table of level.py"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/more.py
      label: "Pan-STARRS colours, warm dust, speed"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/more.txt
      label: "Output of more.py"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/images.sh
      label: "Gets the PTF images"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/ptf_images.txt
      label: "List of PTF images"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/phot.py
      label: "Photometry of the PTF images"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/phot.txt
      label: "Output of phot.py"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/ptf.tbl
      label: "PTF catalogue values (wrong for this star)"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/ztf_dr24_photometry.csv
      label: "ZTF data of the entry"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/gaia_panstarrs_epochs.csv
      label: "Gaia and Pan-STARRS data of the entry"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/gaia_visits.csv
      label: "Gaia DR4 G, BP, RP visits"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/ps1_field.csv
      label: "Pan-STARRS stars in the field"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/ztf_field_g.csv
      label: "ZTF g stars in the field"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/ztf_field_r.csv
      label: "ZTF r stars in the field"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/neo.tbl
      label: "NEOWISE data"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/mep.tbl
      label: "WISE 2010 data"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/f_G.txt
      label: "Gaia G filter"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/f_Gbp.txt
      label: "Gaia BP filter"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/f_Grp.txt
      label: "Gaia RP filter"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/z_g.txt
      label: "ZTF g filter"
    - path: findings/followups/gaia-dr4-2870538750879109504-dusty-episode/code/very-small-grains-since-2012/z_r.txt
      label: "ZTF r filter"
  data_inputs: "Pan-STARRS1 DR2 detections (MAST); PTF images and light-curve table (IRSA); ZTF light curves (IRSA and from the entry); Gaia DR4 epoch photometry G, BP, RP (ESA, bulk files); WISE and NEOWISE (IRSA); filter curves (SVO)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Fade in g (mag); the deep dip of 2020 is cut off"
  series:
    - label: "Pan-STARRS g"
      color: "#16a34a"
      style: points
      points:
        - [2010.678, 0.013]
        - [2010.762, 0.011]
        - [2011.655, 0.039]
        - [2013.738, 0.267]
    - label: "PTF images, g"
      color: "#2563eb"
      style: points
      points:
        - [2011.482, 0.015]
        - [2011.491, 0.021]
        - [2011.499, 0.024]
        - [2011.587, 0.016]
        - [2011.589, -0.008]
        - [2011.646, 0.017]
        - [2011.646, 0.029]
        - [2011.654, 0.029]
        - [2011.654, 0.025]
        - [2011.663, 0.031]
        - [2011.663, 0.047]
        - [2011.671, 0.012]
        - [2011.671, 0.05]
        - [2011.721, 0.031]
        - [2011.731, 0.012]
        - [2011.731, 0.01]
        - [2011.74, 0.02]
        - [2011.74, 0.031]
        - [2011.753, 0.027]
        - [2011.802, 0.031]
        - [2011.822, 0.034]
        - [2012.769, 0.185]
        - [2012.774, 0.171]
        - [2012.867, 0.155]
        - [2012.872, 0.207]
        - [2014.661, 0.43]
        - [2014.671, 0.453]
        - [2014.682, 0.421]
        - [2014.705, 0.47]
        - [2014.719, 0.484]
        - [2014.721, 0.485]
        - [2014.727, 0.486]
        - [2014.732, 0.499]
        - [2014.749, 0.559]
        - [2014.754, 0.529]
        - [2014.762, 0.602]
        - [2014.773, 0.63]
        - [2014.781, 0.593]
        - [2014.789, 0.589]
        - [2014.792, 0.602]
        - [2014.797, 0.608]
        - [2014.803, 0.592]
        - [2014.808, 0.582]
        - [2014.814, 0.575]
        - [2014.822, 0.51]
        - [2014.828, 0.541]
    - label: "ZTF g, groups of 8 days (from the entry)"
      color: "#dc2626"
      style: points
      points:
        - [2018.349, 0.531]
        - [2018.401, 0.431]
        - [2018.419, 0.431]
        - [2018.439, 0.463]
        - [2018.464, 0.519]
        - [2018.489, 0.457]
        - [2018.505, 0.475]
        - [2018.532, 0.46]
        - [2018.553, 0.474]
        - [2018.569, 0.478]
        - [2018.596, 0.487]
        - [2018.618, 0.48]
        - [2018.634, 0.46]
        - [2018.664, 0.446]
        - [2018.681, 0.482]
        - [2018.703, 0.503]
        - [2018.724, 0.56]
        - [2018.737, 0.555]
        - [2018.766, 0.518]
        - [2018.837, 0.647]
        - [2018.853, 0.707]
        - [2018.878, 0.71]
        - [2018.926, 0.677]
        - [2018.963, 0.513]
        - [2018.994, 0.506]
        - [2019.013, 0.484]
        - [2019.027, 0.464]
        - [2019.052, 0.493]
        - [2019.414, 0.268]
        - [2019.426, 0.233]
        - [2019.447, 0.23]
        - [2019.469, 0.205]
        - [2019.495, 0.209]
        - [2019.519, 0.233]
        - [2019.538, 0.241]
        - [2019.561, 0.219]
        - [2019.577, 0.235]
        - [2019.598, 0.231]
        - [2019.624, 0.248]
        - [2019.651, 0.268]
        - [2019.661, 0.261]
        - [2019.69, 0.278]
        - [2019.712, 0.309]
        - [2019.729, 0.308]
        - [2019.76, 0.334]
        - [2019.773, 0.348]
        - [2019.789, 0.353]
        - [2019.824, 0.36]
        - [2019.843, 0.359]
        - [2019.862, 0.389]
        - [2019.888, 0.416]
        - [2019.898, 0.446]
        - [2019.95, 0.537]
        - [2019.997, 0.363]
        - [2020.018, 0.345]
        - [2020.035, 0.315]
        - [2020.066, 0.333]
        - [2020.082, 0.319]
        - [2020.097, 0.358]
        - [2020.312, 0.239]
        - [2020.411, 0.315]
        - [2020.457, 0.308]
        - [2020.477, 0.29]
        - [2020.499, 0.271]
        - [2020.522, 0.255]
        - [2020.542, 0.283]
        - [2020.562, 0.27]
        - [2020.588, 0.254]
        - [2020.608, 0.251]
        - [2020.629, 0.252]
        - [2020.652, 0.233]
        - [2020.671, 0.243]
        - [2020.704, 0.233]
        - [2020.72, 0.497]
        - [2020.74, 0.738]
        - [2020.763, 0.269]
        - [2020.785, 0.175]
        - [2020.796, 0.178]
        - [2020.829, 0.425]
        - [2020.842, 0.719]
        - [2020.873, 0.803]
        - [2020.893, 0.176]
        - [2020.913, 0.187]
        - [2020.938, 0.151]
        - [2020.959, 0.14]
        - [2020.977, 0.145]
        - [2021.006, 0.139]
        - [2021.022, 0.139]
        - [2021.045, 0.143]
        - [2021.097, 0.071]
        - [2021.445, -0.002]
        - [2021.465, 0.012]
        - [2021.487, -0.003]
        - [2021.507, 0.013]
        - [2021.53, -0.003]
        - [2021.552, 0.019]
        - [2021.579, 0.009]
        - [2021.593, 0.011]
        - [2021.619, 0.014]
        - [2021.638, 0.014]
        - [2021.661, 0.017]
        - [2021.683, 0.014]
        - [2021.703, 0.024]
        - [2021.722, 0.015]
        - [2021.746, 0.003]
        - [2021.776, 0.014]
        - [2021.79, 0.018]
        - [2021.809, 0.02]
        - [2021.836, 0.013]
        - [2021.857, 0.019]
        - [2021.883, 0.02]
        - [2021.891, 0.023]
        - [2021.918, 0.02]
        - [2022.434, -0.022]
        - [2022.445, -0.011]
        - [2022.47, -0.026]
        - [2022.491, -0.014]
        - [2022.517, -0.011]
        - [2022.558, -0.019]
        - [2022.582, -0.015]
        - [2022.605, -0.013]
        - [2022.62, -0.0]
        - [2022.642, -0.011]
        - [2022.668, -0.032]
        - [2022.683, -0.011]
        - [2022.714, -0.006]
        - [2022.735, -0.009]
        - [2022.756, 0.001]
        - [2022.777, 0.002]
        - [2022.797, -0.023]
        - [2022.821, -0.008]
        - [2022.843, 0.008]
        - [2022.863, 0.015]
        - [2022.888, 0.013]
        - [2022.902, 0.007]
        - [2022.937, 0.008]
        - [2022.956, 0.003]
        - [2022.975, 0.01]
        - [2023.016, -0.006]
        - [2023.035, -0.026]
        - [2023.063, -0.013]
        - [2023.074, -0.005]
        - [2023.095, -0.027]
        - [2023.419, 0.003]
        - [2023.479, -0.005]
        - [2023.496, -0.026]
        - [2023.523, -0.005]
        - [2023.542, -0.01]
        - [2023.562, -0.007]
        - [2023.589, -0.011]
        - [2023.614, -0.028]
        - [2023.625, -0.011]
        - [2023.654, 0.007]
        - [2023.678, -0.023]
        - [2023.697, -0.025]
        - [2023.716, -0.024]
        - [2023.737, -0.005]
        - [2023.758, -0.022]
        - [2023.785, -0.026]
        - [2023.806, -0.025]
        - [2023.828, -0.01]
        - [2023.85, -0.022]
        - [2023.865, -0.016]
        - [2023.937, -0.011]
        - [2024.002, 0.004]
        - [2024.464, 0.02]
        - [2024.484, 0.02]
        - [2024.531, 0.013]
        - [2024.551, 0.009]
        - [2024.571, 0.022]
        - [2024.591, 0.003]
        - [2024.621, 0.011]
        - [2024.64, 0.018]
        - [2024.66, 0.027]
        - [2024.681, 0.022]
        - [2024.702, 0.026]
        - [2024.729, 0.029]
        - [2024.739, 0.026]
        - [2024.774, 0.014]
        - [2024.791, 0.01]
        - [2024.815, 0.003]
        - [2024.839, 0.006]
        - [2024.861, 0.001]
        - [2024.88, 0.016]
        - [2024.901, 0.02]
        - [2024.93, 0.016]
        - [2024.945, 0.007]
        - [2024.971, 0.013]
        - [2024.993, 0.015]
        - [2025.009, 0.014]
        - [2025.057, 0.025]
        - [2025.083, -0.0]
        - [2025.388, -0.007]
        - [2025.451, 0.005]
        - [2025.467, -0.007]
        - [2025.503, 0.006]
        - [2025.582, -0.01]
        - [2025.626, 0.017]
        - [2025.645, 0.003]
        - [2025.667, 0.006]
        - [2025.689, 0.0]
        - [2025.708, -0.011]
        - [2025.749, -0.023]
evidence:
  - label: "Start of the dimming"
    value: "between October 2011 and August 2012 (entry: 2013)"
  - label: "Fade in g / fade in r, ZTF 2018 to 2020"
    value: "1.55 +- 0.03 (normal dust 1.40, soot 1.33)"
  - label: "Fade in BP / fade in RP, Gaia"
    value: "1.96 +- 0.14 (normal dust 1.64, soot 1.44)"
  - label: "Colour law from Pan-STARRS"
    value: "fade goes as wavelength to the power -1.9 +- 0.2"
  - label: "Jumps in the PTF catalogue, 2011"
    value: "not real, the images show a steady star"
  - label: "Warm dust (500 to 1200 K)"
    value: "below 1% of the light of the star"
---

The entry found a star that was dimmed by changing dust "from 2013 to early 2021", with a very deep dip in September 2020. I checked three things: the kind of dust, the start of the dimming, and older images. **The entry's picture holds.** The dust is finer than usual, and the dimming started earlier.

## Findings

**1. The dust grains are very small.** Dust dims blue light more than red light. The smaller the grains, the stronger this is. I measured it in three independent data sets.

| Data | Measured | Interstellar dust (R = 3.1) | Fine soot | Very fine dust (R = 2.1) |
|---|---|---|---|---|
| ZTF 2018 to 2020, g / r | **1.55 +- 0.03** | 1.40 | 1.33 | 1.57 |
| Gaia 2014 to 2020, BP / RP | **1.96 +- 0.14** | 1.64 | 1.44 | 1.90 |
| Gaia 2014 to 2020, G / RP | **1.35 +- 0.04** | 1.27 | 1.19 | 1.38 |

Pan-STARRS gives the same answer without ZTF or Gaia. From 2010 to 2013 the star faded by 0.26 mag in g, 0.16 in r, 0.10 in i, 0.11 in z and 0.06 in y. This goes as wavelength to the power -1.9 +- 0.2. Soot (power -1) and normal interstellar dust fit clearly worse. So large grains do not play a big role in the slow dimming.

**2. The dimming began in 2012.** I tied the old surveys to ZTF with stars in the same field.

| Time | Survey | g (mag) | Fade |
|---|---|---|---|
| September, October 2010 | Pan-STARRS | 16.85 | 0.01 |
| June to October 2011 | Pan-STARRS, PTF | 16.85 to 16.87 | 0.02 to 0.04 |
| October 2012 | PTF | 17.01 | 0.18 |
| September 2013 | Pan-STARRS | 17.10 | 0.27 |
| September 2014 | PTF | 17.29 | 0.46 |
| October 2014 | PTF | 17.43 | 0.60 |
| August to October 2022 | ZTF | 16.83 | 0 |

In r the star was already 0.07 mag fainter in August 2012 than in 2010. So the star had full light in 2010, the dust came in 2012, and it left in early 2021. **The episode has a clear start and end, and it lasted about nine years.** The star came back to the same brightness within about 0.02 mag.

**3. A warning: the PTF catalogue is wrong for this star.** The PTF light-curve table shows wild jumps in August and September 2011. For example, it gives g = 16.81 and 17.85 within one hour. Some values are brighter than the clear star. I measured the star again in all 22 PTF images of that time. In the 20 images with good comparison stars it stays at 16.84 to 16.88 in g and 16.10 to 16.13 in r. The jumps are not real. Nobody should report them as dips.

**4. The deep dip changes within hours.** On 23 September 2020 the star had 7.7% of its red light left, and 12.8% only 2.2 hours later. In g it rose by 0.65 mag in 1.1 hours (error 0.26 mag). For a star of 0.7 solar radii, the edge of the cloud moved at 5 km/s or more.

This matters for the colour. The entry gives a g / r ratio of 1.6 to 1.7 for this dip. But its deepest g value was measured 1.2 hours before the r value, while the star was getting brighter. The only g and r values taken close together (8 minutes) give 3.94 / 2.79 = **1.41 +- 0.06**. This is lower than in the slow phase. The dense cloud may have larger grains, but this rests on one pair of images.

**5. No warm dust is seen.** WISE at 4.6 microns shows no extra light in the dusty years (less than 11%). So dust at 500 to 1200 K takes up less than 1% of the light of the star. The dust is cold, or it covers only a small part of the sky around the star.

## Controls

- **Field stars.** In each old survey and night I compared the star with 8 to 14 others. They scatter by 0.004 to 0.03 mag in most g images, and up to 0.08 mag in the PTF r images.
- **Same survey only.** The fade from 2010 to 2013 is measured inside Pan-STARRS, so it does not depend on the link to ZTF.
- **Images against the catalogue.** The field stars are steady in the PTF table on the same nights, and this makes the wrong values for our star easy to believe. Only the images show the error.
- **Dust laws.** I computed the expected ratios with the real filter curves and a star of 4,450 K, not with one wavelength per filter.

## Limits

- "Very small grains" comes from the colour only. I did not fit sizes or materials. R = 2.1 is a formula for interstellar dust, used here outside its usual range.
- If the clouds cover only a part of the star, the ratios would be lower, not higher. So this cannot explain the strong colour.
- Two PTF images of 22 August 2011 are poor: the comparison stars scatter by 0.16 and 0.25 mag. I do not use them for the statement in point 3.
- There are almost no data between the end of October 2011 and August 2012, so the exact start is unknown. A change of 0.02 to 0.03 mag may already be there in 2011, but this is close to the error of the link between the surveys.
- The WISE limit for cold dust (300 K) is weak: below 8%.

## Next steps

- Take a spectrum. The entry asks for it too. Gas lines or a young star would explain a cloud of fine dust.
- Watch the star. It has been clear since 2021. If the dust orbits the star, it should come back.
- Check other dips that rest on the PTF table alone in the original images.
