---
parent: tic-232615051-eclipses
id: red-dwarf-weighed-without-star-models
title: "TIC 232615051: the red dwarf weighed without stellar models, plus a fourth main eclipse"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The companion of TIC 232615051 has 0.326 +- 0.008 solar radii and 0.33 +- 0.04 solar masses, from eclipses, Gaia velocities and distance, with no stellar evolution model. This confirms the entry. TESS also saw a fourth main eclipse, in January 2024."
reproduce:
  command: cd findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models && bash fetch.sh; python3 lc.py; python3 dilute.py; python3 joint.py; python3 ridge.py; python3 ctl.py; python3 plot.py
  files:
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/fetch.sh
      label: "TESS cutouts"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/bary.py
      label: "Light-travel correction for the star itself"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/rv_1437442888737399808.csv
      label: "Gaia velocities"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/lc.py
      label: "Light curve around each predicted eclipse"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/lc.txt
      label: "Its output, with the two unusable sectors"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/dilute.py
      label: "Light of other stars in the aperture"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/dilute.txt
      label: "Its output"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/joint.py
      label: "Eclipses and velocities in one model"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/ridge.py
      label: "All orbits that fit, eccentricity forced"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/ridge.txt
      label: "Its output"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/ctl.py
      label: "Fakes, single eclipse times, forecast"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/ctl.txt
      label: "Its output"
    - path: findings/followups/tic-232615051-eclipses/code/red-dwarf-weighed-without-star-models/plot.py
      label: "Plot data"
  data_inputs: "TESS full-frame cutouts (TESScut) of sectors 16, 47, 51, 56, 60, 74, 78 and 83; 36 Gaia DR4 velocities; Gaia DR4 parallax; 2MASS K; Gaia DR3 temperature"
