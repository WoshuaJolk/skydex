---
parent: gaia-dr4-772129433561390976-dark-companion
id: orbit-holds-mass-depends-on-parallax
title: "TIC 56937817: the orbit holds, but the mass depends on which parallax is used"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A blind refit of the raw Gaia data confirms the 865-day orbit. The companion has 1.43 suns with the corrected parallax and 1.60 with the one the entry lists. Best time for velocities: September 2027 to February 2028."
reproduce:
  command: cd findings/followups/gaia-dr4-772129433561390976-dark-companion/code/orbit-holds-mass-depends-on-parallax && bash fetch1.sh; python3 mass.py; python3 vetast.py
  files:
    - path: findings/followups/gaia-dr4-772129433561390976-dark-companion/code/orbit-holds-mass-depends-on-parallax/fetch1.sh
      label: "Fetches the raw star tracking"
    - path: findings/followups/gaia-dr4-772129433561390976-dark-companion/code/orbit-holds-mass-depends-on-parallax/targ.csv
      label: "Gaia orbits of the targets"
    - path: findings/followups/gaia-dr4-772129433561390976-dark-companion/code/orbit-holds-mass-depends-on-parallax/orbit.py
      label: "Orbit fit to raw star tracking"
    - path: findings/followups/gaia-dr4-772129433561390976-dark-companion/code/orbit-holds-mass-depends-on-parallax/mass.py
      label: "Masses, leave-out and scan-angle tests"
    - path: findings/followups/gaia-dr4-772129433561390976-dark-companion/code/orbit-holds-mass-depends-on-parallax/mass.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-772129433561390976-dark-companion/code/orbit-holds-mass-depends-on-parallax/vetast.py
      label: "Blind fit with a new period search in each redraw"
    - path: findings/followups/gaia-dr4-772129433561390976-dark-companion/code/orbit-holds-mass-depends-on-parallax/vetast.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-772129433561390976-dark-companion/code/orbit-holds-mass-depends-on-parallax/res.csv
      label: "Speed fit of every star (code in the lead report)"
    - path: findings/followups/gaia-dr4-772129433561390976-dark-companion/code/orbit-holds-mass-depends-on-parallax/ctl.txt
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
        - [2026.98, -4.6]
        - [2027.05, -6.2]
        - [2027.12, -7.9]
        - [2027.19, -9.6]
        - [2027.26, -11.5]
        - [2027.32, -13.4]
        - [2027.39, -15.5]
        - [2027.46, -17.8]
        - [2027.53, -20.2]
        - [2027.6, -22.6]
        - [2027.67, -25.0]
        - [2027.73, -26.5]
        - [2027.8, -24.4]
        - [2027.87, -12.8]
        - [2027.94, 7.0]
        - [2028.01, 19.3]
        - [2028.08, 22.9]
        - [2028.15, 22.9]
        - [2028.21, 21.6]
        - [2028.28, 19.9]
        - [2028.35, 18.1]
        - [2028.42, 16.3]
        - [2028.49, 14.5]
        - [2028.56, 12.9]
        - [2028.62, 11.2]
        - [2028.69, 9.7]
        - [2028.76, 8.1]
        - [2028.83, 6.6]
        - [2028.9, 5.2]
        - [2028.97, 3.7]
        - [2029.03, 2.2]
        - [2029.1, 0.8]
        - [2029.17, -0.7]
        - [2029.24, -2.2]
        - [2029.31, -3.7]
        - [2029.38, -5.3]
        - [2029.45, -6.9]
        - [2029.51, -8.6]
        - [2029.58, -10.4]
        - [2029.65, -12.2]
        - [2029.72, -14.3]
        - [2029.79, -16.4]
        - [2029.86, -18.7]
        - [2029.92, -21.2]
        - [2029.99, -23.7]
        - [2030.06, -25.8]
        - [2030.13, -26.3]
        - [2030.2, -21.2]
        - [2030.27, -4.9]
        - [2030.34, 13.4]
        - [2030.4, 21.5]
        - [2030.47, 23.2]
        - [2030.54, 22.4]
        - [2030.61, 20.9]
        - [2030.68, 19.1]
        - [2030.75, 17.3]
        - [2030.81, 15.6]
        - [2030.88, 13.8]
        - [2030.95, 12.2]
        - [2031.02, 10.6]
        - [2031.09, 9.0]
        - [2031.16, 7.5]
        - [2031.23, 6.0]
        - [2031.29, 4.6]
        - [2031.36, 3.1]
        - [2031.43, 1.7]
