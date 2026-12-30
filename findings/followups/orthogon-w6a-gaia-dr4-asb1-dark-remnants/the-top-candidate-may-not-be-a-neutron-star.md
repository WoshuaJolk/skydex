---
parent: orthogon-w6a-gaia-dr4-asb1-dark-remnants
id: the-top-candidate-may-not-be-a-neutron-star
title: "The 1.85-sun companion drops to 1.40 suns, and it may not be dark"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "All three orbits are real. But the top candidate used a wrong mass for the visible star and no parallax correction. A dark companion then has 1.40 suns, not 1.85, and a normal star plus an ordinary white dwarf fits slightly better."
reproduce:
  command: cd findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/run.sh
      label: "Runs every test"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/quad.py
      label: "Helper"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/getsp.py
      label: "Helper: Gaia spectra"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/both.py
      label: "Helper: joint fit"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/spec.py
      label: "Helper: reads the spectra"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/swing.py
      label: "Helper: orbit shape"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/swing2.py
      label: "Helper: one spectrum for all visits"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/mass.py
      label: "Where the numbers of the entry come from"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/mass.txt
      label: "Its output"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/lit.py
      label: "Joint fit: dark companion or one that shines"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/lit.txt
      label: "Its output"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/test.py
      label: "Parallax correction, dropped speeds"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/test.txt
      label: "Its output"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/plant.py
      label: "Planted orbits and mass ranges"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/plant.txt
      label: "Its output"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/sk.py
      label: "Speed swing from the raw spectra"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/sk.txt
      label: "Its output"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/pts_one.csv
      label: "Points of the plot, top candidate"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/pts_two.csv
      label: "Points of the plot, second star"
    - path: findings/followups/orthogon-w6a-gaia-dr4-asb1-dark-remnants/code/the-top-candidate-may-not-be-a-neutron-star/pts_three.csv
      label: "Points of the plot, third star"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds, epoch spectra, source, orbit and stellar parameter tables; Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Sky orbit / speed orbit (1 = dark companion)"
  y_label: "Chi2 above the best fit"
  series:
    - label: "4523288483311597056 (top candidate)"
      color: "#C2410C"
      style: line
      points:
        - [0.7, 17.27]
        - [0.72, 12.63]
        - [0.74, 8.89]
        - [0.76, 5.93]
        - [0.78, 3.66]
        - [0.8, 2.01]
        - [0.82, 0.89]
        - [0.84, 0.24]
        - [0.86, 0.0]
        - [0.88, 0.13]
        - [0.9, 0.58]
        - [0.92, 1.3]
        - [0.94, 2.28]
        - [0.96, 3.47]
        - [0.98, 4.85]
        - [1.0, 6.4]
        - [1.02, 8.09]
        - [1.04, 9.91]
        - [1.06, 11.83]
        - [1.08, 13.85]
        - [1.1, 15.95]
        - [1.12, 18.12]
        - [1.14, 20.34]
        - [1.16, 22.62]
        - [1.18, 24.93]
    - label: "4248854126236360448"
      color: "#2855A7"
      style: line
      points:
        - [0.76, 24.68]
        - [0.78, 19.31]
        - [0.8, 14.78]
        - [0.82, 11.0]
        - [0.84, 7.89]
        - [0.86, 5.39]
        - [0.88, 3.43]
        - [0.9, 1.96]
        - [0.92, 0.93]
        - [0.94, 0.29]
        - [0.96, 0.0]
        - [0.98, 0.03]
        - [1.0, 0.34]
        - [1.02, 0.91]
        - [1.04, 1.7]
        - [1.06, 2.7]
        - [1.08, 3.88]
        - [1.1, 5.22]
        - [1.12, 6.7]
        - [1.14, 8.32]
        - [1.16, 10.04]
        - [1.18, 11.87]
        - [1.2, 13.79]
    - label: "6557083934663290752"
      color: "#15803D"
      style: line
      points:
        - [0.8, 23.56]
        - [0.82, 18.14]
        - [0.84, 13.63]
        - [0.86, 9.93]
        - [0.88, 6.94]
        - [0.9, 4.58]
        - [0.92, 2.78]
        - [0.94, 1.47]
        - [0.96, 0.61]
        - [0.98, 0.13]
        - [1.0, 0.0]
        - [1.02, 0.18]
        - [1.04, 0.63]
        - [1.06, 1.32]
        - [1.08, 2.23]
        - [1.1, 3.33]
        - [1.12, 4.6]
        - [1.14, 6.02]
        - [1.16, 7.57]
        - [1.18, 9.24]
        - [1.2, 11.01]
evidence:
  - label: "Top candidate, dark companion"
    value: "1.40 suns (95%: 1.28 to 1.51); the entry has 1.85"
  - label: "Visible star"
    value: "1.37 suns; the 1.63 belongs to a model of 7,224 K, measured 5,077 K"
  - label: "Sky orbit / speed orbit"
    value: "0.87 +- 0.05; 1.00 if dark"
  - label: "Planted dark companions"
    value: "1 of 60 shows such a mismatch"
  - label: "Normal star + 0.8-sun white dwarf"
    value: "Chi2 6.0 better than dark"
  - label: "Other two stars"
    value: "1.53 and 1.39 suns if dark; ratios 0.97 and 1.00"
---

## Findings

The entry lists three subgiant stars with dark, heavy companions: 1.85, 1.63 and 1.34 suns. We refitted all three from the raw Gaia passes and speeds.

