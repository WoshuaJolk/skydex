---
parent: gaia-dr4-1106573382943852032
id: dark-companion-holds-at-the-white-dwarf-limit
title: "The dark companion holds at 1.38 suns, right at the white dwarf limit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We fitted the raw Gaia passes, speeds and spectra again. The companion is dark and has 1.38 suns (1.32 to 1.44). Normal stars are ruled out. A heavy white dwarf, a neutron star, or a 1-sun white dwarf with a red dwarf all fit."
reproduce:
  command: cd findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/quad.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/getsp.py
      label: "Helper: raw Gaia spectra"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/both.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/lit.py
      label: "Helper: companions that shine"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/eem.py
      label: "Helper: table of normal stars"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/small.py
      label: "Helper: orbit from positions only"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/spec.py
      label: "Helper: spectra"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/swing.py
      label: "Helper: spectra"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/swing2.py
      label: "Helper: smooth rest spectrum"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/halo.py
      label: "Helper: masses"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/hk.py
      label: "Helper: spectra"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/joint.py
      label: "Joint orbit, kinds of companions, planted orbits"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/joint.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/spk.py
      label: "Speed swing from the table and from raw spectra"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/spk.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/wd.py
      label: "White dwarf with a red dwarf, other masses of the visible star"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/wd.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/alone.py
      label: "Sky alone and speeds alone"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/alone.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/pair.py
      label: "Planted companions that shine"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/pair.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/pts.py
      label: "Makes the points of the plot"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/pts_joint.csv
      label: "Points of the plot, passes and speeds"
    - path: findings/followups/gaia-dr4-1106573382943852032/code/dark-companion-holds-at-the-white-dwarf-limit/pts_sky.csv
      label: "Points of the plot, passes only"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds, epoch spectra and source table; Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Mass of the dark companion (suns)"
  y_label: "Cost (chi2 above the best)"
  series:
    - label: "Passes and speeds"
      color: "#2855A7"
      style: line
      points:
        - [1.1, 27.27]
        - [1.12, 23.22]
        - [1.14, 19.53]
        - [1.16, 16.19]
        - [1.18, 13.19]
        - [1.2, 10.53]
        - [1.22, 8.19]
        - [1.24, 6.16]
        - [1.26, 4.44]
        - [1.28, 3.02]
        - [1.3, 1.89]
        - [1.32, 1.03]
        - [1.34, 0.43]
        - [1.36, 0.09]
        - [1.38, 0.0]
        - [1.4, 0.14]
        - [1.42, 0.5]
        - [1.44, 1.08]
        - [1.46, 1.86]
        - [1.48, 2.84]
        - [1.5, 4.0]
        - [1.52, 5.34]
        - [1.54, 6.84]
        - [1.56, 8.5]
        - [1.58, 10.31]
        - [1.6, 12.26]
        - [1.62, 14.35]
        - [1.64, 16.56]
        - [1.66, 18.89]
        - [1.68, 21.34]
        - [1.7, 23.89]
        - [1.72, 26.54]
    - label: "Passes only"
      color: "#C2410C"
      style: line
      points:
        - [1.1, 25.57]
        - [1.12, 22.17]
        - [1.14, 19.06]
        - [1.16, 16.25]
        - [1.18, 13.7]
        - [1.2, 11.42]
        - [1.22, 9.39]
        - [1.24, 7.59]
        - [1.26, 6.02]
        - [1.28, 4.66]
        - [1.3, 3.49]
        - [1.32, 2.52]
        - [1.34, 1.72]
        - [1.36, 1.09]
        - [1.38, 0.61]
        - [1.4, 0.28]
        - [1.42, 0.08]
        - [1.44, 0.0]
        - [1.46, 0.04]
        - [1.48, 0.19]
        - [1.5, 0.43]
        - [1.52, 0.76]
        - [1.54, 1.17]
        - [1.56, 1.66]
        - [1.58, 2.22]
        - [1.6, 2.83]
        - [1.62, 3.5]
        - [1.64, 4.21]
        - [1.66, 4.97]
        - [1.68, 5.76]
        - [1.7, 6.58]
        - [1.72, 7.42]
evidence:
  - label: "Companion, if dark"
    value: "1.378 suns (68%: 1.324 to 1.440); entry 1.349"
  - label: "Passes alone, no speeds"
    value: "1.44 suns (68%: 1.37 to 1.54)"
  - label: "Two equal normal stars"
    value: "chi2 worse by 124"
  - label: "White dwarf with a red dwarf"
    value: "fits if the white dwarf has about 1 sun or more"
  - label: "Speed swing from raw spectra"
    value: "49.4 +- 1.5 km/s; entry 49.3"
