---
parent: gaia-dr4-2074708077180885504-eclipsing-865d
id: two-equal-giants-and-an-eclipse-in-1998
title: "Gaia DR4 2074708077180885504: both stars are giants of equal temperature, and 2MASS already saw an eclipse in 1998"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Each eclipse is equally deep in green and infrared light, so both stars are equally hot. Their radii are about 21 and 18 Suns. 2MASS saw the star on 23 June 1998, inside a second eclipse. It was 0.19 mag too faint then, and my forecast was 0.18. The period is right."
reproduce:
  command: cd findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998 && sh fetch.sh && python3 ecl.py && python3 err.py && python3 old.py && python3 size.py && python3 ps1.py
  files:
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/ecl.py
      label: "Eclipse model and joint fit of six colours"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/ecl.txt
      label: "Output of ecl.py: fits for fixed size ratios"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/err.py
      label: "Errors, other edge darkening, forecast from ZTF alone, dates"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/err.txt
      label: "Output of err.py"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/old.py
      label: "2MASS brightness against neighbour stars"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/old.txt
      label: "Output of old.py"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/size.py
      label: "Radii, mass, period with the 1998 point"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/size.txt
      label: "Output of size.py"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/ps1.py
      label: "Pan-STARRS measurements against the model"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/ps1.txt
      label: "Output of ps1.py"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/irsa1.tbl
      label: "NEOWISE measurements"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/ps1.csv
      label: "Pan-STARRS measurements"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/src.csv
      label: "Gaia DR4 source row"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/fetch.sh
      label: "Downloads"
    - path: findings/followups/gaia-dr4-2074708077180885504-eclipsing-865d/code/two-equal-giants-and-an-eclipse-in-1998/plot.json
      label: "Plot data"
  data_inputs: "ZTF DR24 and Gaia DR4 measurements attached to the entry; NEOWISE single exposures, 2MASS and AllWISE catalogues (IRSA); Pan-STARRS DR2 detections (MAST); Gaia DR3 and DR4 gaia_source"
