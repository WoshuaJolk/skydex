---
parent: tic-181958251-eclipsing-binary
id: blended-visits-spoil-gaia-orbit
title: "TIC 181958251: why Gaia's orbit fits badly, and corrected masses of 1.05 and 0.97 Suns"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Gaia's orbit for this pair fits badly (33). Adding its ten blended visits as one velocity for both stars reproduces that orbit and its bad fit. Without them, and from the raw spectra, the masses rise by about 4%. A third star is not needed."
reproduce:
  command: cd findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit && sh fetch.sh && for a in swap why fit mc ecl asn; do python3 $a.py; done
  files:
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/fetch.sh
      label: "Download the data"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/rv.py
      label: "Gaia single velocities"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/dbl.py
      label: "Gaia double velocities"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/ep.py
      label: "Gaia brightness visits"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/quad.py
      label: "Gaia sky tile of a star"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/sload.py
      label: "Reads the spectra"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/swap.py
      label: "Orbit from Gaia velocities, with and without swaps"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/swap.txt
      label: "Result: swaps"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/why.py
      label: "Copies of the published orbit"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/why.txt
      label: "Result: copies of the published orbit"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/orb.py
      label: "Two-star model fitted straight to the spectra"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/fit.py
      label: "Masses from the spectra"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/fit.txt
      label: "Result: masses from the spectra"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/mc.py
      label: "Forced masses and fake spectra"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/mc.txt
      label: "Result: forced masses and fake spectra"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/ecl.py
      label: "Eclipse shape"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/ecl.txt
      label: "Result: eclipse shape"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/asn.py
      label: "Eclipse clock"
    - path: findings/followups/tic-181958251-eclipsing-binary/code/blended-visits-spoil-gaia-orbit/asn.txt
      label: "Result: eclipse clock"
  data_inputs: "Gaia DR4 epoch RVS spectra (DataLink), epoch velocities and epoch photometry; TESS sector 51 (TESScut); ASAS-SN Sky Patrol V3 (star 57623070)"
