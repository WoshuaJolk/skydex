---
parent: gaia-dr4-1856986495503036416
id: the-eclipse-lasts-longer
title: "The 760-day eclipse lasts 1.75 days, not 1.3; a dip of 2016 is a bad measurement; two small stars on a long, narrow orbit fit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "A two-star model gives an eclipse of 1.75 days. The size limit in the entry is about two times too large for its own 1.3 days. Two dwarf stars fit if the orbit is clearly not a circle. A second eclipse can still hide in the data."
reproduce:
  command: cd findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer && python3 fit.py && python3 scan.py && python3 look.py && python3 size.py
  files:
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/load.py
      label: "Reads the data"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/fit.py
      label: "Two-star eclipse model"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/fit.txt
      label: "Output of fit.py"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/scan.py
      label: "Search for a second eclipse"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/scan.txt
      label: "Output of scan.py"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/look.py
      label: "Bad visits and faint nights"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/look.txt
      label: "Output of look.py"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/size.py
      label: "Star sizes and orbit"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/size.txt
      label: "Output of size.py"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/gaia_visits.csv
      label: "Gaia DR4 G, BP, RP visits"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/ztf.csv
      label: "ZTF data"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/atlas_forced.csv
      label: "ATLAS data of the entry"
    - path: findings/followups/gaia-dr4-1856986495503036416/code/the-eclipse-lasts-longer/ps1_dr2.csv
      label: "Pan-STARRS data of the entry"
  data_inputs: "Gaia DR4 epoch photometry G, BP, RP (ESA, bulk files); ATLAS forced photometry and Pan-STARRS1 (from the entry); ZTF light curves (IRSA); Gaia DR3"
plot:
  mode: scatter
  x_label: "Days from the middle of the eclipse"
  y_label: "Light (1 = normal)"
  series:
    - label: "Two-star model, equal radii"
      color: "#9ca3af"
      style: line
      points:
        - [-1.5, 1.0]
        - [-1.45, 1.0]
        - [-1.4, 1.0]
        - [-1.35, 1.0]
        - [-1.3, 1.0]
        - [-1.25, 1.0]
        - [-1.2, 1.0]
        - [-1.15, 1.0]
        - [-1.1, 1.0]
        - [-1.05, 1.0]
        - [-1.0, 1.0]
        - [-0.95, 1.0]
        - [-0.9, 1.0]
        - [-0.85, 0.998]
        - [-0.8, 0.987]
        - [-0.75, 0.968]
        - [-0.7, 0.943]
        - [-0.65, 0.912]
        - [-0.6, 0.877]
        - [-0.55, 0.838]
        - [-0.5, 0.796]
        - [-0.45, 0.751]
        - [-0.4, 0.705]
        - [-0.35, 0.659]
        - [-0.3, 0.612]
        - [-0.25, 0.567]
        - [-0.2, 0.525]
        - [-0.15, 0.487]
        - [-0.1, 0.456]
        - [-0.05, 0.436]
        - [0.0, 0.429]
        - [0.05, 0.436]
        - [0.1, 0.456]
        - [0.15, 0.487]
        - [0.2, 0.525]
        - [0.25, 0.567]
        - [0.3, 0.612]
        - [0.35, 0.659]
        - [0.4, 0.705]
        - [0.45, 0.751]
        - [0.5, 0.796]
        - [0.55, 0.838]
        - [0.6, 0.877]
        - [0.65, 0.912]
        - [0.7, 0.943]
        - [0.75, 0.968]
        - [0.8, 0.987]
        - [0.85, 0.998]
        - [0.9, 1.0]
        - [0.95, 1.0]
        - [1.0, 1.0]
        - [1.05, 1.0]
        - [1.1, 1.0]
        - [1.15, 1.0]
        - [1.2, 1.0]
        - [1.25, 1.0]
        - [1.3, 1.0]
        - [1.35, 1.0]
        - [1.4, 1.0]
        - [1.45, 1.0]
        - [1.5, 1.0]
    - label: "Gaia G, 2015"
      color: "#2563eb"
      style: points
      points:
        - [-0.219, 0.539]
        - [-0.145, 0.487]
        - [0.031, 0.429]
        - [0.105, 0.457]
        - [0.281, 0.602]
        - [0.355, 0.669]
        - [0.606, 0.881]
    - label: "ATLAS nights, 2017 to 2025"
      color: "#dc2626"
      style: points
      points:
        - [1.055, 0.863]
        - [-0.656, 1.022]
        - [-0.402, 0.651]
        - [1.597, 0.98]
        - [-0.073, 0.378]
        - [-0.757, 0.831]
        - [0.24, 0.387]
    - label: "Pan-STARRS i, 2013"
      color: "#16a34a"
      style: points
      points:
        - [-1.508, 1.035]
        - [-0.507, 0.822]
evidence:
  - label: "Eclipse length"
    value: "1.75 +- 0.03 days (entry: about 1.3)"
  - label: "Smallest R1 + R2, circular orbit"
    value: "2.2 Rsun for 1.3 d, 2.9 Rsun for 1.75 d (entry: 4)"
  - label: "Eccentricity if both stars are dwarfs"
    value: "at least about 0.4 (R1 + R2 = 1.9 Rsun)"
  - label: "Gaia dip of 28 April 2016"
    value: "bad measurement: flux error 24%, normal visits 0.3%"
  - label: "Depth of the second eclipse"
    value: "0 to 0.48 mag, cannot be fixed yet"
  - label: "Phases without a hidden second eclipse of 0.6 d"
    value: "about 38%"
---

