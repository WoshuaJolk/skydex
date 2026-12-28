---
parent: gaia-dr4-2091067362782109440-dark-companion
id: orbit-holds-two-parallaxes-mixed
title: "TIC 68347728: the orbit holds, but its two mass measures use different parallaxes"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A blind refit of the raw Gaia data confirms the 1384-day orbit. The listed mass of 1.41 suns and the listed AMRF of 0.941 use different parallaxes. The parallax in the entry gives 1.61 suns, the corrected one 1.42 and an AMRF of 0.88."
reproduce:
  command: cd findings/followups/gaia-dr4-2091067362782109440-dark-companion/code/orbit-holds-two-parallaxes-mixed && bash fetch1.sh; python3 mass.py; python3 vetast.py
  files:
    - path: findings/followups/gaia-dr4-2091067362782109440-dark-companion/code/orbit-holds-two-parallaxes-mixed/fetch1.sh
      label: "Fetches the raw star tracking"
    - path: findings/followups/gaia-dr4-2091067362782109440-dark-companion/code/orbit-holds-two-parallaxes-mixed/targ.csv
      label: "Gaia orbits of the targets"
    - path: findings/followups/gaia-dr4-2091067362782109440-dark-companion/code/orbit-holds-two-parallaxes-mixed/orbit.py
      label: "Orbit fit to raw star tracking"
    - path: findings/followups/gaia-dr4-2091067362782109440-dark-companion/code/orbit-holds-two-parallaxes-mixed/mass.py
      label: "Masses, leave-out and scan-angle tests"
    - path: findings/followups/gaia-dr4-2091067362782109440-dark-companion/code/orbit-holds-two-parallaxes-mixed/mass.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2091067362782109440-dark-companion/code/orbit-holds-two-parallaxes-mixed/vetast.py
      label: "Blind fit with a new period search in each redraw"
    - path: findings/followups/gaia-dr4-2091067362782109440-dark-companion/code/orbit-holds-two-parallaxes-mixed/vetast.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-2091067362782109440-dark-companion/code/orbit-holds-two-parallaxes-mixed/res.csv
      label: "Speed fit of every star (code in the lead report)"
    - path: findings/followups/gaia-dr4-2091067362782109440-dark-companion/code/orbit-holds-two-parallaxes-mixed/ctl.txt
      label: "Summary of the controls"
  data_inputs: "Gaia DR4 epoch astrometry, visit spectra, nss_two_body_orbit, nss_masses and gaia_source"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Predicted speed of the star (km/s)"
  series:
    - label: "Predicted speed, sign may be flipped"
      color: "#3aa0ff"
      style: line
      points:
        - [2026.98, -8.0]
        - [2027.05, -8.2]
        - [2027.12, -8.4]
        - [2027.19, -8.6]
        - [2027.26, -8.7]
        - [2027.32, -8.8]
        - [2027.39, -8.9]
        - [2027.46, -8.9]
        - [2027.53, -8.9]
        - [2027.6, -8.9]
        - [2027.67, -8.8]
        - [2027.73, -8.7]
        - [2027.8, -8.5]
        - [2027.87, -8.2]
        - [2027.94, -7.9]
        - [2028.01, -7.5]
        - [2028.08, -7.0]
        - [2028.15, -6.3]
        - [2028.21, -5.5]
        - [2028.28, -4.4]
        - [2028.35, -3.0]
        - [2028.42, -1.2]
        - [2028.49, 1.3]
        - [2028.56, 4.6]
        - [2028.62, 9.0]
        - [2028.69, 14.8]
        - [2028.76, 21.7]
        - [2028.83, 27.9]
        - [2028.9, 30.3]
        - [2028.97, 28.3]
        - [2029.03, 24.0]
        - [2029.1, 19.5]
        - [2029.17, 15.5]
        - [2029.24, 12.2]
        - [2029.31, 9.4]
        - [2029.38, 7.1]
        - [2029.45, 5.2]
        - [2029.51, 3.5]
        - [2029.58, 2.1]
        - [2029.65, 0.9]
        - [2029.72, -0.2]
        - [2029.79, -1.2]
        - [2029.86, -2.0]
        - [2029.92, -2.8]
        - [2029.99, -3.5]
        - [2030.06, -4.1]
        - [2030.13, -4.7]
        - [2030.2, -5.2]
        - [2030.27, -5.7]
        - [2030.34, -6.1]
        - [2030.4, -6.5]
        - [2030.47, -6.8]
        - [2030.54, -7.2]
        - [2030.61, -7.5]
        - [2030.68, -7.7]
        - [2030.75, -8.0]
        - [2030.81, -8.2]
        - [2030.88, -8.4]
        - [2030.95, -8.5]
        - [2031.02, -8.7]
        - [2031.09, -8.8]
        - [2031.16, -8.8]
        - [2031.23, -8.9]
        - [2031.29, -8.9]
        - [2031.36, -8.9]
        - [2031.43, -8.8]