plot:
  mode: scatter
  x_label: "Orbit phase (0 = deeper eclipse)"
  y_label: "Velocity, km/s"
  series:
    - label: "Star 1, Gaia, right order"
      color: "#d95f02"
      style: points
      points:
        - [0.069, 26.5]
        - [0.079, 27.7]
        - [0.097, 35.6]
        - [0.1, 38.8]
        - [0.112, 41.9]
        - [0.141, 50.5]
        - [0.149, 56.1]
        - [0.188, 69.4]
        - [0.206, 70.3]
        - [0.212, 68.7]
        - [0.252, 72.7]
        - [0.289, 76.6]
        - [0.352, 55.0]
        - [0.362, 54.0]
        - [0.406, 32.8]
        - [0.439, 20.8]
        - [0.649, -82.7]
        - [0.667, -86.6]
        - [0.713, -93.0]
        - [0.826, -90.2]
        - [0.864, -80.4]
        - [0.907, -65.5]
    - label: "Star 2, Gaia, right order"
      color: "#1b6ca8"
      style: points
      points:
        - [0.069, -51.3]
        - [0.079, -55.2]
        - [0.097, -60.2]
        - [0.1, -59.9]
        - [0.112, -62.9]
        - [0.141, -74.4]
        - [0.149, -80.4]
        - [0.188, -86.7]
        - [0.206, -87.8]
        - [0.212, -94.3]
        - [0.252, -95.0]
        - [0.289, -90.7]
        - [0.352, -79.8]
        - [0.362, -72.5]
        - [0.406, -61.3]
        - [0.439, -41.4]
        - [0.649, 52.1]
        - [0.667, 57.3]
        - [0.713, 64.7]
        - [0.826, 57.6]
        - [0.864, 45.9]
        - [0.907, 28.8]
    - label: "Ten blended visits (one velocity)"
      color: "#777777"
      style: points
      points:
        - [0.007, -15.7]
        - [0.036, -20.8]
        - [0.082, -22.6]
        - [0.087, -24.2]
        - [0.417, -28.5]
        - [0.424, -23.0]
        - [0.435, -18.9]
        - [0.468, -16.0]
        - [0.478, -12.5]
        - [0.497, -13.5]
    - label: "Star 1, corrected orbit"
      color: "#d95f02"
      style: line
      points:
        - [0.0, -13.6]
        - [0.017, -4.4]
        - [0.033, 4.6]
        - [0.05, 13.5]
        - [0.067, 22.0]
        - [0.083, 30.2]
        - [0.1, 37.8]
        - [0.117, 44.9]
        - [0.133, 51.4]
        - [0.15, 57.1]
        - [0.167, 62.1]
        - [0.183, 66.2]
        - [0.2, 69.4]
        - [0.217, 71.8]
        - [0.233, 73.2]
        - [0.25, 73.6]
        - [0.267, 73.1]
        - [0.283, 71.6]
        - [0.3, 69.2]
        - [0.317, 65.9]
        - [0.333, 61.7]
        - [0.35, 56.7]
        - [0.367, 50.9]
        - [0.383, 44.5]
        - [0.4, 37.4]
        - [0.417, 29.7]
        - [0.433, 21.6]
        - [0.45, 13.1]
        - [0.467, 4.3]
        - [0.483, -4.6]
        - [0.5, -13.7]
        - [0.517, -22.8]
        - [0.533, -31.7]
        - [0.55, -40.5]
        - [0.567, -49.0]
        - [0.583, -57.1]
        - [0.6, -64.7]
        - [0.617, -71.7]
        - [0.633, -78.2]
        - [0.65, -83.9]
        - [0.667, -88.8]
        - [0.683, -93.0]
        - [0.7, -96.3]
        - [0.717, -98.6]
        - [0.733, -100.1]
        - [0.75, -100.6]
        - [0.767, -100.2]
        - [0.783, -98.8]
        - [0.8, -96.4]
        - [0.817, -93.2]
        - [0.833, -89.1]
        - [0.85, -84.1]
        - [0.867, -78.4]
        - [0.883, -72.0]
        - [0.9, -64.9]
        - [0.917, -57.2]
        - [0.933, -49.1]
        - [0.95, -40.6]
        - [0.967, -31.7]
        - [0.983, -22.7]
        - [1.0, -13.6]
    - label: "Star 2, corrected orbit"
      color: "#1b6ca8"
      style: line
      points:
        - [0.0, -13.6]
        - [0.017, -22.0]
        - [0.033, -30.4]
        - [0.05, -38.5]
        - [0.067, -46.4]
        - [0.083, -54.0]
        - [0.1, -61.0]
        - [0.117, -67.6]
        - [0.133, -73.5]
        - [0.15, -78.8]
        - [0.167, -83.4]
        - [0.183, -87.2]
        - [0.2, -90.2]
        - [0.217, -92.3]
        - [0.233, -93.6]
        - [0.25, -94.0]
        - [0.267, -93.5]
        - [0.283, -92.2]
        - [0.3, -90.0]
        - [0.317, -86.9]
        - [0.333, -83.0]
        - [0.35, -78.4]
        - [0.367, -73.1]
        - [0.383, -67.1]
        - [0.4, -60.6]
        - [0.417, -53.5]
        - [0.433, -46.0]
        - [0.45, -38.2]
        - [0.467, -30.1]
        - [0.483, -21.8]
        - [0.5, -13.4]
        - [0.517, -5.1]
        - [0.533, 3.2]
        - [0.55, 11.3]
        - [0.567, 19.1]
        - [0.583, 26.6]
        - [0.6, 33.6]
        - [0.617, 40.1]
        - [0.633, 46.1]
        - [0.65, 51.3]
        - [0.667, 55.9]
        - [0.683, 59.7]
        - [0.7, 62.8]
        - [0.717, 65.0]
        - [0.733, 66.3]
        - [0.75, 66.8]
        - [0.767, 66.4]
        - [0.783, 65.1]
        - [0.8, 62.9]
        - [0.817, 59.9]
        - [0.833, 56.1]
        - [0.85, 51.6]
        - [0.867, 46.3]
        - [0.883, 40.4]
        - [0.9, 33.8]
        - [0.917, 26.7]
        - [0.933, 19.2]
        - [0.95, 11.4]
        - [0.967, 3.2]
        - [0.983, -5.1]
        - [1.0, -13.6]
evidence:
  - label: "Minimum masses, spectra only"
    value: "1.03 ± 0.02 and 0.96 ± 0.02 Suns"
  - label: "Minimum masses, entry (Gaia orbit)"
    value: "0.99 and 0.91"
  - label: "True masses, with the eclipse tilt"
    value: "1.05 and 0.97 Suns"
  - label: "Goodness of fit, Gaia / our copy of it"
    value: "33 / 35"
  - label: "Goodness of fit without the blended visits"
    value: "7"
  - label: "Period"
    value: "4.0458068 ± 0.0000023 d"
