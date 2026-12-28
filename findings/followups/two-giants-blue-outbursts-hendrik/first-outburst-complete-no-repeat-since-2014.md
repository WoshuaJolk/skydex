---
parent: two-giants-blue-outbursts-hendrik
id: first-outburst-complete-no-repeat-since-2014
title: "2MASS J09112980-3159182: ASAS-SN shows the whole outburst, April 2019 to March 2020, and no repeat from 2014 to 2026"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry had few points of this outburst. ASAS-SN shows a slow, bumpy rise from April 2019, a peak around the start of November, and an end in March 2020. One simple lens does not fit, and the new light got redder. No second outburst above 3% shows from 2014 to 2026."
reproduce:
  command: cd findings/followups/two-giants-blue-outbursts-hendrik/code/first-outburst-complete-no-repeat-since-2014 && sh fetch.sh && python3 nightsg.py && python3 out.py
  files:
    - path: findings/followups/two-giants-blue-outbursts-hendrik/code/first-outburst-complete-no-repeat-since-2014/fetch.sh
      label: "Gets the ASAS-SN light curves"
    - path: findings/followups/two-giants-blue-outbursts-hendrik/code/first-outburst-complete-no-repeat-since-2014/nightsg.py
      label: "ASAS-SN g nights relative to normal"
    - path: findings/followups/two-giants-blue-outbursts-hendrik/code/first-outburst-complete-no-repeat-since-2014/nights_g1.csv
      label: "Output table of nightsg.py"
    - path: findings/followups/two-giants-blue-outbursts-hendrik/code/first-outburst-complete-no-repeat-since-2014/out.py
      label: "Timeline, lens test, colour, repeats, neighbours, energy"
    - path: findings/followups/two-giants-blue-outbursts-hendrik/code/first-outburst-complete-no-repeat-since-2014/out.txt
      label: "Output of out.py"
    - path: findings/followups/two-giants-blue-outbursts-hendrik/code/first-outburst-complete-no-repeat-since-2014/e_gaia.csv
      label: "Gaia DR4 points of the entry, used again"
  data_inputs: "ASAS-SN Sky Patrol V3; Gaia DR4 epoch photometry (points of the entry); Gaia DR3 parallax"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Brightness (1 = normal)"
  series:
    - label: "ASAS-SN g, 5-day means"
      color: "#16a34a"
      style: points
      points:
        - [2018.913, 0.956]
        - [2018.927, 0.951]
        - [2018.94, 0.977]
        - [2018.954, 0.977]
        - [2018.968, 1.018]
        - [2018.982, 0.983]
        - [2018.995, 1.002]
        - [2019.009, 0.954]
        - [2019.023, 0.97]
        - [2019.036, 0.967]
        - [2019.05, 0.997]
        - [2019.064, 0.969]
        - [2019.077, 0.974]
        - [2019.091, 1.04]
        - [2019.105, 0.927]
        - [2019.118, 0.994]
        - [2019.132, 1.012]
        - [2019.146, 0.97]
        - [2019.159, 0.972]
        - [2019.173, 0.985]
        - [2019.187, 0.974]
        - [2019.201, 0.982]
        - [2019.214, 0.996]
        - [2019.228, 0.989]
        - [2019.242, 0.992]
        - [2019.255, 0.989]
        - [2019.269, 1.064]
        - [2019.283, 1.031]
        - [2019.296, 1.002]
        - [2019.31, 1.053]
        - [2019.324, 1.037]
        - [2019.337, 1.076]
        - [2019.351, 1.055]
        - [2019.365, 1.071]
        - [2019.379, 1.149]
        - [2019.392, 1.113]
        - [2019.406, 1.067]
        - [2019.42, 1.142]
        - [2019.433, 1.235]
        - [2019.447, 1.174]
        - [2019.461, 1.285]
        - [2019.474, 1.276]
        - [2019.488, 1.254]
        - [2019.502, 1.246]
        - [2019.748, 1.827]
        - [2019.762, 1.696]
        - [2019.775, 1.697]
        - [2019.789, 1.694]
        - [2019.803, 1.889]
        - [2019.817, 1.996]
        - [2019.83, 2.116]
        - [2019.844, 2.073]
        - [2019.858, 1.973]
        - [2019.871, 1.861]
        - [2019.885, 1.77]
        - [2019.899, 1.694]
        - [2019.912, 1.646]
        - [2019.926, 1.619]
        - [2019.94, 1.59]
        - [2019.953, 1.545]
        - [2019.967, 1.487]
        - [2019.981, 1.451]
        - [2019.995, 1.454]
        - [2020.008, 1.402]
        - [2020.022, 1.386]
        - [2020.036, 1.341]
        - [2020.049, 1.325]
        - [2020.063, 1.241]
        - [2020.077, 1.24]
        - [2020.09, 1.234]
        - [2020.104, 1.234]
        - [2020.118, 1.156]
        - [2020.131, 1.161]
        - [2020.145, 1.113]
        - [2020.159, 1.117]
        - [2020.172, 1.117]
        - [2020.186, 1.073]
        - [2020.2, 1.028]
        - [2020.214, 1.013]
        - [2020.227, 1.064]
        - [2020.323, 1.01]
        - [2020.364, 1.035]
        - [2020.378, 1.003]
        - [2020.392, 0.915]
        - [2020.405, 1.002]
        - [2020.433, 1.019]
        - [2020.46, 1.044]
        - [2020.474, 0.991]
        - [2020.501, 0.982]
    - label: "Gaia BP"
      color: "#2563eb"
      style: points
      points:
        - [2018.955, 0.995]
        - [2019.073, 1.009]
        - [2019.073, 0.989]
        - [2019.073, 1.03]
        - [2019.074, 1.007]
        - [2019.074, 1.015]
        - [2019.108, 1.018]
        - [2019.109, 1.004]
        - [2019.109, 0.99]
        - [2019.109, 1.011]
        - [2019.11, 1.005]
        - [2019.264, 0.99]
        - [2019.336, 1.117]
        - [2019.532, 1.582]
        - [2019.581, 1.635]
        - [2019.581, 1.601]
        - [2019.581, 1.625]
        - [2019.582, 1.616]
        - [2019.582, 1.614]
        - [2019.582, 1.605]
        - [2019.617, 1.716]
        - [2019.617, 1.717]
        - [2019.617, 1.77]
        - [2019.618, 1.73]
        - [2019.618, 1.754]
        - [2019.619, 1.777]
        - [2019.777, 2.014]
        - [2019.848, 2.514]
        - [2020.033, 1.507]
        - [2020.033, 1.501]
    - label: "Gaia RP"
      color: "#dc2626"
      style: points
      points:
        - [2018.955, 1.015]
        - [2019.073, 1.004]
        - [2019.073, 1.013]
        - [2019.073, 1.009]
        - [2019.074, 1.01]
        - [2019.074, 1.007]
        - [2019.108, 1.016]
        - [2019.109, 1.01]
        - [2019.109, 1.013]
        - [2019.109, 1.002]
        - [2019.11, 1.001]
        - [2019.264, 0.986]
        - [2019.264, 0.979]
        - [2019.336, 1.052]
        - [2019.532, 1.267]
        - [2019.581, 1.278]
        - [2019.581, 1.274]
        - [2019.582, 1.271]
        - [2019.582, 1.278]
        - [2019.582, 1.28]
        - [2019.617, 1.346]
        - [2019.617, 1.346]
        - [2019.617, 1.348]
        - [2019.618, 1.351]
        - [2019.618, 1.359]
        - [2019.619, 1.468]
        - [2019.777, 1.509]
        - [2019.777, 1.509]
        - [2019.848, 1.733]
        - [2020.033, 1.299]
        - [2020.033, 1.288]
    - label: "Best single lens (for ASAS-SN g)"
      color: "#6b7280"
      style: line
      points:
        - [2018.906, 1.014]
        - [2018.923, 1.015]
        - [2018.939, 1.016]
        - [2018.956, 1.018]
        - [2018.972, 1.019]
        - [2018.988, 1.02]
        - [2019.005, 1.022]
        - [2019.021, 1.023]
        - [2019.038, 1.025]
        - [2019.054, 1.027]
        - [2019.07, 1.029]
        - [2019.087, 1.031]
        - [2019.103, 1.034]
        - [2019.12, 1.036]
        - [2019.136, 1.039]
        - [2019.153, 1.043]
        - [2019.169, 1.046]
        - [2019.185, 1.05]
        - [2019.202, 1.054]
        - [2019.218, 1.059]
        - [2019.235, 1.065]
        - [2019.251, 1.07]
        - [2019.268, 1.077]
        - [2019.284, 1.084]
        - [2019.3, 1.092]
        - [2019.317, 1.101]
        - [2019.333, 1.111]
        - [2019.35, 1.121]
        - [2019.366, 1.133]
        - [2019.383, 1.147]
        - [2019.399, 1.162]
        - [2019.415, 1.178]
        - [2019.432, 1.196]
        - [2019.448, 1.217]
        - [2019.465, 1.239]
        - [2019.481, 1.263]
        - [2019.498, 1.29]
        - [2019.514, 1.32]
        - [2019.53, 1.352]
        - [2019.547, 1.387]
        - [2019.563, 1.425]
        - [2019.58, 1.465]
        - [2019.596, 1.508]
        - [2019.613, 1.552]
        - [2019.629, 1.598]
        - [2019.645, 1.646]
        - [2019.662, 1.693]
        - [2019.678, 1.739]
        - [2019.695, 1.782]
        - [2019.711, 1.822]
        - [2019.728, 1.858]
        - [2019.744, 1.887]
        - [2019.76, 1.909]
        - [2019.777, 1.923]
        - [2019.793, 1.928]
        - [2019.81, 1.924]
        - [2019.826, 1.911]
        - [2019.843, 1.89]
        - [2019.859, 1.861]
        - [2019.875, 1.826]
        - [2019.892, 1.787]
        - [2019.908, 1.743]
        - [2019.925, 1.698]
        - [2019.941, 1.651]
        - [2019.958, 1.603]
        - [2019.974, 1.557]
        - [2019.99, 1.512]
        - [2020.007, 1.469]
        - [2020.023, 1.429]
        - [2020.04, 1.391]
        - [2020.056, 1.356]
        - [2020.073, 1.323]
        - [2020.089, 1.293]
        - [2020.105, 1.266]
        - [2020.122, 1.241]
        - [2020.138, 1.219]
        - [2020.155, 1.198]
        - [2020.171, 1.18]
        - [2020.188, 1.163]
        - [2020.204, 1.148]
        - [2020.22, 1.135]
        - [2020.237, 1.123]
        - [2020.253, 1.112]
        - [2020.27, 1.102]
        - [2020.286, 1.093]
        - [2020.303, 1.085]
        - [2020.319, 1.078]
        - [2020.335, 1.071]
        - [2020.352, 1.065]
        - [2020.368, 1.06]
        - [2020.385, 1.055]
        - [2020.401, 1.051]
        - [2020.418, 1.047]
        - [2020.434, 1.043]
        - [2020.45, 1.04]
        - [2020.467, 1.037]
        - [2020.483, 1.034]
        - [2020.5, 1.031]
        - [2020.516, 1.029]
        - [2020.533, 1.027]