evidence:
  - label: "Period, blind refit"
    value: "866.5 days (entry: 864.8)"
  - label: "Mass with corrected parallax"
    value: "1.43 suns (1.33 to 1.56)"
  - label: "Mass with the listed parallax"
    value: "1.60 suns (1.47 to 1.74)"
  - label: "Chance above 1.38 suns"
    value: "67% or 96%"
  - label: "Gaia mean velocity"
    value: "38 +- 16 km/s from 44 visits"
  - label: "Best velocity dates"
    value: "late September 2027 and February 2028"
---

The entry proposes a neutron star of 1.44 suns. We fitted the raw data again and looked for velocities.

## Findings

**The orbit is real.** The blind fit gives 866.5 days, an eccentricity of 0.58 and a wobble of 1.53 mas. The entry has 864.8, 0.58 and 1.53.

**The mass depends on the parallax.** The entry's mass comes from Gaia's mass table. It matches a parallax that is corrected by 0.06 mas. The entry's parallax, distance and AMRF are without that correction. With them the companion is heavier:

| Parallax used | Companion mass in suns (68% range) | Chance above 1.38 |
|---|---|---|
| With Gaia's tentative correction | 1.43 (1.33 to 1.56) | 67% |
| As listed in the entry | 1.60 (1.47 to 1.74) | 96% |

So the case for a neutron star over a heavy white dwarf rests on a correction that Gaia itself calls tentative.

**Gaia did see this star's spectrum.** The entry says that the star "lacks Gaia RVS velocities". That is right for single visits. But the main Gaia table has a mean velocity, 38 ± 16 km/s from 44 visits, and the 44 spectra are public. They are too weak to test the orbit. We fitted them along the predicted curve and could not tell the predicted swing of 25 km/s from none.

## How we did it

- **Orbit.** We fitted the raw Gaia star tracking again, with a blind period search that does not know the published orbit.
- **Mass.** We drew the visits at random 400 times, refitted, and turned each orbit into a companion mass. We used Gaia's mass for the visible star.
- **Speeds.** For a dark companion the sky orbit predicts the speed curve of the star, apart from its sign. We fitted all visit spectra at once along that curve.

The code for the speed fit is attached to the [report on TIC 189644408](https://skydex.org/gaia-dr4-5657994653655153408-dark-companion).

## Controls

- **Speeds.** 34 other stars of G 15 to 16.1 with a Gaia sky orbit have enough line signal. 30 of them agree with the predicted speed within 2 errors. The mean ratio of measured to predicted speed is 0.94 ± 0.07. For 21 the orbit clearly beats a star at rest.
- **Scan direction.** A false wobble from a half-resolved pair of stars would follow the scan angle. The orbit beats that model by 820 in BIC, even if the star may also accelerate.
- **Leaving visits out.** Without the five visits that push the mass up most, it is still 1.24 (corrected parallax).

## Limits

- We did not test the entry's brightness and colour checks again.
- We used Gaia's mass for the visible star, 0.73 suns.

## Next steps

- **Velocities at the right time.** The speed changes most between late September 2027 and early February 2028, by 50 km/s. Dates are good to about 27 days. Gaia's sky orbit does not tell whether it goes up or down.
- **Correct the entry:** use one parallax throughout.
- The other four stars of this set are in the [report on TIC 189644408](https://skydex.org/gaia-dr4-5657994653655153408-dark-companion).
