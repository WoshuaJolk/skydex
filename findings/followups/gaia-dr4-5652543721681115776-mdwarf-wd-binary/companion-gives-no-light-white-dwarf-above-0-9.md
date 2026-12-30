---
parent: gaia-dr4-5652543721681115776-mdwarf-wd-binary
id: companion-gives-no-light-white-dwarf-above-0-9
title: "The companion gives no measurable light: a white dwarf of about 0.9 suns or more"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We fitted the raw Gaia data again and get the same dark companion of 0.99 suns. A new test, checked on 18 real binaries, finds no light from it (most likely below 5%). The scan-angle warning of the entry is not in Gaia DR3."
reproduce:
  command: cd findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9 && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/quad.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/lit.py
      label: "Helper: companions that shine"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/fit1.py
      label: "First fit"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/fit1.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/bend.py
      label: "Does the companion shine? Bend of the positions"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/bend.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/pick.py
      label: "Picks the 18 test binaries and fetches their passes"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/real.csv
      label: "The 18 test binaries"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/real.py
      label: "The bend on real binaries with known light"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/real.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/final.py
      label: "Final masses, white dwarf with a red dwarf, plot"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/final.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/planted.py
      label: "Planted copies with known light"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/planted45.txt
      label: "Its output, image width 45"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/planted60.txt
      label: "Its output, image width 60"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/flag.py
      label: "Scan-angle flag against neighbours"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/flag.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/pts_45.csv
      label: "Points of the plot, width 45"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/pts_60.csv
      label: "Points of the plot, width 60"
    - path: findings/followups/gaia-dr4-5652543721681115776-mdwarf-wd-binary/code/companion-gives-no-light-white-dwarf-above-0-9/pts_plain.csv
      label: "Points of the plot, no bend"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds, source table, nss_masses and nss_two_body_orbit; Gaia DR3 source table; Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Share of the light from the companion"
  y_label: "Cost (chi2 above no light)"
  series:
    - label: "With the bend, image width 45 mas"
      color: "#2855A7"
      style: line
      points:
        - [0.0, 0.0]
        - [0.005, 0.49]
        - [0.01, 1.04]
        - [0.015, 1.63]
        - [0.02, 2.26]
        - [0.025, 2.94]
        - [0.03, 3.67]
        - [0.035, 4.44]
        - [0.04, 5.24]
        - [0.045, 6.09]
        - [0.05, 6.97]
        - [0.055, 7.89]
        - [0.06, 8.84]
        - [0.065, 9.82]
        - [0.07, 10.84]
        - [0.075, 11.88]
        - [0.08, 12.96]
        - [0.085, 14.05]
        - [0.09, 15.18]
        - [0.095, 16.32]
        - [0.1, 17.49]
        - [0.105, 18.67]
        - [0.11, 19.87]
        - [0.115, 21.09]
        - [0.12, 22.33]
        - [0.125, 23.57]
        - [0.13, 24.83]
        - [0.135, 26.09]
        - [0.14, 27.36]
        - [0.145, 28.64]
        - [0.15, 29.92]
    - label: "With the bend, image width 60 mas"
      color: "#0F766E"
      style: line
      points:
        - [0.0, 0.0]
        - [0.005, 0.31]
        - [0.01, 0.64]
        - [0.015, 0.99]
        - [0.02, 1.35]
        - [0.025, 1.73]
        - [0.03, 2.12]
        - [0.035, 2.53]
        - [0.04, 2.95]
        - [0.045, 3.38]
        - [0.05, 3.82]
        - [0.055, 4.28]
        - [0.06, 4.75]
        - [0.065, 5.23]
        - [0.07, 5.73]
        - [0.075, 6.23]
        - [0.08, 6.74]
        - [0.085, 7.26]
        - [0.09, 7.79]
        - [0.095, 8.32]
        - [0.1, 8.87]
        - [0.105, 9.42]
        - [0.11, 9.98]
        - [0.115, 10.54]
        - [0.12, 11.11]
        - [0.125, 11.68]
        - [0.13, 12.26]
        - [0.135, 12.84]
        - [0.14, 13.42]
        - [0.145, 14.01]
        - [0.15, 14.6]
    - label: "Speeds and plain light centre only"
      color: "#C2410C"
      style: line
      points:
        - [0.0, 0.0]
        - [0.005, 0.08]
        - [0.01, 0.16]
        - [0.015, 0.24]
        - [0.02, 0.33]
        - [0.025, 0.42]
        - [0.03, 0.51]
        - [0.035, 0.61]
        - [0.04, 0.7]
        - [0.045, 0.8]
        - [0.05, 0.91]
        - [0.055, 1.01]
        - [0.06, 1.12]
        - [0.065, 1.23]
        - [0.07, 1.35]
        - [0.075, 1.47]
        - [0.08, 1.59]
        - [0.085, 1.71]
        - [0.09, 1.84]
        - [0.095, 1.97]
        - [0.1, 2.11]
        - [0.105, 2.25]
        - [0.11, 2.39]
        - [0.115, 2.53]
        - [0.12, 2.68]
        - [0.125, 2.84]
        - [0.13, 3.0]
        - [0.135, 3.16]
        - [0.14, 3.32]
        - [0.145, 3.49]
        - [0.15, 3.67]