The entry found a star that loses 60% of its light every 759.66 days. **The eclipses and the period are right.** I checked the length of the eclipse, the size of the stars, and the search for a second eclipse. Some of these numbers need a change.

## Findings

**1. The eclipse lasts about 1.75 days, not 1.3.** I fitted a model of two round stars, with darker edges, that pass in front of each other. It uses the light of Gaia (G, BP, RP), ATLAS and Pan-STARRS near the eclipse.

| Data | Eclipse length, first to last contact |
|---|---|
| All surveys | 1.75 +- 0.03 days |
| Gaia alone | 1.73 to 1.78 days |

The Gaia star is still 12% fainter 0.6 days after the middle. The entry says that the eclipse "may last up to about 1.7 d", so its upper value was the better one. The same model gives a period of 759.65 +- 0.02 days, which agrees with the entry.

**2. The limit for the star sizes is too high in the entry.** It says that a circular orbit and 1.3 days need R1 + R2 of at least about 4 Rsun. But in one eclipse the stars move by **two times** R1 + R2 (from first to last contact). With the entry's own speed of 27 km/s:

| Eclipse length | Smallest R1 + R2 on a circular orbit |
|---|---|
| 1.3 days | 2.2 Rsun |
| 1.75 days | 2.9 Rsun |

**3. Two dwarfs can do it, if the orbit is not a circle.** The parallax and brightness fit K dwarfs with radii of about 0.7 to 1.25 Rsun. That is the radius if one star gives all the light. Two stars that share the light are smaller, so R1 + R2 is at most about 1.9 Rsun. Then they must move slower than on a circle during the eclipse. This needs an eccentricity of at least 0.40 (0.53 for a sum of 1.6 Rsun), with the eclipse near the far end of the orbit. The entry names this as one of two options. No giant or other large star is needed.

**4. The second Gaia dip is a bad measurement.** The entry lists a dip of 0.77 mag on 28 April 2016 and calls it a dimming away from the main eclipse. The flux error of this visit is 24%. The usual error is 0.3%, and no other visit has more than 3%. BP and RP drop by 2.2 and 1.7 mag in the same visit, more than G, and the star is normal 0.18 days later. Most likely the star was partly outside the measured window. This dip should not be used in the search for a period or a second eclipse.

**5. A second eclipse may still be hidden.** If the main eclipse is near the far end of the orbit, the opposite one is near the close end. It is then short, 0.3 to 0.9 days. I tested all phases against 201 Gaia visits, 781 ZTF nights and 30 Pan-STARRS detections. For a second eclipse of 0.5 mag:

| Length of the second eclipse | Phases where it is excluded |
|---|---|
| 0.4 days | 28% |
| 0.6 days | 38% |
| 0.9 days | 49% |
| 1.7 days (as long as the main one) | 69% |

I did not use ATLAS here, because its light for this star is often wrong (see point 6). With ATLAS the numbers would be 11 to 16 points higher.

**6. The dip of 6 December 2026 is not a clear second eclipse.** ATLAS saw the star at 67% of its light in four images (phase 0.460). A second eclipse in the model can be this deep. But the same phase was seen before:

| Date (MJD) | Survey | Days from the same phase | Light |
|---|---|---|---|
| 58341.47 | ATLAS o | -0.12 | 0.88 +- 0.10 |
| 59101.34 | ATLAS o | +0.09 | 1.19 +- 0.10 |
| 59861.18 | ZTF | +0.27 | 0.97 |
| 61380.23 | ATLAS c | 0 | 0.67 +- 0.06 |

The ZTF point is normal, but a short eclipse could be over by then. The two older ATLAS nights do not show the dip. They are weak evidence, because ATLAS has large errors for this star: 158 of 1,103 nights are more than 20% too bright, and 15 other nights away from the main eclipse are below 80% light. So the dip may be real, but one ATLAS night cannot show it.

## Controls

- **Other star sizes.** I repeated the fit for 18 size ratios. Ratios from 0.70 to 1.25 fit almost equally well. The length is between 1.70 and 1.75 days in all of them.
- **Gaia alone** predicts the other surveys. For the Pan-STARRS night of 2013 it gives 76% to 80% of the light, and 82% was measured. It also predicts deep eclipses on the ATLAS nights of 2021, 2023 and 2025. ATLAS is a little fainter there than predicted.
- **Random resampling** (40 times) gives the errors in the table.
- **Eclipse colour.** Gaia BP, G and RP drop to 44%, 43% and 47% of the light. The eclipse has almost no colour, so there is no sign of a very hot star in the pair.

## Limits

- The colour cannot fix the light of the second star. The second eclipse can be anything from 0 to 0.48 mag deep. A shallow one (below 0.1 mag) would be harder to exclude than point 5 says.
- No single survey covered the start and the end of one eclipse. The model assumes that both sides are equal.
- BP and RP can contain light of a neighbour star 4.8 arcsec away. I let the model add up to 20% of extra light there.
- One ATLAS night (57991) was left out, because the star is two times too bright on it.
- The ATLAS light depends on the normal brightness taken from the entry (o 16.45, c 17.0).
- The star sizes come from distance, brightness and a rough temperature. They are not measured directly.

## Next steps

- Radial velocities can show the orbit. The shape gives the eccentricity and tells where the second eclipse must be.
- Look at the phase 0.35 to 0.65 with a larger telescope or in new ZTF data. One normal night does not exclude a short eclipse.
- The next main eclipse is on 20 January 2028, about 14 UT, with an error of about 5 hours. The entry gives 18 UT with an error of 6 hours, so the two agree.
