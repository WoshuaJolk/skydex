---
parent: hd-17230-b
id: a-known-red-dwarf-causes-the-signal
title: "HD 17230 b is not needed: a known red dwarf 3.6 arcseconds away causes the signal"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The entry says HD 17230 has no comoving star within 60 arcseconds. Kirkpatrick et al. 2024 found a red dwarf at 3.6. We fitted its orbit to the data of the entry: its pull explains them, with 0.098 solar masses. Its brightness gives 0.103."
reproduce:
  command: cd findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/tap.py
      label: "Client of the Gaia archive"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/dr4.csv
      label: "Gaia DR4 rows of both stars"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/koa.csv
      label: "List of the Keck images"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/keck.py
      label: "Position and brightness of the dwarf"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/keck.txt
      label: "Its output"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/speeds.py
      label: "Joins the speeds"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/speeds.csv
      label: "All speeds"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/orbit.py
      label: "Orbit tools"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/red.py
      label: "Gaia positions, one per visit"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/two.py
      label: "Orbit with the dwarf, and wrong angles"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/two2.txt
      label: "Its output"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/post.py
      label: "Free unseen companion"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/sum.py
      label: "Summary of all chains"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/sum.txt
      label: "Its output"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/p_keck.csv
      label: "Keck positions"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/p_gaia.csv
      label: "Gaia positions"
    - path: findings/followups/hd-17230-b/code/a-known-red-dwarf-causes-the-signal/p_back.csv
      label: "Path of a background star"
  data_inputs: "Gaia DR4 source table and epoch astrometry (ESA archive); Keck NIRC2 images of 2011 and 2014 (Keck Observatory Archive, PI Crepp); HIRES and Lick speeds (Teklu et al. 2025, Rosenthal et al. 2021); Hipparcos-Gaia catalog of accelerations"
plot:
  mode: scatter
  x_label: "Offset east of HD 17230 (arcsec)"
  y_label: "Offset north (arcsec)"
  series:
    - label: "Keck 2011 and 2014"
      color: "#C2410C"
      style: points
      points:
        - [-1.0224, -3.6309]
        - [-0.9759, -3.5512]
    - label: "Gaia 2016 and 2017.5"
      color: "#2855A7"
      style: points
      points:
        - [-0.9619, -3.514]
        - [-0.9348, -3.483]
    - label: "Path of a background star, 2011 to 2017.5"
      color: "#7C7C7C"
      style: line
      points:
        - [-1.0224, -3.6309]
        - [-1.8456, -2.9706]
        - [-2.5626, -2.3953]
evidence:
  - label: "Neighbour at 3.6 arcseconds, parallax"
    value: "63.10 ± 0.21 mas; HD 17230 has 61.88"
  - label: "Keck images 2011 and 2014"
    value: "moved 0.09 arcsec relative to HD 17230; a background star would move 1.06"
  - label: "Mass from the orbit"
    value: "0.098 ± 0.006 Msun (59 speeds of the entry), 0.109 ± 0.009 (CLS speeds)"
  - label: "Mass from the Keck brightness"
    value: "0.103 Msun"
  - label: "Best ln likelihood: no companion, free planet, red dwarf"
    value: "-142.4, 15.4, 12.4"
  - label: "Red dwarf placed at five wrong angles"
    value: "ln likelihood worse by 28 to 153"
---

## Findings

**HD 17230 has a red dwarf 3.6 arcseconds away, at the same distance and with the same motion. The entry says there is no such star within 60 arcseconds. The gravity of this dwarf explains the speeds and the Gaia data of HD 17230. The planet is not needed.**

The dwarf is not our discovery. Kirkpatrick et al. (2024, ApJS 271, 55, credit to K. Apps and C. Gelino) found it in Gaia DR3 and in Keck images, proved the common motion, and wrote that it "may be responsible" for the change of speed of HD 17230. The entry does not mention this. We tested that idea with the data of the entry.

**1. The neighbour belongs to HD 17230.**

| | HD 17230 | Neighbour (Gaia DR4 25488745411919488) |
|---|---|---|
| Parallax (mas) | 61.88 | 63.10 ± 0.21 |
| Motion east (mas/yr) | 263.8 | 278.9 |
| Motion north (mas/yr) | −211.6 | −189.4 |
| G magnitude | 8.14 | 15.65 |

Gaia DR4 marks the astrometry of the neighbour as unreliable, and DR3 gives no parallax. This may be why the search of the entry missed it. The Keck images do not depend on Gaia:

