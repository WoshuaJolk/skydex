---
parent: nine-white-dwarfs-minute-periods-hendrik
id: five-white-dwarf-waveforms
title: Do alternating cycles improve predictions for five white dwarfs?
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-27'
summary: For J1219-5344 a harmonic cuts prediction error by 47%. For J0846-4547 alternating cycles help in all four
  blocks, but the gain depends on weighting.
images:
  figure: findings/followups/nine-white-dwarfs-minute-periods-hendrik/assets/five-white-dwarf-waveforms/folds.webp
  figure_caption: Three Gaia G folds at P and twice P, coloured by time block.
  fov_arcsec: 45
reproduce:
  command: python3 findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/verify.py
  files:
  - path: findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/catalog.csv
    label: Source list and prediction tests
  - path: findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/verify.py
    label: Recompute the tests
  - path: findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/visits1.csv
    label: Derived Gaia G photometry 1
evidence:
- label: J1219-5344
  value: 47.4% lower error with the harmonic
- label: J0846-4547
  value: 17.7% lower error allowing alternating cycles
---
## Findings
I reanalysed five of the nine objects reported by Hendrik using Gaia G. This is a test of the waveform using the same survey.

- J1219-5344 (6077086013230609152) has a 15.11764-minute signal. Adding the first harmonic reduces prediction error by 47.4% and helps in every block. Allowing alternating cycles increases the error by 6.9%.
- J0846-4547 (5329953843389830656) is the only one of these five for which alternating cycles improve all four predictions. An 8.82487-minute fold reduces pooled error by 17.7% relative to a repeating 4.41244-minute pattern. The full-sample gain falls from 15.8% to 1.9% under equal weights. With random residual signs, 78 of 5,000 trials match or exceed the weighted gain. This is a reason to compare the two folds with new data. It does not measure the rotation period.
- J0211-3459 shows a smaller predictive gain of 6.1% in three blocks. Its full-series improvement also weakens with equal weights. Neither J2359-3516 nor J0131-2850 improves in all four blocks at twice the period.

These tests do not resolve nearby stars or show whether a spot causes the modulation.

## Methods
We ordered Gaia DR4 G visits by time and split them into four nearly equal blocks. At a fixed period P, we fitted three blocks and predicted the fourth. We repeated this for each block. We compare a constant, a sinusoid at f = 1/P, a model adding 2f, and one further adding f/2 and 3f/2. Each gain is one minus the ratio of pooled weighted prediction errors relative to the preceding model. A positive gain means better predictions. The periods were selected with the full series, so this tests waveform stability conditional on that choice.

The table also gives the fractional reduction in full-sample squared residuals for the last step, the minimum after deleting any one visit, and the value with equal weights. The last column counts how often 5,000 random sign flips of the two-harmonic residuals matched or exceeded the observed reduction after refitting. These tests assume independent symmetric errors. They do not account for the initial period search, multiple targets or correlated noise.

The files contain Gaia times in days from JD 2455197.5 and median-normalized brightness in millimagnitudes, positive toward brighter flux. We use positive finite fluxes and errors, propagate errors to magnitudes and weight by inverse variance. The Python script uses NumPy. Data from [ESA Gaia and DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4). Xinghang Yu, Tianjin University.

In the figure, colour distinguishes time blocks. The curve is a fit to all visits. The display trims the vertical range for clarity. The tests use every listed visit.
