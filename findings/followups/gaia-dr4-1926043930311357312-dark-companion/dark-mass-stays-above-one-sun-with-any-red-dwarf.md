---
parent: gaia-dr4-1926043930311357312-dark-companion
id: dark-mass-stays-above-one-sun-with-any-red-dwarf
title: "The dark companion holds up: even with a hidden red dwarf, the dark part needs at least 1.1 solar masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "Our own fit confirms the orbit. The entry left a white dwarf with a faint red dwarf open. Infrared light speaks against red dwarfs of 0.3 solar masses or more, and with any red dwarf the dark part still needs 1.1 solar masses or more. Two ordinary stars do not fit."
reproduce:
  command: cd findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/tap.py
      label: "Client of the Gaia archive"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/orbit.py
      label: "Orbit tools"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/red.py
      label: "Gaia positions, one per visit"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/orb.py
      label: "Orbit fit"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/orb.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/scen.py
      label: "Hidden companions against orbit and light"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/scen.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/ctl.py
      label: "Light test on 300 single stars, other masses"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/ctl.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/p_lo.csv
      label: "Plot: lower end"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/p_mid.csv
      label: "Plot: middle"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/p_hi.csv
      label: "Plot: upper end"
    - path: findings/followups/gaia-dr4-1926043930311357312-dark-companion/code/dark-mass-stays-above-one-sun-with-any-red-dwarf/p_ch.csv
      label: "Plot: largest white dwarf"
  data_inputs: "Gaia DR4 epoch astrometry (ESA archive); 2MASS and AllWISE (VizieR, Gaia archive); table of dwarf stars by Pecaut and Mamajek"
plot:
  mode: scatter
  x_label: "Red dwarf hidden in the companion (solar masses)"
  y_label: "Dark mass still needed (solar masses)"
  series:
    - label: "Middle value"
      color: "#C2410C"
      style: line
      points:
        - [0.0, 1.42]
        - [0.1, 1.32]
        - [0.2, 1.27]
        - [0.3, 1.26]
        - [0.4, 1.34]
    - label: "Lower end (95%)"
      color: "#2855A7"
      style: line
      points:
        - [0.0, 1.27]
        - [0.1, 1.17]
        - [0.2, 1.11]
        - [0.3, 1.09]
        - [0.4, 1.14]
    - label: "Upper end (95%)"
      color: "#2855A7"
      style: line
      points:
        - [0.0, 1.63]
        - [0.1, 1.53]
        - [0.2, 1.48]
        - [0.3, 1.48]
        - [0.4, 1.61]
    - label: "Largest white dwarf, about 1.38"
      color: "#7C7C7C"
      style: line
      points:
        - [0.0, 1.38]
        - [0.4, 1.38]
evidence:
  - label: "Orbit, independent fit"
    value: "1674 ± 17 d, 3.77 ± 0.05 mas; entry 1667 ± 21 d, 3.78 mas"
  - label: "Dark mass without a red dwarf"
    value: "1.42 (1.27 to 1.63) Msun"
  - label: "Dark mass with a red dwarf of 0.3 Msun"
    value: "1.26 (1.09 to 1.48) Msun"
  - label: "Largest orbit from two ordinary stars"
    value: "2.1 mas; observed 3.8"
  - label: "Stars with a 0.3 Msun red dwarf added that look as clean"
    value: "0 of 300"
  - label: "Expected swing of the speed"
    value: "about 11 km/s to each side in 4.6 years"
---

## Findings

**The entry holds up, and one of its open options becomes narrower. The entry says that a white dwarf with a faint red dwarf would be hard to tell apart from a single dark object. We tested this with infrared light. Whatever red dwarf may hide there, the dark object still needs at least about 1.1 solar masses.**

**1. The orbit is confirmed.** We fitted the 87 Gaia visits with our own code.

