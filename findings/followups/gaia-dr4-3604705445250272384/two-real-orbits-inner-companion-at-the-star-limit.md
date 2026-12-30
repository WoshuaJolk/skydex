---
parent: gaia-dr4-3604705445250272384
id: two-real-orbits-inner-companion-at-the-star-limit
title: "LP 797-73: both orbits are real, the outer companion is a brown dwarf, and the inner one sits right at the star limit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "Two orbits fit the raw Gaia passes down to the noise. With normal starlight the inner companion has 0.070 to 0.081 suns and the outer one 0.043 to 0.048. The option of 0.122 suns for the inner one does not fit."
reproduce:
  command: cd findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/quad.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/getsp.py
      label: "Helper: raw Gaia spectra"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/both.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/lit.py
      label: "Helper: table of normal stars"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/eem.py
      label: "Helper: table of normal stars"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/small.py
      label: "Helper: orbit from positions only"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/spec.py
      label: "Helper: spectra"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/swing.py
      label: "Helper: spectra"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/swing2.py
      label: "Helper: smooth template"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/halo.py
      label: "Helper: masses"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/hk.py
      label: "Helper: orbit shape and spectra"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/ht.py
      label: "Helper: fit of a fixed template"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/two.py
      label: "Model: any number of orbits, plus scan-angle terms"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/run2.py
      label: "Search for one and two orbits"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/run2.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/masses.py
      label: "Best orbits, redrawn passes, light table"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/masses.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/plant.py
      label: "Errors from planted copies"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/plant.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/grid.py
      label: "All sets of three masses"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/grid.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/colour.py
      label: "Brightness against dwarfs of the same colour"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/colour.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/swinglp.py
      label: "Speed swing in the raw spectra, with planted controls"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/swinglp.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/pts_normal.csv
      label: "Points of the plot, normal light"
    - path: findings/followups/gaia-dr4-3604705445250272384/code/two-real-orbits-inner-companion-at-the-star-limit/pts_faint.csv
      label: "Points of the plot, fainter small bodies"
  data_inputs: "Gaia DR4 epoch astrometry, epoch spectra and source table; 2MASS; Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Mass of the inner companion (suns)"
  y_label: "Cost (chi2 above the best)"
  series:
    - label: "Normal light"
      color: "#2855A7"
      style: line
      points:
        - [0.062, 30.5]
        - [0.064, 22.76]
        - [0.066, 15.63]
        - [0.068, 10.1]
        - [0.07, 6.02]
        - [0.072, 2.11]
        - [0.074, 0.29]
        - [0.076, 0.0]
        - [0.078, 1.55]
        - [0.08, 4.68]
        - [0.082, 7.16]
        - [0.084, 11.8]
        - [0.086, 12.13]
        - [0.088, 6.28]
        - [0.09, 30.85]
        - [0.098, 35.85]
        - [0.1, 31.61]
        - [0.102, 27.82]
        - [0.104, 29.6]
        - [0.106, 31.23]
        - [0.108, 33.52]
        - [0.11, 36.24]
        - [0.112, 39.36]
    - label: "Small bodies 0.5 mag fainter"
      color: "#C2410C"
      style: line
      points:
        - [0.062, 34.38]
        - [0.064, 26.67]
        - [0.066, 19.54]
        - [0.068, 14.03]
        - [0.07, 9.89]
        - [0.072, 5.95]
        - [0.074, 4.07]
        - [0.076, 2.57]
        - [0.078, 2.25]
        - [0.08, 2.36]
        - [0.082, 2.02]
        - [0.084, 2.36]
        - [0.086, 1.79]
        - [0.088, 0.0]
        - [0.09, 5.06]
        - [0.092, 8.23]
        - [0.094, 9.02]
        - [0.096, 6.23]
        - [0.098, 4.08]
        - [0.1, 2.63]
        - [0.102, 1.3]
        - [0.104, 1.35]
        - [0.106, 1.61]
        - [0.108, 2.12]
        - [0.11, 2.93]
        - [0.112, 4.15]
        - [0.114, 5.07]
        - [0.116, 6.5]
        - [0.118, 8.14]
        - [0.12, 10.48]
        - [0.122, 12.67]
        - [0.124, 13.95]
        - [0.126, 14.14]
        - [0.128, 14.53]
        - [0.13, 15.12]
evidence:
  - label: "Orbits"
    value: "162.6 and 1985 days; chi2 40 for 55 passes"
  - label: "Inner companion"
    value: "0.075 suns (95%: 0.070 to 0.081); entry 0.080"
  - label: "Outer companion"
    value: "0.046 suns (95%: 0.043 to 0.048); entry 0.050"
  - label: "Inner companion of 0.122 suns"
    value: "chi2 worse by 66 with normal light"
  - label: "Speed swing in Gaia spectra"
    value: "1 +- 5 km/s; 6.5 expected"
