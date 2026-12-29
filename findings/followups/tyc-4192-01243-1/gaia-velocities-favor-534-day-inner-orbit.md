---
parent: tyc-4192-01243-1
id: gaia-velocities-favor-534-day-inner-orbit
title: "Gaia velocities favor a 5.34-day inner orbit and prograde motion in TYC 4192-01243-1"
kind: correction
author: "Erich Hixson (@gostorm21)"
date: "2026-12-29"
summary: "The retrograde classification depends on a 5.66-day astrometric period. Gaia velocities strongly favor 5.34 days. At that period, the positions give prograde motion for either choice of orbital node."
evidence:
  - label: "Gaia DR4 source"
    value: "1629472560168891520 (TYC 4192-1243-1, TIC 199571279)"
  - label: "27 radial velocities"
    value: "5.34168 d versus 5.65514 d in two local fits. Residual RMS 0.49 versus 3.58 km/s. Weighted χ² 15.8 versus 796.0 with 19 degrees of freedom each."
  - label: "Three omitted velocities"
    value: "Prediction RMS 0.95 versus 6.91 km/s without refitting. All three have Gaia outlier status 8."
  - label: "61 astrometric visits"
    value: "Mutual inclinations 129.3° or 160.7° near the catalog period and 19.3° or 43.5° with the period fixed at 5.34168 d."
  - label: "Joint fit"
    value: "2.3° if the light and measured velocities trace the same primary in both orbits. The exact angle depends on companion light."
reproduce:
  command: python3 findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/check.py
  files:
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/README.md
      label: "Method, limitations and Gaia archive queries"
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/check.py
      label: "Period searches, orbit fits, sampling experiment and catalog checks"
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/reduce.py
      label: "Rebuild the epoch tables from Gaia DataLink"
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/figure.py
      label: "Plot both velocity fits"
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/velocity.csv
      label: "30 radial velocities with Gaia SB1 inclusion flags"
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/positions.csv
      label: "Two overlapping selections of along-scan positions"
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/multi.csv
      label: "Gaia DR4 two-orbit astrometric solution"
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/sb.csv
      label: "Gaia DR4 single-orbit solutions including SB1"
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/validation.csv
      label: "Gaia validation record and mutual inclination distribution"
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/orbits.csv
      label: "1,065 Gaia two-orbit solutions before cuts"
    - path: findings/followups/tyc-4192-01243-1/code/gaia-velocities-favor-534-day-inner-orbit/results.json
      label: "Fit parameters, residuals and sample counts"
  data_inputs: "ESA Gaia DR4 epoch astrometry, epoch radial velocities, NSS epoch flags, nss_multiple_orbits, nss_two_body_orbit and nss_orbital_alternative_validation_criteria_k2_a0"
images:
  figure: findings/followups/tyc-4192-01243-1/assets/gaia-velocities-favor-534-day-inner-orbit/figure.webp
  figure_caption: "The same 30 Gaia velocities folded at each fitted period. Each panel subtracts its own fitted systemic velocity and outer orbit. Circles enter the fits, diamonds do not. Bars show Gaia’s quoted uncertainties."
  crosshair: false
---

I reproduced the two retrograde angles (129.3° and 160.7°) that Advait Paliwal reported for TYC 4192-01243-1 using Gaia’s published astrometric orbit. A [second Skydex census](https://skydex.org/gaia-dr4-3d-triple-architecture-zlk-transition) uses the same solution. Gaia also lists a shorter period for this star in its spectroscopic catalog. I wanted to see how that difference affects the inferred direction of motion.

### Which period fits the velocities?

Gaia’s single-lined spectroscopic orbit gives 5.3408 ± 0.0004 days. I refit the same 27 radial velocities, allowing for the 107.93-day outer orbit. A search from 1 to 50 days picked 5.34 days in both the earlier 14 and later 13 measurements.

Fitting eccentric orbits gave a residual RMS of 0.49 km/s near 5.34 days and 3.58 km/s near 5.66 days. Letting the outer period, eccentricity and periastron time vary preserved the advantage (0.45 versus 3.21 km/s). The shorter period also predicted three velocities omitted from Gaia’s spectroscopic solution more closely. These are checks within one dataset.

### Why the positions can give a different answer

Using the 61 visits Gaia selected for its two-orbit solution, I found that the positions alone slightly favored the longer period (χ² 47.3 versus 52.8). A broader, overlapping selection of 70 visits favored the shorter one (47.8 versus 55.4).

I sampled a noiseless 5.34-day orbit at the actual scan times and directions. A circular fit near 5.657 days reproduced about 90% of the weighted signal power with the apparent direction reversed. This makes a sampling alias plausible.

Fixing the period to the velocity result gives **19° or 44°** between the planes from the 61 visits. Both imply prograde motion. A joint fit suggests closer alignment, but the exact angle depends on which stars supply the light.

I’d treat the retrograde classification of this star as provisional. I’d welcome independent spectra that could test both periods and help identify which component contributes the measured velocities.

### What carries over to the census?

I also reproduced all six retrograde classifications from the 399 catalog solutions. For the wider alignment comparison, one detail matters. [Gaia’s documentation](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_non--single_stars/ssec_dm_nss_multiple_orbits.html) says `rv_used = 3` records a radial-velocity correction to the space motion. The flag alone does not resolve the 180° ambiguity in the orbital nodes.

Using the listed nodes, 124 of 298 flagged systems (41.6%) fall below 15°, versus 3.4% on average after shuffling partners. **The alignment excess survives this comparison.** At the catalog point estimates, none of the 298 fall below 15° for both node choices. That leaves the size of the physical alignment excess open. I haven’t tested the other five retrograde candidates with velocities.

Erich Hixson used Claude for the initial analysis and Codex to check the Gaia data, refit the orbits and revise this follow-up.
