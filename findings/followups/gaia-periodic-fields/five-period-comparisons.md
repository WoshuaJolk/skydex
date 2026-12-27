---
parent: gaia-periodic-fields
id: five-period-comparisons
title: 5 Gaia variables with cycles from 21.92 to 93.47 min
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-27'
summary: The 21.92-minute source varies by 0.201 mag peak to peak. The binary CGMW 4-1723 shows a more complex waveform at 93.47 minutes.
images:
  figure: findings/followups/gaia-periodic-fields/assets/five-period-comparisons/folds.webp
  figure_caption: Gaia G at the listed periods and twice those periods, coloured by time block.
  fov_arcsec: 45
reproduce:
  command: python3 findings/followups/gaia-periodic-fields/code/five-period-comparisons/verify.py
  files:
  - path: findings/followups/gaia-periodic-fields/code/five-period-comparisons/periods.json
    label: Gaia DR4 source IDs, periods in seconds and minutes, amplitudes and fit statistics
  - path: findings/followups/gaia-periodic-fields/code/five-period-comparisons/catalog.csv
    label: Source list and prediction tests
  - path: findings/followups/gaia-periodic-fields/code/five-period-comparisons/verify.py
    label: Recompute the tests
  - path: findings/followups/gaia-periodic-fields/code/five-period-comparisons/visits1.csv
    label: Derived Gaia G photometry 1
evidence:
- label: Gaia DR4 1906064017330814720
  value: 0.201 mag peak to peak at 21.92 min
- label: CGMW 4-1723
  value: 93.47 min, 22.2% lower error with a harmonic
- label: Gaia DR4 5931797611893946880
  value: 71.57 min predicts as well as 143.14 min
---
## Findings
This adds working light curves and block-level tests for five rows of our comparison table. All five predict each block better than a constant at the adopted period. They have different prior records.

- [Flanagan's Zenodo report](https://doi.org/10.5281/zenodo.25239601) already identifies the 21.92-minute period of Gaia DR4 1906064017330814720. We recover a fitted amplitude of 201 millimagnitudes peak to peak in 134 visits. A harmonic increases the prediction error.
- The known binary CGMW 4-1723 (4048647245087934336) is listed in the [planetary nebula sample](https://skydex.org/gaia-dr4-ztf-pn-binary-central-stars). Adding a harmonic at the 93.47-minute fold reduces prediction error by 22.2%.
- Gaia DR4 5369167895531930368, 5931797611893946880 and 6689831375098568448 occur in the [hot subdwarf search](https://skydex.org/hot-subdwarf-binary-candidates-gaia-dr4-ztf) TESS test tables at 92.53, 71.57 and 67.71 minutes. Those test frequencies do not by themselves constitute TESS confirmations. Our fixed-period Gaia fits reduce prediction error by 95.5%, 92.7% and 88.0% respectively.

At 71.57 minutes, allowing alternating cycles reduces the in-sample residual sum by 20.8% but increases pooled prediction error by 0.05%. We retain the shorter photometric period for comparison. No new period discovery or binary classification is claimed.

## Methods
We ordered Gaia DR4 G visits by time and split them into four nearly equal blocks. At a fixed period P, we fitted three blocks and predicted the fourth. We repeated this for each block. We compare a constant, a sinusoid at f = 1/P, a model adding 2f, and one further adding f/2 and 3f/2. Each gain is one minus the ratio of pooled weighted prediction errors relative to the preceding model. A positive gain means better predictions. The periods were selected with the full series, so this tests waveform stability conditional on that choice.

The table also gives the fractional reduction in full-sample squared residuals for the last step, the minimum after deleting any one visit, and the value with equal weights. The last column counts how often 5,000 random sign flips of the two-harmonic residuals matched or exceeded the observed reduction after refitting. These tests assume independent symmetric errors. They do not account for the initial period search, multiple targets or correlated noise.

The files contain Gaia times in days from JD 2455197.5 and median-normalized brightness in millimagnitudes, positive toward brighter flux. We use positive finite fluxes and errors, propagate errors to magnitudes and weight by inverse variance. The Python script uses NumPy. Data from [ESA Gaia and DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4). Xinghang Yu, Tianjin University.

In the figure, colour distinguishes time blocks. The curve is a fit to all visits. The display trims the vertical range for clarity. The tests use every listed visit.

## Gaia DR4 periods by source

[Period index (JSON)](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/gaia-periodic-fields/code/five-period-comparisons/periods.json) and [full measurements (CSV)](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/followups/gaia-periodic-fields/code/five-period-comparisons/catalog.csv) include positions, visit counts, time spans, fitted amplitudes and phase shifts. The index includes prediction gains at P, with a harmonic and at twice P. The digits reproduce the folds. They do not specify the period uncertainties.

The longer fold tests whether successive cycles differ. It does not establish an orbital period.

|Source|P (min)|P (s)|Peak to peak (mmag)|2P (min)|
|---|---:|---:|---:|---:|
|Gaia DR4 1906064017330814720|21.9226563911|1315.359383466|200.56|43.8453127822|
|Gaia DR4 6689831375098568448|67.7073307707|4062.439846242|102.61|135.4146615414|
|Gaia DR4 5931797611893946880|71.5696673827|4294.180042962|48.97|143.1393347654|
|Gaia DR4 5369167895531930368|92.5263484155|5551.58090493|101.01|185.052696831|
|Gaia DR4 4048647245087934336|93.473829755|5608.4297853|96.07|186.94765951|
