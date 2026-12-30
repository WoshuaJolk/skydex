---
parent: gaia-dr4-1819170609817506304
id: dark-companion-holds-white-dwarf-is-enough
title: "The dark companion holds at 1.13 suns; a white dwarf is enough, alone or with a small red dwarf"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We fitted the raw Gaia passes and speeds again. The companion has 1.13 suns (1.10 to 1.16), slightly less than the 1.20 of the entry. Normal stars cannot replace it, but a white dwarf with a red dwarf still can."
reproduce:
  command: cd findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/quad.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/getsp.py
      label: "Helper: raw Gaia spectra"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/both.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/lit.py
      label: "Helper: companions that shine"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/eem.py
      label: "Helper: table of normal stars"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/small.py
      label: "Helper: orbit from positions only"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/spec.py
      label: "Helper: spectra"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/swing.py
      label: "Helper: spectra"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/swing2.py
      label: "Helper: smooth rest spectrum"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/halo.py
      label: "Helper: masses"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/hk.py
      label: "Helper: spectra"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/joint.py
      label: "Joint orbit, kinds of companions, planted orbits"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/joint.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/spk.py
      label: "Speed swing from the table and from raw spectra"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/spk.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/wd.py
      label: "White dwarf with a red dwarf, other masses of the visible star"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/wd.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/pts.py
      label: "Makes the points of the plot"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/pts_listed.csv
      label: "Points of the plot, listed speed errors"
    - path: findings/followups/gaia-dr4-1819170609817506304/code/dark-companion-holds-white-dwarf-is-enough/pts_scaled.csv
      label: "Points of the plot, smaller speed errors"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds, epoch spectra and source table; Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Mass of the dark companion (suns)"
  y_label: "Cost (chi2 above the best)"
  series:
    - label: "Speed errors as listed"
      color: "#2855A7"
      style: line
      points:
        - [1.0, 19.1]
        - [1.02, 13.7]
        - [1.04, 9.2]
        - [1.06, 5.6]
        - [1.08, 2.9]
        - [1.1, 1.1]
        - [1.12, 0.1]
        - [1.14, 0.0]
        - [1.16, 0.7]
        - [1.18, 2.3]
        - [1.2, 4.6]
        - [1.22, 7.8]
        - [1.24, 11.7]
        - [1.26, 16.5]
        - [1.28, 22.0]
        - [1.3, 28.2]
        - [1.32, 35.2]
        - [1.34, 42.9]
        - [1.36, 51.2]
    - label: "Speed errors 1.5 times smaller"
      color: "#C2410C"
      style: line
      points:
        - [1.0, 24.6]
        - [1.02, 18.2]
        - [1.04, 12.8]
        - [1.06, 8.3]
        - [1.08, 4.8]
        - [1.1, 2.3]
        - [1.12, 0.7]
        - [1.14, 0.0]
        - [1.16, 0.3]
        - [1.18, 1.4]
        - [1.2, 3.5]
        - [1.22, 6.5]
        - [1.24, 10.4]
        - [1.26, 15.2]
        - [1.28, 20.8]
        - [1.3, 27.3]
        - [1.32, 34.6]
        - [1.34, 42.8]
        - [1.36, 51.8]
evidence:
  - label: "Companion, if dark"
    value: "1.133 suns (68%: 1.103 to 1.164); entry 1.195"
  - label: "Chance of more than 1.38 suns"
    value: "below 0.01%"
  - label: "Two equal normal stars"
    value: "chi2 worse by 305"
  - label: "White dwarf with a red dwarf"
    value: "fits if the white dwarf has about 0.75 suns or more"
  - label: "Speed swing from raw spectra"
    value: "42.8 to 44.4 km/s; entry 44.8"
---

## Findings

The entry says that a small orange star has a dark companion of 1.20 suns on a 44-day orbit. We fitted the raw Gaia passes and speeds again and tested other explanations.

**1. The orbit and the dark companion hold.** The companion comes out slightly lighter.

| | Entry (Gaia catalogue) | Ours |
|---|---:|---:|
| Period (days) | 44.418 | 44.417 |
| Eccentricity | 0.034 | 0.031 |
| Tilt (degrees) | 81.6 | 81.8 |
| Speed swing K (km/s) | 44.8 +- 1.0 | 43.5 |
| Companion (suns) | 1.195 (1.150 to 1.243) | **1.133 (1.103 to 1.164)** |

Both use 0.80 suns for the visible star. The ranges are 68%. The two masses overlap at their edges.

**2. It stays below the mass of a typical neutron star.** Our 95% range is 1.07 to 1.19 suns. In all versions of the fit, the chance of a mass above 1.38 suns is below 0.01%. A single white dwarf explains it. A very light neutron star is not excluded, but nothing asks for one.

**3. Normal stars cannot replace it.**

| Companion | Extra chi2 against a dark one |
|---|---:|
| One normal star | +384 |
| Two equal normal stars | +305 |
| Three equal normal stars | +54 |
| White dwarf of 0.6 suns and a red dwarf | +49 |
| White dwarf of 0.7 suns and a red dwarf | +15 |
| White dwarf of 0.8 suns and a red dwarf | -0.6 |

**4. One open question remains: is the companion one white dwarf or a white dwarf with a red dwarf?** The entry mentions this too. We can narrow it. A white dwarf of about 0.75 suns or more, with a red dwarf of up to about 0.38 suns, fits as well as a single dark body. The wobble on the sky is 0.968 +- 0.025 of the size that the speeds ask for. One dark body gives 1. A white dwarf of 0.8 suns with a red dwarf gives 0.95. This data cannot separate them.

## How we did it

- One orbit was fitted to 92 raw Gaia passes and 46 speeds. The visible star has 0.80 +- 0.035 suns.
- The parallax correction is 0.055 mas. Without it, the companion has 1.152 suns.
- For companions that shine we used the dwarf table of Pecaut and Mamajek.

## Controls

- **Speeds without the speed table.** We measured the swing directly from the 46 raw spectra. Three versions give 43.1, 44.4 and 42.8 km/s, each with an error of about 1.4 to 2.3. This agrees with both values and cannot choose between them.
- **Speed errors.** The listed errors of the speeds look too large by a factor of 1.5. With smaller errors the companion has 1.144 suns. The speeds alone, without the sky, give 44.9 +- 0.6 km/s. So part of the difference to the entry comes from how much weight the sky gets.
- **Planted orbits.** We planted a dark companion of 1.133 suns 72 times with fresh noise. We found 1.139 +- 0.021. When we planted two normal stars instead, the fit preferred the pair by 30 in chi2 (68%: 11 to 46). The real data go strongly the other way.
- **Mass of the visible star.** For 0.75 suns the companion has 1.11 suns. For 0.85 suns it has 1.18.

## Limits

- Gaia gives the star very different metal contents: +0.5 from its colours and -1.1 from one analysis of its spectrum. This makes the mass of the visible star less sure than its error says.
- The light of the red dwarf comes from a table of average stars.

## Next steps

- Take a near-infrared spectrum and look for the lines of a red dwarf.
- Take an ultraviolet image. A young white dwarf would show there.
- About ten speeds with an error of 0.1 km/s would fix the swing and the mass.
