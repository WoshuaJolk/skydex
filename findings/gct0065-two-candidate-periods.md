---
id: gct0065-two-candidate-periods
name: GCT0065 (RL00jqx)
short_description: "GCT0065 (RL00jqx): a Kuiper belt object that brightens and fades every few hours, with two likely periods"
claim: "The trans-Neptunian candidate GCT0065 varies by about 0.45 mag peak to peak. In a sinusoidal search from 2.5 to 48 hours, two periods lead: 4.841 and 6.097 hours. The data do not decide between them."
claim_type: characterization
status: candidate
kind: trans-neptunian-object-light-curve
uat:
  - Trans-Neptunian objects
moving: true
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-27"
viewer: figure
coords:
  ra_deg: 232.144846
  dec_deg: -19.066388
  epoch_mjd: 59371.070255
identifiers:
  - "GCT0065"
  - "NSC0521"
  - "RL00jqx"
images:
  fov_arcsec: 36
  scale_label: '36" across, north up, east left. Same brightness scale in both images'
  cutouts:
  - src: findings/assets/gct0065-two-candidate-periods/2021_1.webp
    label: "2021-06-06 · 01:41 UTC · DECam VR · mag 22.55. The two small dots to the right are cosmic rays"
    crosshair: [0.380, 0.527]
  - src: findings/assets/gct0065-two-candidate-periods/2021_2.webp
    label: "2021-06-06 · 04:40 UTC · DECam VR · mag 22.89, fainter"
    crosshair: [0.620, 0.473]
  figure: findings/assets/gct0065-two-candidate-periods/folded.webp
  figure_caption: "All 82 measurements folded on the two leading periods. Both fit almost equally well."
summary_rows:
  - label: leading periods
    value: "4.841 h or 6.097 h"
    dim: "single-peaked light curve · chi-squared 84.3 and 86.2 for 71 degrees of freedom"
  - label: rotation
    value: "the same, or 9.68 h or 12.19 h"
    dim: "doubled if the body is elongated and shows two peaks per turn"
  - label: amplitude
    value: "about 0.45 mag, peak to peak"
    dim: "from the sinusoidal fits"
  - label: data
    value: "72 DECam and 10 Rubin measurements"
    dim: "2014 to 2025"
reproduce:
  command: "python3 findings/code/gct0065-two-candidate-periods/two_periods.py"
  files:
    - path: findings/code/gct0065-two-candidate-periods/measurements.csv
      label: "The 82 measurements used"
    - path: findings/code/gct0065-two-candidate-periods/two_periods.py
      label: "Period search. Add simulate, null or years for the other tests"
  repo: null
  data_inputs: "Public DECam images from the NOIRLab archive, Gaia DR3 stars, and Rubin magnitudes from the MPC Isolated Tracklet File"
credit:
  observed_by: "Observers of the public DECam programmes, and the Vera C. Rubin Observatory"
  measured_by: "Simonluca Landi, with Claude Code (Anthropic). Rubin magnitudes as published"
  found_by: "The object was published by Gioele Cerati (GCT0065) and Federico Giorgi (NSC0521), and observed by Rubin (RL00jqx)"
data:
  survey: "DECam archival images and Rubin"
  release: "Public archive images and MPC Isolated Tracklet File"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources:
    - "Cerati, arXiv:2611.14330v6"
    - "Giorgi, table notes of doi:10.5281/zenodo.25157200"
    - "Skydex entries and follow-ups"
  result: "No earlier report of a period or of variability found, apart from my follow-up of the same day. Giorgi's preprint could not be read."
reported_to: "not applicable: no new astrometry"
---

## Plain-language summary

GCT0065, an icy body beyond Neptune, brightens and fades every few hours, probably because it rotates. The strongest candidates for the repeat time are 4.84 and 6.10 hours. Other values remain possible, and more data are needed.

## Introduction

I do not claim the discovery of this object: Gioele Cerati and Federico Giorgi published it first. My [follow-up](https://skydex.org/gct-archive-407-tnos#followup-gct0065-brightness-variation) showed that its brightness changes within hours, but left the period open.

## Methods

I measured GCT0065 against Gaia stars on the same sensor in public DECam images, and kept 72 measurements in five filters. I excluded those with a formal error above 0.30 mag, a position off by more than 3 pixels, or a Gaia star within 4 arcsec. Each image needed at least 20 reference stars. I added ten published Rubin magnitudes. Their errors were not available to me, so I assumed 0.07 mag (0.12 in g).

All values were corrected for distance, light travel time and phase angle (0.15 mag per degree). I fitted a sinusoid at each period from 2.5 to 48 hours, with a free offset for each telescope and filter and 0.05 mag added in quadrature to every error.

## Results

| Period (h) | Cycles per day | Chi-squared, all data | DECam only | Larger aperture |
|---|---|---|---|---|
| 4.841 | 4.957632 | 84.3 | 70.2 | 98.3 |
| 6.097 | 3.936280 | 86.2 | 78.2 | 103.1 |
| next best | | 96.8 (10.85 h) | 86.6 (6.96 h) | 105.5 (17.09 h) |

Constant brightness gives 172.6. Use the frequencies to reproduce the fits: over eleven years, the rounded periods are not precise enough. The two leading periods differ by about one cycle per day, a common ambiguity when an object is observed at similar hours on different nights.

Two tests used artificial data with the same dates:

- **No period:** I flipped the sign of the residuals at random, night by night, in 999 trials. None improved on a constant as much as the real data (88.3), but 5% exceeded 77.7. The full search alone can therefore produce large improvements.
- **Known period:** I made 600 sinusoids with 1 to 9.5 cycles per day, 0.3 to 0.6 mag peak to peak, and noise 1.12 times the adopted errors. In 32 cases the second period was within 4 of the best chi-squared and the third more than 7 away, as here. The true period was one of the first two in 29 of them, and the first in 20.

## Discussion

- **Not decided:** DECam alone prefers 4.841 hours, and adding Rubin almost removes that preference.
- **Sensitive to single years:** without 2015, neither period is among the best three (6.46 hours leads). Without 2021, 10.85 hours leads. Without 2014, 8.56 hours is almost level with 4.841. Without 2017 or 2022, the two leaders swap.
- **Limits:** the 29 of 32 is not the probability that one of these periods is right. It holds only for sinusoids with the assumed errors. With a more complex shape (two harmonics), 8.42 and 21.69 hours come within 7 of the best chi-squared. With a phase slope of 0.05, the third period (10.81 hours) also comes within 7.
- **Shape:** an elongated body, surface patches or a close pair could all cause this variation. These data cannot tell them apart.
- **Next test:** six or more hours of continuous imaging on one night, with a 2 to 4 m telescope, repeated on the next night.

The first 2021 image also shows two small dots to the right of GCT0065. They are cosmic-ray hits on the detector: in the raw image they cover one to three pixels, while stars and GCT0065 are spread over about three pixels in width. They look round only because the published image is smoothed. They are more than 50 pixels away and do not affect the brightness of GCT0065.

Measurements and text by Simonluca Landi, with AI assistance from Claude Code (Anthropic). A second AI system, Codex (OpenAI), reviewed the draft.

## Names and citation
Names: GCT0065, NSC0521, RL00jqx.

To cite this entry: Landi, S. (2026), "GCT0065 (RL00jqx): a Kuiper belt object that brightens and fades every few hours, with two likely periods", Skydex, https://skydex.org/gct0065-two-candidate-periods

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.

## Corrections

- 2026-12-27: added a note on two cosmic-ray hits in the first 2021 image. No measurement changed.