**The three orbits are real.** Our fits give 1,348, 2,218 and 1,896 days. The entry has 1,348, 2,215 and 1,900.

**The top candidate, Gaia DR4 4523288483311597056, is not shown to be a neutron star.** Three things change:

1. **The mass of the visible star is wrong.** The entry uses 1.63 suns. That Gaia number belongs to a model star of 7,224 K, but the same spectrum gives 5,077 K. Gaia's other two values, from the colours, are 1.37 and 1.44 suns. The model star behind the 1.37 has 4,855 K, which fits.
2. **The parallax correction was left out.** Gaia lists a correction of 0.054 mas for this star. It makes the orbit on the sky smaller: 1.68 au instead of 1.77.
3. **The 1.85 suns come from the speeds alone.** The sky orbit gives less. With both data sets, the correction and a visible star of 1.37 +- 0.11 suns, a dark companion has **1.40 suns (95% range 1.28 to 1.51)**. The chance that it is below 1.44 suns is 78%.

**The companion of this star may also give light.** If it is dark, the orbit on the sky and the orbit from the speeds must have the same size. The sky orbit is only 0.87 +- 0.05 of the other one. A companion that shines does exactly that, because Gaia then sees the middle of the light, not the star alone. This is a hint of 2.5 sigma, not a proof.

| What the companion could be (top candidate) | Chi2 against a dark companion |
|---|---:|
| Normal star + ordinary white dwarf of 0.8 suns | -6.0 |
| Normal star + white dwarf of 1.0 suns | -5.2 |
| Three equal normal stars | -1.6 |
| Dark | 0 |
| Two equal normal stars (visible star then 1.09 suns) | +0.6 |
| One normal star | +444 |

So the claim that two normal stars are ruled out does not hold for this star. With the entry's 1.63 suns they would cost +18. With the mass from the colours they fit as well as a dark object does.

**The other two stars hold up better.**

| Star | Sky orbit / speed orbit | Dark companion (suns) | 95% range | Two equal normal stars |
|---|---:|---:|---|---:|
| 4523288483311597056 | 0.87 +- 0.05 | 1.40 | 1.28 to 1.51 | +0.6 |
| 4248854126236360448 | 0.97 +- 0.05 | 1.53 | 1.30 to 1.75 | +6.3 |
| 6557083934663290752 | 1.00 +- 0.05 | 1.39 | 1.31 to 1.46 | +43.9 |

- For the third star, two equal normal stars are ruled out. For the second they are unlikely.
- A normal star together with a white dwarf of 0.8 or 1.0 suns fits both as well as a dark object (chi2 changes by 1.5 or less). Neither star needs a neutron star.

The plot shows how well each size ratio fits. A dark companion sits at 1.00.

## How we did it

- We fitted one orbit to the raw Gaia passes and the raw Gaia speeds of each star: 107 passes and 51 speeds, 83 and 34, 78 and 52.
- We used the parallax correction that Gaia lists for each star.
- The mass of the visible star was free, but pulled towards the Gaia value from the colours, with its error. The pull is part of the chi2.
- For a companion that shines, we took its light from a standard table of normal stars (Pecaut & Mamajek).
- We rebuilt the entry's own numbers from the Gaia orbit table first. We get the same size ratios (0.917, 1.025, 1.032). For the top candidate the speeds alone give 1.86 suns, against 1.85 in the entry. This is how we know where they come from.

## Controls

- **Parallax correction.** For the top candidate the ratio is 0.91 without it, 0.87 with it and 0.85 with 1.5 times as much. It stays below 1 each time. Without the correction the hint drops to 1.7 sigma, and two normal stars cost +10.5.
- **Dropping one speed at a time.** The ratio of the top candidate stays between 0.85 and 0.90. The error from this test is 0.053, the same as from the fit.
- **Planted orbits.** We made 60 false data sets with a dark companion. Only 1 showed a mismatch as large as the real one. With a normal star and a white dwarf planted, 18 of 60 did.
- **Raw spectra.** We measured the speed swing of the top candidate straight from its 51 raw spectra: 10.6 km/s. Gaia's speeds give 10.6 too. A dark companion needs 9.3. The fit error is 0.6, but leaving out one spectrum at a time gives 1.0, so this check alone is only 1.4 sigma. It uses the same light as Gaia's speeds, so it is not new evidence.

## Limits

- We looked at three stars, and the hint of light is in one of them. That makes 2.5 sigma a little weaker.
- The masses of the visible stars come from models. We did not make our own.
- Three equal small stars fit all three systems (chi2 within 0.5 of dark, or better). Such tight groups are rare, but these data do not rule them out.
- For the second star, the raw spectra give a larger swing (16.4 +- 1.0 km/s) than Gaia's speeds (15.0 +- 0.7) and the joint fit (14.1). We do not know why. One of its 35 speeds is far off (-81 km/s), and we dropped it.
- The orbit of the second star is longer than the time Gaia watched it.
- VizieR was down, so we did not look for older speeds from the ground.

## Next steps

- Take a high-resolution spectrum of the top candidate. A normal star of about 0.86 suns would give roughly 7% of the light, and its lines could show up.
- Measure the speed of the top candidate a few times over the orbit. A swing of 9.3 km/s means dark, 10.5 means light.
- Correct the mass of the visible star in the entry, and add the parallax correction.
