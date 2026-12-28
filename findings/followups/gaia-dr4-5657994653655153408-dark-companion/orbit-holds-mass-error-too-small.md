---
parent: gaia-dr4-5657994653655153408-dark-companion
id: orbit-holds-mass-error-too-small
title: "TIC 189644408: the orbit holds, but the mass error is too small"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A blind refit of the raw Gaia data finds the same orbit, and Gaia spectra agree with its predicted speed. The companion mass is 1.3 to 1.9 suns, much less certain than the listed 1.29 to 1.54. Best time for new velocities: 2027."
reproduce:
  command: cd findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small && bash fetch.sh; python3 run.py; python3 ctl.py; python3 sig.py; python3 final.py; python3 mass.py; python3 vetast.py; python3 flags.py; python3 next.py
  files:
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/fetch.sh
      label: "Fetches all Gaia data"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/orb.py
      label: "Archive query"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/ctlq.py
      label: "Orbits of the targets and controls"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/mk.py
      label: "Star list"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/targ.csv
      label: "Gaia orbits of the targets"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/pool.csv
      label: "Gaia orbits of the control pool"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/all.csv
      label: "Stars used"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/pull.py
      label: "Gaia visit spectra"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/rv.py
      label: "Gaia visit times"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/ep.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/quad.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/pat.txt
      label: "Line patterns from bright dwarfs"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/joint.py
      label: "Fit of all visit spectra at once"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/orbfit.py
      label: "The same fit along a known sky orbit"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/run.py
      label: "Runs it on every star"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/res.csv
      label: "Its output"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/ctl.py
      label: "Summary of the controls"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/ctl.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/sig.py
      label: "Shuffled visits"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/sig.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/final.py
      label: "All line patterns"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/final.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/orbit.py
      label: "Orbit fit to raw star tracking"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/mass.py
      label: "Masses, leave-out and scan-angle tests"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/mass.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/vetast.py
      label: "Blind fit with a new period search in each redraw"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/vetast.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/flags.py
      label: "Counts the solution flags"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/flags.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/next.py
      label: "Dates for new velocities"
    - path: findings/followups/gaia-dr4-5657994653655153408-dark-companion/code/orbit-holds-mass-error-too-small/next.txt
      label: "Its output"
  data_inputs: "Gaia DR4 epoch astrometry, visit spectra, nss_two_body_orbit, nss_masses and gaia_source"
plot:
  mode: scatter
  x_label: "Speed swing predicted from the sky orbit (km/s)"
  y_label: "Speed swing measured in Gaia spectra (km/s)"
  series:
    - label: "Control stars"
      color: "#8a94a6"
      style: points
      points:
        - [19.3, 6.6]
        - [13.0, 20.4]
        - [12.9, 5.6]
        - [15.2, 27.8]
        - [12.6, 11.4]
        - [13.8, 13.6]
        - [16.9, 22.5]
        - [16.1, 29.7]
        - [20.0, 21.9]
        - [17.1, 11.5]
        - [17.3, 6.9]
        - [19.0, 2.0]
        - [13.3, 14.6]
        - [17.4, 13.5]
        - [15.1, 18.5]
        - [16.3, 22.5]
        - [14.4, 15.5]
        - [17.7, 43.7]
        - [16.9, 16.7]
        - [17.4, 18.8]
        - [15.2, 12.8]
        - [13.4, 11.0]
        - [18.3, 13.1]
        - [18.4, 6.9]
        - [14.2, 21.2]
        - [18.8, 27.7]
        - [14.5, 15.1]
        - [17.6, 3.7]
        - [18.3, 23.4]
        - [24.4, 10.2]
        - [17.5, 11.2]
        - [18.5, 19.4]
        - [15.1, 10.1]
        - [15.4, 1.0]
    - label: "This star"
      color: "#ff9f43"
      style: points
      points:
        - [24.1, 21.0]
    - label: "Measured = predicted"
      color: "#3aa0ff"
      style: line
      points:
        - [0, 0]
        - [40, 40]
evidence:
  - label: "Period, blind refit"
    value: "1420.4 days (entry: 1421.1)"
  - label: "Companion mass, 68% range"
    value: "1.33 to 1.88 suns (entry: 1.29 to 1.54)"
  - label: "Same, with the parallax listed in the entry"
    value: "1.48 to 2.11 suns"
  - label: "Speed swing K predicted / best fit"
    value: "24 / 21 km/s (1-error range 14.5 to 29)"
  - label: "Shuffled visits that fit as well"
    value: "3%"
  - label: "Next close passage"
    value: "August 2027, +- 18 days"
