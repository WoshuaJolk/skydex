---
parent: ztf-galactic-plane-dimming-candidates-hendrik
id: eclipse-under-way-now-shallower-in-infrared
title: "ZTF J195301.46+260113.1: the 492-day eclipse is due now, with its middle near 2 January 2027, and it is much shallower in infrared"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Older Pan-STARRS eclipses from 2010 to 2014 confirm the clock of this red giant: 491.57 days. WISE saw the April 2024 eclipse near its middle: 0.16 mag deep, against about 0.38 in red light. The next eclipse should run from about 19 December 2026 to 15 January 2027."
reproduce:
  command: cd findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared && sh fetch.sh && python3 ps1.py && python3 wise.py && python3 fit.py && python3 second.py && python3 final.py
  files:
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/fetch.sh
      label: "Gets the ZTF, Pan-STARRS and WISE data"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/ps1.py
      label: "Pan-STARRS images corrected with neighbours"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/ps1_clean.csv
      label: "Output of ps1.py"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/wise.py
      label: "WISE light by half year"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/wise_visits.csv
      label: "Output of wise.py"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/gaia_visits.csv
      label: "Gaia DR4 G, BP, RP visits"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/fit.py
      label: "One eclipse shape for all bands and years"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/fit.txt
      label: "Output of fit.py"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/fit.json
      label: "Fit values read by the next scripts"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/all_points.csv
      label: "All points used, as change in mag"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/final.py
      label: "Depths, timing tests, two-star model, dates"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/final.txt
      label: "Output of final.py"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/second.py
      label: "Search for a second eclipse"
    - path: findings/followups/ztf-galactic-plane-dimming-candidates-hendrik/code/eclipse-under-way-now-shallower-in-infrared/second.txt
      label: "Output of second.py"
  data_inputs: "ZTF DR light curve (IRSA); Pan-STARRS DR2 detections (MAST); AllWISE and NEOWISE single exposures (IRSA); Gaia DR4 epoch photometry (ESA, bulk files)"
