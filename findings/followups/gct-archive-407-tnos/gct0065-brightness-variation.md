---
parent: gct-archive-407-tnos
id: gct0065-brightness-variation
title: GCT0065 changes brightness by 0.3 to 0.4 magnitudes within three hours, in 2014 and again in 2021
kind: follow-up
author: Simonluca Landi (@simonlucalandi)
date: '2026-12-27'
summary: DECam images show GCT0065 brightening by 0.42 mag in 1.7 hours in May 2014 and fading by 0.34 mag in 3.0 hours in June 2021. Nearby static sources stay constant. The rotation period is not determined.
evidence:
  - label: 4 May 2014
    value: VR 22.90 to 22.48 in 1.7 hours, a change of 0.42 ± 0.07 mag
  - label: 6 June 2021
    value: VR 22.55 to 22.89 in 3.0 hours, a change of 0.34 ± 0.05 mag
  - label: Injected moving sources of constant brightness
    value: 0 of 600 change as much as GCT0065 in the 2014 pair, and 0 of 600 in the 2021 pair
  - label: Static sources of mag 21 to 23 within 3 arcmin
    value: median change below 0.02 mag and robust scatter of 0.035 mag in both pairs
  - label: Period
    value: not determined; fits from 4.6 to 24.9 hours remain acceptable in a search from 2.5 to 48 hours
images:
  figure: findings/followups/gct-archive-407-tnos/assets/gct0065-brightness-variation/lightcurve.webp
  figure_caption: Top, the three nights with several precise exposures. Bottom, lowest chi-squared near each trial period. Many periods remain acceptable.
reproduce:
  command: python3 findings/followups/gct-archive-407-tnos/code/gct0065-brightness-variation/period_scan.py
  data_inputs: Public DECam images from the NOIRLab archive and Gaia DR3 stars. The script reads the measured light curve in lightcurve.csv.
  files:
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-brightness-variation/lightcurve.csv
      label: All 47 measurements, including the 14 not used and why
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-brightness-variation/period_scan.py
      label: Period scan
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-brightness-variation/chi2_envelope.csv
      label: Lowest chi-squared against period
---

### Plain-language summary

GCT0065, a Kuiper belt object about 38 au from Earth, changes brightness by a third or more within a few hours. It is probably rotating, but its rotation period and shape are still unknown.

### The object

Gioele Cerati published GCT0065 with positions from 2014 to 2023 ([arXiv:2611.14330](https://arxiv.org/abs/2611.14330)). Federico Giorgi lists it as NSC0521 ([Zenodo](https://doi.org/10.5281/zenodo.25157200)), and Rubin observed it in 2025 as RL00jqx. I found it independently in DECam images, but later, and claim no discovery. I found no earlier report of its variability in Cerati's paper, Giorgi's table notes or the Skydex entries. I could not read Giorgi's preprint.

### Measurements

I measured 47 public DECam exposures from 2014 to 2021, with apertures scaled to the seeing. Each image was calibrated on 48 to 216 Gaia stars on the same sensor. The analysis uses 33 exposures, all in the VR filter. The table gives those with formal errors below 0.06 mag.

| Night (UTC) | Time | VR mag |
|---|---|---|
| 30 April 2014 | 05:28, 06:20, 07:11 | 22.49, 22.48, 22.38 |
| 4 May 2014 | 05:34, 06:25, 07:15 | 22.90, 22.59, 22.48 |
| 7 March 2016 | 09:08, 09:11 | 22.84, 22.81 |
| 6 June 2021 | 01:41, 04:40 | 22.55, 22.89 |

The change on 30 April 2014 is not significant. The 4 May 2014 change drew my attention to this object. The 2021 pair was measured afterwards, as a check.

### Could the change be false?

- **Measurement error:** I added 600 artificial sources to each pair of images. They had constant brightness, close to that of GCT0065, moved as it does, and were measured in the same way. None changed as much as GCT0065. The largest changes were 0.33 mag in 2014 and 0.25 mag in 2021. Their scatter, 0.07 and 0.05 mag, is the error I quote. The trailing of up to 0.4 arcsec within an exposure was not simulated.
- **Aperture:** a larger aperture gives 0.42 and 0.33 mag. It is noisier: 4 and 8 of the 600 artificial sources change that much.
- **Fixed sources under the object:** in the other exposures of the same night, the largest flux measured at any of its positions is 12 ± 3% of its own.
- **Sky transparency:** the first 2021 exposure recorded about 0.3 mag less light per second, possibly because of thin cloud. The Gaia stars correct for this. The pipeline zero points also give a dimming of 0.33 mag.

Two other reductions use the same 2021 images, so they are not independent observations:

- **Wentao Li:** the [published fluxes](https://skydex.org/gct-archive-407-tnos/followups/gct0065-panstarrs.md) are 7327.6 and 6450.7. With the change of 0.146 mag in my star zero points, they give a dimming of 0.28 mag.
- **Cerati:** the magnitudes are 23.00 and 22.92, with errors of 0.15 each. They show no dimming, and differ from my result by about two standard deviations. I do not know the reason.

### What it means

- **Supported:** the brightness changes within hours, in 2014 and in 2021.
- **Possible causes:** an elongated body, bright and dark areas on its surface, or two bodies passing in front of each other. These data cannot tell them apart.
- **Range:** after correction for distance and phase angle, the precise points span about 0.53 mag. If shape alone caused this, and the body were seen from its equator, one axis would be at least about 1.6 times another. This is an illustration, not a measurement. A contact binary is neither shown nor excluded.
- **Period:** unknown. A sinusoid fits with single-peaked periods between 4.6 and 24.9 hours, and an elongated body would rotate in twice that time. The search covered 2.5 to 48 hours, with a phase slope of 0.15 mag per degree. "Acceptable" means within 9 of the best chi-squared. This is an exploratory cut, not a confidence interval.

A dense series on consecutive nights with a 2 to 4 m telescope is the next step.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the draft.