evidence:
  - label: "Start and end (g light 5% above normal)"
    value: "about late April 2019 and mid March 2020"
  - label: "Peak"
    value: "29 October to 8 November 2019, g light 2.0 times normal (neighbours included)"
  - label: "Single lens, misfit per point"
    value: "G 177/34, BP 202/30, RP 102/31, ASAS-SN g 809/382"
  - label: "Colour of the new light, BP-RP"
    value: "0.48 in July 2019, 0.76 in January 2020"
  - label: "Highest 30-day mean outside the outburst"
    value: "1.031 times normal (118 means, 2014 to 2026)"
  - label: "Energy of the new light in G alone"
    value: "about 0.8 to 2.3 x 10^42 erg for 5 to 8 kpc"
---

The entry reports blue outbursts of two red giants. It asks for more light curves. **For the first giant, ASAS-SN has the whole outburst, almost night by night. It lasted about eleven months, had bumps, and has not come back.** I could not test the second giant (2MASS J17563308-2850089). ASAS-SN does not list it, because its field is too crowded.

## Findings

**1. The full timeline.** The values are 10-day means in ASAS-SN g light. 1 is normal.

| When | g light |
|---|---|
| Until early April 2019 | 0.96 to 1.00 |
| Mid April to mid May 2019 | 1.03 to 1.06 |
| June 2019 | 1.12 to 1.28 |
| Late September 2019 | 1.83 |
| 9 to 19 October 2019 | 1.70 |
| 29 October to 8 November 2019 | **2.02** |
| December 2019 | 1.61 to 1.45 |
| January 2020 | 1.40 to 1.24 |
| From 17 March 2020 | normal, 0.91 to 1.06 |