---

## Findings

The entry holds. We fitted the raw Gaia passes and speeds with our own code and get the same orbit and a dark companion of **1.38 suns (1.32 to 1.44)**. The entry gives 1.349 (1.276 to 1.421).

| | This audit | Entry |
|---|---|---|
| Period (days) | 101.65 | 101.64 |
| Eccentricity | 0.704 | 0.708 |
| Tilt (degrees) | 106.1 | 106.0 |
| Speed swing K (km/s) | 49.4 | 49.3 |
| Companion (suns) | 1.378 (1.324 to 1.440) | 1.349 (1.276 to 1.421) |

Most of the difference in mass comes from the visible star. We used 0.88 ± 0.05 suns, between the Gaia values of 0.86, 0.90 and 0.95. The entry used 0.865.

**Normal stars cannot be the companion.**

| Companion | chi2 against dark |
|---|---|
| One normal star | +344 |
| Two equal normal stars | +124 |
| Three equal normal stars | +36 |
| White dwarf of 0.8 suns with a normal star | +16 |
| White dwarf of 0.95 suns with a red dwarf of 0.39 | +4.0 |
| White dwarf of 1.0 suns with a red dwarf of 0.37 | +1.9 |

**White dwarf or neutron star stays open.** The mass is right at the limit for white dwarfs (about 1.38 suns). Half of the allowed range lies above it and half below. A pair made of a white dwarf of about 1 sun and a small red dwarf also fits. The entry calls such a pair disfavoured at about 2 sigma. We agree for a white dwarf of 0.95 suns, but not for heavier ones.

## How we did it

We used 146 Gaia passes, 78 Gaia speeds and 80 raw Gaia spectra. We fitted the orbit in three separate ways:

| Data | Speed swing K (km/s) | Companion (suns) |
|---|---|---|
| Passes and speeds together | 49.4 | 1.378 |
| Passes only (K predicted) | 52.2 (49.4 to 55.7) | 1.44 (1.37 to 1.54) |
| Raw spectra, orbit shape from the joint fit | 49.4 ± 1.5 | not fitted |

The passes alone already ask for a companion of about 1.4 suns. The speeds of the raw spectra then agree with the swing that the passes predict.

## Controls

- Planted orbits: a dark companion of 1.378 suns is found again as 1.378 ± 0.050.
- Planted light, with the visible star kept at 0.88 suns. The test sees normal stars when they are there, but it cannot tell a dark companion from a 1.0-sun white dwarf with a red dwarf:

| Planted companion (1.38 suns in total) | Its own model beats dark in |
|---|---|
| Two equal normal stars | 100% of 72 cases (by 85 in chi2) |
| Three equal normal stars | 94% (by 13) |
| White dwarf of 0.8 with a normal star | 97% (by 8) |
| White dwarf of 1.0 with a red dwarf | 56% (by 0.3) |

- The planted lines at the end of `joint.txt` for two normal stars and for the 0.8-sun white dwarf let the visible star drift to other masses (0.50 and 0.77 suns). Use `pair.txt` for these.
- The sky orbit is 1.04 ± 0.04 times the size expected from the speeds. Light from the companion would make this number smaller than 1.
- A different parallax correction (0 to 0.070 mas) moves the mass between 1.37 and 1.41.
- A visible star of 0.75 or 0.95 suns gives a companion of 1.28 or 1.41.
- One speed is 4 sigma off. Without it the companion has 1.36 suns.

## Limits

- **The speeds alone are weak.** They prefer a rounder orbit with K = 41 km/s and e = 0.64. In simulated data with the joint orbit, only 4% of the cases give a K that low. We think it is chance, because the raw spectra and the passes agree with each other, but the mass rests mainly on the passes.
- The raw spectra are faint (signal-to-noise about 3.6 per pixel). K moves between 46.6 and 49.8 with the smoothing we choose, and leaving out visits one by one gives an error of 5 km/s.
- The Gaia speed errors are a little too small. We added 2.4 km/s to them.
- The visible star's metal content is unclear. Gaia gives −0.05 from the colours and −0.70 from the spectrum. A metal-poor star would be lighter, and so would the companion.

## Next steps

1. About ten sharp ground spectra, several of them within five days of closest approach, where the speed changes fastest. They would fix K and the shape, and also the metal content and so the mass of the visible star.
2. A deep infrared spectrum to look for a red dwarf of 0.3 to 0.4 suns beside a white dwarf.
3. An ultraviolet image. A hot white dwarf would show there; a neutron star would not.