plot:
  mode: scatter
  x_label: "Hours from mid-eclipse"
  y_label: "Brightness (1 = normal)"
  series:
    - label: "Main, sector 47"
      color: "#3aa0ff"
      style: points
      points:
        - [-7.96, 1.0001]
        - [-7.62, 1.0003]
        - [-7.29, 1.0023]
        - [-6.96, 1.0002]
        - [-6.62, 1.0015]
        - [-6.29, 1.0015]
        - [-5.96, 1.0014]
        - [-5.62, 0.9982]
        - [-5.29, 0.9996]
        - [-4.96, 0.9978]
        - [-4.62, 0.9991]
        - [-4.29, 0.9935]
        - [-3.96, 0.9832]
        - [-3.62, 0.9698]
        - [-3.29, 0.9588]
        - [-2.96, 0.9439]
        - [-2.62, 0.9285]
        - [-2.29, 0.912]
        - [-1.96, 0.9012]
        - [-1.62, 0.89]
        - [-1.29, 0.8826]
        - [-0.96, 0.8771]
        - [-0.62, 0.8766]
        - [-0.29, 0.8746]
        - [0.04, 0.8739]
        - [0.38, 0.8736]
        - [0.71, 0.8747]
        - [1.04, 0.8784]
        - [1.38, 0.886]
        - [1.71, 0.8936]
        - [2.04, 0.9033]
        - [2.38, 0.9177]
        - [2.71, 0.9316]
        - [3.04, 0.9466]
        - [3.38, 0.9611]
        - [3.71, 0.9737]
        - [4.04, 0.9861]
        - [4.38, 0.9943]
        - [4.71, 0.9967]
        - [5.04, 0.9991]
        - [5.38, 1.0031]
        - [5.71, 0.9995]
        - [6.04, 0.9991]
        - [6.38, 0.9988]
        - [6.71, 0.9999]
        - [7.71, 1.002]
    - label: "Main, sector 56"
      color: "#7cc4ff"
      style: points
      points:
        - [-7.89, 1.0005]
        - [-7.39, 0.9999]
        - [-6.89, 1.0004]
        - [-6.39, 0.9996]
        - [-5.89, 0.9997]
        - [-5.39, 0.9988]
        - [-4.89, 1.0007]
        - [-4.39, 0.996]
        - [-3.89, 0.9817]
        - [-3.39, 0.9628]
        - [-2.89, 0.9403]
        - [-2.39, 0.9197]
        - [-1.89, 0.9001]
        - [-1.39, 0.8863]
        - [-0.89, 0.8768]
        - [-0.39, 0.8776]
        - [0.11, 0.8751]
        - [0.61, 0.8757]
        - [1.11, 0.8819]
        - [1.61, 0.8925]
        - [2.11, 0.907]
        - [2.61, 0.9288]
        - [3.11, 0.9488]
        - [3.61, 0.9725]
        - [4.11, 0.9872]
        - [4.61, 0.9984]
        - [5.11, 1.001]
        - [5.61, 1.0]
        - [6.11, 1.0015]
        - [6.61, 0.9984]
        - [7.11, 1.0004]
        - [7.61, 0.999]
    - label: "Main, sector 74 (new)"
      color: "#ff9f43"
      style: points
      points:
        - [-7.87, 1.0]
        - [-7.37, 1.0002]
        - [-6.87, 1.0016]
        - [-6.37, 1.0]
        - [-5.87, 1.0017]
        - [-5.37, 0.9998]
        - [-4.87, 1.0003]
        - [-4.37, 0.9957]
        - [-3.87, 0.9798]
        - [-3.37, 0.9622]
        - [-2.87, 0.9401]
        - [-2.37, 0.9191]
        - [-1.87, 0.897]
        - [-1.37, 0.8848]
        - [-0.87, 0.8775]
        - [-0.37, 0.8768]
        - [0.13, 0.8787]
        - [0.63, 0.8761]
        - [1.13, 0.8817]
        - [1.63, 0.8922]
        - [2.13, 0.9105]
        - [2.63, 0.9295]
        - [3.13, 0.951]
        - [3.63, 0.9739]
        - [4.13, 0.9895]
        - [4.63, 0.9987]
        - [5.13, 1.0006]
        - [5.63, 1.0004]
        - [6.13, 0.9982]
        - [6.63, 0.9976]
        - [7.13, 0.9981]
        - [7.63, 1.0001]
    - label: "Main, sector 83"
      color: "#7bd88f"
      style: points
      points:
        - [-7.89, 0.9993]
        - [-7.39, 1.0014]
        - [-6.89, 1.0012]
        - [-6.39, 1.0004]
        - [-5.89, 1.0005]
        - [-5.39, 1.0012]
        - [-4.89, 0.9996]
        - [-4.39, 0.9941]
        - [-3.89, 0.9804]
        - [-3.39, 0.9599]
        - [-2.89, 0.9394]
        - [-2.39, 0.9171]
        - [-1.89, 0.9]
        - [-1.39, 0.8859]
        - [-0.89, 0.8768]
        - [-0.39, 0.8756]
        - [0.11, 0.876]
        - [0.61, 0.8774]
        - [1.11, 0.8796]
        - [1.61, 0.8906]
        - [2.11, 0.9081]
        - [2.61, 0.9281]
        - [3.11, 0.9496]
        - [3.61, 0.9724]
        - [4.11, 0.989]
        - [4.61, 0.9987]
        - [5.11, 0.9993]
        - [5.61, 1.001]
        - [6.11, 1.0005]
        - [6.61, 0.9987]
        - [7.14, 1.0003]
        - [7.64, 1.001]
    - label: "Second, sector 60"
      color: "#8a94a6"
      style: points
      points:
        - [-7.87, 1.0029]
        - [-7.37, 1.0013]
        - [-6.87, 0.9991]
        - [-6.37, 1.0006]
        - [-5.87, 1.0016]
        - [-5.37, 0.999]
        - [-4.87, 0.9976]
        - [-4.37, 0.9969]
        - [-3.87, 0.996]
        - [-3.37, 0.9952]
        - [-2.87, 0.9932]
        - [-2.37, 0.9919]
        - [-1.87, 0.9939]
        - [-1.37, 0.991]
        - [-0.87, 0.9904]
        - [-0.37, 0.9914]
        - [0.13, 0.9912]
        - [0.63, 0.9901]
        - [1.13, 0.9898]
        - [1.63, 0.991]
        - [2.13, 0.9928]
        - [2.63, 0.9939]
        - [3.13, 0.9954]
        - [3.63, 0.9955]
        - [4.13, 0.9981]
        - [4.63, 0.9981]
        - [5.13, 0.999]
        - [5.63, 1.0002]
evidence:
  - label: "Radius of the red dwarf"
    value: "0.326 +- 0.008 Suns (entry: 0.306 +- 0.011)"
  - label: "Mass of the red dwarf"
    value: "0.33 +- 0.04 Suns (entry: 0.31 +- 0.03)"
  - label: "Main star"
    value: "0.92 +- 0.02 solar radii, 1.06 +- 0.15 solar masses"
  - label: "Eccentricity"
    value: "0.19 +- 0.04 (entry: 0.17 +- 0.03)"
  - label: "Period"
    value: "243.32301 +- 0.00005 days"
  - label: "Main eclipses in TESS"
    value: "4 (entry: 3); the new one is in sector 74"
  - label: "Wobble expected in Gaia positions"
    value: "0.8 mas, enough to explain the poor position fit"