---

## Findings

The entry says that LP 797-73 is a small red star with two companions: an inner one of about 0.080 suns and an outer brown dwarf of about 0.050 suns. We tested this with the raw Gaia data.

**1. Both orbits are real.** We searched for them again with our own code, over many periods.

| | Period (days) | Eccentricity | Wobble (mas) | Tilt (degrees) |
|---|---:|---:|---:|---:|
| Inner, ours | 162.6 +- 0.2 | 0.12 +- 0.04 | 2.07 +- 0.05 | 60 +- 3 |
| Inner, entry | 162.5 | 0.11 | 2.05 | 60 |
| Outer, ours | 1985 +- 53 | 0.30 +- 0.02 | 6.08 +- 0.13 | 53 +- 1 |
| Outer, entry | 1993 | 0.29 | 6.08 | 53 |

With both orbits the leftover scatter is 0.09 mas, which is the noise of the data (chi2 40 for 55 passes and 19 free numbers). One orbit alone leaves 0.8 mas. The next best pair of periods is worse by 270.

The entry reports a "reduced chi2 of 51.81" for this fit. That would mean a very bad fit. We find about 1.1. The number may be a total chi2 that got the wrong name.

**2. The outer companion is a brown dwarf.** We looked at all sets of three masses. Each body shines like a normal dwarf of its mass. Each set must give both wobbles and the brightness of the star.

| | Entry | Normal light | Small bodies 0.5 mag fainter |
|---|---:|---:|---:|
| Visible star | 0.193 | 0.174 (0.159 to 0.190) | 0.184 (0.165 to 0.205) |
| Inner companion | 0.080 | 0.075 (0.070 to 0.081) | 0.088 (0.074 to 0.112) |
| Outer companion | 0.050 | 0.046 (0.043 to 0.048) | 0.049 (0.045 to 0.054) |

(Suns, with 95% ranges.) The outer companion stays between 0.04 and 0.055 suns in every version that uses the star's brightness. The limit for a star is about 0.075.

**3. The inner companion sits right at the limit, and could be on either side.** With normal light, the chance that it is above 0.075 suns is 63%. The entry allows up to 0.122 suns. That does not work with normal light: such a star is too bright, and its light would hide much of the wobble (chi2 worse by 66). It needs companions about 1 mag fainter than normal. The plot shows the cost for each mass.

**4. Gaia's spectra are too weak to confirm the inner orbit.** The orbit should move the star by 6.5 km/s. We find 1 +- 5 km/s in 37 spectra. This fits both 6.5 and zero. A swing of 20 km/s is ruled out.

## How we did it

- The fit uses 55 Gaia passes. The errors come from 300 planted copies of the best orbits with fresh noise.
- For the light we used the dwarf table of Pecaut and Mamajek. Below 0.078 suns we let the light drop steeply, as it does in old brown dwarfs.
- The brightness of the star (G and K) counts with an error of 0.3 and 0.15 mag.
- For the speeds we compared each raw spectrum with two bright dwarfs of the same colour.

## Controls

- **Double image?** A close pair of stars can fool Gaia in a way that depends on the scan direction. Adding such terms does not replace the inner orbit (0.6 to 0.7 mas are left). With both orbits in the fit, it improves chi2 by only 1.
- **Too bright for one star?** No. Of 177 nearby dwarfs of the same colour, 57% are brighter. So there is no sign of extra light. But the spread is 0.3 mag, so this alone is a weak test.
- **Larger errors.** When we draw the passes again instead, the errors are twice as large. With those, the inner companion is 0.076 (0.068 to 0.088) and the outer one 0.047 (0.042 to 0.052) suns.
- **Planted swings.** We made the spectra of a third bright dwarf as noisy as ours and planted 0, 6.5 and 20 km/s. We got back about 0, 7 and 21, each +- 4 to 5.

## Limits

- The masses depend on the light of very small stars, which varies with age and metals. A young system would have brighter small bodies.
- Half a magnitude of extra faintness already moves the inner companion from 0.075 to 0.088 suns.
- With the brightness left out, a lighter visible star is possible, and the outer companion could reach 0.08 suns (95%).
- We did not test whether the three-body system is stable, or the tilt between the two orbits.

## Next steps

- Take spectra with an error below 1 km/s over one 163-day orbit. Expect a swing of 6.5 km/s.
- Look for a second set of lines in the near-infrared. This would weigh the inner companion directly.