plot:
  mode: scatter
  x_label: "Days from the middle of the eclipse"
  y_label: "Change in brightness (mag, up = fainter)"
  series:
    - label: "ZTF and Pan-STARRS r"
      color: "#dc2626"
      style: points
      points:
        - [-59.01, -0.005]
        - [-58.8, 0.007]
        - [-58.07, -0.035]
        - [-57.64, 0.026]
        - [-56.24, -0.051]
        - [-55.98, -0.071]
        - [-55.81, 0.0]
        - [-55.74, -0.03]
        - [-53.81, 0.001]
        - [-52.78, 0.028]
        - [-51.77, -0.021]
        - [-50.76, 0.066]
        - [-50.24, -0.048]
        - [-49.82, -0.004]
        - [-48.98, 0.009]
        - [-48.77, -0.005]
        - [-46.93, 0.024]
        - [-46.79, 0.073]
        - [-46.24, -0.029]
        - [-44.83, -0.028]
        - [-44.79, -0.007]
        - [-44.0, 0.059]
        - [-42.81, 0.015]
        - [-41.03, 0.01]
        - [-39.81, 0.064]
        - [-38.99, -0.026]
        - [-37.8, 0.039]
        - [-37.79, 0.059]
        - [-36.94, -0.05]
        - [-35.75, 0.043]
        - [-35.72, -0.018]
        - [-35.03, -0.011]
        - [-33.82, 0.006]
        - [-33.78, 0.062]
        - [-33.13, 0.03]
        - [-33.04, -0.068]
        - [-33.04, -0.015]
        - [-31.81, 0.035]
        - [-31.8, -0.06]
        - [-31.11, -0.043]
        - [-30.99, 0.026]
        - [-30.12, 0.004]
        - [-29.81, -0.019]
        - [-29.79, 0.035]
        - [-29.13, 0.036]
        - [-28.99, 0.032]
        - [-28.13, -0.008]
        - [-28.02, -0.043]
        - [-27.78, 0.034]
        - [-27.09, 0.043]
        - [-26.13, 0.0]
        - [-25.99, 0.005]
        - [-25.84, 0.009]
        - [-25.72, 0.019]
        - [-25.13, -0.053]
        - [-23.84, 0.015]
        - [-23.69, 0.009]
        - [-23.11, 0.096]
        - [-22.13, 0.057]
        - [-22.04, 0.014]
        - [-19.81, 0.11]
        - [-19.06, 0.004]
        - [-18.98, 0.052]
        - [-17.14, -0.006]
        - [-16.07, 0.01]
        - [-15.13, 0.013]
        - [-15.12, 0.061]
        - [-13.03, 0.066]
        - [-12.91, 0.07]
        - [-11.11, 0.117]
        - [-10.81, 0.104]
        - [-9.38, 0.142]
        - [-8.81, 0.181]
        - [-6.11, 0.292]
        - [-5.28, 0.268]
        - [-4.78, 0.345]
        - [-4.11, 0.327]
        - [-3.37, 0.374]
        - [-3.12, 0.376]
        - [-1.13, 0.382]
        - [-1.07, 0.372]
        - [0.21, 0.478]
        - [0.87, 0.388]
        - [2.12, 0.364]
        - [4.11, 0.334]
        - [4.15, 0.309]
        - [4.69, 0.323]
        - [5.87, 0.276]
        - [5.94, 0.308]
        - [6.13, 0.277]
        - [8.08, 0.217]
        - [8.93, 0.154]
        - [8.94, 0.059]
        - [9.57, 0.172]
        - [10.17, 0.1]
        - [12.12, 0.046]
        - [12.67, 0.04]
        - [12.94, 0.033]
        - [16.1, 0.064]
        - [17.97, 0.036]
        - [18.1, 0.011]
        - [18.96, -0.013]
        - [20.88, 0.028]
        - [20.95, 0.006]
        - [22.92, 0.001]
        - [24.58, -0.04]
        - [24.97, 0.017]
        - [25.89, 0.025]
        - [26.57, -0.068]
        - [26.95, 0.043]
        - [28.87, -0.028]
        - [28.9, 0.048]
        - [31.87, 0.019]
        - [31.87, 0.039]
        - [32.11, 0.066]
        - [33.59, 0.006]
        - [33.88, 0.045]
        - [35.85, -0.051]
        - [35.87, -0.011]
        - [36.69, 0.003]
        - [37.63, -0.007]
        - [37.87, 0.008]
        - [38.89, 0.079]
        - [41.66, 0.038]
        - [41.81, 0.008]
        - [43.82, 0.024]
        - [44.89, 0.016]
        - [45.66, 0.076]
        - [47.68, 0.02]
        - [47.82, -0.043]
        - [47.87, 0.037]
        - [49.8, 0.037]
        - [49.89, 0.011]
        - [51.64, 0.025]
        - [51.82, 0.017]
        - [54.82, -0.035]
        - [57.82, 0.048]
        - [59.6, -0.063]
        - [59.83, 0.053]
    - label: "Gaia G"
      color: "#2563eb"
      style: points
      points:
        - [-47.77, -0.011]
        - [-44.63, -0.011]
        - [-31.66, 0.001]
        - [-26.97, 0.006]
        - [-23.06, 0.003]
        - [-18.78, 0.011]
        - [-4.14, 0.231]
        - [7.47, 0.157]
        - [9.6, 0.086]
        - [16.52, 0.01]
        - [25.15, -0.006]
        - [30.06, 0.002]
        - [32.39, -0.006]
    - label: "Pan-STARRS z"
      color: "#ca8a04"
      style: points
      points:
        - [-0.58, 0.24]
        - [-0.3, 0.217]
    - label: "WISE W1"
      color: "#7c3aed"
      style: points
      points:
        - [-58.45, 0.002]
        - [-25.61, -0.005]
        - [-13.08, 0.009]
        - [2.45, 0.157]
        - [17.23, 0.009]
        - [29.61, 0.002]
        - [54.28, 0.005]
evidence:
  - label: "Period"
    value: "491.57 +- 0.10 d"
  - label: "Middle of the 2021 eclipse"
    value: "MJD 59441.4 +- 0.6"
  - label: "Next middle"
    value: "2 January 2027 +- 1 day (MJD 61407.7)"
  - label: "Next start and end"
    value: "about 19 December 2026 and 15 January 2027"
  - label: "Depth in the middle, from one shared shape"
    value: "r 0.42, G 0.29, z 0.23, W1 0.18, W2 0.20 mag"
  - label: "WISE, 26 April 2024, 2 days after the middle"
    value: "W1 0.157, W2 0.180 mag fainter; other visits scatter by 0.011"
---

The second star of this entry is a distant red giant that is eclipsed every 492 days for about 25 days. The entry used ZTF and Gaia. It says that a companion with a disk may cause the eclipses, and that colour data would help. **I added Pan-STARRS (2010 to 2014) and WISE (2010 to 2024). The clock holds back to 2010. The eclipse is much shallower in infrared than in red light. And the next eclipse should be under way right now.**