| | Entry | Ours |
|---|---|---|
| Period (days) | 1667 ± 21 | 1674 ± 17 |
| Shape (eccentricity) | 0.37 ± 0.04 | 0.36 ± 0.03 |
| Orbit of the light (mas) | 3.78 ± 0.08 | 3.77 ± 0.05 |
| Parallax (mas) | 1.52 ± 0.06 | 1.52 ± 0.04 |

A period close to the length of the Gaia mission is often wrong. But Gaia lists this one with an error of 1.7%. In our comparison with ground-based orbits, all 33 periods with an error below 3% were right ([follow-up](https://skydex.org/gaia-dr4-long-orbits-hipparcos-test/followups/true-periods-from-the-ground-show-which-are-safe)).

**2. A hidden red dwarf does not make the dark object light.** We asked: if a red dwarf of a given mass is part of the companion, how much dark mass is still needed for the observed orbit? The light of the red dwarf counts against it, because it pulls the centre of light back.

| Red dwarf in the companion (Msun) | Dark mass still needed (Msun, 95% range) | Fit to the light, change of chi-square |
|---|---|---|
| none | 1.42 (1.27 to 1.63) | 0 |
| 0.1 | 1.32 (1.17 to 1.53) | +0.8 |
| 0.2 | 1.27 (1.11 to 1.48) | +2.7 |
| 0.3 | 1.26 (1.09 to 1.48) | +4.8 |
| 0.4 | 1.34 (1.14 to 1.61) | +8.9 |
| 0.5 | 1.63 (1.32 to 2.08) | +13.6 |

This uses the corrected parallax and a visible star of about 0.7 solar masses. With the parallax as listed, all dark masses are about 0.1 higher. For a visible star of 0.55 to 0.75 the lower ends stay between 1.08 and 1.31.

**3. The infrared light speaks against a red dwarf of 0.3 solar masses or more.** We used eight brightness values from Gaia, 2MASS and WISE. As a check, we took 300 single stars of the same colour, and added the light of a red dwarf to each of them.

| Red dwarf | Our star, change of chi-square | Single stars that look as clean | Stars with such a dwarf added that look as clean |
|---|---|---|---|
| 0.3 | +5.1 | 2% | 0 of 300 |
| 0.4 | +9.5 | 2% | 0 of 300 |
| 0.5 | +13.9 | 3% | 0 of 300 |

The star has less extra light than nearly all ordinary single stars.

**4. Two ordinary stars are ruled out.** No pair of normal stars gives an orbit of the light larger than 2.1 mas. The observed size is 3.8 mas. This confirms the entry.

## What is left

- A single white dwarf of 1.2 to 1.4 solar masses, which is rare.
- A neutron star. The middle value for a single dark object (1.42) is close to the largest mass of a white dwarf (about 1.38), so the orbit cannot decide.
- Two white dwarfs, for example 0.7 and 0.7. We cannot test this.
- A massive white dwarf with a red dwarf below about 0.3.

## Limits

- **The visible star is a little odd.** It is about 0.5 magnitudes fainter than a normal star of its colour at this distance, and its fit to the light is worse than for 95% of the single stars (chi-square 12.2 against 8.2). It may be poor in metals, or the parallax may be too large. A smaller parallax would make the dark mass **larger**.
- This also helps the test in point 3, because extra light would make the star too bright. If the parallax is too large, that test becomes weaker.
- Its mass from the infrared brightness is 0.63, and from its colour about 0.70. A spectrum would settle this. Both values are inside the range that we tested.
- The brightness table of normal stars is for metals like the Sun.
- The GALEX survey has no source within 12 arcminutes, so this field was probably not observed in the ultraviolet. There is no limit on a hot white dwarf.

## Next steps

- One ultraviolet image: a young, hot white dwarf would show, a neutron star would not.
- One spectrum for the metals and the mass of the visible star.
- Speeds over the next years. For our orbit and a dark mass of 1.42 the star swings by about 11 km/s to each side in 4.6 years. A few spectra per year would test the orbit and the mass.
