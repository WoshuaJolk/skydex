---
parent: three-hidden-white-dwarfs-red-dwarf-orbits
id: j2150-white-dwarf-eclipse-and-tilts
title: "J2150-1228 eclipses: its white dwarf vanishes behind the red dwarf every 7.5 hours; and sky orbits for all three stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "ASAS-SN shows a 4% dip in blue light, 33 minutes long, at the moment set by the Gaia velocities. The white dwarf has about 5,400 K. Gaia positions show the orbit of all three stars, and raise the third companion from 0.37 to about 0.65 solar masses."
reproduce:
  command: cd findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/run.sh
      label: "Runs every test"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/dls.py
      label: "Downloads the TESS light curves"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/rv.py
      label: "Orbits from single Gaia velocities"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/rv.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/geo.py
      label: "Sizes, masses, eclipse geometry"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/geo.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/red.py
      label: "Reads the Gaia positions"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/orbit.py
      label: "Helper of red.py"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/sky.py
      label: "Sky orbits, tilt, controls"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/sky_J0037.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/sky_J2150.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/sky_J0925.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/asas.py
      label: "Eclipse test in ASAS-SN"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/asas.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/shape.py
      label: "Sharp eclipse or smooth wave"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/shape.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/ecl2.py
      label: "ZTF and Gaia brightness of J2150"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/joint.py
      label: "All bands together, temperature, tilt"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/joint.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/others.py
      label: "Same test on the other two stars"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/others.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/ecl.py
      label: "TESS eclipse and transit test"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/ecl.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/scan.py
      label: "Fine timing scan in TESS"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/scan.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/pair.py
      label: "Light of normal stars"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/pair.txt
      label: "Its output"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/profile.csv
      label: "Folded ASAS-SN brightness of J2150 with errors"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/p_g.csv
      label: "Plot: g"
    - path: findings/followups/three-hidden-white-dwarfs-red-dwarf-orbits/code/j2150-white-dwarf-eclipse-and-tilts/p_V.csv
      label: "Plot: V"
  data_inputs: "ASAS-SN Sky Patrol V3; Gaia DR4 epoch positions, velocities and brightness; ZTF (SNAD viewer); TESS SPOC light curves; Montreal white dwarf cooling models; GALEX value from the entry"
plot:
  mode: scatter
  x_label: "Orbit phase (0.75: companion behind the red dwarf)"
  y_label: "Brightness of J2150-1228 (%, waves removed)"
  series:
    - label: "ASAS-SN g"
      color: "#2855A7"
      style: points
      points:
        - [0.025, 0.214]
        - [0.075, 0.076]
        - [0.125, -0.21]
        - [0.175, 0.034]
        - [0.225, 0.368]
        - [0.275, -0.199]
        - [0.325, 0.041]
        - [0.375, -0.056]
        - [0.425, -0.044]
        - [0.475, 0.346]
        - [0.525, -0.322]
        - [0.575, -0.01]
        - [0.625, -0.127]
        - [0.65625, -0.61]
        - [0.66875, 0.61]
        - [0.68125, 0.22]
        - [0.69375, -0.244]
        - [0.70625, 0.282]
        - [0.71875, -0.844]
        - [0.73125, -3.809]
        - [0.74375, -4.394]
        - [0.75625, -4.194]
        - [0.76875, -3.779]
        - [0.78125, -4.593]
        - [0.79375, -2.084]
        - [0.80625, -0.025]
        - [0.81875, 0.472]
        - [0.83125, 0.256]
        - [0.84375, -0.318]
        - [0.875, 0.033]
        - [0.925, -0.286]
        - [0.975, -0.032]
    - label: "ASAS-SN V"
      color: "#C2410C"
      style: points
      points:
        - [0.025, -0.084]
        - [0.075, -0.255]
        - [0.125, 0.499]
        - [0.175, -0.615]
        - [0.225, -0.616]
        - [0.275, 0.309]
        - [0.325, 1.238]
        - [0.375, -0.443]
        - [0.425, -0.022]
        - [0.475, -0.204]
        - [0.525, -0.965]
        - [0.575, -0.073]
        - [0.625, 1.399]
        - [0.65625, -0.51]
        - [0.66875, 1.138]
        - [0.68125, -0.638]
        - [0.69375, 0.337]
        - [0.70625, 0.442]
        - [0.71875, -3.045]
        - [0.73125, -3.81]
        - [0.74375, -3.931]
        - [0.75625, -5.152]
        - [0.76875, -1.221]
        - [0.78125, -2.374]
        - [0.79375, -0.607]
        - [0.80625, -0.57]
        - [0.81875, -0.743]
        - [0.83125, -1.91]
        - [0.84375, 1.063]
        - [0.875, 0.454]
        - [0.925, -0.234]
        - [0.975, 0.55]