## Findings

**1. The next eclipse is due now.** I have not seen any data from it yet.

| | Start | Middle | End |
|---|---|---|---|
| This eclipse | about 19 December 2026 | **2 January 2027 +- 1 day** | about 15 January 2027 |
| The one after | about 24 April 2028 | 8 May 2028 | about 20 May 2028 |

The entry gives 5 January 2027, "a few days" either way, so the two agree. The star is low in the west after sunset, about 50 degrees from the Sun.

**2. Older eclipses fit the clock.** I fitted one eclipse shape to all bands and years. The period is 491.57 +- 0.10 days. The entry has 492.3 +- 0.6 days. These eclipses are new:

| Date | Band | Days from the middle | Fainter by (mag) |
|---|---|---|---|
| 8 November 2010 | z | -0.6 | 0.24 |
| 9, 15 and 28 July 2013 | r | -9.4, -3.4, +9.6 | 0.14, 0.37, 0.17 |
| 22 November 2014 | z | -0.3 | 0.22 |
| 26 April 2024 | W1, W2 | +2.4 | 0.157, 0.180 |

**3. The eclipse is shallower at longer wavelengths.** The depths are for the middle of the eclipse, with the shared shape:

| Band | Depth (mag) | Compared with r |
|---|---|---|
| r | 0.42 +- 0.03 | 1 |
| G | 0.29 +- 0.05 | 0.69 |
| z | 0.23 +- 0.01 | 0.55 |
| W1 (3.4 microns) | 0.18 +- 0.02 | 0.42 |
| W2 (4.6 microns) | 0.20 +- 0.02 | 0.48 |

This does not depend on the fit alone. On 26 April 2024 the star was 0.157 mag fainter in W1. In r, three nights at the same part of other eclipses (0 to 2 days after the middle) were 0.36, 0.39 and 0.48 mag fainter. In the same April 2024 eclipse r was 0.37 mag fainter 1.1 days before the middle and still 0.31 mag fainter 5.9 days after it.

## What this means

- **Thin normal dust alone does not fit.** It could explain r and z. But then W1 should drop by only about 0.03 mag, not 0.16.
- **A long eclipse does not need a disk.** If the two stars together weigh 2.5 Suns (my assumption), they are about 360 Sun radii apart. Then two giants with radii that add up to about 60 Suns can make a 26-day eclipse.
- **Two pictures are left.** (a) A disk with a dense part and a thinner dusty part. (b) A cooler giant that passes in front and adds its own infrared light, which makes the infrared eclipse look shallower.
- **They can be told apart.** In picture (b) there must be a second eclipse, half an orbit later, that is clear in infrared. If the companion is 1.5 times larger than the giant, it should be about 0.09 mag deep in W1. If it is 3 times larger, only 0.02 mag. This assumes round orbits.

**No clear second eclipse yet.** At exactly half an orbit r changes by -0.01 +- 0.01 mag. There is a weak hint of a 0.03 mag dip a little later, at 0.54 of the orbit, in r, G and RP. I do not count it as real: G and RP have only a few points there, and two WISE visits near that place (0.52 and 0.55 of the orbit) show no drop larger than 0.01 mag.

## Controls

- **Other clocks.** I scored the Gaia, WISE and early Pan-STARRS data with the clock from ZTF r alone (491.53 days). The score is 45. For 216 shifted clocks the best score is 6.5.
- **Half and double period.** Both fit clearly worse (misfit 604 and 478, against 374).
- **Pan-STARRS neighbours.** I corrected each image with at least 4 neighbour stars on the same image. This removed one bad z image from October 2012 that looked like a fade.
- **WISE.** The 21 other half-year visits scatter by 0.011 mag, and none is more than 0.027 mag faint.

## Limits

- The infrared depth comes from one WISE visit in one eclipse. The z depth comes from two nights. No r, z and infrared data are from the same night.
- The night of 29 August 2025 was deeper in r (0.48 mag) than the others. Depths may change between eclipses.
- WISE never looked closer than 11 days to exactly half an orbit, so it cannot rule out picture (b).
- The mass and the size of the orbit are assumed, not measured.

## Next steps

- **Observe now, until about 20 January 2027:** r, i, z and, if possible, J, H, K on the same nights, with some nights after the end to compare.
- Take a spectrum near 2 January and one after 20 January. Extra lines or gas in the eclipse would favour a disk.
- Look for the second eclipse in infrared near 5 September 2027.