---

The entry confirms the eclipses of this pair and takes the masses from Gaia's orbit. It warns that this orbit fits badly (goodness of fit 33, where a good fit is within about 3 of zero). It names line blending, activity and a third star as untested causes. We tested them with Gaia's public velocities and raw spectra.

## The cause

Gaia lists 32 visits. In 22 the two stars are split and each has a velocity. In the other ten the lines overlap and Gaia gives a single velocity. We fitted orbits to these numbers in different ways:

| Data | Visits | Swings, km/s | Eccentricity | Goodness of fit |
|---|---|---|---|---|
| **Gaia's published orbit** | **31 of 32** | **79.3 and 86.3** | **0.040** | **33** |
| 22 split visits plus ten blended, worst dropped | 31 | 79.0 and 86.1 | 0.044 | 35 |
| 22 split visits only | 22 | 80.3 and 87.5 | 0.003 | 7 |

In the second row the single velocity of a blended visit is used for both stars. That copies the published orbit almost exactly, including its direction (177 against 176 degrees). So the likely cause is that blended visits were used as if both stars moved at the same speed. In truth the stars differ by up to about 90 km/s in those visits. This pulls the swings and the masses down and makes a round orbit look slightly oval. We cannot see Gaia's internal steps, so this is an inference from a very close match.

**Two visits have the stars the wrong way round.** In the table of split velocities, the visits at BTJD 17.48 and 1103.38 list the stars in the opposite order from the other 20. They are also the only two with `is_reordered` set to false. Anyone who fits the table as it stands gets chi2 20,540 for 44 velocities and an eccentricity of 0.5. Swapping these two gives 144. The published orbit does not show this error.

## Corrected masses

We also fitted all 32 raw spectra at once, without using any velocity. The model is two moving copies of one unknown star spectrum.

| | Heavier star, Suns | Lighter star, Suns |
|---|---|---|
| Entry, from Gaia's orbit | 0.99 ± 0.05 | 0.91 ± 0.05 |
| Gaia velocities, 22 split visits | 1.03 | 0.95 |
| Raw spectra, all 32 visits | 1.03 ± 0.02 | 0.96 ± 0.02 |

These are minimum masses. The new values lie inside the entry's error bars, so its result was not wrong, only a little low, as it suspected. The shape of the TESS eclipses gives a tilt of 84.2 to 84.5 degrees, which adds 1.5%. The **true masses are about 1.05 and 0.97 Suns**.

The radii add up to 1.93 Suns, split as roughly 1.03 and 0.91. Two such stars should give about as much light as Gaia measures, which is 1.9 times that of the Sun.

## Is there a third star?

None is needed. Once the blended visits are gone, the split velocities scatter by only about 1.5 km/s more than their errors, which starspots could cause. The orbit is round: the eccentricity is 0.003 ± 0.004.

The eclipses also keep a steady clock. ASAS-SN sees both of them from 2014 to 2026. Together with TESS they give a period of 4.0458068 ± 0.0000023 days, ten times sharper than from one TESS sector. The depths show no clear change over those years, so the orbit is not tipping fast.

## Controls

- **Different starts.** Fits from 60 km/s or from an oval orbit end at the same masses.
- **Fake spectra.** Twenty sets with known masses gave them back within 1%, with a scatter of 0.023 and 0.016 Suns. These are our error bars.
- **Forced masses.** Forcing the heavier star to the entry's 0.99 makes the fit to the spectra worse by 6 in chi2. Forcing it to 0.95 or 1.12 is worse by 22 and 30.
- **Splits.** Halves of the spectra give 0.96 to 1.05 for the heavier star, and 0.90 to 0.97 for the lighter one.

## Limits

- The fit to the spectra assumes both stars have the same spectrum. The second star is a little cooler, so its share of the light (0.38) may be slightly off.
- The ten blended visits alone cannot give an orbit; they only help the others.
- The eclipse model uses standard limb darkening and leaves more scatter than noise alone (chi2 about 530 to 600 for 344 points). The split of the radii is therefore uncertain by several percent.
- The eclipse times scatter more than their errors (chi2 20 for 11), so the period error may be about 1.4 times larger.

## Next steps

- **Check other Gaia double-lined orbits with a bad fit.** Any close pair with many visits near its eclipses could have the same problem, with masses that are too low.
- Use the split visits only, and check the order of the two stars, before fitting an orbit.