evidence:
  - label: "Eclipse of J2150-1228"
    value: "4.4 ± 0.3% in g, 3.4 ± 0.4% in V, 33 minutes long"
  - label: "Eclipse times"
    value: "BJD 2460000.0675 + n × 0.3133423 days"
  - label: "White dwarf in J2150-1228"
    value: "about 5,400 K, 0.63 ± 0.03 solar masses, tilt above 85°"
  - label: "J0925+8129"
    value: "tilt 47° (42 to 52), companion 0.65 (0.56 to 0.77), not 0.37"
  - label: "J0037-1343"
    value: "no eclipse: tilt below about 86°, companion 0.58 to 0.60"
  - label: "Neutron star in J2150-1228 or J0925+8129"
    value: "excluded"
---

## Findings

**The entry is right: all three red dwarfs have a dead companion. We can now add three things. J2150-1228 eclipses. All three orbits show up on the sky, not only one. And the companion of J0925+8129 is much heavier than the minimum in the entry.**

**1. The white dwarf of J2150-1228 disappears behind the red dwarf in every orbit.** The entry proposed this as a next step, and thought ZTF had too few points. ASAS-SN has 4,759 usable points from 2012 to 2026. They show a flat-bottomed dip exactly where the Gaia velocities put the companion behind the star. The rest of the orbit is flat.

| Data | Points | Light lost in the eclipse | Expected from a 5,370 K white dwarf |
|---|---|---|---|
| ASAS-SN g | 3,712 | 4.4 ± 0.3% | 4.4% |
| ASAS-SN V | 1,047 | 3.4 ± 0.4% | 3.2% |
| ZTF g | 205 | 3.8 ± 1.2% | 4.2% |
| ZTF r | 267 | 1.6 ± 0.6% | 1.9% |
| Gaia BP (blue) | 41 | 3.5 ± 1.2% | 3.3% |
| Gaia G | 45 | 1.3 ± 0.8% | 1.2% |
| Gaia RP (red) | 40 | -0.1 ± 0.6% | 0.7% |

One white dwarf explains all seven colours (chi-square 2.2). This is direct light from the white dwarf.

- **Temperature:** 5,370 K for 0.65 solar masses; 5,260 to 5,490 K for 0.60 to 0.70. Models give a cooling age near 5 billion years.
- **Length:** 32.8 ± 1.1 minutes. The longest possible eclipse is 31 minutes for a red dwarf of 0.42 solar radii. So we see the orbit almost edge-on (above 85°, if the radius is good to 4%), and the star may be slightly larger.
- **Mass of the white dwarf:** 0.63 ± 0.03 solar masses.
- **Middle of the eclipse:** BJD 2460000.0675 (± 0.0004) + n × 0.3133423 (± 0.0000001) days.

We found no earlier report of the eclipse. The VSX catalogue lists the star (ASAS J215026-1228.2) as a rotating variable with the same period.

**2. All three stars move on the sky with the period of their velocities.** Gaia's catalogue has a position orbit only for J0037-1343. For J0925+8129 it lists a weak one of 1.30 days. We used the single visits instead. In a blind search from 0.2 to 4 days, the best period is the velocity period for all three stars.

| Star | Best period on the sky | Size of the star's orbit, positions alone | Expected from velocities at the fitted tilt | Tilt (95%) | Companion (solar masses, 95%) |
|---|---|---|---|---|---|
| J0037-1343 | 1.1753 d | 0.52 ± 0.05 mas | 0.58 mas | 84° (78 to 89) | 0.585 (0.56 to 0.62) |
| J2150-1228 | 0.3133 d | 0.16 ± 0.02 mas | 0.15 mas | 78° (62 to 89) | 0.66 (0.59 to 0.79) |
| J0925+8129 | 0.9298 d | 0.32 ± 0.02 mas | 0.34 mas | 47° (42 to 52) | 0.65 (0.56 to 0.77) |