| Date | Source | Separation (arcsec) | Position angle (deg) |
|---|---|---|---|
| Aug 2011 | Keck NIRC2, 6 images | 3.772 | 195.7 |
| Oct 2014 | Keck NIRC2, 4 images | 3.683 | 195.4 |
| 2016.0 | Gaia DR3 | 3.643 | 195.3 |
| 2017.5 | Gaia DR4 | 3.606 | 195.0 |

Between the two Keck dates, a background star would have moved by 1.06 arcseconds relative to HD 17230. This one moved by 0.09. At 16.16 pc it is now 58 au away on the sky.

**2. Its gravity explains the data, with the right mass.** We fitted one orbit to the Gaia epochs, the motion since Hipparcos, the speeds, the positions of 2011, 2014 and 2017.5, and the relative motion in Gaia DR4. The dwarf is the only companion, and its mass is free.

| Way to get the mass | Mass (Msun) |
|---|---|
| Orbit, 59 HIRES speeds of the entry | 0.098 (+0.006, −0.006) |
| Orbit, 68 HIRES and Lick speeds of Rosenthal et al. 2021 | 0.109 (+0.009, −0.008) |
| Brightness in the Keck images (M_K = 9.4, relation of Mann et al. 2019) | 0.103 |

The orbit knows nothing about the brightness, and the two agree. This is 103 to 114 Jupiter masses, not 4 to 11.

**3. The fit is as good as it should be.**

| Model (Gaia, motion, 59 speeds) | Best ln likelihood |
|---|---|
| No companion | −142.4 |
| Free unseen companion (P < 300 yr, e < 0.45) | 15.4 |
| The red dwarf | 12.4 |

The unseen companion may take any orbit. The dwarf must also pass through these three positions and match its measured motion (chi-square about 2), and still loses only 3. This is no evidence for a second body.

## Controls

**Dwarf at a wrong place.** We turned the dwarf around HD 17230 and repeated the fit.

| Turned by | Best ln likelihood |
|---|---|
| 0° (true place) | 12.4 |
| 45° | −43.0 |
| 90° | −106.7 |
| 180° | −140.2 |
| 270° | −92.1 |
| 315° | −16.4 |

Only the true place works. At 180° the dwarf is no better than no companion at all.

**The mass range of the entry was too narrow even without the dwarf.** The entry lists the best mass at each period, and stops at 300 years. We let mass, period and shape vary together (equal weight for equal steps in the logarithm of period and mass).

| Limits | Mass, 95% range (Jupiter masses) | Chance of more than 13 |
|---|---|---|
| Entry: P < 300 yr, e ≤ 0.45 | 4.08 to 10.95 | "strictly" below 13 |
| Ours: P < 300 yr, e < 0.45 | 4.0 to 38 | 51% |
| Ours: P < 300 yr, e < 0.75 | 4.5 to 55 | 65% |
| Ours: P < 10,000 yr, e < 0.95 | 5.6 to 611 | 88% |

The data give the pull, and the pull is mass divided by distance squared. A small body close by and a star far away look the same.

## Limits

- The period (375 to 1090 years, 95%) and the shape of the orbit are poorly known. The chains differ from each other in period, but not in mass. Of the four chains in the mass table, the medians are 0.097 to 0.109.
- We did not search for an extra planet beside the dwarf, and we do not give a limit for one.
- The Keck positions come from raw images without a distortion map. We used errors of 12 to 15 mas. In 2011 the star was behind a mask, so its centre comes from the halo.
- The Gaia values of the dwarf carry the flag "unreliable" (RUWE 3.9). We gave its position an error of 4 mas and its relative motion 1.5 mas/yr, much more than the formal errors. The dwarf may itself be a close pair. The orbit gives the mass of the pair.
- The brightness mass uses one narrow filter (K continuum) and the 2MASS magnitude of HD 17230.
- The controls at wrong angles used shorter chains (2500 steps against 7000).
- A mass profile without any prior was too slow, and we stopped it. The table above depends on the prior. The lower end of the range does not matter for the conclusion.

## Next steps

- The entry should be changed from a planet to a red dwarf companion, with credit to Kirkpatrick et al. 2024.
- Other entries with a slow pull should be checked for Gaia neighbours **without** a parallax or with the "unreliable" flag, not only for neighbours with matching motion.
- One new image of the pair would fix the orbit better: the dwarf moves by about 27 mas per year.
