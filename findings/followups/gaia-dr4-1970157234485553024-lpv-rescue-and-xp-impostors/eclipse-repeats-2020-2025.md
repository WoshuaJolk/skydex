---
parent: gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors
id: eclipse-repeats-2020-2025
title: "G1970's dip came back in 2020 and 2025, when Gaia's orbit puts the partner behind the red giant"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "ZTF and ASAS-SN show this giant fading for about 29 days in May 2020 and September 2025 (7% in green), when Gaia's orbit puts its partner behind it. So light comes from the partner's place. A pair of F stars fits the green light, but not all the light that Gaia saw lost in 2015."
evidence:
  - label: Light lost in green (ZTF g)
    value: "0.079 ± 0.008 mag in 2020, 0.084 ± 0.010 in 2025; other methods give 0.06 to 0.09"
  - label: Same dates in ASAS-SN g
    value: "0.048 ± 0.009 and 0.070 ± 0.006 mag (neighbours blend in and dilute it)"
  - label: Length, half depth to half depth
    value: "29.0 ± 0.8 days"
  - label: Middles
    value: "27 May 2020 (MJD 58996.5 ± 0.7) and 23 September 2025 (MJD 60941.5 ± 0.4)"
  - label: Period from the two eclipses
    value: "972.5 ± 0.4 days (972.8 ± 0.3 in a second fit)"
  - label: Next eclipse
    value: "middle 22 or 23 May 2028, half hidden from about 8 May to 6 June"
images:
  figure: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/assets/eclipse-repeats-2020-2025/figure.webp
  figure_caption: "Top: brightness around the two dates, one point a night, with the fitted eclipse shapes. Bottom: how much fainter each 20-day window is than the weeks around it, for every date of both surveys."
reproduce:
  command: "cd findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/ && uv run --with numpy,pandas,scipy python eclipse.py"
  files:
    - path: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/README.md
      label: What each file is
    - path: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/eclipse.py
      label: Prints the measured numbers
    - path: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/config.json
      label: Windows and grids used
    - path: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/results.json
      label: Those numbers
    - path: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/lightcurve.csv
      label: ZTF and ASAS-SN points of the star
    - path: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/comparison.csv
      label: Nightly ZTF values of 14 comparison stars and two neighbours
    - path: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/gaia.csv
      label: Gaia DR4 brightness, visit by visit
    - path: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/velocities.csv
      label: Gaia DR4 velocities, visit by visit
    - path: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/orbit.csv
      label: Gaia DR4 orbit
    - path: findings/followups/gaia-dr4-1970157234485553024-lpv-rescue-and-xp-impostors/code/eclipse-repeats-2020-2025/make_figure.py
      label: Draws the figure
  data_inputs: "ZTF g light curves (SNAD mirror), ASAS-SN Sky Patrol V3 (release 85548276addd484b), Gaia DR4 epoch photometry, epoch velocities and nss_two_body_orbit"
---

## Findings
River Baig's parent entry found this giant, called G1970 for short, and its single dip (Gaia, 7 February 2015). It left grazing eclipses, pulsation and a close pair of ordinary stars open. In older survey data **the dip came back twice.**

- **Right dates.** Gaia's velocities alone put the partner behind the giant on 24 May 2020 (± 2 days) and 18 September 2025 (± 6 days). The fades are centred 3 and 5 days later.
- **No other date is as deep.** These are the two deepest 20-day windows of both surveys: 0.075 and 0.074 mag in ZTF g (next: 0.047), 0.078 and 0.062 in ASAS-SN g (next: 0.034).
- **The partner is behind.** Gaia's velocities, taken from 2015 to January 2020, rise at this point of the orbit: the giant is being pulled away from us, so the partner lies beyond it.

So the partner is not simply dark: something at its place gives about 7% of the green light. Baig's pair of F stars, 1.33 to 1.35 Suns each, would give 6 to 8% (converted from the entry's 1.6% in Gaia's wide G band).

## Ruled out
| Could it be | Result |
| --- | --- |
| A dark body or dust crossing in front | Wrong side of the orbit. With the partner in front (2018, 2023, 2026) it was at most 0.010 mag fainter. October 2015 has only nine nights (ASAS-SN V), 0.01 to 0.03 mag faint; later passages do not repeat it |
| A neighbour star or a survey fault | 14 comparison stars and the neighbours at 6 and 19 arcsec changed by at most 0.014 mag in ZTF |

## Limits
- **What shines is not identified.** Gaia's 2015 dip is too deep for an F pair alone: 0.048 mag in G, 0.093 in blue and 0.036 in red, against about 0.018, 0.047 and 0.010. A 0.03 mag fade of the giant itself would about close the gap, but it was that faint on only 4 of Gaia's 96 other visits. A single cooler star with another body, or glowing gas, stays possible.
- **A compact object is not excluded,** only one that gives no light and has no shining company.
- The 2015 dip and a weak fade in ASAS-SN V (autumn 2017) fit the same clock; alone they prove little. January 2023 has too few nights.

**Next test:** the spectra that Baig proposes for 2027. Both of Baig's dates in May 2028 (17 and 27 to 28) fall inside the next eclipse.

## Already known
The star, its orbit, the 2015 dip and the F-pair option: River Baig. Wentao Li's test for light in 204 heavy pairs lists the star without a flag. Eclipses on dates from Gaia's orbits: Jack Wallner and Snowstar38, whose tables do not list it. We found no report of a repeat in Skydex, GitHub, ADS, arXiv, the SCI archive (ag8), VSX, the ASAS-SN variable-star catalogue or our index of Zenodo (28 December 2026). SIMBAD's Harvard mirror listed nothing within 72 arcsec in one search, then stopped answering, so this is not confirmed.

Measured by Haden Wasserbaech, working with Claude AI agents; a separate agent, not told the result, found the same two fades with its own code. Data: ZTF (Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation) through the SNAD viewer (Malanchev et al. 2023); ASAS-SN (Shappee et al., in prep.; Kochanek et al. 2017; Shappee et al. 2014), supported by the Gordon and Betty Moore Foundation (GBMF5490, GBMF10501), the Alfred P. Sloan Foundation (G-2021-14192, G-2026-79678) and the U.S. National Science Foundation (AST-2407205); ESA Gaia, processed by the Gaia DPAC (CC BY-NC 3.0 IGO).