plot:
  mode: scatter
  x_label: "Days from the middle of the second eclipse"
  y_label: "Fading (mag)"
  series:
    - label: "ZTF r"
      color: "#dc2626"
      style: points
      points:
        - [-19.73, -0.005]
        - [-17.85, 0.002]
        - [-17.85, 0.01]
        - [-16.73, 0.005]
        - [-13.87, -0.005]
        - [-10.89, 0.011]
        - [-4.79, 0.151]
        - [1.1, 0.225]
        - [5.1, 0.147]
        - [7.21, 0.083]
        - [7.21, 0.078]
        - [10.14, 0.013]
        - [10.14, 0.012]
        - [11.09, -0.002]
        - [13.08, -0.006]
        - [13.09, 0.007]
        - [17.08, -0.02]
        - [17.08, -0.008]
        - [17.08, 0.013]
        - [17.09, 0.001]
        - [-16.55, -0.007]
        - [-10.54, -0.008]
        - [-8.55, 0.052]
        - [-6.54, 0.079]
        - [-3.55, 0.198]
        - [-1.64, 0.227]
        - [0.4, 0.236]
        - [3.42, 0.177]
        - [5.47, 0.122]
        - [8.41, 0.05]
        - [10.37, 0.005]
        - [13.47, 0.001]
        - [15.47, -0.004]
        - [17.49, 0.003]
        - [19.43, 0.013]
    - label: "ZTF g"
      color: "#16a34a"
      style: points
      points:
        - [-16.87, -0.024]
        - [-16.86, 0.012]
        - [-16.86, -0.006]
        - [-13.8, 0.01]
        - [-10.8, 0.011]
        - [-7.87, 0.054]
        - [-7.77, 0.023]
        - [-7.77, 0.059]
        - [-1.87, 0.226]
        - [1.12, 0.248]
        - [8.19, 0.053]
        - [11.14, 0.013]
        - [14.15, 0.005]
        - [17.15, 0.012]
        - [17.16, -0.005]
        - [17.16, 0.041]
        - [17.16, 0.0]
        - [-4.97, 0.159]
        - [-16.49, 0.014]
        - [-10.57, 0.013]
        - [-8.51, 0.011]
        - [-6.57, 0.099]
        - [-3.58, 0.212]
        - [-1.52, 0.237]
        - [0.5, 0.259]
        - [3.5, 0.185]
        - [5.4, 0.134]
        - [8.49, 0.073]
        - [10.4, -0.002]
        - [13.44, 0.015]
        - [15.43, 0.001]
        - [19.46, -0.0]
    - label: "Gaia G"
      color: "#9ca3af"
      style: points
      points:
        - [13.83, -0.001]
        - [14.0, -0.002]
        - [14.08, -0.003]
        - [2.98, 0.213]
        - [-17.2, -0.002]
        - [13.52, 0.001]
        - [13.6, -0.0]
    - label: "Infrared: 2MASS 1998 (at -3.5 d) and WISE 2019 (at +0.5 d)"
      color: "#2563eb"
      style: points
      points:
        - [0.55, 0.231]
        - [-3.48, 0.188]
    - label: "Model (r)"
      color: "#111827"
      style: line
      points:
        - [-20.0, -0.0]
        - [-19.5, -0.0]
        - [-19.0, -0.0]
        - [-18.5, -0.0]
        - [-18.0, -0.0]
        - [-17.5, -0.0]
        - [-17.0, -0.0]
        - [-16.5, -0.0]
        - [-16.0, -0.0]
        - [-15.5, -0.0]
        - [-15.0, -0.0]
        - [-14.5, -0.0]
        - [-14.0, -0.0]
        - [-13.5, -0.0]
        - [-13.0, -0.0]
        - [-12.5, -0.0]
        - [-12.0, -0.0]
        - [-11.5, -0.0]
        - [-11.0, 0.001]
        - [-10.5, 0.0051]
        - [-10.0, 0.0114]
        - [-9.5, 0.0197]
        - [-9.0, 0.0295]
        - [-8.5, 0.0408]
        - [-8.0, 0.0533]
        - [-7.5, 0.0669]
        - [-7.0, 0.0813]
        - [-6.5, 0.0963]
        - [-6.0, 0.1116]
        - [-5.5, 0.1271]
        - [-5.0, 0.1426]
        - [-4.5, 0.1577]
        - [-4.0, 0.1723]
        - [-3.5, 0.186]
        - [-3.0, 0.1986]
        - [-2.5, 0.2098]
        - [-2.0, 0.2195]
        - [-1.5, 0.2272]
        - [-1.0, 0.233]
        - [-0.5, 0.2366]
        - [0.0, 0.2379]
        - [0.5, 0.237]
        - [1.0, 0.2338]
        - [1.5, 0.2284]
        - [2.0, 0.2209]
        - [2.5, 0.2117]
        - [3.0, 0.2007]
        - [3.5, 0.1883]
        - [4.0, 0.1747]
        - [4.5, 0.1603]
        - [5.0, 0.1452]
        - [5.5, 0.1298]
        - [6.0, 0.1143]
        - [6.5, 0.0989]
        - [7.0, 0.0838]
        - [7.5, 0.0693]
        - [8.0, 0.0556]
        - [8.5, 0.0429]
        - [9.0, 0.0314]
        - [9.5, 0.0213]
        - [10.0, 0.0127]
        - [10.5, 0.0061]
        - [11.0, 0.0016]
        - [11.5, -0.0]
        - [12.0, -0.0]
        - [12.5, -0.0]
        - [13.0, -0.0]
        - [13.5, -0.0]
        - [14.0, -0.0]
        - [14.5, -0.0]
        - [15.0, -0.0]
        - [15.5, -0.0]
        - [16.0, -0.0]
        - [16.5, -0.0]
        - [17.0, -0.0]
        - [17.5, -0.0]
        - [18.0, -0.0]
        - [18.5, -0.0]
        - [19.0, -0.0]
        - [19.5, -0.0]
        - [20.0, -0.0]
evidence:
  - label: "Period, with the 1998 point"
    value: "865.45 +- 0.04 days (entry: 865.43 +- 0.06)"
  - label: "Fade in June 1998"
    value: "0.186 +- 0.018 mag seen, 0.18 forecast; none of 267 similar neighbours is as faint"
  - label: "Surface brightness, star 2 / star 1"
    value: "1.05 +- 0.05 in green, 1.00 +- 0.04 at 3.4 microns"
  - label: "Radii"
    value: "About 21 and 18 Suns (error about 12%)"
  - label: "Total mass"
    value: "2.7 Suns (2.0 to 3.7)"
---

The entry reports two eclipses in every orbit of 865.43 days, 0.45 and 0.24 mag deep, and says that the stars are probably giants. I fitted a model of two round stars to the ZTF and Gaia measurements of the entry. I added infrared data that the entry does not use. The results of the entry hold, and there is more to learn.

