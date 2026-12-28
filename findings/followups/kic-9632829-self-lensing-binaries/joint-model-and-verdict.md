---
parent: kic-9632829-self-lensing-binaries
id: joint-model-and-verdict
title: "KIC 9632829 in the full joint model of Kawahara et al.: a 1.20 ± 0.10 Msun lens, most likely a massive white dwarf"
kind: follow-up
author: Tharindu Jayasinghe (@tjayasinghe)
date: 2026-12-27
summary: "Pulse, eclipse, Gaia spectra and Gaia positions fitted together with the DR4 self-lensing paper's own code. The companion is 1.20 ± 0.10 Msun and no eclipse is seen. A cool, massive white dwarf fits best. A light neutron star is not excluded."
reproduce:
  command: cd findings/followups/kic-9632829-self-lensing-binaries/code/joint-model-and-verdict && python3 audit.py data && python3 joint_model.py data && python3 summarise.py data && python3 star_age.py data && python3 make_figure.py
  files:
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/joint-model-and-verdict/joint_model.py
      label: Joint model, run with the authors' functions; lists every change from the paper
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/joint-model-and-verdict/summarise.py
      label: Posterior table, convergence, eclipse search and curves
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/joint-model-and-verdict/joint_results.json
      label: Results of the six fits
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/joint-model-and-verdict/star_age.py
      label: Isochrone fit of the visible star
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/joint-model-and-verdict/star_age.json
      label: Isochrone results
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/joint-model-and-verdict/audit.py
      label: Audit from raw data (all four stars), which also downloads the inputs
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/joint-model-and-verdict/audit_results.json
      label: Audit results
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/joint-model-and-verdict/make_figure.py
      label: Draws the figure
  data_inputs: "Kepler DR25 light curves and target pixels (MAST); Gaia DR4 epoch astrometry and RVS epoch spectra (ESA); code, white dwarf tracks and MIST grid from github.com/HajimeKawahara/GaiaTessSLB at commit 1224c75. The entry's own files were not used."
images:
  figure: findings/followups/kic-9632829-self-lensing-binaries/assets/joint-model-and-verdict/figure.webp
  figure_caption: "Joint fit of KIC 9632829. (a) Kepler pulse. (b) Half an orbit later, with the eclipse that a white dwarf at three temperatures would give on a circular orbit. (c) Gaia spectra. (d) Gaia positions along the orbit. Orange: median and 68% range of the adopted fit. (e) Companion mass; the dotted line is 1.37 Msun. (f) Published self-lensing binaries and Gaia's probable heavy white dwarfs (Yamaguchi et al. 2024); arrows mark lower limits."
evidence:
  - label: Companion mass, adopted fit
    value: "1.20 ± 0.10 Msun (95%: 1.02-1.40), 5% chance of more than 1.37"
  - label: Same fit with the paper's wider star priors
    value: "1.48 +0.25 -0.19 Msun, with 71% above 1.37, but the star comes out at 2.12 Rsun, too large for its brightness and distance"
  - label: Eclipse half an orbit after the pulse
    value: "none: flux change +9 ± 19 ppm; a white dwarf at 8,000 / 12,000 / 16,000 K would give -41 / -127 / -197 ppm"
  - label: White dwarf temperature, if it is one
    value: "below 7,900 K (90%) or 10,700 K (95%)"
  - label: Orbit
    value: "P = 20.76645 ± 0.00022 d, K = 54.5 ± 3.0 km/s, inclination 88.28 ± 0.13°"
---

## Findings

**Verdict: a strong self-lensing candidate with a compact companion of 1.20 ± 0.10 Msun, most likely a cool, massive white dwarf.** A neutron star is possible but not needed. The star stays a candidate until ground-based spectra show the orbit.