The place on the orbit agrees too, within 5 degrees (errors 4 to 10; a half turn stays open). The 1.30-day orbit of J0925+8129 explains the positions much less well (chi-square gain 31 against 71), so it is a false period.

**3. J0925+8129 has a normal white dwarf, not a light one.** The entry gives at least 0.37 solar masses and says that two small stars could replace it by light alone. At 0.56 to 0.65 solar masses, a pair of normal stars would give 2.4 to 3.3 times the light of the whole system. That is excluded now.

**4. Neutron stars are excluded.** The entry left this open for tilts below 41° (J2150-1228) and 30° (J0925+8129). Both orbits are tilted more than that.

**5. J0037-1343 does not eclipse.** A white dwarf of 5,000 K would take away 6% of the g light. ASAS-SN shows 0.3 ± 0.4%. Even 3,500 K should be just visible. So the tilt is below about 86.3°, and the companion has 0.58 to 0.60 solar masses. The "almost edge-on" of the entry is still fine.

## A correction for the ultraviolet

The entry uses the ultraviolet light for upper limits on the temperature, and suggests a Hubble spectrum. For J2150-1228 the limit holds (6,800 K). But a 5,370 K white dwarf would have an ultraviolet magnitude of 23.8, and the star shows 19.9. So about 97% of this ultraviolet light comes from the active red dwarf. The ultraviolet of J0037-1343 may also be mostly from the star, and its 7,200 K should be seen as an upper limit.

## Controls

- **Other phases:** we ran the same seven-band search at 60 other places of the orbit. The largest gain in chi-square was 19, against 312 for the eclipse. Without ASAS-SN the gain is still 27.
- **Smooth waves:** star spots and tides make smooth waves. A model with eight waves per orbit fits worse than one short eclipse (chi-square 3,900 against 3,870 in g, with 9 more free numbers).
- **Cameras:** all eight ASAS-SN cameras show the dip, with 2.2 to 4.4%.
- **Planted eclipses** of 4% come back at 3.5 to 3.6%, so real depths may be about a tenth larger than the simple test gives. The joint fit above cuts the points differently, and gives larger values.
- **Neighbour:** the star 7″ away is too faint (G 18.8) to cause the dip.
- **Other stars:** J0925+8129, which cannot eclipse at 47°, shows nothing in nine TESS sectors. It is too faint for a sharp test in ASAS-SN (g: 0.3 ± 1.4%; V has too few points).
- **Planted sky orbits** with tilts of 30, 50 and 70° come back at 30, 50 to 51, and 70 to 75°. Orbits at 88° come back at 82 to 87°, because the error can only go one way.
- **Resampled visits:** 300 random selections of the visits give the same tilts (J0925+8129: 42 to 51°).

## Limits

- The tilts from positions assume round orbits. The velocities agree with that (deviations below 0.04, with errors of 0.01 to 0.03).
- The white dwarf may give some light of its own to the positions. We allowed for this up to its ultraviolet limit.
- We removed single points that fit badly before the eclipse test. This makes a dip slightly shallower.
- We do not know the ASAS-SN colour bands perfectly, so the temperature may be off by 100 to 200 K more than the error shows.
- In TESS, a white dwarf in front of the star would block 0.16 to 0.29% at any temperature. J0925+8129 shows none (0.01 ± 0.02%). J0037-1343 shows 0.08 ± 0.03%, half of what we expect for a central crossing. The same scan finds such dips in 8% of random places, so we do not count it.
- TESS Sector 92 lists J2150-1228, but the star falls on the edge of the chip and the images are empty.

## Next steps

- One night with a 0.5 to 1 metre telescope in g or u, 30 seconds per image. The start of the eclipse should take about a minute, and its shape gives the radius of the red dwarf.
- A long time series of eclipse times can search for a third body.
- J2150-1228 is 38.7 parsecs away, close for an eclipsing white dwarf with a red dwarf. RR Caeli is nearer (21 parsecs); we did not check a full list.
