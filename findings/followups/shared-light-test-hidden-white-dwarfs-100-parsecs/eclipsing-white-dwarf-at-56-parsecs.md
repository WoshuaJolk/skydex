---
parent: shared-light-test-hidden-white-dwarfs-100-parsecs
id: eclipsing-white-dwarf-at-56-parsecs
title: "One of the hidden white dwarfs eclipses: 34 minutes every 1.48 days, 56 parsecs away; and four more companions weighed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "TESS shows star 6803255276634099456 losing 0.55% of its light when its companion goes behind it, and 0.15% when the companion crosses in front. This is a cool white dwarf near 4,400 K. Gaia positions also weigh the four stars that had only a minimum mass."
reproduce:
  command: cd findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/run.sh
      label: "Runs every test"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/dlt.py
      label: "Downloads the TESS light curves"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/dlc.py
      label: "Downloads the TESS image cutouts"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/dlg.py
      label: "Downloads the Gaia visits"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/dla.py
      label: "Downloads ASAS-SN within its limits"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/entry.txt
      label: "Output of the code of the entry"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/screen.py
      label: "Orbits and ASAS-SN eclipse search"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/asas21.py
      label: "ASAS-SN at the predicted eclipses"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/asas21.txt
      label: "Its output"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/tdip.py
      label: "TESS search of all stars, every phase"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/tdip.txt
      label: "Its output"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/fit.py
      label: "One timetable for all eclipses"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/fit.txt
      label: "Its output"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/tr.py
      label: "White dwarf in front of the star"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/tr.txt
      label: "Its output"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/phases.csv
      label: "Dip at every other phase"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/pix.py
      label: "Where the light is lost"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/pix.txt
      label: "Its output"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/temp.py
      label: "Temperature, size, tilt"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/temp.txt
      label: "Its output"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/last.py
      label: "Velocity timing, age, folded curve"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/last.txt
      label: "Its output"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/red.py
      label: "Reads the Gaia positions"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/orbit.py
      label: "Helper of red.py"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/sky21.py
      label: "Sky orbits of all 21 stars"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/sky21.txt
      label: "Its output"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/p_e.csv
      label: "Folded eclipse with errors"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/p_t.csv
      label: "Folded crossing with errors"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/pl_e.csv
      label: "Plot: eclipse"
    - path: findings/followups/shared-light-test-hidden-white-dwarfs-100-parsecs/code/eclipsing-white-dwarf-at-56-parsecs/pl_t.csv
      label: "Plot: crossing"
  data_inputs: "TESS (SPOC, TESS-SPOC, QLP, image cutouts); Gaia DR4 epoch positions and velocities; ASAS-SN Sky Patrol V3; Montreal white dwarf models; GALEX GR6/7"