## Findings

**2MASS saw an eclipse in 1998.** The infrared survey 2MASS took its only image of this star on 23 June 1998. That is nine orbits before the second eclipse of 2019. My model puts this date 3.5 days before the middle of a second eclipse. The star should then be 0.18 mag too faint (95% range 0.13 to 0.21).

To test this, I predicted the 2MASS brightness from the Gaia and WISE brightness. I made the rule with 267 neighbour stars of similar colour:

| Light | Target is fainter than the rule by | Scatter of the neighbours |
|---|---|---|
| J (1.2 microns) | 0.189 mag | 0.021 |
| H (1.6 microns) | 0.193 mag | 0.025 |
| K (2.2 microns) | 0.177 mag | 0.025 |
| **Mean** | **0.186 mag** | **0.018** |

None of the 267 neighbours is as faint. The star spends only 4% of its time in eclipses, so a chance hit is unlikely. With this point, the period is 865.45 +- 0.04 days.

**The two stars are equally hot.** A cooler star would make one eclipse deeper in green light and shallower in infrared light. This does not happen:

| Light | Main eclipse, deepest point seen | Second eclipse, deepest point seen |
|---|---|---|
| Green (g) | 0.46 | 0.26 |
| Red (r) | 0.45 | 0.24 |
| Near infrared (i) | 0.44 | not seen |
| 3.4 microns (W1) | not seen | 0.23 |
| 4.6 microns (W2) | not seen | 0.25 |

In the fit, the surface of star 2 is 1.05 +- 0.05 times as bright as star 1 in green light, and 1.00 +- 0.04 times at 3.4 microns. So the temperatures agree within about 200 degrees. The main eclipse is deeper only because of the stretched orbit: the stars pass closer to each other's centre in the sky.

**Both stars are giants.** Together their radii are 7.5% of the size of the orbit. The brightness, the colour and the distance (6.1 kpc) give the real sizes:

| | Value | 16 to 84% |
|---|---|---|
| Radius of star 1 | 21.5 Suns | 19 to 24 |
| Radius of star 2 | 18.2 Suns | 16 to 21 |
| Size of the orbit | 2.5 au | 2.25 to 2.75 |
| Total mass | 2.7 Suns | 2.0 to 3.7 |

For the brightness I had to correct the 2MASS value for the 1998 eclipse. Without this, the total mass comes out as 1.9 Suns, which is too low by 30%. Anyone who uses the 2MASS values of this star should add this correction.

**The shape of the orbit.** The eccentricity is 0.44 (0.43 to 0.46), and the orbit is tilted by 88.1 degrees. The entry says about 0.4. The eclipses last a little longer than in the entry: 13.8 and 22.8 days from first to last contact (entry: about 12 and 21).

## Controls

- **Forecast.** I fitted only the ZTF data and forecast the others. Gaia, June 2017 and February 2018: 0.203 and 0.053 mag forecast, 0.213 and 0.059 seen. WISE, October 2019: 0.233 forecast, 0.229 and 0.249 seen.
- **No false eclipses.** Pan-STARRS looked 54 times from 2009 to 2013. The model says that all these dates are outside of eclipses. No measurement is faint by more than 0.02 mag.
- **Neighbours of other colours.** With 161 closer matches or 517 wider ones, the 1998 fade is 0.187 or 0.188 mag. The 118 neighbours that 2MASS saw in the same night show no shift like this.
- **Edge darkening.** Stars are darker at the edge. With 20% more or less of this effect, the results stay within the errors.

## Limits

- The eclipses are partial. So the ratio of the two radii is not well known: 0.69 to 1.18 (95%). The sum is known much better.
- The radii and the mass depend on the distance. I used the Gaia DR4 parallax with the offset that Gaia lists for this star: 0.112 + 0.053 = 0.165 mas. The mass changes with the third power of the distance. Without the offset it would be 8.5 Suns.
- I assumed 2.6 +- 0.35 mag of dust in visual light, from the Gaia DR4 value.
- The model has no spots and no third star.

## Next steps

- Take spectra. The light of the two stars is similar, so both sets of lines should show. Their speeds differ by up to about 45 km/s in some parts of the orbit. This gives both masses without the distance. Two giants of equal temperature in eclipses are rare, and they are a good test of star models.
- The last second eclipse was around 2 December 2026. The next main eclipse is on 4 August 2027 (middle at MJD 61621.9 +- 0.1), as the entry says. The next second eclipse is around 15 April 2029.