---

This entry is one of five by the same author. Each one is a star with a heavy unseen companion, found from its wobble on the sky. We tested all five.

## Findings

**The orbit is real.** The blind fit gives 1420.4 days, an eccentricity of 0.72 and a wobble of 2.09 mas. The entry has 1421.1, 0.72 and 2.09.

**The spectra agree with it.** The entry asks for velocities as the decisive test. Gaia has no ready-made speeds for the single visits, but it does publish the spectra of all 83 visits, and a mean velocity of -30 ± 5 km/s. We fitted the 83 spectra along the predicted speed curve:

| Speed swing | Fit is worse than the best by (chi2) |
|---|---|
| +24 km/s, as predicted for a dark companion | 0.2 |
| 0, star at rest | 6.6 |
| -24 km/s, the same orbit turned round | 21.6 |

The sky orbit alone allows both signs, and the spectra pick one. The best value is 21 km/s. This is a hint, not a proof: if we shuffle the visits, 3% of the shuffles do as well.

**The mass is less certain than listed.** The star was closest to its companion near the end of the Gaia data, in October 2019. Few visits cover that passage, and the mass hangs on them.

| Parallax used | Companion mass in suns (68% range) | Chance above 1.38 |
|---|---|---|
| With Gaia's tentative correction | 1.49 (1.33 to 1.88) | 73% |
| As listed in the entry | 1.67 (1.48 to 2.11) | 99% |

Without the visits from mid-2019 on, the mass is about 2.0.

**Two parallaxes are mixed in the entry.** The listed mass of 1.41 comes from Gaia's mass table. That value matches a parallax that is corrected by 0.06 mas. The listed distance and the listed AMRF of 0.955 use the parallax without it. Both cannot hold at once. The same is true for the other four entries.

**All five stars:**

| Star | Entry | Corrected parallax | Listed parallax | Do the spectra test the orbit? |
|---|---|---|---|---|
| TIC 189644408 | 1.41 (1.29-1.54) | 1.49 (1.33-1.88) | 1.67 (1.48-2.11) | Yes, they agree |
| TIC 68347728 | 1.41 (1.31-1.52) | 1.42 (1.32-1.53) | 1.61 (1.48-1.74) | Too faint |
| TIC 56937817 | 1.44 (1.34-1.56) | 1.43 (1.33-1.56) | 1.60 (1.47-1.74) | Too faint |
| TIC 445812624 | 1.45 (1.27-1.66) | 1.40 (1.25-1.61) | 1.53 (1.36-1.78) | Too faint |
| TIC 189805773 | 1.07 (1.05-1.09) | 1.08 (1.05-1.10) | 1.12 (1.09-1.15) | Undecided |

All five periods come back within 0.3%. For the last four stars our errors match the entries.

## How we did it

- **Orbit.** We fitted the raw Gaia star tracking again, with a blind period search that does not know the published orbit.
- **Mass.** We drew the visits at random 400 times, refitted, and turned each orbit into a companion mass. We used Gaia's mass for the visible star.
- **Speeds.** For a dark companion the sky orbit predicts the speed curve of the star, apart from its sign. We fitted all visit spectra at once along that curve.

## Controls

- **Speeds.** 34 other stars of G 15 to 16.1 with a Gaia sky orbit have enough line signal. 30 of them agree with the predicted speed within 2 errors. The mean ratio of measured to predicted speed is 0.94 ± 0.07. For 21 the orbit clearly beats a star at rest.
- **Line patterns.** Five patterns and two line widths all prefer the predicted curve over a star at rest, by 6 to 8 in chi2. The best speed lies between 21 and 31 km/s in nine of the ten fits and is 62 in one.
- **Scan direction.** A false wobble from a half-resolved pair of stars would follow the scan angle. The orbit beats that model by 1230 in BIC, even if the star may also accelerate.

## Limits

- The speeds do not weigh the companion. They only support the orbit.
- Above 1.38 suns a neutron star is likely, below it a heavy white dwarf fits. This star can be either.
- We did not test the entry's brightness and colour checks again.

## Next steps

- **Velocities in 2027.** The next close passage is in August 2027. The predicted speed is highest near July 2027 and lowest near December 2027, 48 km/s lower. Dates are good to about 18 days. A few spectra with errors of 1 km/s in that window would fix the shape of the orbit and most of the mass error.
- **Correct the entry:** use one parallax throughout and widen the mass error.
