---
parent: gaia-dr4-eccentric-warm-jupiter-outer-companions
id: toi-5232-neighbour-test
title: "TOI-5232: the star 1.42 arcsec away does not explain its Gaia acceleration"
kind: follow-up
author: "Kristof (@Kr1tya3), AI-assisted"
date: "2027-01-02"
summary: "TOI-5232 was set aside because of a star 1.42 arcsec away. Its Gaia DR4 acceleration stays when scans near that star are removed. The cause is a candidate unseen companion of about 13 Jupiter masses or more, probably not a planet."
evidence:
  - label: Scans with the star over 0.8" away
    value: "54 of 94 passages; north acceleration 0.034 ± 0.006 mas/yr² (all: 0.033 ± 0.006)"
  - label: Pull of the star itself
    value: "about 650 times too weak (0.7 solar masses assumed, 885 au in projection)"
  - label: Stars with a similar neighbour
    value: "1 of 130 shows an acceleration this clear; 2 of 130 pass all rules"
  - label: Companion mass
    value: "14 Jupiter masses or more on a circular orbit, about 13 or more on stretched orbits"
reproduce:
  command: "python3 findings/followups/gaia-dr4-eccentric-warm-jupiter-outer-companions/code/toi-5232-neighbour-test/audit.py"
  files:
    - path: findings/followups/gaia-dr4-eccentric-warm-jupiter-outer-companions/code/toi-5232-neighbour-test/cuts.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr4-eccentric-warm-jupiter-outer-companions/code/toi-5232-neighbour-test/audit.py
      label: Recomputes the TOI-5232 tests and the mass limits (needs numpy)
    - path: findings/followups/gaia-dr4-eccentric-warm-jupiter-outer-companions/code/toi-5232-neighbour-test/transits.csv
      label: Gaia DR4 positions of TOI-5232, one per passage
    - path: findings/followups/gaia-dr4-eccentric-warm-jupiter-outer-companions/code/toi-5232-neighbour-test/neighbour_controls.csv
      label: The same search on 130 stars with a neighbour 1.2 to 1.7 arcsec away
  data_inputs: "Gaia DR4 EpochAstrometryGoldenSample, nss_acceleration_astro and nss_resolved_pair"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-eccentric-warm-jupiter-outer-companions/code/toi-5232-neighbour-test/cuts.csv", "x": "cut_arcsec", "y": ["north_mas_yr2"], "err": "error"}
    mode: "scatter"
    x_label: "Scans removed if the neighbour is closer than (arcsec)"
    y_label: "Northward acceleration (mas per year squared)"
    series:
      - label: "Measured with the remaining scans"
        style: points
        points:
          [[0, 0.03259, 0.00562], [0.3, 0.03319, 0.00569], [0.5, 0.03325, 0.00574], [0.8, 0.0336, 0.00607], [1, 0.03302, 0.00617], [1.2, 0.03665, 0.00872]]
---

## What this adds

The parent survey found that TOI-5232 (Gaia DR4 2048174967505679488) passed its curvature test, then vetoed it as a 1.42" comoving pair. The pair is real, and Gaia DR4 itself lists the acceleration. This follow-up asks only whether the neighbour can cause the signal.

## Tests

- **Stray light.** Gaia measures along its scan direction, so the neighbour can only disturb passages where it falls close to the star along the scan. Removing those passages leaves the acceleration unchanged. With only the 30 passages more than 1.2" clear, it is still 0.037 ± 0.009 mas/yr² north.
- **Gravity.** At 885 au in projection, a 0.7 solar mass star pulls about 650 times too weakly. That mass is an assumption; no plausible mass closes the gap.
- **Other checks.** Gaia's two telescopes agree (cosine 0.99). The signal survives scan-angle terms, a jump at the December 2018 refocus (the gain drops from 35 to 15), and leaving out any one passage.
- **Similar stars.** Of 130 stars with a resolved neighbour 1.2 to 1.7" away, one shows an acceleration with a gain above 10 (it has 29). TOI-5232 has 35. Gain is twice the log-likelihood improvement, less a penalty for the extra parameters.

## What the companion could be

Orbits from 2 to 30 years with eccentricity up to 0.8 need at least 13.3 Jupiter masses at a chi-squared within 4 of the best fit (12.6 within 9). Longer orbits mean a heavier companion, so a brown dwarf or a small star is more likely than a giant planet. This is a candidate, not a confirmed companion.

## Limits

- The neighbour tests were chosen after TOI-5232 passed a search of 750 hot Jupiter hosts.
- The brightness of the neighbours in the 130-star sample was not matched to this one, which is 4.6 magnitudes fainter than TOI-5232.
- The mass range assumes the companion gives no light. If it does, it is heavier.
- The discovery paper (Schulte et al. 2024, arXiv:2401.05923) reports no velocity trend for TOI-5232. We did not fit those velocities. New ones spread over several years would be the decisive test.
