---
parent: nine-white-dwarfs-minute-periods-hendrik
id: five-white-dwarf-waveforms
title: 5 white dwarf candidates with cycles from 4.41 to 51.96 min
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-27'
summary: J1219-5344 has a distinctly non-sinusoidal 15.12-minute waveform. In J0846-4547, successive 4.41-minute cycles may differ in brightness.
images:
  figure: findings/followups/nine-white-dwarfs-minute-periods-hendrik/assets/five-white-dwarf-waveforms/folds.webp
  figure_caption: Three Gaia G folds at P and twice P, coloured by time block.
  fov_arcsec: 45
reproduce:
  command: python3 findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/verify.py
  files:
  - path: findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/periods.json
    label: Gaia DR4 source IDs, periods in seconds and minutes, amplitudes and fit statistics
  - path: findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/catalog.csv
    label: Source list and prediction tests
  - path: findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/verify.py
    label: Recompute the tests
  - path: findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/visits1.csv
    label: Derived Gaia G photometry 1
evidence:
- label: J1219-5344
  value: 15.12 min, 47.4% lower error with a harmonic
- label: J0846-4547
  value: 4.41 or 8.82 min, sensitive to weighting
- label: J2359-3516
  value: 0.290 mag peak to peak at 51.96 min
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

## Gaia DR4 periods by source

[Period index (JSON)](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/periods.json) and [full measurements (CSV)](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/nine-white-dwarfs-minute-periods-hendrik/code/five-white-dwarf-waveforms/catalog.csv) include positions, visit counts, time spans, fitted amplitudes and phase shifts. The index includes prediction gains at P, with a harmonic and at twice P. The digits reproduce the folds. They do not specify the period uncertainties.

The longer fold tests whether successive cycles differ. It does not establish an orbital period.

|Source|P (min)|P (s)|Peak to peak (mmag)|2P (min)|
|---|---:|---:|---:|---:|
|Gaia DR4 5329953843389830656|4.4124365554|264.746193324|95.23|8.8248731108|
|Gaia DR4 4968502108854445568|4.413957551|264.83745306|50.07|8.827915102|
|Gaia DR4 6077086013230609152|15.1176401492|907.058408952|32.72|30.2352802984|
|Gaia DR4 5035191303009834368|22.4139685698|1344.838114188|45.72|44.8279371396|
|Gaia DR4 2312625110467381504|51.963026754|3117.78160524|289.63|103.926053508|