evidence:
  - label: "Companion, if dark"
    value: "0.991 suns (68%: 0.973 to 1.012); entry 0.992"
  - label: "Light of the companion"
    value: "0, most likely below 5%; entry 6.8% (2.0 to 15.9)"
  - label: "White dwarf beside a hidden red dwarf"
    value: "about 0.9 suns or more"
  - label: "Test on 18 real binaries"
    value: "light preferred in 9 of 9 with light; 0 to 1% found in 9 of 9 without"
  - label: "Scan-angle flag in Gaia DR3"
    value: "0.011, normal for its neighbours; entry quotes 0.169"
---

## Findings

The entry holds. The companion has **0.99 suns (0.97 to 1.01)** if it is dark, the same as in the entry. We also looked for its light in a new way, and found none.

| | This audit | Entry |
|---|---|---|
| Period (years) | 5.70 (5.68 to 5.73) | 5.63 (5.58 to 5.68) |
| Eccentricity | 0.672 | 0.675 |
| Tilt (degrees) | 106.1 | 106.1 |
| Companion, if dark (suns) | 0.991 (0.973 to 1.012) | 0.992 ± 0.027 |
| Light of the companion | 0; most likely below 5% | 6.8% (2.0 to 15.9) |

**The white dwarf has about 0.9 suns or more, even with a hidden red dwarf.** The entry left room for a faint red dwarf next to a white dwarf. We can now say how much room:

| Red dwarf (suns) | Its share of the light | White dwarf it needs (suns) | chi2 against dark |
|---|---|---|---|
| none | 0 | 0.99 | 0 |
| 0.10 | 0.8% | 0.91 | +0.5 to +0.8 |
| 0.12 | 1.7% | 0.90 to 0.92 | +1.1 to +1.8 |
| 0.15 | 3.4% | 0.89 to 0.93 | +2.3 to +4.2 |
| 0.18 | 5.9% | 0.98 | +4.7 to +8.7 |
| 0.22 | 11.5% | 1.07 to 1.13 | +11 to +19 |

(The two values are for the two image widths explained below.)

The entry gives 1.18 suns when light is allowed, with a range up to 1.84. Masses above 1.5 suns need more than 15% of light, which fits badly (chi2 worse by 16 to 32).

**The scan-angle warning in the entry is not in Gaia DR3.** The entry quotes `ipd_gof_harmonic_amplitude = 0.169`, a possible sign of a second light. Gaia DR3 gives 0.011 for this star. That is normal: 39% of 1,556 neighbours of similar brightness have more. In the Gaia DR4 source table this field is empty. We could not find where 0.169 comes from.

## How we did it

We fitted 100 Gaia passes and 24 Gaia speeds with our own code. The visible star has 0.45 ± 0.02 suns.

**A second light bends the positions.** At most, the two objects are about 34 mas apart along Gaia's scan. That is less than the width of Gaia's image, so Gaia sees one star. When the two are close, a faint second light pulls the measured position towards it in proportion to the distance. When they are further apart it pulls less than that. So light changes the *shape* of the orbit that Gaia measures. A dark companion does not do this. The test needs no speeds. That helps here, because the speeds of this faint star have errors of 8 km/s.

| Light of the companion | Cost with the bend (chi2) | Cost without it (speeds and plain light centre) |
|---|---|---|
| 0 | 0 | 0 |
| 3% | +2.4 to +3.9 | +0.8 |
| 5% | +4.3 to +7.4 | +1.3 |
| 10% | +9.9 to +18.5 | +3.2 |
| 15% | +16 to +32 | +5.5 |

The two values are for images with a width (sigma) of 60 and 45 mas.

## Controls

**Real stars.** We ran the test on 18 other nearby Gaia binaries (30 to 140 pc). Their light is known from their speeds (`nss_masses`).

- 9 binaries with 5 to 29% of light: the bend prefers light in all 9, and in 8 of them by 3 or more in chi2 (the ninth: 1.0).
- 9 binaries without light: we find 0 to 1% in all 9.
- The *amount* of light is only good to a factor of about 2. Found divided by known has a middle value of 0.96 for a width of 52 mas, 0.72 for 45 and 1.28 for 60. That is why we give results for 45 and 60.

**Planted light.** We made 45 copies of our star for each amount of light and fitted the passes alone. The real star gives 0 (0 to 1.1%).

| Planted light | Copies where we would find nothing |
|---|---|
| 0 | 58% |
| 3% | 29 to 36% |
| 5% | 11 to 29% |
| 8% | 2 to 22% |
| 12% | 2 to 9% |

So the limit of 5% is a best estimate, not a wall. About 10% of light is unlikely, but cannot be fully excluded by this test alone.

**Scan angle.** Extra terms that depend on the scan angle do not help: they gain 0.1 to 2.7 in chi2 for two numbers each.

**A slip of ours.** Our first fit did not let the visible star go below 0.5 suns and gave a companion of 1.03. We fixed this before the results above.

## Limits

- We used one image width for all stars and directions. The real image of Gaia is not exactly a Gaussian.
- The visible star's mass sets the companion's mass: 0.40 gives 0.95 suns and 0.50 gives 1.03.
- Two white dwarfs of about 0.5 suns each would also be dark, and still fit.
- The passes need 0.040 mas of extra noise.

## Next steps

1. An ultraviolet image or a blue spectrum. A white dwarf that is not too old would show beside this red star.
2. An infrared spectrum with good signal, to look for a red dwarf of 0.1 to 0.2 suns.
3. The bend test can be used on other dark companions with orbits of 30 mas or more.