- **For a white dwarf:** 95% of the probability lies below the white dwarf limit of about 1.37 Msun. Gaia has already found probable white dwarfs this heavy in near-circular orbits of 18 to 49 d ([Yamaguchi et al. 2024](https://arxiv.org/abs/2309.15905)).
- **Why a neutron star stays open:** the lightest precisely measured one has 1.174 ± 0.004 Msun ([Martinez et al. 2015](https://arxiv.org/abs/1509.08805)). Mass alone cannot separate the two here, and the missing eclipse fits both a neutron star and a cold white dwarf.

### The joint model
I ran the published functions of [Kawahara et al. 2026](https://arxiv.org/abs/2612.16695) on this star. "Dark lens" means that the companion gives off no light. One orbit has to explain the pulse, the missing eclipse, 45 Gaia spectra and 736 Gaia CCD positions. As a check, the setup reproduces the likelihoods stored with the authors' own SLB6 fit.

| Fit | Companion (Msun) | 95% range | Star (Rsun) |
|---|---|---|---|
| **Dark lens, isochrone star (adopted)** | **1.20 ± 0.10** | 1.02-1.40 | 1.85 ± 0.06 |
| Dark lens, the paper's 15% star priors | 1.48 +0.25 -0.19 | 1.12-2.00 | 2.12 ± 0.17 |
| White dwarf, isochrone star | 1.21 +0.05 -0.08 | 1.04-1.29 | 1.82 +0.06 -0.05 |
| White dwarf, the paper's star priors | 1.23 +0.05 -0.09 | 1.03-1.30 | 1.90 +0.10 -0.11 |
| Adopted fit without Gaia positions | 1.15 ± 0.10 | 0.96-1.35 | 1.83 ± 0.06 |
| Adopted fit without Gaia spectra | 1.13 ± 0.12 | 0.91-1.38 | 1.81 ± 0.07 |

The white dwarf fits stop at 1.30 Msun, where the cooling tracks end.

**Why not 1.48?** The pulse height ties the companion's mass to the square of the star's radius. The paper's priors let the radius drift to 2.12 Rsun without asking whether such a star matches the observed brightness. At the same temperature it would have to lie at 1.64 kpc, while the fit itself gives 1.35 ± 0.04 kpc. The authors' isochrone tool, which does use brightness and distance, gives 1.78 ± 0.07 Rsun, 1.06 ± 0.06 Msun and an age near 10 Gyr. I adopt that star. The verdict does rest on this choice: with the wider priors, 71% of the probability would lie above 1.37 Msun.

**Changes from the paper:**
- Kepler's 29.4-min data and response replace TESS.
- All Gaia epoch velocities of this star are flagged invalid, so each visit enters through its spectrum.
- White dwarf fits also use the days on either side of half an orbit, because an eccentric orbit can shift the eclipse.
- White dwarf results come from reweighting the dark-lens draws. With the isochrone star only about 250 draws carry the weight, so its limits are rough.

All dark-lens chains converged (R-hat ≤ 1.014, no divergences).

### What the raw data say on their own
- Separate blind searches find 20.766 d in Kepler, 20.76 d in Gaia positions and 20.74 d in Gaia spectra.
- The pulse is present in all 17 Kepler quarters. The extra light lies 0.6 ± 0.3″ from the star, and the nearest Gaia neighbour is 13″ away.
- One in 20,000 random ephemerides matches the Gaia wobble as well as the Kepler one. None of 3,000 date shuffles matches the velocity signal.

### Loose ends
- **The Gaia wobble is 1.49 ± 0.23 times what the joint fit expects** (2.2σ). The velocities agree (1.08 ± 0.08). A heavier companion would close part of the gap.
- **Odd pulses are brighter than even ones,** 264 ± 18 against 185 ± 17 ppm (2.7σ). Lensing does not explain that.
- **A 3.5σ dip of 65 ± 19 ppm** sits 0.52 d after half an orbit. Noise reaches 3.0σ elsewhere in the orbit, and the Gaia data disfavour the eccentricity it needs, so I do not count it as an eclipse.
- **Eccentricity:** the fit gives e < 0.11 (95%), but the paper's bounds of ± 0.1 on each component partly set that limit.

### What would settle it
Two spectra near 27 January and 6 February 2027 should differ by about 109 km/s; the [earlier follow-up](https://skydex.org/kic-9632829-self-lensing-binaries) lists the exact windows and the previous Kepler DR25 detection of this signal. With this star, a semi-amplitude of 54 km/s means 1.20 Msun and 59 km/s means 1.37 Msun, so a precision of 1 km/s would tell whether the companion exceeds the white dwarf limit.

If confirmed, this would have the shortest period and the heaviest lens of the published self-lensing binaries that I found. [TIC 382044802](https://arxiv.org/abs/2612.16695) now holds both, at 21.7 d and 1.04 Msun.

The audit code also covers the other three stars of the entry. KIC 5015667 and KIC 2161250 are consistent with lensing; KIC 4751561 remains weak.

AI use: Claude (Anthropic) did the analysis, wrote the code and drafted this text.
