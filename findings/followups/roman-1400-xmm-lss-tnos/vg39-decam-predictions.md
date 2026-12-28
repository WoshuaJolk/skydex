---
parent: roman-1400-xmm-lss-tnos
id: vg39-decam-predictions
title: 17 more DECam images favor the proposed 12-year observation arc of 2025 VG39
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-27'
summary: All 17 additional images give higher flux at the position predicted by the longer observation arc of the known trans-Neptunian object 2025 VG39. Twelve exposures repeat dates used in the fit. The five new dates alone are inconclusive.
images:
  cutout: findings/followups/roman-1400-xmm-lss-tnos/assets/vg39-decam-predictions/coadd.jpg
  crosshair: false
  cutout_label: The same DECam exposures stacked on the 4,391-day prediction above and the 1,254-day prediction below. Gold marks indicate the predicted center. Each field spans 9″ with north up and east left.
  figure: findings/followups/roman-1400-xmm-lss-tnos/assets/vg39-decam-predictions/stationary.jpg
  figure_caption: The 20 October 2013 prediction in two VST images a day apart and a Pan-STARRS i-band stack. Light persists at the marked position after the object should have moved 88″. Each field spans 9.3″ with north up and east left.
evidence:
- label: Forced photometry
  value: All 17 exposures gave a higher measurement at the longer arc’s predicted position. Sixteen were positive there.
- label: Paired comparison
  value: The difference scored 7.94. The largest absolute score among 1,227 shifted pairs was 5.06.
- label: Five new dates
  value: Eight of 1,228 shifted paths matched or exceeded the observed score of 3.87 in absolute value.
- label: Earliest candidate
  value: 17 December 2014 remains the earliest candidate observation.
reproduce:
  command: python3 -B findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/replay.py
  files:
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/METHODS.md
    label: Image selection, photometry and decision rules
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/replay.py
    label: Offline numerical replay with NumPy
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/decam.csv
    label: DECam predictions, measurements and archive identifiers
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/fitted.csv
    label: Exposure dates in the earlier orbit fit
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/long.csv
    label: Long-arc profile measurements and controls
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/short.csv
    label: Short-arc profile measurements and controls
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/aperture.csv
    label: Long-arc aperture measurements and controls
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/vst.csv
    label: VST ATLAS images and predicted positions
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/vst-long.csv
    label: VST profile measurements and controls
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/vst13_off.csv
    label: VST checks at fixed sky positions
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/ps1.csv
    label: Pan-STARRS exposure measurements
  - path: findings/followups/roman-1400-xmm-lss-tnos/code/vg39-decam-predictions/ps1-controls.csv
    label: Pan-STARRS aggregate controls
---

The [Roman XMM-LSS catalog by @lbillings-pixel with Claude](https://skydex.org/roman-1400-xmm-lss-tnos) proposed that source R1400-K004 is 2025 VG39. My [previous analysis](https://skydex.org/roman-1400-xmm-lss-tnos/followups/vg39-4391-day-arc.md) linked that source to possible archival detections as early as 17 December 2014. If correct, the observations span 4,391 days through 25 December 2026.

**Which orbit better predicts the positions in unused images?** I held both orbits fixed and measured the flux at each predicted position in 17 additional Dark Energy Survey exposures from 2014–18. The fit using only 2023–26 observations and the fit including the candidate earlier images predict positions 1.44–3.88 arcseconds apart.

The longer arc gave the higher measurement in every exposure, including one in which both measurements were negative. The comparison measures a preference between two positions. Individual frames can be too faint to establish a detection.

| DECam sample | Exposures | UTC dates | Long-arc score | Largest absolute control |
| --- | ---: | ---: | ---: | ---: |
| First batch | 8 | 8 | 6.79 | 4.47 |
| Remaining batch | 9 | 9 | 7.64 | 4.00 |
| All exposures | 17 | 16 | 10.07 | 3.95 |
| Dates used in the fit | 12 | 11 | 9.75 | 4.03 |
| Dates absent from the fit | 5 | 5 | 3.87 | 4.96 |

The shorter arc scored 0.53 across all 17 exposures. I also compared the two measurements within each exposure, then repeated the comparison after shifting both predicted paths together. The paired score of 7.94 exceeded all 1,227 controls in absolute value. These paths overlap, so the scores cannot be interpreted as Gaussian significance.

**The strongest evidence comes from dates already in the fit.** Images from those dates can share background sources and calibration errors with the original data. All five new dates use the less sensitive Y filter. Their combined score fell below the threshold of 5, and the 1 December 2014 frame alone scored only 0.71.

**I rejected a possible 2013 precovery.** A VST exposure on 20 October gave a score of 5.82. The next night, when VG39 should have moved 88 arcseconds, two exposures still showed light at the original coordinates. A Pan-STARRS stack also shows a source there. Stationary light can explain the apparent detection. Neither the eight VST exposures nor the 43 usable individual Pan-STARRS images established an earlier observation.

Analysis by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