The entry only knew that the star was normal again in February 2021. In fact the outburst was over about eleven months earlier. It has two humps: one in late September and the main one a month later.

**2. A simple gravitational lens does not fit.** The curve looks roughly symmetric, so I tested this. A single lens may add constant light of its own in every band, and I searched a wide range of lens shapes. The misfit is still large: 177 for 34 points in G, 202 for 30 in BP, 102 for 31 in RP. In ASAS-SN g it is 809 for 382 nights. A simple running mean gives 555 for 381.

**3. The new light became redder.** A lens would keep its colour the same.

| Gaia visit | Extra BP light | Extra RP light | BP-RP of the extra light |
|---|---|---|---|
| Rise, July 2019 | 0.62 | 0.28 | 0.48 |
| Rise, August 2019 | 0.74 | 0.35 | 0.53 |
| Peak, 7 November 2019 | 1.51 | 0.73 | 0.56 |
| Fall, 13 January 2020 | 0.50 | 0.29 | 0.76 |

The ratio of BP to RP drops from 2.22 +- 0.11 in July to 1.72 +- 0.14 in January. That is a change of 2.8 sigma. Hot gas that cools would do this. The entry said that the colour changes and that the curve is lopsided. Both hold.

**4. No repeat.** I made 118 means of 30 days each, from May 2014 to December 2026, outside the outburst. The highest is 1.031. So there was no second outburst of even a tenth of this size, apart from the yearly gaps (11 weeks in 2019). An outburst much shorter than 30 days could also be missed.

