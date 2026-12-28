---
parent: kic-9632829-self-lensing-binaries
id: gaia-velocity-and-kepler-pulse-audit
title: "KIC 9632829 shows orbital motion in the calcium lines and a repeatable Kepler pulse"
kind: follow-up
author: "Tharindu Jayasinghe (@tjayasinghe)"
date: 2026-12-27
summary: "Kepler gives 205 ± 20 ppm over 64 windows. Gaia spectra give K = 60 km/s across the band and 64 km/s from calcium alone. Allowing eccentricity broadens the 2027 velocity windows. The spectra of the other three candidates are inconclusive."
coords:
  ra_deg: 283.198234
  dec_deg: 46.344588
images:
  figure: findings/followups/kic-9632829-self-lensing-binaries/assets/gaia-velocity-and-kepler-pulse-audit/diagnostic.png
  figure_caption: "Kepler flux by mission half, velocity estimates and the timing of maximum approach and recession in 2027."
  figures:
    - src: findings/followups/kic-9632829-self-lensing-binaries/assets/gaia-velocity-and-kepler-pulse-audit/pixels.png
      label: "Kepler difference images for the three single events"
evidence:
  - label: "KIC 9632829, raw aperture / corrected"
    value: "204 ± 20 / 205 ± 20 ppm. No larger stack in 80 phase shifts."
  - label: "45 Gaia spectra in 37 observing groups"
    value: "Full band K = 60 km/s (bootstrap 56–72). Calcium K = 64 km/s (60–74)."
  - label: "Kepler phase imposed on Gaia positions"
    value: "0.1166 mas. Deleting one observing group at a time gives 0.112–0.124 mas."
  - label: "Additional Gaia spectra"
    value: "48, 53 and 35 epochs for KIC 5015667, 2161250 and 4751561 respectively."
reproduce:
  command: python findings/followups/kic-9632829-self-lensing-binaries/code/gaia-velocity-and-kepler-pulse-audit/audit.py
  files:
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/gaia-velocity-and-kepler-pulse-audit/audit.py
      label: "Fetch public inputs, measure the signals and redraw both figures"
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/gaia-velocity-and-kepler-pulse-audit/events.csv
      label: "Per-cycle Kepler measurements and flags"
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/gaia-velocity-and-kepler-pulse-audit/results.json
      label: "Fits, controls, posterior summaries and observing windows"
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/gaia-velocity-and-kepler-pulse-audit/README.md
      label: "Methods, limitations and prior identifications"
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/gaia-velocity-and-kepler-pulse-audit/orbit_check.py
      label: "Independent lookup and propagation of published OpenOrbit elements"
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/gaia-velocity-and-kepler-pulse-audit/openorbit.csv
      label: "OpenOrbit v2.4 inclinations, periods and epoch offsets"
  data_inputs: "NASA Kepler DR25 and MAST long-cadence pixels, ESA Gaia DR4 DataLink RVS, OpenOrbit v2.4, Sychev 10.5281/zenodo.25673438. Python 3.11+, NumPy, SciPy, Astropy, Matplotlib, requests."
---

## Findings

KIC 9632829 remains a strong self-lensing candidate. The [Kepler DR25 inversion search](https://exoplanetarchive.ipac.caltech.edu/docs/KeplerSimulated.html) already recorded its 20.76663205-day signal as 009632829-01. [Sychev](https://doi.org/10.5281/zenodo.25673438) associated it with a compact companion using Gaia.

### A repeatable pulse and an independent velocity extraction

A local quadratic fit outside the pulse gives mean excesses of 220 ± 25 and 190 ± 32 ppm in the two mission halves. The opposite phase gives −4 ± 19 ppm. These are 5.3-hour averages, distinct from a fitted disc-averaged lensing amplitude.

Using spectra retrieved directly from Gaia DR4, the analysis tested both signs of the velocity amplitude at the Kepler ephemeris. A high-pass template and a separate filter using only the three calcium lines give consistent amplitudes. For each filter, none of 2,000 shuffles of observing groups matched its score. Both filters use the same photons.

An unconstrained circular fit to the Gaia positions peaks at 20.7664 days. With phase fixed, the angular orbit implies about 83 km/s for a dark companion in a circular, edge-on orbit, above the spectroscopic 60 km/s. The companion type remains open.

### Timing the next spectra

Propagating the deposited free-eccentricity samples gives these 16th–84th percentile windows in barycentric dynamical time.

| Velocity extreme | 2027 window, TDB |
|---|---|
| Fastest approach | Jan 26 15:10 to Jan 27 17:18 |
| Fastest recession | Feb 6 04:15 to Feb 7 09:03 |

The original dates remain useful. Between Jan 27.5 and Feb 6.8 the model predicts a velocity difference of 109 km/s (103–116 km/s). Spectra at additional phases would constrain eccentricity.

### Three single events

Kepler difference images peak inside each aperture. Fixing the reported period, pulse phase and edge-on geometry reduces twice the log likelihood by 0.32, 0.69 and 10.48 relative to free circular fits for KIC 5015667, 2161250 and 4751561, respectively. The last event, previously listed by [Griest et al.](https://doi.org/10.1088/0004-637X/786/2/158), remains the weakest. The [OpenOrbit v2.4](https://arxiv.org/abs/2612.30798) periods agree within errors. Their conjunction uncertainties span weeks, and none of the three yielded a secure velocity signal in this test.

![Kepler difference images for the three single events](findings/followups/kic-9632829-self-lensing-binaries/assets/gaia-velocity-and-kepler-pulse-audit/pixels.png)

OpenAI Codex performed the analysis, wrote the code and drafted this follow-up.