plot:
  mode: scatter
  x_label: "Minutes from the middle"
  y_label: "Light of star 6803255276634099456 (%)"
  series:
    - label: "White dwarf goes behind the star"
      color: "#2855A7"
      style: points
      points:
        - [-101.5, 0.0669]
        - [-94.5, 0.0013]
        - [-87.5, -0.06]
        - [-80.5, -0.0704]
        - [-73.5, -0.0577]
        - [-66.5, -0.0915]
        - [-59.5, 0.0197]
        - [-52.5, 0.0523]
        - [-45.5, 0.0111]
        - [-38.5, 0.0856]
        - [-31.5, 0.0306]
        - [-24.5, 0.0708]
        - [-17.5, -0.185]
        - [-10.5, -0.5378]
        - [-3.5, -0.54]
        - [3.5, -0.5992]
        - [10.5, -0.5189]
        - [17.5, -0.1895]
        - [24.5, 0.0405]
        - [31.5, -0.0648]
        - [38.5, -0.0091]
        - [45.5, -0.0399]
        - [52.5, -0.0282]
        - [59.5, -0.0191]
        - [66.5, -0.0624]
        - [73.5, -0.0401]
        - [80.5, -0.0179]
        - [87.5, 0.0819]
        - [94.5, 0.0406]
        - [101.5, -0.0401]
    - label: "White dwarf crosses in front"
      color: "#C2410C"
      style: points
      points:
        - [-101.5, 0.0461]
        - [-94.5, -0.034]
        - [-87.5, 0.034]
        - [-80.5, 0.0299]
        - [-73.5, 0.0307]
        - [-66.5, 0.0151]
        - [-59.5, -0.0511]
        - [-52.5, 0.0019]
        - [-45.5, 0.005]
        - [-38.5, -0.0505]
        - [-31.5, -0.0162]
        - [-24.5, -0.0338]
        - [-17.5, -0.0449]
        - [-10.5, -0.1267]
        - [-3.5, -0.1075]
        - [3.5, -0.2375]
        - [10.5, -0.122]
        - [17.5, 0.0425]
        - [24.5, 0.0008]
        - [31.5, 0.0273]
        - [38.5, 0.0759]
        - [45.5, 0.0223]
        - [52.5, -0.0206]
        - [59.5, -0.0178]
        - [66.5, 0.0158]
        - [73.5, 0.0014]
        - [80.5, -0.0351]
        - [87.5, 0.0196]
        - [94.5, -0.0476]
        - [101.5, 0.0001]
evidence:
  - label: "Eclipse (white dwarf hidden)"
    value: "0.55 ± 0.02%, 34 minutes, 50 eclipses in 4 sectors"
  - label: "White dwarf in front"
    value: "0.15 ± 0.03%: radius 0.014 ± 0.001 solar radii"
  - label: "Eclipse times"
    value: "BJD 2459900.5350 + n × 1.483388 days"
  - label: "White dwarf"
    value: "0.57 ± 0.03 solar masses, about 4,200 to 4,500 K"
  - label: "Tilts of the entry"
    value: "all 17 confirmed from single Gaia visits"
  - label: "Four stars without a tilt in the entry"
    value: "companions 0.90, 0.59, 0.52 and 0.68 solar masses"
---

## Findings

**The entry is right about its 17 pairs. One of them eclipses. In star 6803255276634099456 (TIC 290048573, 56 parsecs away) the white dwarf goes behind the red dwarf every 1.48 days, and also crosses in front of it. So we see the light of one of these hidden white dwarfs directly, and also its shadow.**

**1. The eclipse.** The Gaia velocities give the moment when the companion is behind the star. We searched the TESS data of 20 stars at every phase of their orbits. This star has a clear dip, and it is at the predicted moment.

| | Result |
|---|---|
| Light lost | 0.55 ± 0.02% |
| Length | 34.4 ± 0.5 minutes |
| Eclipses used | 50, in sectors 28, 68, 92 and 95 |
| Depth per sector | 0.56, 0.56, 0.54, 0.56% (errors 0.04 to 0.06) |
| Middle | BJD 2459900.5350 + n × 1.483388 days |
| Period from the eclipses, from the velocities | 1.483388 days, 1.483402 ± 0.000017 days |
| Time predicted by the velocities minus time seen | 0 ± 11 minutes |

**2. The white dwarf in front of the star.** Exactly half an orbit later there is a second dip of 0.15 ± 0.03% (5 sigma). At 142 other phases the largest dip is 3.4 sigma. A body as small as the Earth blocks this much of a red dwarf. We corrected for its gravity, which bends some light back to us (0.04%). The radius is then 0.014 ± 0.001 solar radii. A white dwarf of 0.57 solar masses should have 0.013. A neutron star would not block anything visible, and a normal star of this mass would be far larger.

**3. What it is.** The mass is 0.57 ± 0.03 solar masses, the tilt about 87.7°. The lost light means a cool white dwarf of about 4,200 to 4,500 K. Models then give a cooling age of roughly 7 to 9 billion years.