**5. Too long and too strong for a normal flare.** All the new light together equals about 150 days of the normal G light of the star. The Gaia visits alone give 135 days. The star is about 5 to 8 kpc away (from the Gaia parallax). Then the outburst gave about 0.8 to 2.3 x 10^42 erg in G light alone. A normal stellar flare lasts hours to days, not eleven months. Gas falling onto a hidden companion is my best guess, but these data do not prove it.

## Controls

- **Neighbours.** Five stars within one arcminute went through the same steps. Four of them stay between 0.95 and 1.02 in the months of the outburst. The fifth is much fainter (g about 17.1) and noisy, 0.92 to 1.08.
- **One bad frame.** On 3 November 2019 one image shows no star at all. It is a single exposure, and the nights before and after are normal. I left it out.
- **Two telescopes.** Gaia and ASAS-SN rise and fall together.

## Limits

- ASAS-SN also collects light of close neighbours (one is 4.9 arcsec away). So its factor of 2.0 is lower than the 2.4 of SkyMapper g.
- There are no ASAS-SN nights from 11 July to 28 September 2019. Gaia fills part of this gap.
- I tested only a single lens. Two lenses together can make bumps, but they cannot easily make the colour change.
- In the rise, ASAS-SN g gained less than expected from Gaia BP (0.4 to 0.5 of it, later 0.68). Either the star jumped between 10 and 14 July 2019, or the spectrum of the new light changed. I cannot tell which.
- The energy ignores dust and all light outside G. The real value is higher.

## Next steps

- One spectrum. Emission lines would show gas around a companion even now.
- Look at older data before 2014 for an earlier outburst.
- For the second giant, OGLE or careful image work is needed.