evidence:
  - label: "Period, blind refit"
    value: "1381 days (entry: 1384)"
  - label: "Mass with corrected parallax"
    value: "1.42 suns (1.32 to 1.53), AMRF 0.88"
  - label: "Mass with the listed parallax"
    value: "1.61 suns (1.48 to 1.74), AMRF 0.95"
  - label: "Chance above 1.38 suns"
    value: "66% or 97%"
  - label: "Without the year around the close passage"
    value: "no useful mass"
  - label: "Next close passage"
    value: "November 2028, +- 66 days"
---

The entry proposes a companion of 1.41 suns, on the border between white dwarfs and neutron stars. We fitted the raw data again.

## Findings

**The orbit is real.** The blind fit gives 1381 days, an eccentricity of 0.58 and a wobble of 1.60 mas. The entry has 1384, 0.57 and 1.59.

**The entry mixes two parallaxes.** Its mass of 1.41 comes from Gaia's mass table and matches a parallax that is corrected by 0.05 mas. Its AMRF (a number that grows with the mass of a dark companion) of 0.941 uses the parallax without correction. Each choice gives its own pair:

| Parallax used | Companion mass in suns (68% range) | AMRF | Chance above 1.38 |
|---|---|---|---|
| With Gaia's tentative correction | 1.42 (1.32 to 1.53) | 0.88 | 66% |
| As listed in the entry | 1.61 (1.48 to 1.74) | 0.95 | 97% |

Both AMRF values are above the 0.78 that the entry uses as the limit for ordinary companions. So the companion stays dark either way. But whether it is a white dwarf or a neutron star rests on the correction.

**One year carries the mass.** The star was closest to its companion in mid-2017. Without the visits from mid-2016 to mid-2017 the fit gives no useful mass. Without any other year the mass hardly moves.

**The Gaia spectra are too weak.** The entry is right that Gaia gives no velocities for this star. The spectra of 41 visits are public, though. We fitted them along the predicted speed curve. They prefer motion over rest only slightly, and about one in ten shuffles of the visits does as well.

## How we did it

- **Orbit.** We fitted the raw Gaia star tracking again, with a blind period search that does not know the published orbit.
- **Mass.** We drew the visits at random 400 times, refitted, and turned each orbit into a companion mass. We used Gaia's mass for the visible star.
- **Speeds.** For a dark companion the sky orbit predicts the speed curve of the star, apart from its sign. We fitted all visit spectra at once along that curve.

The code for the speed fit is attached to the [report on TIC 189644408](https://skydex.org/gaia-dr4-5657994653655153408-dark-companion).

## Controls

- **Speeds.** 34 other stars of G 15 to 16.1 with a Gaia sky orbit have enough line signal. 30 of them agree with the predicted speed within 2 errors. The mean ratio of measured to predicted speed is 0.94 ± 0.07. For 21 the orbit clearly beats a star at rest.
- **Scan direction.** A false wobble from a half-resolved pair of stars would follow the scan angle. The orbit beats that model by 1020 in BIC, even if the star may also accelerate.
- **Leaving visits out.** Without the five visits that push the mass up most, it is 1.17 (corrected parallax).

## Limits

- The data cover 1.3 orbits, so only one close passage was seen.
- We did not test the entry's brightness and colour checks again.

## Next steps

- **Velocities in 2028.** The predicted speed changes little until early 2028. It then moves by about 35 km/s until the close passage in November 2028. That date is good to about 66 days.
- **Correct the entry:** use one parallax throughout.
- The other four stars of this set are in the [report on TIC 189644408](https://skydex.org/gaia-dr4-5657994653655153408-dark-companion).