**4. All 17 tilts of the entry are confirmed, and four more companions are weighed.** The entry takes its tilts from Gaia's catalogue. We fitted the single Gaia visits ourselves, with period and phase from the velocities. All 17 tilts agree with the catalogue within about one catalogue error (4° at most). The other four stars had only a minimum mass:

| Star | Distance (pc) | Period (days) | Minimum mass in the entry | Tilt (95%) | True mass (95%) |
|---|---|---|---|---|---|
| 3719202126535830912 | 38.6 | 0.66 | 0.89 | 81° (75 to 87) | 0.90 (0.87 to 0.95) |
| 2595081092068004736 | 40.0 | 1.97 | 0.54 | 72° (67 to 76) | 0.59 (0.55 to 0.64) |
| 4092911285484114944 | 46.3 | 2.86 | 0.51 | 84° (76 to 89) | 0.52 (0.47 to 0.56) |
| 6843893501273424768 (J2150-1228) | 38.6 | 0.31 | 0.65 | 79° (63 to 89) | 0.68 (0.59 to 0.80) |

For the last star, the eclipse in [our earlier follow-up](https://skydex.org/three-hidden-white-dwarfs-red-dwarf-orbits) gives a better value of 0.63 ± 0.03. So all 21 companions have the mass of a white dwarf, and none reaches 1 solar mass.

## Was the eclipse known?

We found no published report. But the dip was seen before: an automated search of TESS Sector 95 by Tim Lantin lists it in the data files of [another entry](https://skydex.org/tic-206497169-eclipsing-companion), with a period of 1.4845 days, and sorted it out as "off target". VSX has no variable star here.

## Controls

- **Is it this star?** Yes. In the TESS images the missing light is centred on the star, within 1 to 4″ (errors 1 to 3″). The nearest Gaia neighbour is 14″ away and too faint. The nearest one bright enough is 19″ away. The velocities also give the same period and time, and they belong to this star.
- **Other phases:** the same search at 40 other phases gives a chi-square gain of 31 at most, against 519 for the eclipse.
- **Other stars:** none of the other TESS stars has a convincing dip at the predicted time. The strongest is 3.3 sigma (1691738453404634368, 0.08%), and noise reaches 3 to 4 sigma somewhere in the orbit of most stars. 3719202126535830912 shows many dips of 0.04% all around its orbit, which are leftovers of its fast light changes. Stars 4092911285484114944 and 479062099605699200 have too little data for a good test.
- **Blue light:** ASAS-SN sees nothing at the eclipse times of this star (0.5 ± 0.9% in g). A 4,400 K white dwarf would give about 1.4%, so this fits. In the same data the eclipse of J2150-1228 stands out clearly, and no other star has a signal at its predicted time.
- **Wrong periods:** in the sky orbits, the true period always beats 40 wrong ones.

## Limits

- The temperature assumes a hydrogen surface. We used the I band and the Gaia red band as stand-ins for the TESS band; they differ by 200 K. The cooling age is uncertain by at least one billion years.
- The radius uses a red dwarf of 0.34 solar radii, good to about 4%.
- The masses use the velocities of Gaia and a star mass from its infrared brightness (3%).
- For 504299189994290816 the orbit on the sky is 6% larger than the velocities predict, more than our errors allow (1%). The mass changes little, but one of the errors is too small there.
- Ultraviolet: GALEX gives 22.3 ± 0.4 for the eclipsing star, and the white dwarf should be near 28 to 29. The ultraviolet light is from the red dwarf. The entry's ultraviolet limits remain valid as upper limits, but a Hubble spectrum may show only the red dwarf if the others are as cool.

## Next steps

- One eclipse in red light (i or z band) with a 1 metre telescope or larger, with an error below 0.1% per minute. The steep start and end lasts about one minute and gives the size of both stars.
- 4261885091414286336 (tilt 86°, limit for an eclipse 85.6°) and 5687798496872251776 (85°, limit 86.5°) are the next best stars for eclipses. TESS shows none so far, but the test of the first one is weak (errors of 0.08%).