---

The entry found that a red dwarf eclipses this Sun-like star every 243 days. Its mass and size rested on models of the main star. We measured both in another way.

## How it works without star models

An eclipse gives sizes compared with the orbit. The velocities give the pull. Together they fix the surface gravity of the *companion*, whatever the main star is. We then need one real length. We took it from the brightness of the main star: its K magnitude, Gaia's distance and its temperature give its radius. No theory of how stars evolve enters.

## Findings

| | This work | Entry (uses star models) |
|---|---|---|
| Red dwarf, radius | 0.326 ± 0.008 Suns | 0.306 ± 0.011 |
| Red dwarf, mass | 0.33 ± 0.04 Suns | 0.31 ± 0.03 |
| Main star, radius | 0.92 ± 0.02 Suns | |
| Main star, mass | 1.06 ± 0.15 Suns | 0.95 ± 0.06 (assumed) |
| Eccentricity | 0.19 ± 0.04 | 0.17 ± 0.03 |

**The entry's result holds.** The radius comes out 6% larger, 1.5 times the combined error. For a red dwarf of this mass, a radius close to a third of the Sun is normal. It is not swollen.

**A fourth main eclipse.** TESS also caught the one of 20 January 2024, in sector 74. The entry does not list it. It has the same depth and is on time within 0.4 minutes. The four main eclipses give a period of 243.32301 ± 0.00005 days. The entry has 243.32314 ± 0.00008.

**No sign of a third body in the timing.** All four main eclipses fit a steady clock within 0.3 minutes.

**Why Gaia's position fit is poor.** Gaia gives this star a RUWE of 3.7, where 1 is normal. That can hint at a hidden extra star. Here it needs none: the known orbit should move the main star by 0.8 mas to each side. Gaia's unexplained scatter is 0.39 mas. That is about what such an orbit leaves over.

## The weak point: eccentricity

Many orbits fit almost equally well. A more oval orbit goes with a lighter pair:

| Eccentricity | Fit worse by | Red dwarf, Suns | Main star, Suns | Red dwarf's surface brightness against the main star |
|---|---|---|---|---|
| 0.13 | 10.0 | 0.37 | 1.31 | 0.09 |
| 0.17 | 0.8 | 0.34 | 1.13 | 0.11 |
| 0.19 | 0 | 0.33 | 1.06 | 0.11 |
| 0.23 | 0.4 | 0.31 | 0.93 | 0.14 |
| 0.27 | 1.5 | 0.29 | 0.80 | 0.19 |
| 0.29 | 9.5 | 0.27 | 0.73 | 0.21 |

The radius of the red dwarf stays between 0.325 and 0.328 along the whole table. The more oval orbits need a red dwarf that is brighter than its mass allows (about 3700 K at 0.29 Suns). So we prefer 0.17 to 0.23. This last step does use what is known about red dwarfs.

## Controls

- **Fake data.** Eighteen sets with known stars return the radius within 0.001 and the mass within 0.01 Suns on average. The spread is 0.001 and 0.03.
- **Light from other stars.** A neighbour puts extra light into the TESS aperture: about 4.5% in the small one and 14% in the large one. We measured this from the light that is lost in eclipse, which belongs to the star alone. After the correction both apertures give the same radius. Without it they differ by 6% in the size ratio.
- **Other baselines.** A curved baseline and the large aperture both prefer an eccentricity of 0.21 and 0.23. The radius does not change.
- **Second eclipses.** The two usable ones, sectors 16 and 60, fall on time within their errors of 5 minutes.

## Limits

- The fit is not perfect: chi2 is 836 for 662. Most of the excess is in sectors 47 and 16. We scaled the "fit worse by" column for this.
- Predicted second eclipses in sectors 51 and 78 could not be used. The star is badly placed on the camera and the data are noise.
- The main star's radius uses Gaia's temperature (5470 K, we allowed 100 K). We allowed 0.04 mas for the parallax, because the orbit disturbs it.
- The mass error comes mostly from Gaia's velocities and the eccentricity.
- We fixed part of the edge darkening of the main star to a typical value.

## Next steps

- **Ten precise velocities** over one orbit would fix the eccentricity and bring the red dwarf's mass to about 2%. The star has magnitude 12.2.
- **Next main eclipses as seen from Earth (UTC, ± 1 minute):** 21 May 2027 04:51, 19 January 2028 12:37, 18 September 2028 20:23. The first agrees with the entry's forecast (04:52).
