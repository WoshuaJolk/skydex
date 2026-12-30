---
parent: l-64-33
id: the-speeds-now-agree-with-a-brown-dwarf
title: "L 64-33: a better speed measurement agrees with the sky, so the companion is a brown dwarf of 33 to 38 Jupiter masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "We measured the speed swing again from raw Gaia spectra with 40 normal red dwarfs as controls: 1.40 +- 0.32 km/s. That gives 33 Jupiter masses, in line with 38 from the sky. A small star is excluded by more than 3.9 sigma."
reproduce:
  command: cd findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/run.sh
      label: "Runs every test"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/quad.py
      label: "Helper"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/getsp.py
      label: "Helper: raw Gaia spectra, list of stars"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/both.py
      label: "Helper: orbit model"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/lit.py
      label: "Helper: table of normal stars"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/eem.py
      label: "Helper: table of normal stars"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/small.py
      label: "Helper: orbit from positions only"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/spec.py
      label: "Helper: spectra"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/swing.py
      label: "Helper: spectra"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/swing2.py
      label: "Helper: smooth rest spectrum"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/halo.py
      label: "Helper: masses"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/hk.py
      label: "Helper: orbit shape and spectra"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/vis.py
      label: "Speed of every visit against a clean template"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/run1.py
      label: "Swing, normal dwarfs, shuffled dates, planted swings, masses"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/run1.txt
      label: "Its output"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/joint.py
      label: "Second method"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/joint.txt
      label: "Its output"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/third.py
      label: "Search for a third body"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/third.txt
      label: "Its output"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/pts.py
      label: "Makes the points of the plot"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/pts_obs.csv
      label: "Points of the plot, measured speeds"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/pts_fit.csv
      label: "Points of the plot, our fit"
    - path: findings/followups/l-64-33/code/the-speeds-now-agree-with-a-brown-dwarf/pts_dark.csv
      label: "Points of the plot, dark companion"
  data_inputs: "Gaia DR4 epoch astrometry, epoch spectra, epoch speeds and source table; Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Part of the orbit (0 = closest approach)"
  y_label: "Speed against the mean (km/s)"
  series:
    - label: "Measured, groups of about 4 visits"
      color: "#111827"
      style: points
      points:
        - [0.038, -0.71]
        - [0.136, -1.42]
        - [0.241, -0.76]
        - [0.385, -1.29]
        - [0.471, -0.45]
        - [0.576, 0.3]
        - [0.728, 0.89]
        - [0.807, -0.41]
        - [0.893, 2.11]
        - [0.965, 2.27]
    - label: "Our fit"
      color: "#2855A7"
      style: line
      points:
        - [0.0, -0.518]
        - [0.02, -1.192]
        - [0.04, -1.574]
        - [0.06, -1.699]
        - [0.08, -1.681]
        - [0.1, -1.597]
        - [0.12, -1.487]
        - [0.14, -1.369]
        - [0.16, -1.252]
        - [0.18, -1.139]
        - [0.2, -1.031]
        - [0.22, -0.929]
        - [0.24, -0.831]
        - [0.26, -0.738]
        - [0.28, -0.65]
        - [0.3, -0.565]
        - [0.32, -0.484]
        - [0.34, -0.406]
        - [0.36, -0.33]
        - [0.38, -0.257]
        - [0.4, -0.186]
        - [0.42, -0.116]
        - [0.44, -0.048]
        - [0.46, 0.019]
        - [0.48, 0.085]
        - [0.5, 0.15]
        - [0.52, 0.215]
        - [0.54, 0.279]
        - [0.56, 0.342]
        - [0.58, 0.406]
        - [0.6, 0.469]
        - [0.62, 0.533]
        - [0.64, 0.597]
        - [0.66, 0.661]
        - [0.68, 0.726]
        - [0.7, 0.792]
        - [0.72, 0.858]
        - [0.74, 0.924]
        - [0.76, 0.991]
        - [0.78, 1.057]
        - [0.8, 1.123]
        - [0.82, 1.186]
        - [0.84, 1.245]
        - [0.86, 1.295]
        - [0.88, 1.329]
        - [0.9, 1.333]
        - [0.92, 1.283]
        - [0.94, 1.132]
        - [0.96, 0.808]
        - [0.98, 0.239]
        - [1.0, -0.518]
    - label: "Dark companion"
      color: "#C2410C"
      style: line
      points:
        - [0.0, -0.542]
        - [0.02, -1.249]
        - [0.04, -1.649]
        - [0.06, -1.78]
        - [0.08, -1.761]
        - [0.1, -1.673]
        - [0.12, -1.558]
        - [0.14, -1.435]
        - [0.16, -1.312]
        - [0.18, -1.194]
        - [0.2, -1.08]
        - [0.22, -0.973]
        - [0.24, -0.871]
        - [0.26, -0.774]
        - [0.28, -0.681]
        - [0.3, -0.592]
        - [0.32, -0.507]
        - [0.34, -0.425]
        - [0.36, -0.346]
        - [0.38, -0.269]
        - [0.4, -0.194]
        - [0.42, -0.122]
        - [0.44, -0.05]
        - [0.46, 0.02]
        - [0.48, 0.089]
        - [0.5, 0.157]
        - [0.52, 0.225]
        - [0.54, 0.292]
        - [0.56, 0.359]
        - [0.58, 0.425]
        - [0.6, 0.492]
        - [0.62, 0.559]
        - [0.64, 0.626]
        - [0.66, 0.693]
        - [0.68, 0.761]
        - [0.7, 0.829]
        - [0.72, 0.898]
        - [0.74, 0.968]
        - [0.76, 1.038]
        - [0.78, 1.108]
        - [0.8, 1.176]
        - [0.82, 1.243]
        - [0.84, 1.305]
        - [0.86, 1.357]
        - [0.88, 1.393]
        - [0.9, 1.397]
        - [0.92, 1.344]
        - [0.94, 1.186]
        - [0.96, 0.847]
        - [0.98, 0.251]
        - [1.0, -0.542]
