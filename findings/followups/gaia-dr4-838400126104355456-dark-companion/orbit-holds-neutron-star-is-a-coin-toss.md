---
parent: gaia-dr4-838400126104355456-dark-companion
id: orbit-holds-neutron-star-is-a-coin-toss
title: "TIC 445812624: the orbit holds, but a neutron star is close to a coin toss"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A blind refit of the raw Gaia data confirms the 385-day orbit, also against scan-angle effects. The companion has 1.40 suns (1.25 to 1.61) with the corrected parallax: a 54% chance to be above the limit for white dwarfs."
reproduce:
  command: cd findings/followups/gaia-dr4-838400126104355456-dark-companion/code/orbit-holds-neutron-star-is-a-coin-toss && bash fetch1.sh; python3 mass.py; python3 vetast.py
  files:
    - path: findings/followups/gaia-dr4-838400126104355456-dark-companion/code/orbit-holds-neutron-star-is-a-coin-toss/fetch1.sh
      label: "Fetches the raw star tracking"
    - path: findings/followups/gaia-dr4-838400126104355456-dark-companion/code/orbit-holds-neutron-star-is-a-coin-toss/targ.csv
      label: "Gaia orbits of the targets"
    - path: findings/followups/gaia-dr4-838400126104355456-dark-companion/code/orbit-holds-neutron-star-is-a-coin-toss/orbit.py
      label: "Orbit fit to raw star tracking"
    - path: findings/followups/gaia-dr4-838400126104355456-dark-companion/code/orbit-holds-neutron-star-is-a-coin-toss/mass.py
      label: "Masses, leave-out and scan-angle tests"
    - path: findings/followups/gaia-dr4-838400126104355456-dark-companion/code/orbit-holds-neutron-star-is-a-coin-toss/mass.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-838400126104355456-dark-companion/code/orbit-holds-neutron-star-is-a-coin-toss/vetast.py
      label: "Blind fit with a new period search in each redraw"
    - path: findings/followups/gaia-dr4-838400126104355456-dark-companion/code/orbit-holds-neutron-star-is-a-coin-toss/vetast.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-838400126104355456-dark-companion/code/orbit-holds-neutron-star-is-a-coin-toss/res.csv
      label: "Speed fit of every star (code in the lead report)"
    - path: findings/followups/gaia-dr4-838400126104355456-dark-companion/code/orbit-holds-neutron-star-is-a-coin-toss/ctl.txt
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
        - [2026.98, 6.5]
        - [2027.05, 11.2]
        - [2027.12, 15.6]
        - [2027.19, 19.4]
        - [2027.26, 22.3]
        - [2027.32, 23.2]
        - [2027.39, 18.7]
        - [2027.46, 2.6]
        - [2027.53, -21.8]
        - [2027.6, -31.0]
        - [2027.67, -27.2]
        - [2027.73, -20.1]
        - [2027.8, -13.1]
        - [2027.87, -6.7]
        - [2027.94, -0.8]
        - [2028.01, 4.5]
        - [2028.08, 9.4]
        - [2028.15, 14.0]
        - [2028.21, 18.0]
        - [2028.28, 21.4]
        - [2028.35, 23.2]
        - [2028.42, 21.4]
        - [2028.49, 10.7]
        - [2028.56, -13.0]
        - [2028.62, -29.8]
        - [2028.69, -29.4]
        - [2028.76, -22.9]
        - [2028.83, -15.8]
        - [2028.9, -9.1]
        - [2028.97, -3.0]
        - [2029.03, 2.5]
        - [2029.1, 7.6]
        - [2029.17, 12.2]
        - [2029.24, 16.5]
        - [2029.31, 20.2]
        - [2029.38, 22.8]
        - [2029.45, 22.8]
        - [2029.51, 16.4]
        - [2029.58, -2.9]
        - [2029.65, -25.7]
        - [2029.72, -30.8]
        - [2029.79, -25.7]
        - [2029.86, -18.5]
        - [2029.92, -11.6]
        - [2029.99, -5.3]
        - [2030.06, 0.4]
        - [2030.13, 5.6]
        - [2030.2, 10.5]
        - [2030.27, 14.9]
        - [2030.34, 18.9]
        - [2030.4, 22.0]
        - [2030.47, 23.3]
        - [2030.54, 20.1]
        - [2030.61, 6.3]
        - [2030.68, -18.4]
        - [2030.75, -30.8]
        - [2030.81, -28.2]
        - [2030.88, -21.3]
        - [2030.95, -14.2]
        - [2031.02, -7.7]
        - [2031.09, -1.7]
        - [2031.16, 3.7]
        - [2031.23, 8.6]
        - [2031.29, 13.2]
        - [2031.36, 17.4]
        - [2031.43, 20.9]
evidence:
  - label: "Period, blind refit"
    value: "384.6 days (entry: 384.7)"
  - label: "Mass with corrected parallax"
    value: "1.40 suns (1.25 to 1.61)"
  - label: "Mass with the listed parallax"
    value: "1.53 suns (1.36 to 1.78)"
  - label: "Chance above 1.38 suns"
    value: "54% or 79%"
  - label: "Mass from each half of the visits"
    value: "1.19 and 1.61 suns"
  - label: "Predicted speed swing"
    value: "27 km/s, testable within a year"
---

The entry proposes a neutron star of 1.45 suns. We fitted the raw data again. A period close to one year deserves extra care, because Gaia's own yearly pattern can fake such orbits.

## Findings

**The orbit is real.** The blind fit gives 384.6 days, an eccentricity of 0.35 and a wobble of 1.10 mas. The entry has 384.7, 0.38 and 1.13. All 40 redrawn data sets with a new period search give the same period.

**The mass is open.**

| Parallax used | Companion mass in suns (68% range) | Chance above 1.38 |
|---|---|---|
| With Gaia's tentative correction | 1.40 (1.25 to 1.61) | 54% |
| As listed in the entry | 1.53 (1.36 to 1.78) | 79% |

1.38 suns is about the heaviest a white dwarf can be. The entry's mass uses the corrected parallax, while its listed parallax, distance and AMRF do not. The even and the odd visits alone give 1.19 and 1.61. So a white dwarf is about as likely as a neutron star.

**The Gaia spectra are too weak.** There are 67 visits with public spectra. We fitted them along the predicted speed curve and could not tell the predicted swing of 27 km/s from none.

## How we did it

- **Orbit.** We fitted the raw Gaia star tracking again, with a blind period search that does not know the published orbit.
- **Mass.** We drew the visits at random 400 times, refitted, and turned each orbit into a companion mass. We used Gaia's mass for the visible star.
- **Speeds.** For a dark companion the sky orbit predicts the speed curve of the star, apart from its sign. We fitted all visit spectra at once along that curve.

The code for the speed fit is attached to the [report on TIC 189644408](https://skydex.org/gaia-dr4-5657994653655153408-dark-companion).

## Controls

- **Speeds.** 34 other stars of G 15 to 16.1 with a Gaia sky orbit have enough line signal. 30 of them agree with the predicted speed within 2 errors. The mean ratio of measured to predicted speed is 0.94 ± 0.07. For 21 the orbit clearly beats a star at rest.
- **Scan direction.** A false wobble from a half-resolved pair of stars would follow the scan angle. The orbit beats that model by 950 in BIC, even if the star may also accelerate.
- **Leaving visits out.** Without the five visits that push the mass up most, it is 1.12 (corrected parallax).

## Limits

- We did not test the entry's brightness and colour checks again.
- We used Gaia's mass for the visible star, 0.62 suns. The star has few metals, which makes that mass less sure than its small error suggests.

## Next steps

- **Velocities.** The full swing of about 54 km/s passes within one orbit. The best months are March 2027 and September 2027, on opposite sides of the curve. Gaia's sky orbit does not tell whether it goes up or down between them.
- **Correct the entry:** use one parallax throughout.
- The other four stars of this set are in the [report on TIC 189644408](https://skydex.org/gaia-dr4-5657994653655153408-dark-companion).