evidence:
  - label: "Speed swing"
    value: "1.40 +- 0.32 km/s; entry 1.14 +- 0.30; dark companion 1.59"
  - label: "Companion from the speeds"
    value: "33 Jupiter masses (25 to 42); entry 27"
  - label: "Companion from the sky, if dark"
    value: "38 Jupiter masses"
  - label: "Normal dwarfs with a swing this large"
    value: "0 of 40"
  - label: "A star of 75 Jupiter masses"
    value: "excluded by more than 3.9 sigma"
---

## Findings

L 64-33 is a red dwarf 70 light-years away. The entry says that its companion is a brown dwarf of about 38 Jupiter masses. It notes one weak point: the conclusion depends on a speed swing that is only a 3.5 sigma result. We measured that swing again from Gaia's raw spectra.

**1. The swing is real, and a bit larger than in the entry.**

| Source | Swing K (km/s) |
|---|---:|
| Entry, Gaia speed table | 1.14 +- 0.30 |
| Same table, our fit | 1.14 +- 0.33 |
| **Raw spectra, our measurement** | **1.40 +- 0.32** |
| Expected if the companion is dark | 1.59 |

We put 40 normal red dwarfs through the same test. None shows a swing as large as this one. In 1,000 tries with shuffled dates, none does either.

**2. Both ways to weigh the companion now agree well.**

| Method | Companion (Jupiter masses) |
|---|---:|
| Position on the sky, dark companion | 38.3 |
| Speeds, entry | 27 (19 to 35) |
| **Speeds, ours** | **33 (25 to 42)** |

In the entry the two masses differ by 1.4 sigma. Now they differ by 0.6 sigma. Our 95% upper limit from the speeds is 50 Jupiter masses.

**3. It is not a small star.** A star needs at least about 75 Jupiter masses. That would give a swing of 2.7 to 2.9 km/s. We are more than 3.9 sigma below that. A shining companion would also make the speed swing larger than the dark value of 1.59, and we see no sign of that.

**4. We find no third body.** We searched for a second period in what is left of the positions and speeds. The best ones (21.4 days in the positions, 20.7 in the speeds) are not the same, and they are no better than what normal dwarfs show.

## How we did it

- We fitted the orbit to the 84 raw Gaia passes. It agrees with the entry: 1061.4 days, eccentricity 0.550, wobble 6.71 mas.
- We built one clean red-dwarf spectrum from the average spectra of the 40 normal dwarfs. Then we measured each of the 39 visits against it.
- The orbit on the sky fixes the dates and the shape of the swing. Only its size and the mean speed are free.
- The visible star has 0.336 suns, as in the entry.

## Controls

- **Error from real stars.** The 40 normal dwarfs scatter by 0.30 km/s around zero. Their formal errors are 0.26. So we raised our formal error of 0.29 by 10%, to 0.32.
- **Planted swings.** We planted 1.59 and 3.00 km/s in the normal dwarfs. We found 1.55 and 2.91.
- **Parts of the data.** The first and second half give 1.30 and 1.44. Leaving out any one visit gives 1.31 to 1.57.
- **Another method.** A joint fit with the star's own spectrum, without the other dwarfs, gives 1.25 to 1.35 +- 0.27.
- **A mistake we caught.** Our first version used each star's own average as the template. It gave 1.07 km/s, but it also found planted swings about 20% too small. Part of that came from the way we planted them.

## Limits

- L 64-33 needs 0.58 km/s of extra speed noise. Most of the normal dwarfs need none, but 2 of 40 need as much. Spots on the star could cause it.
- The mass depends on the mass of the visible star. A star of 0.30 suns would lower the companion by about 7%.
- Gaia's spectra come from one instrument. A ground-based check is still missing.

## Next steps

- Take spectra with an error of 0.1 km/s or better, near the closest approach and half an orbit later. They would measure the swing to a few percent.
